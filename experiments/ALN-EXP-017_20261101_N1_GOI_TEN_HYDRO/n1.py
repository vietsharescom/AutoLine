"""ALN-EXP-017 N1 — gọi tên trên box chuyên gia Hydro: so sánh chính M2 (12 thuộc tính + g5) vs M1 (GPT chọn 1 trong 7) (README §2, QĐ 78–79).
Thử khô:    python experiments/ALN-EXP-017_20261101_N1_GOI_TEN_HYDRO/n1.py --thu-kho      → runs/ALN-EXP-017/dry/ (chỉ token / lỗi, KHÔNG chấm)
Chính thức: python scripts/run_exp.py ALN-EXP-017 -- python …/n1.py --chinh-thuc    (bị chặn tới khi config có đơn giá + trần USD)
Khoá OpenAI đọc lúc chạy từ env_file (Andy #502) — không in, không ghi log, không chép vào D:\\AutoLine. Ảnh gửi qua leak_guard (mã mờ).
Ghi dồn goi_ten.jsonl từng lượt; chạy lại không gọi lại lượt đã có."""
import argparse
import base64
import importlib.util
import json
import random
import sys
import threading
import time
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import cv2
import numpy as np
import yaml

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "src"))
CFG = yaml.safe_load((HERE / "config.yaml").read_text(encoding="utf-8"))
RUNS = ROOT / "runs" / "ALN-EXP-017"


# ---------------------------------------------------------------- §2.1 chọn đơn vị
def _cham(a, b):
    ax, ay, aw, ah = a
    bx, by, bw, bh = b
    return min(ax + aw, bx + bw) > max(ax, bx) and min(ay + ah, by + bh) > max(ay, by)


def _sat_mep(b, m):
    x, y, w, h = b["bbox"]
    return x <= m or y <= m or x + w >= b["W"] - m or y + h >= b["H"] - m


def chon_don_vi(boxes, cfg):
    """Mỗi (nhóm vết, lớp) 1 box theo seed: ưu tiên không chạm box lớp khác cùng khung, rồi không sát mép; ghi cờ `da_nhan` / `edge_cut`."""
    theo_khung = defaultdict(list)
    for b in boxes:
        theo_khung[b["khung"]].append(b)
    nhom = defaultdict(list)
    for b in boxes:
        if b["bbox"][2] >= cfg["canh_min_px"] and b["bbox"][3] >= cfg["canh_min_px"]:
            nhom[(b["nhom"], b["lop"])].append(b)
    rng = random.Random(cfg["seed"])
    out = []
    for k in sorted(nhom):
        def chong(b):
            return sorted({o["lop"] for o in theo_khung[b["khung"]] if o["lop"] != b["lop"] and _cham(o["bbox"], b["bbox"])})
        bs = sorted(nhom[k], key=lambda b: (b["khung"], list(b["bbox"])))
        hang = min((bool(chong(b)), _sat_mep(b, cfg["mep_px"])) for b in bs)
        b = rng.choice([b for b in bs if (bool(chong(b)), _sat_mep(b, cfg["mep_px"])) == hang])
        out.append({"id": f"{k[0]}|{k[1]}", "nhom": k[0], "lop": k[1], "khung": b["khung"], "bbox": list(b["bbox"]), "W": b["W"], "H": b["H"],
                    "cap": b["cap"], "da_nhan": chong(b), "edge_cut": _sat_mep(b, cfg["mep_px"])})
    return out


# ---------------------------------------------------------------- F12: 2 ảnh / lượt
def ve_khung(im, bbox, cfg):
    """Khung vẽ NGOÀI box (cách khung_le_px), không che pixel trong box."""
    a = im.copy()
    x, y, w, h = (int(round(v)) for v in bbox)
    le, t = cfg["khung_le_px"], cfg["khung_day_px"]
    H, W = a.shape[:2]
    ix0, iy0, ix1, iy1 = x - le, y - le, x + w + le, y + h + le                 # mép trong của khung (loại trừ)
    ox0, oy0, ox1, oy1 = max(0, ix0 - t), max(0, iy0 - t), min(W, ix1 + t), min(H, iy1 + t)
    m = np.zeros((H, W), bool)
    m[oy0:oy1, ox0:ox1] = True
    m[max(0, iy0):max(0, iy1), max(0, ix0):max(0, ix1)] = False
    a[m] = cfg["khung_mau_bgr"]
    return a


