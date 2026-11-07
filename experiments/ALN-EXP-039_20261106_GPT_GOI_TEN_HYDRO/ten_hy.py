"""ALN-EXP-039 — GPT zero-shot tự gọi tên vết trên 258 khung Hydro E1 (README v0.1 APPROVED, QĐ 157).

    python scripts/run_exp.py ALN-EXP-039 -- python experiments/ALN-EXP-039_20261106_GPT_GOI_TEN_HYDRO/ten_hy.py --buoc thu
Bước: thu (3 khung + ước chi phí) · goi (phần còn lại) · cham (0 USD: bảng + hình).
Dùng lại `e1.py` (ALN-EXP-019): nap_hy · chon_khung_sach (đọc tệp đã khoá) · anh_gui · quy_ve_goc · Goi (ghi jsonl + trần) · chay_song_song.
Khác E1: ảnh CẢ KHUNG (không crop dải) · prompt nguyên văn LVL-EXP-037 A-box · KHÔNG response_format (prompt đòi JSON list, giữ như LVL-037).
"""
import argparse
import base64
import collections
import hashlib
import importlib.util
import json
import re
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "src"))
RUNS = ROOT / "runs" / "ALN-EXP-039"
PROMPT = HERE / "prompt_mo.txt"
PROMPT_SHA = "7c3c5b4309b33732fd987b16fddde8802aa0c1c48bc91b36e382f5870299ffa8"   # nguyên văn LVL-EXP-037 A-box
TRAN_USD = 2.0
SO_THU = 3
RPT026 = ROOT / "docs/records/reports/ALN-RPT-026_20261106_KHAO_SAT_GPT_LINEVUE"
RPT027 = ROOT / "docs/records/reports/ALN-RPT-027_20261106_PARETO_TEN_GPT_LINEVUE"
RPT028 = ROOT / "docs/records/reports/ALN-RPT-028_20261106_GPT_THAY_GI_SO_DINH_NGHIA"


def _mod(ten, tep):
    sp = importlib.util.spec_from_file_location(ten, tep)
    m = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)
    return m


E1 = _mod("e1", next((ROOT / "experiments").glob("ALN-EXP-019_*/e1.py")))
E1.CFG["chi_phi"]["tran_usd"] = TRAN_USD          # trần riêng EXP-039 (README §3.6)


