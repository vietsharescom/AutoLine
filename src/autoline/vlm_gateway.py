"""ALN-FID-026 v0.3 (QĐ 331) — cổng VLM chung + Decision Policy phối hợp GPT ↔ đặc tính ↔ người xác nhận.

Thành phần (FID §3):
- `lop_enum()`            : danh sách tên lớp khoá (§3.2) — lấy từ cây lớp (L2 lop_loi + OTHER + UNCERTAIN), không ghi tay.
- `schema_goi_ten()`      : JSON schema đầu ra gọi tên theo `candidate_id` (không vẽ lại box).
- `kiem_dau_ra()`         : kiểm đầu ra model theo schema (T1).
- `quyet_dinh()`          : bảng luật §3.4 (+ §3.5 mức tự động, §3.5b phiếu DINOv2) — không bỏ phiếu ngầm, không tự thành nhãn.
- `Cong`                  : một request / ảnh · top-k · gọi lại khi sai tên · ngân sách (dừng khi vượt) · log (§3.6).
- Adapter: `AdapterGia` (test, không mạng). Adapter thật (OpenAI / Qwen) thêm sau, cùng giao diện `goi()` (T7).
Không gọi model trả tiền: ngân sách mặc định 0 USD (QĐ 318 — chạy thử cần README EXP + Andy duyệt USD).
"""
from __future__ import annotations

import json
import time
from dataclasses import dataclass, field
from pathlib import Path

import yaml

from autoline import canonical_taxonomy as CT

ROOT = Path(__file__).resolve().parents[2]
CFG = ROOT / "configs/vlm_gateway.yaml"
CONG_LOP = ROOT / "configs/cong_lop.yaml"

from autoline.ref018_v3 import QUYEN_TOI_DA, THANG  # noqa: E402 — QĐ 337: MỘT bộ trạng thái đặc tính = 7 bậc Sổ đặc tính REF-018 V3

VALIDITY = THANG                                   # trạng thái đặc tính hợp lệ (sheet C `trang_thai`)


def co_tham_quyen(trang_thai):
    """Đặc tính được tính là PHIẾU ở Decision Policy khi quyền tối đa của trạng thái ≥ xep_hang (≥ THRESHOLD_VALIDATED, QĐ 173 / 209 / 337)."""
    return QUYEN_TOI_DA[trang_thai] in ("xep_hang", "quyet_dinh")
TRANG_THAI = ("PREFILL", "REVIEW", "CONFLICT_REVIEW", "UNCERTAIN_REVIEW")
MUC = ("L1", "L2", "L3")
UNC = "UNCERTAIN"


# ------------------------------------------------------------------ §3.2 khoá tên lớp
def lop_enum(cay=None) -> list[str]:
    cay = cay or CT.load_cay()
    n = cay["nodes"]
    lop = [k for k, v in n.items() if v.get("tang") == "L2" and v.get("vai_tro") == "lop_loi"]
    return lop + ["OTHER", UNC]


def schema_goi_ten(enum=None) -> dict:
    enum = enum or lop_enum()
    return {
        "type": "object", "additionalProperties": False, "required": ["ket_qua"],
        "properties": {"ket_qua": {"type": "array", "items": {
            "type": "object", "additionalProperties": False,
            "required": ["candidate_id", "lop", "mo_ta", "do_tin", "ly_do"],   # strict json_schema: mọi trường phải required
            "properties": {
                "candidate_id": {"type": "string"},
                "lop": {"type": "string", "enum": list(enum)},
                "mo_ta": {"type": "string", "maxLength": 120},
                "do_tin": {"type": "number", "minimum": 0, "maximum": 1},
                "ly_do": {"type": "string", "maxLength": 200}}}}}}