def _co(a, canh):
    s = canh / max(a.shape[:2])
    return cv2.resize(a, (max(1, round(a.shape[1] * s)), max(1, round(a.shape[0] * s))), interpolation=cv2.INTER_AREA if s < 1 else cv2.INTER_CUBIC)


def hai_anh(im, bbox, cfg):
    """-> (ảnh thu nhỏ có khung, crop có lề, meta biến đổi toạ độ)."""
    goc = ve_khung(im, bbox, cfg)
    x, y, w, h = (int(round(v)) for v in bbox)
    le = max(int(round(cfg["crop_le_ti_le"] * max(w, h))), cfg["crop_le_min_px"])
    H, W = im.shape[:2]
    c = [max(0, x - le), max(0, y - le), min(W, x + w + le), min(H, y + h + le)]
    thu, crop = _co(goc, cfg["thu_nho_canh_dai_px"]), _co(goc[c[1]:c[3], c[0]:c[2]], cfg["crop_canh_dai_px"])
    return thu, crop, {"goc_wh": [W, H], "thu_nho_wh": [thu.shape[1], thu.shape[0]], "crop_xyxy": c, "crop_wh": [crop.shape[1], crop.shape[0]],
                       "le_px": le}


def ma_hoa(a, q):
    ok, b = cv2.imencode(".jpg", a, [cv2.IMWRITE_JPEG_QUALITY, q])
    if not ok:
        raise RuntimeError("không mã hoá được JPEG")
    return b.tobytes()


# ---------------------------------------------------------------- khoá API
def doc_khoa(text, nhan):
    """Giá trị của dòng `<nhan> = <giá trị>`; không thấy → dừng, chỉ in TÊN các dòng (không bao giờ in giá trị)."""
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


# ---------------------------------------------------------------- M1 đa số (QĐ 78)
def m1_da_so(labels):
    """3 lượt (None = lượt error) → đa số >= 2 / 3 (1 / 1 khi thử khô 1 lượt). Không đa số → uncertain `phieu_lech`; quá ít lượt hợp lệ → error."""
    can = (2 * len(labels) + 2) // 3
    ok = [l for l in labels if l is not None]
    rec = {"status": None, "suggested_class": None, "uncertainty_type": None, "uncertainty_reason": None, "ly_do_m1": None}
    if len(ok) < can:
        return {**rec, "status": "error"}
    top, n = Counter(ok).most_common(1)[0]
    if n < can:
        return {**rec, "status": "uncertain", "uncertainty_type": "may", "uncertainty_reason": "phieu_lech"}
    if top == "uncertain":
        return {**rec, "status": "uncertain", "ly_do_m1": "gpt_chon_uncertain"}
    return {**rec, "status": "suggested", "suggested_class": top}


# ---------------------------------------------------------------- §2.3 chỉ số + KTC + kết luận
def macro(cap):
    """cap = [(lớp chuyên gia, lớp gợi ý hoặc None)]; None (uncertain / error / ngoài phạm vi) = sai. Trung bình đều theo lớp có mặt."""
    n, d = Counter(), Counter()
    for lop, g in cap:
        n[lop] += 1
        d[lop] += g == lop
    return float(np.mean([d[l] / n[l] for l in n])) if n else float("nan")


def do_phu(goi_y):
    return sum(g is not None for g in goi_y) / len(goi_y) if goi_y else float("nan")