class Goi(E1.Goi):
    """Goi của E1, chỉ đổi: tổng chi phí = log EXP-039 · gọi không response_format · đọc JSON list {bbox_2d, label}."""

    def _tong_tat_ca(self):
        v = r = 0
        if self.f.exists():
            for x in self.f.read_text(encoding="utf-8").splitlines():
                if x.strip():
                    o = json.loads(x)
                    v += o.get("tok_vao", 0)
                    r += o.get("tok_ra", 0)
        return {"vao": v, "ra": r}

    def mot(self, key, jpeg, meta):
        import io

        from PIL import Image
        if key in self.ban and not self.ban[key].get("error"):
            return self.ban[key]
        if self.usd() > TRAN_USD:
            raise SystemExit(f"DỪNG: vượt trần {TRAN_USD} USD (đã {self.usd():.3f}) — hỏi Andy")
        _, csha = self.lg.canonical_pixels(Image.open(io.BytesIO(jpeg)))
        a = E1.CFG["api"]
        req = self.lg.build_request(self.tpl, self.lg.opaque_image_id(csha), jpeg, {"model": a["model"]})
        self.lg.preflight("vlm_call", request=req)
        kw = {"model": a["model"], "max_completion_tokens": a["max_completion_tokens"],
              "messages": [{"role": "user", "content": [
                  {"type": "text", "text": req["user"]},
                  {"type": "image_url", "image_url": {"url": "data:image/jpeg;base64," + base64.b64encode(jpeg).decode(), "detail": a["image_detail"]}}]}]}
        rec = {"key": key, **meta, "opaque_image_id": req["opaque_image_id"], "anh_gui_sha256": hashlib.sha256(jpeg).hexdigest(),
               "anh_gui_byte": len(jpeg), "prompt_sha256": self.prompt_sha, "utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
               "tok_vao": 0, "tok_ra": 0}
        for lan in range(a["goi_lai_khi_loi_mang"]):
            try:
                for thu in range(2):                                  # không đọc được JSON list → gọi lại 1 lần
                    t0 = time.time()
                    r = self.client.chat.completions.create(**kw)
                    rec["tok_vao"] += r.usage.prompt_tokens
                    rec["tok_ra"] += r.usage.completion_tokens
                    rec.update(model_tra=r.model, request_id=getattr(r, "_request_id", None) or r.id, s=round(time.time() - t0, 2),
                               raw=r.choices[0].message.content, lan_goi=thu + 1)
                    o = doc_list(rec["raw"])
                    if o is not None:
                        rec["parsed"] = o
                        rec.pop("error", None)
                        break
                    rec["error"] = "khong_doc_duoc_2_lan"
                break
            except Exception as e:  # mạng → thử lại; khoá / tiền / model → dừng hẳn
                msg = f"{type(e).__name__}: {str(e)[:300]}"
                rec["error"] = msg
                if any(s in msg for s in ("insufficient_quota", "invalid_api_key", "model_not_found", "does not exist")):
                    self._ghi(rec)
                    raise SystemExit("DỪNG: lỗi khoá / hạn mức / model — xem dòng cuối " + self.f.name)
                time.sleep(5 * (lan + 1))
        if rec.get("model_tra") and rec["model_tra"] != a["model"]:
            self._ghi(rec)
            raise SystemExit(f"DỪNG: model trả về {rec['model_tra']} ≠ {a['model']} — hỏi Andy")
        self._ghi(rec)
        return rec


def doc_list(raw):
    """raw → list [{bbox_2d, label}] (bỏ rào ```json); hỏng → None."""
    t = re.sub(r"^```(?:json)?\s*|\s*```$", "", (raw or "").strip())
    try:
        o = json.loads(t)
    except (TypeError, ValueError):
        return None
    if isinstance(o, dict):
        o = next((v for v in o.values() if isinstance(v, list)), None)
    if not isinstance(o, list) or not all(isinstance(x, dict) for x in o):
        return None
    return o


def khung_e1():
    x16, D, khung, theo, cum, nhom = E1.nap_hy()
    sach = E1.chon_khung_sach(D, set(khung))          # đọc runs/ALN-EXP-019/hy_khung_sach.json đã khoá
    return D, theo, sorted(khung) + sorted(sach)


def _viec(D, ds):
    import cv2
    import numpy as np
    out = []
    for k in ds:
        def f(k=k):
            arr = cv2.cvtColor(cv2.imdecode(np.fromfile(str(D["raw"] / D["khung"][k]["tep"]), np.uint8), cv2.IMREAD_COLOR), cv2.COLOR_BGR2RGB)
            h, w = arr.shape[:2]
            jpeg, wg, hg = E1.anh_gui(arr, [0, 0, w, h], 1)
            return jpeg, {"bo": "hy", "khung": k, "zoom": 1, "crop_xyxy": [0, 0, w, h], "wh_gui": [wg, hg]}
        out.append((f"hy|{k}|ca_khung", f))
    return out