def kiem_dau_ra(out, ids, enum=None) -> list[str]:
    """Lỗi schema của một đầu ra gọi tên (rỗng = hợp lệ). `ids` = candidate_id đã gửi."""
    enum = set(enum or lop_enum())
    loi = []
    if not isinstance(out, dict) or not isinstance(out.get("ket_qua"), list):
        return ["thieu ket_qua"]
    thay = set()
    for r in out["ket_qua"]:
        if not isinstance(r, dict):
            loi.append("dong khong phai object")
            continue
        cid = r.get("candidate_id")
        if cid not in ids:
            loi.append(f"candidate_id la: {cid}")
        thay.add(cid)
        if r.get("lop") not in enum:
            loi.append(f"lop ngoai danh sach: {r.get('lop')}")
        dt = r.get("do_tin")
        if not isinstance(dt, (int, float)) or not 0 <= dt <= 1:
            loi.append(f"do_tin sai: {dt}")
        if "box" in r or "bbox" in r:
            loi.append("khong duoc ve lai box")
    for cid in set(ids) - thay:
        loi.append(f"thieu candidate_id: {cid}")
    return loi


# ------------------------------------------------------------------ §3.5 mức tự động
def muc_lop(lop, mien="", cong=None) -> str:
    cong = cong if cong is not None else (yaml.safe_load(CONG_LOP.read_text(encoding="utf-8")) or {})
    dong = (cong.get("lop") or {}).get(lop) or {}
    m = (dong.get(mien) or {}).get("muc") or cong.get("mac_dinh", "L1")
    assert m in MUC, m
    return m


# ------------------------------------------------------------------ §3.4 Decision Policy
def quyet_dinh(dac_tinh=(), gpt=(), cau_hinh="A", dino=None, mien="", cong=None) -> dict:
    """Phối hợp một candidate.
    dac_tinh: [(lop, trang_thai), …] — đặc tính đo trên box theo `feature_id` Sổ đặc tính (FID-024); trang_thai ∈ 7 bậc sổ;
              chỉ trạng thái có thẩm quyền (`co_tham_quyen`) mới là phiếu; ngoài miền → không đưa vào (cờ riêng).
    gpt: [(lop, vai), …] — vai ∈ {"goi_ten", "discovery"}; mọi phiếu GPT = MỘT nguồn (§3.4 luật thêm, T4).
    cau_hinh: "A" (GPT không thấy Feature Card → độc lập) · "B" (đã thấy → không độc lập, T3).
    dino: lớp của bộ gọi lớp DINOv2 + đặc tính (§3.5b) — cùng nguồn với đặc tính.
    Trả: trang_thai · goi_y · so_phieu · y_kien_dac_tinh · ly_do. Không trạng thái nào tự thành nhãn — người xác nhận luôn quyết.
    """
    assert cau_hinh in ("A", "B")
    for _, v in dac_tinh:
        assert v in VALIDITY, v
    val = sorted({l for l, v in dac_tinh if co_tham_quyen(v)} | ({dino} if dino else set()))  # đặc tính + DINOv2 = 1 nguồn
    y_kien = "NO_OPINION" if not val else ("CONFLICT" if len(set(val)) > 1 else val[0])
    g = sorted({l for l, _ in gpt if l and l != UNC})
    G = (g[0] if len(g) == 1 else ("CONFLICT" if g else UNC)) if gpt else UNC

    def ket(tt, goi_y, phieu, ly_do):
        return {"trang_thai": tt, "goi_y": goi_y, "so_phieu": phieu, "y_kien_dac_tinh": y_kien, "ly_do": ly_do}

    def prefill_hay_review(x, phieu, ly_do):
        m = muc_lop(x, mien, cong)
        if m in ("L2", "L3"):
            return ket("PREFILL", x, phieu, f"{ly_do} · lớp {x} mức {m}")
        return ket("REVIEW", x, phieu, f"{ly_do} · lớp {x} mức L1 (chưa qua cổng) → chỉ gợi ý")

    if y_kien == "CONFLICT":
        return ket("CONFLICT_REVIEW", None, 0, f"đặc tính có thẩm quyền / DINOv2 chỉ nhiều lớp: {val}")
    if G == "CONFLICT":
        return ket("CONFLICT_REVIEW", None, 0, f"các phiếu GPT khác nhau: {g}")
    F = None if y_kien == "NO_OPINION" else y_kien
    if F and G != UNC:
        if F == G:
            phieu = 2 if cau_hinh == "A" else 1
            return prefill_hay_review(F, phieu, f"đặc tính = GPT ({'2 phiếu độc lập' if phieu == 2 else 'cấu hình B: 1 phiếu'})")
        return ket("CONFLICT_REVIEW", None, 0, f"đặc tính {F} ≠ GPT {G} — hiện cả 2, người phân xử")
    if F and G == UNC:
        return ket("REVIEW", F, 1, f"GPT UNCERTAIN · gợi ý theo đặc tính {F}")
    if G != UNC:
        return prefill_hay_review(G, 1, "GPT một mình (không đặc tính có thẩm quyền ≥ THRESHOLD_VALIDATED)")
    return ket("UNCERTAIN_REVIEW", None, 0, "không đặc tính có thẩm quyền + GPT UNCERTAIN")