def delta_ktc(don, n, seed):
    """Δ = macro(M2) − macro(M1), KTC 95 % percentile, rút CỤM có hoàn lại (cùng chỉ số cụm cho 2 nhánh — stats._draws, FID-000 §3.9–3.10).
    Lớp vắng trong một lần rút → bỏ lớp đó khỏi trung bình lần đó (đếm `lan_thieu_lop`)."""
    from autoline import stats
    lops = sorted({d["lop"] for d in don})
    cums = sorted({d["cum"] for d in don})
    ci = {c: i for i, c in enumerate(cums)}
    li = {l: j for j, l in enumerate(lops)}
    N, A, B = (np.zeros((len(cums), len(lops))) for _ in range(3))
    for d in don:
        i, j = ci[d["cum"]], li[d["lop"]]
        N[i, j] += 1
        A[i, j] += d["m1"] == d["lop"]
        B[i, j] += d["m2"] == d["lop"]
    units = stats._sorted_units([stats.Unit(id=c, num=0.0, den=1.0) for c in cums])
    idx = np.array([ci[u.id] for u in units])[stats._draws(units, n, seed)]
    n_, a_, b_ = N[idx].sum(1), A[idx].sum(1), B[idx].sum(1)
    co = n_ > 0
    with np.errstate(divide="ignore", invalid="ignore"):
        ma = np.where(co, a_ / n_, np.nan)
        mb = np.where(co, b_ / n_, np.nan)
    dl = np.nanmean(mb, 1) - np.nanmean(ma, 1)
    point = macro([(d["lop"], d["m2"]) for d in don]) - macro([(d["lop"], d["m1"]) for d in don])
    low, high = (float(x) for x in np.percentile(dl, [2.5, 97.5]))
    return {"delta": point, "low": low, "high": high, "n_cum": len(cums), "n_lan": n, "seed": seed,
            "lan_thieu_lop": int((~co).any(1).sum())}


def ket_luan(r, phu_m2, delta_min, phu_min):
    """Bảng F07 (CONS-028 §2.10) + FID-000 §3.10: FAIL = cận trên ≤ 0 · PASS cần cận dưới > 0, Δ̂ ≥ δ, độ phủ ≥ c_min."""
    if r["high"] <= 0:
        return "FAIL"
    if r["low"] > 0:
        if r["delta"] < delta_min:
            return "M2_HON_DUOI_MUC"
        if phu_m2 < phu_min:
            return "M2_HON_PHU_THAP"
        return "PASS"
    return "INCONCLUSIVE"


# ---------------------------------------------------------------- §2.4 chi phí
def kiem_chi_phi(gia, tok_vao, tok_ra, chinh_thuc):
    """USD đã dùng; vượt trần → dừng. Lượt chính thức bị chặn khi chưa có đơn giá hoặc trần (README §2.4)."""
    if None in (gia["usd_moi_trieu_token_vao"], gia["usd_moi_trieu_token_ra"], gia["tran_usd"]):
        if chinh_thuc:
            raise SystemExit("chưa có đơn giá / trần USD trong config — lượt chính thức bị chặn (README §2.4)")
        return None
    usd = tok_vao / 1e6 * gia["usd_moi_trieu_token_vao"] + tok_ra / 1e6 * gia["usd_moi_trieu_token_ra"]
    if usd > gia["tran_usd"]:
        raise SystemExit(f"vượt trần {gia['tran_usd']} USD (đã {usd:.4f}) — dừng, hỏi Andy")
    return usd


def da_co(path):
    p = Path(path)
    if not p.exists():
        return set()
    return {r["key"] for r in (json.loads(x) for x in p.read_text(encoding="utf-8").splitlines() if x.strip()) if not r.get("error")}


# ---------------------------------------------------------------- gọi GPT
def _kiem_m1(o, schema):
    return isinstance(o, dict) and set(o) == set(schema["required"]) and o.get("label") in schema["properties"]["label"]["enum"]


def goi(client, req, schema, ten_schema, cfg_api):
    """1 lượt: system + 2 ảnh (mã mờ) → JSON theo schema strict. Không đúng schema → gọi lại 1 lần → error."""
    from autoline import g5
    content = [{"type": "text", "text": req["user"]}]
    for im in req["images"]:
        content.append({"type": "image_url", "image_url": {"url": f"data:{req['mime']};base64,{base64.b64encode(im['pixels']).decode()}",
                                                           "detail": cfg_api["image_detail"]}})
    kw = {"model": cfg_api["model"], "max_completion_tokens": cfg_api["max_completion_tokens"],
          "messages": [{"role": "system", "content": req["system"]}, {"role": "user", "content": content}],
          "response_format": {"type": "json_schema", "json_schema": {"name": ten_schema, "schema": schema, "strict": True}}}
    tok_vao = tok_ra = 0
    out = {}
    for lan in range(2):
        t0 = time.time()
        r = client.chat.completions.create(**kw)
        tok_vao += r.usage.prompt_tokens
        tok_ra += r.usage.completion_tokens
        raw = r.choices[0].message.content
        try:
            o = json.loads(raw)
        except (TypeError, ValueError):
            o = None
        ok = g5.kiem_dau_ra(o) if ten_schema == "m2" else _kiem_m1(o, schema)
        out = {"raw": raw, "parsed": o if ok else None, "model_tra": r.model, "s": round(time.time() - t0, 2), "lan_goi": lan + 1}
        if ok:
            break
    out.update(tok_vao=tok_vao, tok_ra=tok_ra, schema_ok=out["parsed"] is not None)
    if not out["schema_ok"]:
        out["error"] = "ngoai_schema_2_lan"
    return out


