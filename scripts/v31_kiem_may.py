"""T44 / ALN-329 — V3.1 kiểm máy (QĐ 327): M05 ảnh dẫn xuất · M06 lịch sử dùng theo video · M07 bề rộng sợi _09 / _14.

Chạy: python scripts/v31_kiem_may.py --buoc m05|m06|m07|tat
Đầu ra nhỏ (git): docs/.../V3_KIEM_KE/V3_1/ · phần nặng (cache hash): runs/ALN-329/
Không đọc / ghi nhãn; không chạy model. Ảnh _14 / _09 chỉ đọc để băm + đo sợi (dẫn xuất ghi lineage GOLD_V1_LIMITED / EFFORT_PILOT).
"""
import argparse
import csv
import hashlib
import json
import re
import statistics as st
import sys
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
V3 = ROOT / "docs/records/reports/ALN-RPT-046_20261113_KE_HOACH_TRIEN_KHAI_SAU_TU_VAN_CONS066/V3_KIEM_KE"
OUT = V3 / "V3_1"
NANG = ROOT / "runs/ALN-329"
RAW_LV = ROOT / "data/raw/linevue"
IMG = {".jpg", ".jpeg", ".png", ".bmp", ".tif", ".tiff", ".webp"}
TXT = {".json", ".jsonl", ".csv", ".md", ".yaml", ".yml", ".html", ".txt", ".xml", ".py"}
QUET = ["runs", "Andy1011", "experiments", "docs", "data/derived", "configs"]
VAI = {"inspection_14": "TG-LV-v1", "inspection_09": "EF-LV-p09"}   # QĐ 352 / 371 (tên cũ GOLD_V1_LIMITED / EFFORT_PILOT)
MAX_TXT = 200 * 1024 * 1024


