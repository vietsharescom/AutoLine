"""ALN-RPT-011 — nghiệm thu FID-003 v1.2 (ALN-036, bước 3): kiểm bằng máy T1 (phần máy) · T2a / T2b / T2d (phần số) · T3a · T3b · T7 · T8 · T9
trên lượt chuẩn hoá đã chạy `data/derived/cableinspect_ad_nen_v1_xam128` (4.798 ảnh, 2026-11-01). Chỉ ĐỌC, không ghi data/.

  python docs/records/reports/ALN-RPT-011_20261102_NGHIEM_THU_FID003_CHUAN_HOA_HYDRO/nghiem_thu.py [--limit N]
→ ket_qua.json · box_keep.csv · mau_xem.json (danh sách cho T2c / T2d / T6 xem tận mắt) cạnh tệp này.
T7: dựng lại 100 % ảnh bằng `normalize.rebuild` trong **2 tiến trình độc lập** (2 lượt pool riêng), so sha + content id.
"""
import argparse
import csv
import json
import random
import sys
import time
from collections import Counter, defaultdict
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
sys.path.insert(0, str(ROOT / "src"))
from autoline import data, normalize  # noqa: E402

DER = ROOT / "data" / "derived" / "cableinspect_ad_nen_v1_xam128"
SEED = 20261102


def _check_image(args):
    """T3a + T3b trên 1 ảnh: điểm ảnh vùng giữ khớp gốc 100 % · vùng BG đúng màu nền."""
    raw_path, mask_path, out_path, bg = args
    raw = np.asarray(Image.open(raw_path).convert("RGB"))
    lab = np.asarray(Image.open(mask_path))
    out = np.asarray(Image.open(out_path).convert("RGB"))
    keep = lab != normalize.BG
    return {"t3b_khop": bool((out[keep] == raw[keep]).all()), "t3a_nen_dung": bool((out[~keep] == np.array(bg, np.uint8)).all()),
            "giu_ti_le": round(float(keep.mean()), 4)}


def _rebuild(args):
    rec, raw_path, mask_path = args
    r = normalize.rebuild(rec, raw_path, mask_path)
    return rec["parent_image_id"], r["match"], r["problems"]