def chuan_bi(u, D, pj, ten):
    from PIL import Image

    from autoline import declare, leak_guard
    im = cv2.imdecode(np.fromfile(str(D["raw"] / D["khung"][u["khung"]]["tep"]), np.uint8), cv2.IMREAD_COLOR)
    thu, crop, meta = hai_anh(im, u["bbox"], CFG["anh"])
    anh = []
    for a in (thu, crop):
        b = ma_hoa(a, CFG["anh"]["jpeg_q"])
        _, sha = leak_guard.canonical_pixels(Image.fromarray(cv2.cvtColor(a, cv2.COLOR_BGR2RGB)))
        anh.append((leak_guard.opaque_image_id(sha), b))
    req = declare.tao_request(pj, ten, anh, {"model": CFG["api"]["model"]})
    leak_guard.preflight("vlm_call", request=req)
    return req, meta


def chay_goi(units, D, luot, out_dir, chinh_thuc):
    from openai import OpenAI

    from autoline import declare
    pj = declare.load_project()
    khoa = doc_khoa(Path(CFG["api"]["env_file"]).read_text(encoding="utf-8"), CFG["api"]["key_label"])
    client = OpenAI(api_key=khoa)
    del khoa
    out_dir.mkdir(parents=True, exist_ok=True)
    f = out_dir / "goi_ten.jsonl"
    xong = da_co(f)
    viec = [(u, nh, l) for u in units for nh in CFG["nhanh"]["chinh"] for l in range(luot) if f"{u['id']}|{nh}|{l}" not in xong]
    print(f"goi: {len(xong)} lượt đã có, còn {len(viec)}", flush=True)
    lock, dung = threading.Lock(), threading.Event()
    cu = doc_ban_ghi(f) if f.exists() else []                                   # trần tính cả lượt đã gọi ở lần chạy trước
    tong = {"vao": sum(r.get("tok_vao", 0) for r in cu), "ra": sum(r.get("tok_ra", 0) for r in cu)}
    kiem_chi_phi(CFG["chi_phi"], tong["vao"], tong["ra"], chinh_thuc)

    def mot(v):
        if dung.is_set():
            return
        u, nh, l = v
        ten = nh.lower()
        rec = {"key": f"{u['id']}|{nh}|{l}", "don_vi": u["id"], "nhanh": nh, "luot": l}
        try:
            req, meta = chuan_bi(u, D, pj, ten)
            rec.update(versions=req["versions"], anh_ma=[i["opaque_image_id"] for i in req["images"]], anh_meta=meta)
            for k in range(CFG["api"]["goi_lai_khi_loi_mang"]):
                try:
                    rec.update(goi(client, req, pj["schemas"][ten], ten, CFG["api"]))
                    break
                except Exception as e:  # mạng / hết hạn mức → dừng hết nếu là lỗi khoá / tiền
                    msg = f"{type(e).__name__}: {str(e)[:300]}"
                    rec["error"] = msg
                    if any(s in msg for s in ("insufficient_quota", "invalid_api_key", "model_not_found", "does not exist")):
                        dung.set()
                        break
                    time.sleep(5 * (k + 1))
        except Exception as e:
            rec["error"] = f"{type(e).__name__}: {str(e)[:300]}"
        with lock:
            tong["vao"] += rec.get("tok_vao", 0)
            tong["ra"] += rec.get("tok_ra", 0)
            with f.open("a", encoding="utf-8") as fh:
                fh.write(json.dumps(rec, ensure_ascii=False) + "\n")
            try:
                kiem_chi_phi(CFG["chi_phi"], tong["vao"], tong["ra"], chinh_thuc)
            except SystemExit:
                dung.set()
                raise

    with ThreadPoolExecutor(CFG["api"]["luong"]) as ex:
        list(ex.map(mot, viec))
    if dung.is_set():
        raise SystemExit("DỪNG: lỗi khoá / model / hạn mức hoặc vượt trần — xem dòng cuối goi_ten.jsonl")
    return f


