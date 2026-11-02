#!/usr/bin/env python3
"""T11 bước 2 (FID-007 v1.6 §3.7, QĐ 83): GPT M1 gọi tên từng box Andy vẽ mù ở vòng 1 → so với lớp Andy.

  python scripts/t11_m1.py --thu-kho     # 2 box × 1 lượt: chỉ token / lỗi
  python scripts/t11_m1.py --chinh-thuc  # mọi box (lớp + bat_dinh) × 3 lượt, trần 3 USD (QĐ 83)
  python scripts/t11_m1.py --so          # chỉ tổng hợp lại từ runs/ALN-044/m1/goi_ten.jsonl
  thêm --ho-so: prompt M1 theo hồ sơ hydro7 (QĐ 84, CONS-034 B11 — GPT được trả uncertain / out_of_scope / not_defect) → runs/ALN-044/m1_ho_so/

Đầu vào: runs/ALN-044/cvat/vong1_khoa_20261102_b2.json (sha kiểm lúc chạy). Cách gọi = M1 của ALN-EXP-017 (n1.py: 2 ảnh khung ngoài box,
prompt / schema `m1` của declare, leak_guard mã mờ, đa số 3 lượt). Khoá OpenAI đọc lúc chạy — không in, không ghi.
Phần so (`so_khop`) là hàm thuần — tests/test_t11_m1.py.
"""
import argparse
import hashlib
import importlib.util
import json
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))
_s = importlib.util.spec_from_file_location("n1", next((ROOT / "experiments").glob("ALN-EXP-017_*/n1.py")))
N1 = importlib.util.module_from_spec(_s)
_s.loader.exec_module(N1)

VONG1 = ROOT / "runs" / "ALN-044" / "cvat" / "vong1_khoa_20261102_b2.json"
SHA_VONG1 = "1354d48b90794dbdb5441b57a7177c9d302374783f01c8c28296a12f6c29f712"
PILOT = ROOT / "runs" / "ALN-044" / "pilot" / "danh_sach.json"
RAW = ROOT / "data" / "raw" / "linevue"
OUT = ROOT / "runs" / "ALN-044" / "m1"
TRAN_USD = 3.0      # QĐ 83
LUOT = 3


def don_vi(vong1, pilot):
    """Mỗi box vòng 1 = 1 đơn vị: id `P01#b3` (box lớp) / `P09#u2` (bat_dinh); lớp Andy = tên lớp hoặc `bat_dinh:<ly_do>`."""
    tep = {a["ma"]: a["path"] for a in pilot["anh"]}
    out = []
    for ma, r in sorted(vong1["anh"].items()):
        for i, b in enumerate(r["box"], 1):
            out.append({"id": f"{ma}#b{i}", "ma": ma, "tep": tep[ma], "bbox": b["bbox"], "andy": b["lop"], "muc": b["muc"]})
        for i, b in enumerate(r["bat_dinh"], 1):
            out.append({"id": f"{ma}#u{i}", "ma": ma, "tep": tep[ma], "bbox": b["bbox"], "andy": f"bat_dinh:{b['ly_do']}", "muc": None})
    return out


NGOAI = ("uncertain", "out_of_scope", "not_defect")


def so_khop(units, m1):
    """m1 = {id: kết quả m1_da_so}. → bảng so: box lớp (GPT = Andy / khác lớp / uncertain / error) + bat_dinh (GPT có gán lớp lỗi không)."""
    lop = [u for u in units if not u["andy"].startswith("bat_dinh")]
    bd = [u for u in units if u["andy"].startswith("bat_dinh")]

    def kq(u):
        r = m1.get(u["id"]) or {"status": "error"}
        return r["status"], r.get("suggested_class")
    t = Counter()
    theo_lop, nham = {}, Counter()
    for u in lop:
        st, g = kq(u)
        k = g if st == "suggested" and g in NGOAI else ("trung" if st == "suggested" and g == u["andy"] else ("khac_lop" if st == "suggested" else st))
        t[k] += 1
        d = theo_lop.setdefault(u["andy"], Counter())
        d["n"] += 1
        d[k] += 1
        if k == "khac_lop":
            nham[f"{u['andy']} → {g}"] += 1
    b = Counter()
    for u in bd:
        st, g = kq(u)
        b[g if st == "suggested" and g in NGOAI else ("gpt_gan_lop_loi" if st == "suggested" else st)] += 1
    return {"box_lop": {"n": len(lop), **t}, "theo_lop": {k: dict(v) for k, v in sorted(theo_lop.items())},
            "nham_nhieu_nhat": nham.most_common(10), "bat_dinh": {"n": len(bd), **b},
            "ti_le_trung": round(t["trung"] / len(lop), 4) if lop else None,
            "selective_accuracy": round(t["trung"] / (t["trung"] + t["khac_lop"]), 4) if t["trung"] + t["khac_lop"] else None}


def _doc_vong1():
    raw = VONG1.read_bytes()
    if hashlib.sha256(raw).hexdigest() != SHA_VONG1:
        raise SystemExit(f"[t11_m1] sha {VONG1.name} lệch bản khoá — dừng")
    return json.loads(raw.decode("utf-8"))