def khoa():
    """Ghi sha cấu hình trước khi gọi (README §3.2) — chạy lại: lệch → dừng."""
    if hashlib.sha256(PROMPT.read_bytes()).hexdigest() != PROMPT_SHA:
        raise SystemExit("DỪNG: prompt_mo.txt lệch sha khoá")
    k = {"prompt_sha256": PROMPT_SHA, "model": E1.CFG["api"]["model"], "image_detail": E1.CFG["api"]["image_detail"],
         "jpeg_q": E1.CFG["api"]["jpeg_q"], "tran_usd": TRAN_USD, "code_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
         "e1_sha256": hashlib.sha256(Path(E1.__file__).read_bytes()).hexdigest()}
    f = RUNS / "khoa.json"
    if f.exists():
        cu = json.loads(f.read_text(encoding="utf-8"))
        lech = [x for x in ("prompt_sha256", "model", "image_detail", "jpeg_q", "tran_usd") if cu.get(x) != k[x]]
        if lech:
            raise SystemExit(f"DỪNG: cấu hình lệch khoá: {lech}")
        return
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(json.dumps(k, ensure_ascii=False, indent=1), encoding="utf-8")


def buoc_goi(chi_thu):
    khoa()
    D, theo, ds = khung_e1()
    if len(ds) != 258:
        raise SystemExit(f"DỪNG: {len(ds)} khung ≠ 258")
    if chi_thu:                                         # 1 sạch + 2 có vết
        ds = [k for k in ds if not theo.get(k)][:1] + [k for k in ds if theo.get(k)][:SO_THU - 1]
    goi = Goi(RUNS / "goi_ten_hy.jsonl", prompt_tep=str(PROMPT), prompt_sha=PROMPT_SHA)
    E1.chay_song_song(goi, _viec(D, ds))
    rs = [goi.ban[k] for k, _ in _viec(D, ds) if k in goi.ban]
    loi = [r["key"] for r in rs if r.get("error")]
    tb = goi.usd() / max(len(goi.ban), 1)
    print(f"{len(rs)} lượt · lỗi {len(loi)} · box {sum(len(r.get('parsed') or []) for r in rs)} · "
          f"{goi.usd():.4f} USD · {tb:.4f} USD / lượt → ước 258 lượt {tb * 258:.2f} USD (trần {TRAN_USD})")
    if chi_thu:
        for r in rs:
            print(" ", r["khung"], "| sạch" if not theo.get(r["khung"]) else f"| chuyên gia {len(theo[r['khung']])} vết", "|", (r.get("raw") or "")[:300])
        if tb * 258 > TRAN_USD:
            print(f"⚠ ước {tb * 258:.2f} USD > trần {TRAN_USD} — hỏi Andy trước khi gọi tiếp")