def doc_ban_ghi(f):
    moi = {}
    for x in f.read_text(encoding="utf-8").splitlines():
        if x.strip():
            r = json.loads(x)
            if r["key"] not in moi or not r.get("error"):
                moi[r["key"]] = r
    return list(moi.values())


def tom_tat_thu_kho(f, n_don_vi):
    """Thử khô: CHỈ token / thời gian / lỗi / schema — không đối chiếu lớp chuyên gia (không nhìn kết quả gọi tên)."""
    rs = doc_ban_ghi(f)
    tt = {}
    for nh in CFG["nhanh"]["chinh"]:
        x = [r for r in rs if r["nhanh"] == nh]
        ok = [r for r in x if not r.get("error")]
        tt[nh] = {"luot": len(x), "ok": len(ok), "loi": sorted({r.get("error", "")[:120] for r in x if r.get("error")}),
                  "goi_lai_schema": sum(r.get("lan_goi", 1) > 1 for r in ok),
                  "tok_vao_tb": round(float(np.mean([r["tok_vao"] for r in ok])), 1) if ok else None,
                  "tok_ra_tb": round(float(np.mean([r["tok_ra"] for r in ok])), 1) if ok else None,
                  "giay_tb": round(float(np.mean([r["s"] for r in ok])), 2) if ok else None,
                  "model_tra": sorted({r.get("model_tra") for r in ok})}
    luot_chinh = 236 * CFG["nhanh"]["luot"]
    du = {nh: {"tok_vao": round(tt[nh]["tok_vao_tb"] * luot_chinh) if tt[nh]["tok_vao_tb"] else None,
               "tok_ra": round(tt[nh]["tok_ra_tb"] * luot_chinh) if tt[nh]["tok_ra_tb"] else None} for nh in tt}
    return {"so_don_vi": n_don_vi, "nhanh": tt, "du_toan_token_luot_chinh": du, "luot_moi_nhanh_luot_chinh": luot_chinh}


# ---------------------------------------------------------------- phần chấm (QĐ 80)
def tong_hop(rs, units, td, luot, nhanh=("M1", "M2")):
    """Gom lượt → kết quả đơn vị. Thiếu lượt / lượt lỗi → M1 theo m1_da_so, M2 → error (g5 bước 0). Gợi ý = lớp khi `suggested`, None nếu khác."""
    from autoline import g5
    by = defaultdict(dict)
    for r in rs:
        by[(r["don_vi"], r["nhanh"])][r["luot"]] = r
    out = []
    for u in units:
        k = dict(u)
        if "M1" in nhanh:
            ls = [((by[(u["id"], "M1")].get(l) or {}).get("parsed") or {}).get("label") for l in range(luot)]
            r1 = m1_da_so(ls)
            k.update(m1=r1["suggested_class"], m1_status=r1["status"], m1_luot=ls)
        if "M2" in nhanh:
            os_ = [(by[(u["id"], "M2")].get(l) or {}).get("parsed") for l in range(luot)]
            r2 = g5.decide(os_, td, variant="M2", che_do=CFG["nhanh"]["m2_che_do"], meta={"model": CFG["api"]["model"]})
            k.update(m2=r2["suggested_class"] if r2["status"] == "suggested" else None, m2_status=r2["status"], m2_reason=r2["uncertainty_reason"],
                     m2_lech=max((sum(a["attributes"][t] != b["attributes"][t] for t in a["attributes"]) for i, a in enumerate(os_) for b in os_[i + 1:]
                                  if a and b), default=None))
        out.append(k)
    return out


def m0_theo_fold(units):
    """M0 (khám phá): lớp đông nhất ở phần train của fold (đơn vị thuộc fold khác); hoà → tên lớp nhỏ nhất."""
    out = {}
    for f in sorted({u["fold"] for u in units}):
        c = Counter(u["lop"] for u in units if u["fold"] != f)
        out[f] = min(c, key=lambda l: (-c[l], l))
    return out