# ------------------------------------------------------------------ §3.6 cổng: adapter · ngân sách · log
class VuotNganSach(RuntimeError):
    pass


class AdapterGia:
    """Adapter test (không mạng, 0 USD): trả lớp theo bảng `tra` (candidate_id → lop) hoặc theo hàm."""
    ten = "gia"

    def __init__(self, tra=None, ham=None, usd=0.0):
        self.tra, self.ham, self.usd, self.so_lan = tra or {}, ham, usd, 0

    def goi(self, anh_id, boxes, prompt, schema, lan=0):
        self.so_lan += 1
        if self.ham:
            return self.ham(anh_id, boxes, lan), self.usd
        return {"ket_qua": [{"candidate_id": b["candidate_id"], "lop": self.tra.get(b["candidate_id"], UNC),
                             "do_tin": 0.5, "ly_do": "gia"} for b in boxes]}, self.usd


def doc_khoa(text, nhan):
    """Giá trị dòng `<nhan> = <giá trị>` trong tệp env; KHÔNG bao giờ in / ghi giá trị (chỉ tên dòng khi thiếu)."""
    ten = []
    for ln in text.splitlines():
        ln = ln.strip()
        if not ln or ln.startswith("#") or "=" not in ln:
            continue
        k, v = ln.split("=", 1)
        ten.append(k.strip())
        if k.strip() == nhan:
            return v.strip().strip('"').strip("'")
    raise SystemExit(f"env_file không có dòng `{nhan} = …`; tên các dòng: {ten}")


class AdapterOpenAI:
    """T28c (QĐ 333): GPT thật qua OpenAI chat completions + json_schema strict. Chỉ dùng khi README EXP + USD đã duyệt.
    `prompt` = {"system", "user", "images": [jpeg bytes]}. USD tính từ usage × đơn giá cấu hình. Khoá đọc lúc chạy, không in / ghi."""
    ten = "openai"

    def __init__(self, cfg):
        from openai import OpenAI
        for k in ("model_id", "env_file", "key_label", "usd_moi_trieu_token_vao", "usd_moi_trieu_token_ra"):
            if not cfg.get(k) or cfg.get(k) == "CHUA_CHON":
                raise SystemExit(f"AdapterOpenAI: thiếu `{k}` trong cấu hình")
        self.cfg = cfg
        khoa = doc_khoa(Path(cfg["env_file"]).read_text(encoding="utf-8"), cfg["key_label"])
        self.client = OpenAI(api_key=khoa)
        del khoa
        self.tho = []          # request meta + response thô (không gồm ảnh / khoá)

    def goi(self, anh_id, boxes, prompt, schema, lan=0):
        import base64
        content = [{"type": "text", "text": prompt["user"]}]
        for b in prompt["images"]:
            content.append({"type": "image_url", "image_url": {"url": "data:image/jpeg;base64," + base64.b64encode(b).decode(),
                                                               "detail": self.cfg.get("image_detail", "high")}})
        t0 = time.time()
        r = self.client.chat.completions.create(
            model=self.cfg["model_id"], max_completion_tokens=int(self.cfg.get("max_completion_tokens", 2000)),
            messages=[{"role": "system", "content": prompt["system"]}, {"role": "user", "content": content}],
            response_format={"type": "json_schema", "json_schema": {"name": "goi_ten", "schema": schema, "strict": True}})
        vao, ra = r.usage.prompt_tokens, r.usage.completion_tokens
        usd = vao / 1e6 * float(self.cfg["usd_moi_trieu_token_vao"]) + ra / 1e6 * float(self.cfg["usd_moi_trieu_token_ra"])
        raw = r.choices[0].message.content
        try:
            out = json.loads(raw)
        except (TypeError, ValueError):
            out = None
        self.tho.append({"anh_id": anh_id, "lan": lan, "model_tra": r.model, "tok_vao": vao, "tok_ra": ra, "usd": round(usd, 6),
                         "giay": round(time.time() - t0, 2), "raw": raw})
        return out, usd