# ---------------------------------------------------------------- chấm (0 USD)
def cham():
    HG = _mod("hydro_gpt", RPT028 / "hydro_gpt.py")
    TG = _mod("ten_gpt", RPT026 / "ten_gpt.py")
    D, theo, ds = khung_e1()
    goi = [json.loads(x) for x in (RUNS / "goi_ten_hy.jsonl").read_text(encoding="utf-8").splitlines() if x.strip()]
    ban = {}
    for r in goi:
        if r["key"] not in ban or not r.get("error"):
            ban[r["key"]] = r
    box, luot = [], []
    for k in ds:
        r = ban.get(f"hy|{k}|ca_khung")
        if not r or r.get("error"):
            luot.append({"khung": k, "loi": True})
            continue
        ex = theo.get(k, [])
        w, h = r["wh_gui"]
        n = 0
        for it in r.get("parsed") or []:
            g = E1.quy_ve_goc(it.get("bbox_2d"), [0, 0, w, h], w, h, 1)
            if g is None:
                continue
            n += 1
            ten = HG._chuan(str(it.get("label") or ""))
            rong, dai = min(g[2], g[3]), max(g[2], g[3])
            box.append({"khung": k, "bbox": [round(v, 1) for v in g], "ten_goc": it.get("label"), "ten": ten,
                        "nhom": TG.nhom_ten(ten) if ten else "khác", "rong": rong, "dai": dai, "co": HG._bin(rong),
                        "hinh": HG.hinh(rong, dai), "trung": HG.trung(g, ex), "sach": not ex})
        luot.append({"khung": k, "n": n, "sach": not ex, "lop_co": sorted({e["lop"] for e in ex})})
    # bảng 1 — theo tên
    dem = collections.Counter(b["ten"] for b in box)
    nb = len(box)
    bang, cd = [], 0
    for t, s in dem.most_common():
        bb = [b for b in box if b["ten"] == t]
        cd += s
        bang.append({"ten": t, "nhom": bb[0]["nhom"], "so": s, "pt": round(100 * s / nb, 1), "cong_don": round(100 * cd / nb, 1),
                     "co": dict(collections.Counter(b["co"] for b in bb)), "hinh": dict(collections.Counter(b["hinh"] for b in bb)),
                     "rong_tv": round(sorted(b["rong"] for b in bb)[len(bb) // 2]),
                     "trung": dict(collections.Counter(b["trung"] for b in bb).most_common())})
    # bảng 2 — theo nhóm, cạnh LineVue (RPT-027)
    lv = json.loads((RPT027 / "ket_qua.json").read_text(encoding="utf-8"))
    lv_nhom = collections.Counter()
    for r in lv["bang"]:
        lv_nhom[TG.nhom_ten(r["ten"])] += r["so"]
    nlv = sum(lv_nhom.values())
    nhom = []
    for ten_nhom, _ in TG.NHOM:
        bb = [b for b in box if b["nhom"] == ten_nhom]
        nhom.append({"nhom": ten_nhom, "hy": len(bb), "hy_pt": round(100 * len(bb) / max(nb, 1), 1), "lv": lv_nhom[ten_nhom],
                     "lv_pt": round(100 * lv_nhom[ten_nhom] / max(nlv, 1), 1), "so_ten_hy": len({b["ten"] for b in bb}),
                     "trung": dict(collections.Counter(b["trung"] for b in bb).most_common())})
    # bảng 3 — ngược: mỗi vết chuyên gia, GPT có vẽ không + gọi tên gì
    import autoline.tim_vung as tv
    nguoc = {}
    for k in ds:
        r = ban.get(f"hy|{k}|ca_khung")
        if not r or r.get("error"):
            continue
        bk = [b for b in box if b["khung"] == k]
        for e in theo.get(k, []):
            hit = [b for b in bk if tv.tam_trong(tuple(b["bbox"]), tuple(e["bbox"]), 5, 0.25)]
            o = nguoc.setdefault(e["lop"], {"vet": 0, "gpt_ve": 0, "ten": collections.Counter()})
            o["vet"] += 1
            o["gpt_ve"] += bool(hit)
            for b in hit:
                o["ten"][b["ten"]] += 1
    nguoc = {l: {**o, "ten": dict(o["ten"].most_common())} for l, o in sorted(nguoc.items(), key=lambda x: -x[1]["vet"])}
    rs = [ban[k] for k in ban]
    kq = {"exp": "ALN-EXP-039", "khung": len(ds), "luot_loi": sum(1 for x in luot if x.get("loi")), "box": nb, "so_ten": len(dem),
          "khung_co_box": sum(1 for x in luot if x.get("n")), "khung_sach": sum(1 for x in luot if x.get("sach")),
          "khung_sach_co_box": sum(1 for x in luot if x.get("sach") and x.get("n")),
          "tok_vao": sum(r.get("tok_vao", 0) for r in rs), "tok_ra": sum(r.get("tok_ra", 0) for r in rs),
          "co": dict(collections.Counter(b["co"] for b in box)), "hinh": dict(collections.Counter(b["hinh"] for b in box)),
          "trung": dict(collections.Counter(b["trung"] for b in box).most_common()),
          "bang": bang, "nhom": nhom, "lv_box": nlv, "nguoc": nguoc}
    c = E1.CFG["chi_phi"]
    kq["usd"] = round(kq["tok_vao"] / 1e6 * c["usd_moi_trieu_token_vao"] + kq["tok_ra"] / 1e6 * c["usd_moi_trieu_token_ra"], 4)
    (HERE / "ket_qua.json").write_text(json.dumps(kq, ensure_ascii=False, indent=1), encoding="utf-8")
    (RUNS / "box.json").write_text(json.dumps(box, ensure_ascii=False), encoding="utf-8")
    print(f"{kq['khung']} khung · lỗi {kq['luot_loi']} · {nb} box · {len(dem)} tên · {kq['usd']} USD")
    ve(D, box, bang)


def ve(D, box, bang, toi_da=12):
    """Lưới crop mỗi tên (≤ 12) — figs/ten_NN.png; khung đỏ = box GPT, chữ = lớp chuyên gia trúng."""
    import cv2
    import numpy as np
    from PIL import Image, ImageDraw, ImageFont
    fig = HERE / "figs"
    fig.mkdir(exist_ok=True)
    for p in fig.glob("ten_*.png"):
        p.unlink()
    f = ImageFont.truetype("arial.ttf", 13)
    fb = ImageFont.truetype("arialbd.ttf", 16)
    cache = {}

    def anh(k):
        if k not in cache:
            if len(cache) > 40:
                cache.clear()
            cache[k] = cv2.cvtColor(cv2.imdecode(np.fromfile(str(D["raw"] / D["khung"][k]["tep"]), np.uint8), cv2.IMREAD_COLOR), cv2.COLOR_BGR2RGB)
        return cache[k]
    O, COT = 180, 6
    tens = [r for r in bang]
    trang, hang = [], []
    for r in tens:
        bb = [b for b in box if b["ten"] == r["ten"]][:toi_da]
        hang.append((r, bb))
    # mỗi trang ≤ 6 tên (2 hàng / tên)
    for i in range(0, len(hang), 6):
        trang.append(hang[i:i + 6])
    for ti, tg in enumerate(trang, 1):
        H = sum(30 + O * ((len(bb) + COT - 1) // COT) for _, bb in tg) + 10
        can = Image.new("RGB", (COT * O + 10, H), "white")
        d = ImageDraw.Draw(can)
        y = 5
        for r, bb in tg:
            d.text((8, y + 6), f"{r['ten']}  —  {r['so']} box ({r['pt']} %) · nhóm {r['nhom']} · trúng: "
                   + ", ".join(f"{k} {v}" for k, v in list(r["trung"].items())[:3]), fill="black", font=fb)
            y += 30
            for j, b in enumerate(bb):
                a = anh(b["khung"])
                x, yy, w, h = b["bbox"]
                m = max(w, h) * 0.35 + 10
                x1, y1 = int(max(0, x - m)), int(max(0, yy - m))
                x2, y2 = int(min(a.shape[1], x + w + m)), int(min(a.shape[0], yy + h + m))
                im = Image.fromarray(a[y1:y2, x1:x2])
                s = (O - 6) / max(im.width, im.height)
                im = im.resize((max(1, int(im.width * s)), max(1, int(im.height * s))))
                dd = ImageDraw.Draw(im)
                dd.rectangle([(x - x1) * s, (yy - y1) * s, (x - x1 + w) * s, (yy - y1 + h) * s], outline=(255, 40, 40), width=2)
                cx, cy = 5 + (j % COT) * O, y + (j // COT) * O
                can.paste(im, (cx, cy))
                d.rectangle([cx, cy + O - 22, cx + O - 6, cy + O - 6], fill=(255, 255, 255))
                d.text((cx + 2, cy + O - 21), f"{'không trúng' if b['trung'].startswith('không') else b['trung']} · {int(b['rong'])} px", fill=(0, 0, 160), font=f)
            y += O * ((len(bb) + COT - 1) // COT)
        can.save(fig / f"ten_{ti:02d}.png")
    print(f"hình: {len(trang)} trang figs/ten_*.png")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--buoc", required=True, choices=["thu", "goi", "cham"])
    a = ap.parse_args()
    if a.buoc == "cham":
        cham()
    else:
        buoc_goi(a.buoc == "thu")