def ma_tran(cap):
    m = defaultdict(Counter)
    for lop, g in cap:
        m[lop][g if g is not None else "uncertain"] += 1
    return {k: dict(v) for k, v in m.items()}


def chi_phi(rs, gia, so_anh, so_vet):
    tv, tr = sum(r.get("tok_vao", 0) for r in rs), sum(r.get("tok_ra", 0) for r in rs)
    usd = tv / 1e6 * gia["usd_moi_trieu_token_vao"] + tr / 1e6 * gia["usd_moi_trieu_token_ra"]
    return {"luot_goi": len(rs), "tok_vao": tv, "tok_ra": tr, "tok_vao_tb": tv / len(rs) if rs else None, "tok_ra_tb": tr / len(rs) if rs else None,
            "usd": usd, "usd_moi_anh": usd / so_anh if so_anh else None, "usd_moi_vet": usd / so_vet if so_vet else None,
            "crop_moi_anh": so_vet / so_anh if so_anh else None, "gia": "V2 bên thứ ba, chưa xác nhận"}


def nhom_da_xem():
    """67 nhóm Andy xem khi đặt luật (REF-011: bảng mẫu 51 ô + bài kiểm 1, 2) — như RPT-009 tao_bai_kiem_mu.nhom_da_xem."""
    ref = ROOT / "docs/records/references/ALN-REF-011"
    s = {f"C{x['cap']}:{x['ma_vet']}" for x in json.loads((ref / "mau_51.json").read_text(encoding="utf-8"))}
    for f in ("dap_an.json", "dap_an_2.json"):
        for x in json.loads((ref / f).read_text(encoding="utf-8"))["bai"]:
            s.add(f"C{int(x['tep'].split('/')[0].split('_')[1])}:{x['ma_vet']}")
    return s


def _phan(kq, loc):
    x = [k for k in kq if loc(k)]
    return {"n": len(x), "macro_m1": macro([(k["lop"], k["m1"]) for k in x]), "macro_m2": macro([(k["lop"], k["m2"]) for k in x]),
            "phu_m1": do_phu([k["m1"] for k in x]), "phu_m2": do_phu([k["m2"] for k in x])}


def cham(kq, rs, so_anh):
    c = CFG["chi_so"]
    m0 = m0_theo_fold(kq)
    for k in kq:
        k["m0"] = m0[k["fold"]]
    r = delta_ktc(kq, c["bootstrap_n"], c["bootstrap_seed"])
    phu2 = do_phu([k["m2"] for k in kq])
    lops = sorted({k["lop"] for k in kq})

    def dung_khi_goi(nh):
        x = [k for k in kq if k[nh] is not None]
        return sum(k[nh] == k["lop"] for k in x) / len(x) if x else None
    return {
        "so_don_vi": len(kq), "chinh": {"macro_m1": macro([(k["lop"], k["m1"]) for k in kq]), "macro_m2": macro([(k["lop"], k["m2"]) for k in kq]),
                                         "delta": r, "phu_m1": do_phu([k["m1"] for k in kq]), "phu_m2": phu2,
                                         "ket_luan": ket_luan(r, phu2, c["delta_min"], c["phu_min"]), "delta_min": c["delta_min"], "phu_min": c["phu_min"]},
        "kham_pha": {"macro_m0": macro([(k["lop"], k["m0"]) for k in kq]), "m0_theo_fold": m0},
        "bao_them": {
            "dung_tren_phan_goi_ten": {"m1": dung_khi_goi("m1"), "m2": dung_khi_goi("m2")},
            "theo_lop": {l: {"n": sum(k["lop"] == l for k in kq), "m1": sum(k["lop"] == l and k["m1"] == l for k in kq),
                             "m2": sum(k["lop"] == l and k["m2"] == l for k in kq)} for l in lops},
            "ma_tran_m1": ma_tran([(k["lop"], k["m1"]) for k in kq]), "ma_tran_m2": ma_tran([(k["lop"], k["m2"]) for k in kq]),
            "status_m1": dict(Counter(k["m1_status"] for k in kq)), "status_m2": dict(Counter(k["m2_status"] for k in kq)),
            "ly_do_m2": dict(Counter(k["m2_reason"] for k in kq if k["m2_reason"])),
            "nhat_quan_m1_3_3": sum(len(set(k["m1_luot"])) == 1 and None not in k["m1_luot"] for k in kq) / len(kq),
            "m2_lech_toi_da": dict(Counter(k["m2_lech"] for k in kq)),
            "theo_cap": {cp: _phan(kq, lambda k, cp=cp: k["cap"] == cp) for cp in sorted({k["cap"] for k in kq})},
            "khong_xem_khi_dat_luat": _phan(kq, lambda k: not k["da_xem"]), "da_xem_khi_dat_luat": _phan(kq, lambda k: k["da_xem"]),
            # số phụ (như QĐ 72): gọi lớp chuyên gia HOẶC một lớp box chồng (`da_nhan`) = đúng
            "so_phu_da_nhan": {nh: macro([(k["lop"], k["lop"] if k[nh] in [k["lop"], *k["da_nhan"]] else None) for k in kq])
                               for nh in ("m1", "m2")},
            "co_edge_cut": sum(k["edge_cut"] for k in kq), "co_da_nhan": sum(bool(k["da_nhan"]) for k in kq)},
        "chi_phi": chi_phi(rs, CFG["chi_phi"], so_anh, len(kq)),
    }