def tao_adapter(cfg, **kw):
    a = cfg.get("adapter", "gia")
    if a == "gia":
        return AdapterGia(**kw)
    if a == "openai":
        return AdapterOpenAI(cfg)
    raise NotImplementedError(f"adapter {a} chưa có (Qwen / model khác: thêm adapter cùng giao diện goi())")


@dataclass
class Cong:
    cfg: dict = field(default_factory=lambda: yaml.safe_load(CFG.read_text(encoding="utf-8")))
    adapter: object = None
    enum: list = None
    da_tieu_usd: float = 0.0
    log: list = field(default_factory=list)
    ghi_log: bool = False

    def __post_init__(self):
        self.enum = self.enum or lop_enum()
        self.adapter = self.adapter or tao_adapter(self.cfg)
        self.schema = schema_goi_ten(self.enum)

    def _ngan_sach(self):
        u = float(self.cfg.get("uoc_usd_moi_anh", 0))
        if u > float(self.cfg.get("ngan_sach_usd_anh", 0)) or self.da_tieu_usd + u > float(self.cfg.get("ngan_sach_usd_lo", 0)):
            raise VuotNganSach(f"ước {u} USD / ảnh · đã tiêu {self.da_tieu_usd} · trần ảnh {self.cfg.get('ngan_sach_usd_anh')} · trần lô {self.cfg.get('ngan_sach_usd_lo')} → DỪNG")

    def goi_ten(self, anh_id, candidates, prompt=""):
        """Một request / ảnh. candidates: [{candidate_id, diem, …}]. Trả {candidate_id: {lop, do_tin, ly_do, schema_fail}}."""
        xep = sorted(candidates, key=lambda c: -float(c.get("diem", 0)))
        k = int(self.cfg.get("top_k", 7))
        gui, bo = xep[:k], xep[k:]
        self._ngan_sach()
        t0 = time.time()
        ids = [c["candidate_id"] for c in gui]
        out, loi, usd = None, [], 0.0
        for lan in range(int(self.cfg.get("retry", 2)) + 1):
            out, u = self.adapter.goi(anh_id, gui, prompt, self.schema, lan)
            usd += float(u)
            loi = kiem_dau_ra(out, ids, self.enum)
            if not loi:
                break
        self.da_tieu_usd += usd
        hong = bool(loi)
        kq = {}
        if hong:
            kq = {i: {"lop": UNC, "do_tin": 0.0, "ly_do": "schema_fail", "schema_fail": True} for i in ids}
        else:
            for r in out["ket_qua"]:
                kq[r["candidate_id"]] = {"lop": r["lop"], "do_tin": float(r["do_tin"]), "ly_do": r.get("ly_do", ""),
                                         "mo_ta": r.get("mo_ta", ""), "schema_fail": False}
        rec = {"anh_id": anh_id, "adapter": getattr(self.adapter, "ten", "?"), "model_id": self.cfg.get("model_id"),
               "prompt_version": self.cfg.get("prompt_version"), "cau_hinh": self.cfg.get("cau_hinh"),
               "so_box_vao": len(candidates), "so_box_gui": len(gui),
               "khong_gui": [{"candidate_id": c["candidate_id"], "ly_do": f"ngoai top_k {k}"} for c in bo],
               "usd": round(usd, 6), "giay": round(time.time() - t0, 3), "schema_fail": hong, "loi": loi[:5]}
        self.log.append(rec)
        if self.ghi_log:
            p = ROOT / self.cfg.get("log", "runs/vlm_gateway/log.jsonl")
            p.parent.mkdir(parents=True, exist_ok=True)
            with open(p, "a", encoding="utf-8") as f:
                f.write(json.dumps(rec, ensure_ascii=False) + "\n")
        return kq