def _goi_tat_ca(units, luot, chinh_thuc, ho_so=False):
    import threading
    from concurrent.futures import ThreadPoolExecutor

    import cv2
    import numpy as np
    from openai import OpenAI
    from PIL import Image

    from autoline import declare, leak_guard
    pj = declare.load_project()
    cfg = N1.CFG
    if ho_so:
        from autoline import taxonomy
        mau, sc = declare.tao_m1_ho_so(pj["tu_dien"], taxonomy.load_ho_so())
    else:
        mau, sc = pj["prompts"]["m1"], pj["schemas"]["m1"]
    gia = dict(cfg["chi_phi"], tran_usd=TRAN_USD)
    khoa = N1.doc_khoa(Path(cfg["api"]["env_file"]).read_text(encoding="utf-8"), cfg["api"]["key_label"])
    client = OpenAI(api_key=khoa)
    del khoa
    OUT.mkdir(parents=True, exist_ok=True)
    f = OUT / ("goi_ten.jsonl" if chinh_thuc else "thu_kho.jsonl")
    xong = N1.da_co(f)
    cu = N1.doc_ban_ghi(f) if f.exists() else []
    tong = {"vao": sum(r.get("tok_vao", 0) for r in cu), "ra": sum(r.get("tok_ra", 0) for r in cu)}
    N1.kiem_chi_phi(gia, tong["vao"], tong["ra"], True)
    viec = [(u, l) for u in units for l in range(luot) if f"{u['id']}|M1|{l}" not in xong]
    print(f"[t11_m1] {len(xong)} lượt đã có, còn {len(viec)}", flush=True)
    lock, dung = threading.Lock(), threading.Event()

    def mot(v):
        if dung.is_set():
            return
        u, l = v
        rec = {"key": f"{u['id']}|M1|{l}", "don_vi": u["id"], "nhanh": "M1", "luot": l}
        try:
            im = cv2.imdecode(np.fromfile(str(RAW / u["tep"]), np.uint8), cv2.IMREAD_COLOR)
            thu, crop, meta = N1.hai_anh(im, u["bbox"], cfg["anh"])
            anh = []
            for a in (thu, crop):
                _, sha = leak_guard.canonical_pixels(Image.fromarray(cv2.cvtColor(a, cv2.COLOR_BGR2RGB)))
                anh.append((leak_guard.opaque_image_id(sha), N1.ma_hoa(a, cfg["anh"]["jpeg_q"])))
            req = leak_guard.build_request_nhieu(mau, anh, pj["versions"]["m1"], {"model": cfg["api"]["model"]})
            leak_guard.check_request(req)
            leak_guard.preflight("vlm_call", request=req)
            rec.update(versions=req["versions"], anh_meta=meta)
            rec.update(N1.goi(client, req, sc, "m1", cfg["api"]))
        except Exception as e:
            rec["error"] = f"{type(e).__name__}: {str(e)[:300]}"
            if any(s in rec["error"] for s in ("insufficient_quota", "invalid_api_key", "model_not_found")):
                dung.set()
        with lock:
            tong["vao"] += rec.get("tok_vao", 0)
            tong["ra"] += rec.get("tok_ra", 0)
            with f.open("a", encoding="utf-8") as fh:
                fh.write(json.dumps(rec, ensure_ascii=False) + "\n")
            try:
                N1.kiem_chi_phi(gia, tong["vao"], tong["ra"], True)
            except SystemExit:
                dung.set()

    with ThreadPoolExecutor(cfg["api"]["luong"]) as ex:
        list(ex.map(mot, viec))
    usd = N1.kiem_chi_phi(dict(gia, tran_usd=1e9), tong["vao"], tong["ra"], True)
    print(f"[t11_m1] token {tong['vao']:,} vào + {tong['ra']:,} ra ≈ {usd:.2f} USD (trần {TRAN_USD})", flush=True)
    if dung.is_set():
        raise SystemExit("[t11_m1] DỪNG: lỗi khoá / model / hạn mức hoặc chạm trần — xem dòng cuối " + f.name)
    return f, usd


def tong_hop(f, units, luot):
    rs = [r for r in N1.doc_ban_ghi(f)]
    nhan = {}
    for r in rs:
        p = r.get("parsed")
        nhan.setdefault(r["don_vi"], {})[r["luot"]] = p["label"] if p else None
    m1 = {u["id"]: N1.m1_da_so([nhan.get(u["id"], {}).get(l) for l in range(luot)]) for u in units}
    return m1, so_khop(units, m1)


def main(argv=None):
    ap = argparse.ArgumentParser()
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--thu-kho", action="store_true")
    g.add_argument("--chinh-thuc", action="store_true")
    g.add_argument("--so", action="store_true")
    ap.add_argument("--ho-so", action="store_true")
    a = ap.parse_args(argv)
    global OUT
    if a.ho_so:
        OUT = OUT.with_name("m1_ho_so")
    units = don_vi(_doc_vong1(), json.loads(PILOT.read_text(encoding="utf-8")))
    if a.thu_kho:
        f, usd = _goi_tat_ca(units[:2], 1, False, a.ho_so)
        rs = N1.doc_ban_ghi(f)
        print(f"[t11_m1] thử khô: {len(rs)} lượt · lỗi {sum(bool(r.get('error')) for r in rs)} · schema ok {sum(bool(r.get('schema_ok')) for r in rs)}")
        return 0
    f = OUT / "goi_ten.jsonl"
    usd = None
    if a.chinh_thuc:
        f, usd = _goi_tat_ca(units, LUOT, True, a.ho_so)
    m1, r = tong_hop(f, units, LUOT)
    r |= {"vong1_sha": SHA_VONG1, "luot": LUOT, "usd": usd, "model": N1.CFG["api"]["model"], "ho_so": bool(a.ho_so)}
    (OUT / "ket_qua.json").write_text(json.dumps(r, ensure_ascii=False, indent=1), encoding="utf-8")
    (OUT / "de_xuat.json").write_text(json.dumps({u["id"]: {**u, "m1": m1[u["id"]]} for u in units}, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps({k: r[k] for k in ("box_lop", "ti_le_trung", "selective_accuracy", "bat_dinh")}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