def main(limit=None, workers=8):
    t0 = time.time()
    man = json.loads((DER / "manifest.json").read_text(encoding="utf-8"))
    recs = man["records"][:limit] if limit else man["records"]
    ds = data.load_hydro(ROOT / "data" / "raw" / "cableinspect_ad", ROOT / "projects" / "autoline" / "split", verify="manifest")
    frames = {Path(f.filename).stem: f for f in (ds.frames.values() if isinstance(ds.frames, dict) else ds.frames)}
    so_do = {j["image_id"]: j for j in map(json.loads, (DER / "so_do.jsonl").read_text(encoding="utf-8").splitlines())}
    by_stem = {r["parent_image_id"]: r for r in recs}
    kq = {"lượt_chuẩn_hoá": json.loads((DER / "RUN_INFO.json").read_text(encoding="utf-8")), "số_ảnh_kiểm": len(recs)}

    # T8 — cổng manifest train
    try:
        normalize.require_pass_records(DER / "manifest.json")
        kq["T8"] = {"đạt": True, "ghi": "require_pass_records: mọi bản ghi PASS + đủ trường"}
    except normalize.NormalizeError as e:
        kq["T8"] = {"đạt": False, "ghi": str(e)}

    # T3a / T3b — toàn bộ ảnh
    jobs = [(str(ROOT / frames[s].path), str(DER / r["mask_id"]), str(DER / r["output_file"]), r["background_color"]) for s, r in by_stem.items()]
    with ProcessPoolExecutor(workers) as ex:
        px = list(ex.map(_check_image, jobs, chunksize=16))
    kq["T3b"] = {"đạt": all(p["t3b_khop"] for p in px), "ảnh_lệch": sum(not p["t3b_khop"] for p in px), "trên": len(px)}
    kq["T3a"] = {"đạt": all(p["t3a_nen_dung"] for p in px), "ảnh_lệch": sum(not p["t3a_nen_dung"] for p in px), "trên": len(px),
                 "ghi": "vùng BG = đúng màu nền (128,128,128); xanh ngoài vùng giữ đã tô hết theo luật màu EXP-013"}
    print(f"T3 xong {time.time() - t0:.0f}s", flush=True)

    # T7 — dựng lại 2 tiến trình độc lập
    rj = [(r, str(ROOT / frames[s].path), str(DER / r["mask_id"])) for s, r in by_stem.items()]
    lan = []
    for _ in range(2):
        with ProcessPoolExecutor(workers) as ex:
            lan.append({k: (m, p) for k, m, p in ex.map(_rebuild, rj, chunksize=16)})
    sai = sorted({k for L in lan for k, (m, _p) in L.items() if not m})
    kq["T7"] = {"đạt": not sai, "ảnh_dựng_lại_lệch": len(sai), "trên": len(rj), "lượt_độc_lập": 2, "mẫu_lệch": sai[:10]}
    print(f"T7 xong {time.time() - t0:.0f}s", flush=True)

    # T2 — giữ lỗi theo box (đọc nhãn SAU khi mask đã tạo)
    rows, groups = [], {}
    masks = {}
    for g in (ds.gts.values() if isinstance(ds.gts, dict) else ds.gts):
        stem = Path(g.frame_id.split("/")[-1]).stem
        if stem not in by_stem:
            continue
        if stem not in masks:
            masks = {stem: np.asarray(Image.open(DER / by_stem[stem]["mask_id"]))}
        b = normalize.box_keep(masks[stem], g.box)
        rows.append({"gt_id": g.gt_id, "anh": stem, "lop": g.label, "muc": g.muc, "nhom": g.source_group_id, "cap": stem[:3],
                     "w": round(g.box[2], 1), "h": round(g.box[3], 1), **b})
    with open(HERE / "box_keep.csv", "w", newline="", encoding="utf-8") as fo:
        w = csv.DictWriter(fo, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    lop = defaultdict(list)
    for r in rows:
        lop[r["lop"]].append(r)
    kq["T2a"] = {lp: {"n": len(v), "tam_trong_vung_giu": round(sum(x["center_kept"] for x in v) / len(v), 4)} for lp, v in sorted(lop.items())}
    kq["T2b"] = {lp: {"giu_trung_vi": float(np.median([x["keep"] for x in v])), "giu_p5": float(np.percentile([x["keep"] for x in v], 5)),
                      "box_giu_duoi_50": sum(x["keep"] < 0.5 for x in v), "box_giu_50_90": sum(0.5 <= x["keep"] < 0.9 for x in v)}
                 for lp, v in sorted(lop.items())}
    giao_bg = [r for r in rows if r["bg"] > 0]
    kq["T2d"] = {"box_giao_BG": len(giao_bg), "trên": len(rows), "theo_lop": dict(Counter(r["lop"] for r in giao_bg)),
                 "ghi": "phần số; 'xem tận mắt hết' + 0 lỗi nhìn thấy bị tô = Claude xem, Andy xác nhận (mau_xem.json)"}
    kq["T2c_danh_sach"] = {"box_giu_duoi_50": sum(r["keep"] < 0.5 for r in rows), "box_giu_50_90": sum(0.5 <= r["keep"] < 0.9 for r in rows)}

    # T1 — phần máy: luật thước (thước chạm cáp → U + REVIEW). Mọi ảnh PASS ⇒ 0 ảnh thước chạm cáp.
    kq["T1_may"] = {"anh_thuoc_cham_cap": sum(1 for s in by_stem if so_do.get(s, {}).get("thuoc_cham", 0) > 0), "trên": len(by_stem),
                    "ghi": "thước xa cáp → BG; còn lại xem tận mắt trên video có thước (EXP-013: C03_B01, C03_B02)"}
    # T9 — báo cáo loại trừ
    kq["T9"] = normalize.exclusion_report(recs, [{"parent_image_id": r["anh"], "group": r["nhom"], "cls": r["lop"]} for r in rows])

    # mẫu xem tận mắt (seed cố định): T2c mọi box < 50 % + 20 box 50–90 % · T2d box giao BG ưu tiên broken / nhỏ · T6 60 ảnh phân tầng theo số đo
    rnd = random.Random(SEED)
    b50 = [r["gt_id"] for r in rows if r["keep"] < 0.5]
    b5090 = [r["gt_id"] for r in rows if 0.5 <= r["keep"] < 0.9]
    tang = {"cap_phinh_lech_lon": sorted(so_do.values(), key=lambda j: -j.get("rong_lech", 0)),
            "u_nhieu": sorted(so_do.values(), key=lambda j: -j.get("u_ti_le", 0)),
            "ext_nhieu": sorted(so_do.values(), key=lambda j: -j.get("ext_ti_le", 0)),
            "thuoc_video": [j for j in so_do.values() if j["image_id"].startswith(("C03_B01", "C03_B02"))]}
    t6 = {k: [j["image_id"] for j in (v[:12] if k != "thuoc_video" else rnd.sample(v, min(12, len(v))))] for k, v in tang.items()}
    t6["anh_thuong"] = rnd.sample(sorted(by_stem), 12)
    (HERE / "mau_xem.json").write_text(json.dumps({"seed": SEED, "T2c_duoi_50": b50, "T2c_50_90_mau20": rnd.sample(b5090, min(20, len(b5090))),
                                                   "T2d_giao_BG": [r["gt_id"] for r in sorted(giao_bg, key=lambda r: (r["lop"] != "broken strand", r["w"] * r["h"]))],
                                                   "T6": t6}, ensure_ascii=False, indent=1), encoding="utf-8")
    kq["giay"] = round(time.time() - t0, 1)
    (HERE / "ket_qua.json").write_text(json.dumps(kq, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps({k: v for k, v in kq.items() if k not in ("T2a", "T2b", "lượt_chuẩn_hoá")}, ensure_ascii=False)[:1500])


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--limit", type=int)
    ap.add_argument("--workers", type=int, default=8)
    a = ap.parse_args()
    main(a.limit, a.workers)