def manifest():
    with open(V3 / "manifest_linevue_v3.csv", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def dhash(p, n=8):
    try:
        im = Image.open(p).convert("L").resize((n + 1, n), Image.BILINEAR)
    except Exception:
        return None
    a = np.asarray(im, dtype=np.int16)
    bits = (a[:, 1:] > a[:, :-1]).flatten()
    return int("".join("1" if b else "0" for b in bits), 2)


def _cache(ten):
    p = NANG / ten
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else {}


def _luu_cache(ten, d):
    NANG.mkdir(parents=True, exist_ok=True)
    (NANG / ten).write_text(json.dumps(d), encoding="utf-8")


def ten_video(s):
    m = re.search(r"(?:new_)?(inspection_\d+|old_old_video_\d+|old_video_\d+)", s)
    if not m:
        return None
    v = m.group(1)
    return v.replace("old_old_video", "old_video")


# ---------------------------------------------------------------- M05
def m05():
    M = manifest()
    dich = {r["sha256"]: r for r in M if r["video"] in VAI}
    print(f"M05: tập khoá {len(dich)} ảnh gốc ({Counter(r['video'] for r in dich.values())})")
    cache = _cache("hash_cache.json")
    dh_goc = {}
    for r in dich.values():
        dh_goc[r["sha256"]] = dhash(RAW_LV / r["path"])
    anh_ra, txt_ra = [], defaultdict(lambda: defaultdict(int))
    sha_pat = re.compile(rb"[0-9a-f]{64}")
    ten_pat = re.compile(rb"(?:new_)?inspection_(?:09|14)_[A-Za-z0-9_]*?f\d+")
    n_img = n_txt = 0
    for goc in QUET:
        for p in (ROOT / goc).rglob("*"):
            if not p.is_file():
                continue
            rel = p.relative_to(ROOT).as_posix()
            ext = p.suffix.lower()
            if ext in IMG:
                n_img += 1
                st_ = p.stat()
                k = f"{rel}|{st_.st_size}|{int(st_.st_mtime)}"
                if k not in cache:
                    cache[k] = [sha(p), dhash(p)]
                s, d = cache[k]
                v_ten = ten_video(rel)
                lop, video, goc_sha = None, None, None
                if s in dich:
                    lop, video, goc_sha = "A_trung_sha", dich[s]["video"], s
                elif v_ten in VAI:
                    lop, video = "B_ten_tep", v_ten
                elif d is not None:
                    best = min(((bin(d ^ g).count("1"), h) for h, g in dh_goc.items() if g is not None), default=(99, None))
                    if best[0] <= 4:
                        lop, video, goc_sha = "C_dhash_le4", dich[best[1]]["video"], best[1]
                if lop:
                    anh_ra.append({"tep": rel, "lop": lop, "video": video, "vai": VAI[video], "goc_sha256": goc_sha or "",
                                   "thu_muc": "/".join(rel.split("/")[:2])})
            elif ext in TXT:
                if p.stat().st_size > MAX_TXT or rel.startswith("docs/records/reports/ALN-RPT-046_20261113_KE_HOACH_TRIEN_KHAI_SAU_TU_VAN_CONS066/V3_KIEM_KE"):
                    continue
                n_txt += 1
                b = p.read_bytes()
                tm = "/".join(rel.split("/")[:2])
                for m in ten_pat.findall(b):
                    v = "inspection_14" if b"_14_" in m else "inspection_09"
                    txt_ra[tm][(v, "ten")] += 1
                for m in set(sha_pat.findall(b)):
                    r = dich.get(m.decode())
                    if r:
                        txt_ra[tm][(r["video"], "sha")] += 1
    _luu_cache("hash_cache.json", cache)
    OUT.mkdir(parents=True, exist_ok=True)
    with open(OUT / "m05_anh_dan_xuat.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["tep", "lop", "video", "vai", "goc_sha256", "thu_muc"])
        w.writeheader()
        w.writerows(sorted(anh_ra, key=lambda r: r["tep"]))
    tong_txt = []
    for tm, c in sorted(txt_ra.items()):
        for (v, kieu), n in sorted(c.items()):
            tong_txt.append({"thu_muc": tm, "video": v, "kieu": kieu, "so_lan": n})
    with open(OUT / "m05_tham_chieu_chu.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["thu_muc", "video", "kieu", "so_lan"])
        w.writeheader()
        w.writerows(tong_txt)
    tom = {"so_anh_quet": n_img, "so_tep_chu_quet": n_txt, "thu_muc_quet": QUET,
           "anh_dan_xuat": dict(Counter((r["video"], r["lop"]) for r in anh_ra).items()),
           "theo_thu_muc": dict(Counter((r["thu_muc"], r["video"]) for r in anh_ra))}
    tom = {k: ({" | ".join(a): b for a, b in v.items()} if isinstance(v, dict) else v) for k, v in tom.items()}
    (OUT / "m05_tom_tat.json").write_text(json.dumps(tom, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"M05: quét {n_img} ảnh · {n_txt} tệp chữ → {len(anh_ra)} ảnh dẫn xuất / bản sao")
    for (tm, v), n in sorted(Counter((r["thu_muc"], r["video"]) for r in anh_ra).items()):
        print(f"  ảnh  {tm} | {v} | {n}")
    for r in tong_txt:
        print(f"  chữ  {r['thu_muc']} | {r['video']} | {r['kieu']} | {r['so_lan']}")


# ---------------------------------------------------------------- M06
def m06():
    M = manifest()
    vids = defaultdict(lambda: {"anh": 0, "da_dung": Counter(), "andy1011": 0})
    for r in M:
        v = r["video"] or "old_old_defect_folder"
        x = vids[v]
        x["anh"] += 1
        for t in filter(None, re.split(r"[;|, ]+", r["da_dung"])):
            x["da_dung"][t] += 1
        if r["andy1011"]:
            x["andy1011"] += 1
    m05 = []
    p = OUT / "m05_tham_chieu_chu.csv"
    if p.exists():
        with open(p, encoding="utf-8") as f:
            m05 = list(csv.DictReader(f))
    ref = defaultdict(set)
    for r in m05:
        ref[r["video"]].add(r["thu_muc"])
    anh = defaultdict(set)
    p = OUT / "m05_anh_dan_xuat.csv"
    if p.exists():
        with open(p, encoding="utf-8") as f:
            for r in csv.DictReader(f):
                anh[r["video"]].add(r["thu_muc"])
    vai = {"inspection_14": "TG-LV-v1", "inspection_09": "EF-LV-p09", "old_old_defect_folder": "TR-LV-c39"}
    rows = []
    for v in sorted(vids):
        x = vids[v]
        role = vai.get(v, "CA-LV-old" if v.startswith("old_video") else "TR-LV")
        rows.append({"video": v, "anh": x["anh"], "split_role": role,
                     "train_rf_pilot": x["da_dung"].get("pilot", 0),
                     "chon_luat_E2_Q4_L01": sum(x["da_dung"].get(k, 0) for k in ("E2", "Q4", "L01")),
                     "E3": x["da_dung"].get("E3", 0),
                     "gpt_RPT030": x["da_dung"].get("RPT-030", 0) + x["da_dung"].get("RPT030", 0),
                     "khao_sat_EXP065": x["da_dung"].get("EXP-065", 0) + x["da_dung"].get("EXP065", 0),
                     "nguoi_xem_Andy1011": x["andy1011"],
                     "anh_dan_xuat_o": " · ".join(sorted(anh.get(v, []))),
                     "tham_chieu_chu_o": " · ".join(sorted(ref.get(v, []))) if v in VAI else "(chỉ quét _09 / _14)",
                     "prior_exposure": ""})
    for r in rows:
        if r["video"] == "inspection_14":
            r["prior_exposure"] = "MEASURED (QĐ 328): Andy xếp Shadow / Discoloration · 5 ảnh từng xếp Deposit · EXP-065 đo 94 ảnh · T1-15 thử 10 ảnh"
        elif r["video"] == "inspection_09":
            r["prior_exposure"] = "1 ảnh f72 (RPT-030 / EXP-065), đã loại"
        elif r["video"] == "old_old_defect_folder":
            r["prior_exposure"] = "Andy xem 39 ảnh (ALN-189)"
        else:
            r["prior_exposure"] = "DEV — đã train / chọn luật / xem"
    OUT.mkdir(parents=True, exist_ok=True)
    with open(OUT / "m06_lich_su_dung.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    print("M06: da_dung keys:", sorted({k for x in vids.values() for k in x["da_dung"]}))
    for r in rows:
        print(" | ".join(str(r[k]) for k in r))


# ---------------------------------------------------------------- M04a (QĐ 329): cùng lượt quay? — metadata + trình tự khung
def m04a():
    from datetime import datetime, timedelta
    M = [r for r in manifest() if r["video"]]
    F = defaultdict(list)
    ten = {}
    for r in M:
        if r["frame"]:
            F[r["video"]].append(int(r["frame"]))
        ten[r["video"]] = re.sub(r"^val_(anomaly|normal)_|_f\d+_\d+\.jpg$", "", Path(r["path"]).name)
    exif = defaultdict(set)
    for v in F:
        for r in [x for x in M if x["video"] == v][::20]:
            im = Image.open(RAW_LV / r["path"])
            exif[v].add((im.size, len(im.getexif()), hashlib.md5(repr(getattr(im, "quantization", None)).encode()).hexdigest()[:8]))
    rows = []
    for v in sorted(F):
        fs = sorted(F[v])
        m = re.search(r"win_(\d{8})_(\d{2})_(\d{2})_(\d{2})", ten[v])
        bd = datetime.strptime("".join(m.groups()), "%Y%m%d%H%M%S") if m else None
        kt30 = bd + timedelta(seconds=fs[-1] / 30) if bd else None
        rows.append({"video": v, "ten_goc": ten[v], "khung_min": fs[0], "khung_max": fs[-1], "so_anh": len(fs),
                     "buoc_khung_chia_het_60": f"{sum(x % 60 == 0 for x in fs)}/{len(fs)}",
                     "bat_dau_ghi": bd.isoformat(sep=" ") if bd else "", "ket_thuc_uoc_30fps": kt30.isoformat(sep=" ", timespec="seconds") if kt30 else "",
                     "exif_co_ngay": "không" if all(e[1] == 0 for e in exif[v]) else "có",
                     "co_anh_bang_jpeg": " · ".join(sorted({f"{e[0][0]}x{e[0][1]} q{e[2]}" for e in exif[v]}))})
    OUT.mkdir(parents=True, exist_ok=True)
    with open(OUT / "m04a_luot_quay.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    for r in rows:
        print(" | ".join(str(r[k]) for k in r))


# ---------------------------------------------------------------- M07
def dai_pixel(xam):
    """Dải cáp dọc bằng pixel: năng lượng gradient ngang theo cột → đoạn cột liên tục cao nhất (không model)."""
    from scipy.ndimage import gaussian_filter, uniform_filter1d
    a = gaussian_filter(xam.astype(np.float64), 1.5)
    gx = np.abs(np.diff(a, axis=1))
    gy = np.abs(np.diff(a, axis=0))
    e = gx[:-1, :] + gy[:, :-1]
    col = uniform_filter1d(e.mean(axis=0), 25)
    nguong = np.percentile(col, 50) + 0.1 * (col.max() - np.percentile(col, 50))  # chỉnh trên 10 ảnh _09 so mask SAM: IoU cột TV 0,77 · min 0,73
    on = col >= nguong
    idx = np.flatnonzero(on)
    if idx.size == 0:
        return None
    cat = np.flatnonzero(np.diff(idx) > 10)
    dau, cuoi = np.r_[0, cat + 1], np.r_[cat, idx.size - 1]
    k = int(np.argmax([col[idx[a]:idx[b] + 1].sum() for a, b in zip(dau, cuoi)]))
    x0, x1 = int(idx[dau[k]]), int(idx[cuoi[k]]) + 1
    m = np.zeros_like(xam, dtype=bool)
    m[:, x0:x1] = True
    return m, (x0, x1)


def m07():
    from autoline import be_rong_soi as B
    M = manifest()
    # (1) _09: mask SAM 3 có sẵn (runs/ALN-030/lo_N09) → đo + kiểm dải pixel so mask
    dc = json.loads((ROOT / "runs/ALN-030/lo_N09/dai_cap/dai_cap.json").read_text(encoding="utf-8"))["anh"]
    by_sha = {r["sha256"]: r for r in M}
    kq = []
    for r in dc:
        g = by_sha.get(r["anh_sha256"])
        if not g:
            continue
        xam = np.asarray(Image.open(RAW_LV / g["path"]).convert("L"))
        mk = np.asarray(Image.open(ROOT / "runs/ALN-030/lo_N09/dai_cap/mask" / f"{r['ma']}.png").convert("L")) > 127
        if mk.shape != xam.shape:  # mask theo crop
            full = np.zeros_like(xam, dtype=bool)
            x0, y0, x1, y1 = r["crop_xyxy"]
            full[y0:y1, x0:x1] = mk[: y1 - y0, : x1 - x0]
            mk = full
        sam = B.do_soi(xam, mk)
        px = dai_pixel(xam)
        pxm, (a, b) = px if px else (None, (None, None))
        cols = np.flatnonzero(mk.any(axis=0))
        iou_cot = None
        if pxm is not None and cols.size:
            s0, s1 = int(cols.min()), int(cols.max()) + 1
            iou_cot = round(max(0, min(b, s1) - max(a, s0)) / (max(b, s1) - min(a, s0)), 3)
        pix = B.do_soi(xam, pxm) if pxm is not None else {"soi_px": None}
        kq.append({"video": "inspection_09", "ma": r["ma"], "path": g["path"], "nguon_mask": "SAM3 (lo_N09)",
                   "soi_px_sam": sam.get("soi_px"), "rong_dai_sam": sam.get("rong_dai_px"),
                   "dai_pixel": f"{a}-{b}", "iou_cot_pixel_vs_sam": iou_cot, "soi_px_pixel": pix.get("soi_px"),
                   "rong_dai_pixel": None if a is None else b - a})
    # (2) _14: không có mask → dải pixel trên mẫu đều 20 ảnh (theo frame)
    v14 = sorted([r for r in M if r["video"] == "inspection_14"], key=lambda r: int(r["frame"] or 0))
    mau = v14[:: max(1, len(v14) // 20)][:20]
    for g in mau:
        xam = np.asarray(Image.open(RAW_LV / g["path"]).convert("L"))
        px = dai_pixel(xam)
        if not px:
            kq.append({"video": "inspection_14", "path": g["path"], "nguon_mask": "pixel", "soi_px_pixel": None})
            continue
        pxm, (a, b) = px
        pix = B.do_soi(xam, pxm)
        kq.append({"video": "inspection_14", "ma": "", "path": g["path"], "nguon_mask": "pixel",
                   "soi_px_sam": None, "rong_dai_sam": None, "dai_pixel": f"{a}-{b}", "iou_cot_pixel_vs_sam": None,
                   "soi_px_pixel": pix.get("soi_px"), "rong_dai_pixel": b - a})
    OUT.mkdir(parents=True, exist_ok=True)
    cot = ["video", "ma", "path", "nguon_mask", "soi_px_sam", "rong_dai_sam", "dai_pixel", "iou_cot_pixel_vs_sam",
           "soi_px_pixel", "rong_dai_pixel"]
    with open(OUT / "m07_be_rong_soi.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cot, extrasaction="ignore")
        w.writeheader()
        w.writerows(kq)

    def tv(xs):
        xs = [x for x in xs if x is not None]
        return (round(st.median(xs), 1), len(xs)) if xs else (None, 0)
    tom = {}
    for v in ("inspection_09", "inspection_14"):
        rr = [r for r in kq if r["video"] == v]
        tom[v] = {"so_anh": len(rr), "soi_sam": tv([r.get("soi_px_sam") for r in rr]),
                  "soi_pixel": tv([r.get("soi_px_pixel") for r in rr]),
                  "rong_dai_sam": tv([r.get("rong_dai_sam") for r in rr]),
                  "rong_dai_pixel": tv([r.get("rong_dai_pixel") for r in rr]),
                  "iou_cot_pixel_vs_sam": tv([r.get("iou_cot_pixel_vs_sam") for r in rr])}
    (OUT / "m07_tom_tat.json").write_text(json.dumps(tom, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(tom, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--buoc", choices=["m04a", "m05", "m06", "m07", "tat"], default="tat")
    a = ap.parse_args()
    if a.buoc in ("m04a", "tat"):
        m04a()
    if a.buoc in ("m07", "tat"):
        m07()
    if a.buoc in ("m05", "tat"):
        m05()
    if a.buoc in ("m06", "tat"):
        m06()