def main():
    ap = argparse.ArgumentParser()
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--thu-kho", action="store_true")
    g.add_argument("--chinh-thuc", action="store_true")
    a = ap.parse_args()
    sp = importlib.util.spec_from_file_location("exp016", ROOT / "experiments/ALN-EXP-016_20261101_HYDRO_DATA_CHUAN_LOP/do.py")
    X = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(X)
    D = X.nap({"du_lieu": CFG["du_lieu"]})
    units = chon_don_vi(D["boxes"], CFG["chon_don_vi"])
    print(f"đơn vị: {len(units)}", flush=True)
    if a.thu_kho:
        units = sorted(random.Random(CFG["chon_don_vi"]["seed"]).sample(units, CFG["thu_kho"]["so_don_vi"]), key=lambda u: u["id"])
        f = chay_goi(units, D, CFG["thu_kho"]["luot"], RUNS / "dry", chinh_thuc=False)
        tt = tom_tat_thu_kho(f, len(units))
        (RUNS / "dry" / "tom_tat_thu_kho.json").write_text(json.dumps(tt, ensure_ascii=False, indent=1), encoding="utf-8")
        print(json.dumps(tt, ensure_ascii=False, indent=1))
        return
    kiem_chi_phi(CFG["chi_phi"], 0, 0, chinh_thuc=True)
    lock = json.loads((ROOT / CFG["du_lieu"]["split"] / "split_hydro_lock.json").read_text(encoding="utf-8"))
    cum = {n: (f"cum{i:03d}", c["fold"]) for i, c in enumerate(lock["fold_cum"]) for n in c["nhom"]}
    da_xem = nhom_da_xem()
    for u in units:
        u["cum"], u["fold"] = cum[u["nhom"]]
        u["da_xem"] = u["nhom"] in da_xem
    out = RUNS / "chinh"
    f = chay_goi(units, D, CFG["nhanh"]["luot"], out, chinh_thuc=True)
    rs = doc_ban_ghi(f)
    loi = [r for r in rs if r.get("error")]
    from autoline import declare
    kq = tong_hop(rs, units, declare.load_tu_dien(), CFG["nhanh"]["luot"])
    bc = cham(kq, rs, so_anh=len({u["khung"] for u in units}))
    bc["luot_loi_con_lai"] = len(loi)
    bc["goi_ten_jsonl_sha256"] = __import__("hashlib").sha256(f.read_bytes()).hexdigest()
    bc["config_sha256"] = __import__("hashlib").sha256((HERE / "config.yaml").read_bytes()).hexdigest()
    (out / "don_vi.jsonl").write_text("\n".join(json.dumps(k, ensure_ascii=False) for k in kq) + "\n", encoding="utf-8")
    (out / "ket_qua.json").write_text(json.dumps(bc, ensure_ascii=False, indent=1), encoding="utf-8")
    (HERE / "ket_qua.json").write_text(json.dumps(bc, ensure_ascii=False, indent=1), encoding="utf-8")   # bản trong git (chỉ số, không ảnh)
    print(json.dumps({"chinh": bc["chinh"], "chi_phi": bc["chi_phi"], "luot_loi_con_lai": len(loi)}, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
