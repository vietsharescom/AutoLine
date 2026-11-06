"""ALN-FID-002 v0.6 (QĐ 153 / 154 / 155) — chia LineVue theo TRỌN video + chọn ~10 khung `_09` cho Andy chấm điểm + chấm điểm + sổ đọc.
Train 15 video (+ old_defect_folder) · `_09` = nghiệm thu chấm điểm (không vẽ gold) · `_14` = test mở một lần lúc bàn giao.
Chạy:
  python -m autoline.split.linevue chia      [--khoa]   kiểm / ghi projects/autoline/split/linevue/split_linevue_v1.json
  python -m autoline.split.linevue chon09    [--khoa]   ~10 khung `_09` -> chon_09_v1.json (+ ghi sổ đọc `_09`)
  python -m autoline.split.linevue gan_trung            đo gần trùng GIỮA các video (dHash 256 bit) -> runs/ALN-FID-002/gan_trung_video.json
Không --khoa: chỉ in, không ghi."""
import argparse
import datetime
import hashlib
import json
import random
from pathlib import Path

import numpy as np

from .. import manifest as M

ROOT = Path(__file__).resolve().parents[3]
KHO = ROOT / "data/raw/linevue/manifest_sha256.json"
OUT = ROOT / "projects/autoline/split/linevue"
RUN_09, RUN_14 = "inspection_09", "inspection_14"
SEED_09 = 20261106


class ChiaLoi(Exception):
    """Kiểm toàn vẹn / sổ đọc thất bại: không ghi tệp."""


# ---------------------------------------------------------------- §3.1 vai theo video
def vai_theo_video(kho):
    """Mỗi ảnh kho -> {path, sha256, run, label, frame, vai}. Tên không nhận dạng -> ChiaLoi (không đoán vai)."""
    out = []
    for t in kho["tep"]:
        stem = Path(t["path"]).stem
        q = M.parse_name(stem)
        if q["source"] == "unparsed":
            raise ChiaLoi(f"tên tệp LineVue không nhận dạng: {t['path']}")
        run = q["run"]
        vai = "nghiem_thu_09" if run == RUN_09 else "test_14" if run == RUN_14 else "train"
        out.append({"path": t["path"], "sha256": t["sha256"], "run": run, "label": q["label"], "frame": q["frame"], "vai": vai})
    return out


# ---------------------------------------------------------------- §3.3 chọn ~10 khung `_09`
def chon_khung_09(kho, n_anomaly=8, n_good=2, seed=SEED_09):
    """Gom khung `_09` theo cụm (giao thức LineVue: cùng nhãn ảnh, cách <= 30 khung); mỗi cụm lấy khung GIỮA (trung vị dưới);
    rút có seed n_anomaly cụm anomaly + n_good cụm good (ít cụm hơn -> lấy hết). Chạy lại ra cùng danh sách."""
    rows = []
    for t in kho["tep"]:
        stem = Path(t["path"]).stem
        q = M.parse_name(stem)
        if q["run"] == RUN_09 and q["frame"] is not None:
            rows.append({"path": t["path"], "sha256": t["sha256"], "image_id": stem, "run": q["run"], "frame": q["frame"],
                         "label": q["label"], "source": q["source"]})
    M.assign_linevue_clusters(rows, M.GAP_FRAMES)
    cum = {}
    for r in rows:
        cum.setdefault(r["linevue_cluster_id"], []).append(r)
    rng, out = random.Random(seed), []
    for lab, n in (("anomaly", n_anomaly), ("good", n_good)):
        ids = sorted(c for c, rs in cum.items() if rs[0]["label"] == lab)
        pick = sorted(rng.sample(ids, n)) if n < len(ids) else ids
        for c in pick:
            rs = sorted(cum[c], key=lambda r: (r["frame"], r["path"]))
            g = rs[(len(rs) - 1) // 2]
            out.append({"path": g["path"], "sha256": g["sha256"], "frame": g["frame"], "label": lab, "cum": c, "so_khung_cum": len(rs)})
    return out


# ---------------------------------------------------------------- §3.3 chấm điểm
def _trong(p, b):
    return b[0] <= p["x"] <= b[2] and b[1] <= p["y"] <= b[3]


def cham_diem(diem, box):
    """diem = [{x, y, loai: loi | bat_dinh}] (Andy) · box = [[x1, y1, x2, y2]] (máy, box thẳng).
    trúng = điểm `loi` trong >= 1 box · sót = điểm `loi` ngoài mọi box · thừa = box không chứa điểm nào (kể cả bat_dinh)."""
    loi = [p for p in diem if p["loai"] == "loi"]
    trung = sum(any(_trong(p, b) for b in box) for p in loi)
    thua = sum(not any(_trong(p, b) for p in diem) for b in box)
    return {"diem_loi": len(loi), "trung": trung, "sot": len(loi) - trung, "box": len(box), "thua": thua}


# ---------------------------------------------------------------- sổ đọc
def _doc(so):
    so = Path(so)
    return [json.loads(x) for x in so.read_text(encoding="utf-8").splitlines() if x.strip()] if so.is_file() else []


def ghi_so_doc(so, tap, muc_dich):
    so = Path(so)
    so.parent.mkdir(parents=True, exist_ok=True)
    rec = {"luc": datetime.datetime.now().astimezone().isoformat(timespec="seconds"), "tap": tap, "muc_dich": muc_dich}
    with so.open("a", encoding="utf-8") as f:
        f.write(json.dumps(rec, ensure_ascii=False) + "\n")
    return rec


def mo_test_14(so, muc_dich):
    """`_14` mở MỘT lần (SRS-CS-009): sổ đã có lần đọc -> từ chối, không ghi thêm."""
    cu = [r for r in _doc(so) if r["tap"] == "test_14"]
    if cu:
        raise ChiaLoi(f"`_14` đã mở lúc {cu[0]['luc']} ({cu[0]['muc_dich']}) — không mở lần hai")
    return ghi_so_doc(so, "test_14", muc_dich)


# ---------------------------------------------------------------- §6 R2 gần trùng giữa video
def _popcount(x):
    x = x.copy()
    c = np.zeros(x.shape, dtype=np.int64)
    while np.any(x):
        c += (x & np.uint64(1)).astype(np.int64)
        x >>= np.uint64(1)
    return c


def min_hamming_khac_video(h, vid):
    """h: mảng uint64 (hoặc ma trận n × k uint64 cho hash dài) · vid: video từng ảnh -> Hamming nhỏ nhất tới ảnh KHÁC video."""
    h = np.asarray(h, dtype=np.uint64)
    if h.ndim == 1:
        h = h[:, None]
    vid = np.asarray(vid)
    out = np.empty(len(h), dtype=np.int64)
    for i in range(len(h)):
        m = vid != vid[i]
        d = _popcount(h[m] ^ h[i]).sum(axis=1)
        out[i] = d.min() if len(d) else 10 ** 9
    return out


def _dhash256(path):
    from PIL import Image
    with Image.open(path) as im:
        s = M.dhash(im, size=16)
    return [int(s[k:k + 16], 16) for k in range(0, 64, 16)]


def do_gan_trung(kho, anh_dir, nguong=(10, 20, 30, 40)):
    rows = [r for r in vai_theo_video(kho) if r["run"]]
    h = np.array([_dhash256(Path(anh_dir) / r["path"]) for r in rows], dtype=np.uint64)
    d = min_hamming_khac_video(h, [r["run"] for r in rows])
    n = len(rows)
    return {"so_anh": n, "so_video": len({r["run"] for r in rows}), "bit": 256,
            "ty_le_min_hamming_khac_video_le": {str(t): round(float((d <= t).sum()) / n, 4) for t in nguong},
            "trung_vi": float(np.median(d)), "p05": float(np.percentile(d, 5)), "min": int(d.min()),
            "cap_gan_nhat": sorted(({"path": r["path"], "d": int(x)} for r, x in zip(rows, d)), key=lambda z: z["d"])[:20]}


# ---------------------------------------------------------------- ghi khoá
def _ghi(path, doc):
    path.parent.mkdir(parents=True, exist_ok=True)
    b = json.dumps(doc, ensure_ascii=False, indent=1).encode("utf-8")
    path.write_bytes(b)
    return hashlib.sha256(b).hexdigest()


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("buoc", choices=["chia", "chon09", "gan_trung"])
    ap.add_argument("--khoa", action="store_true")
    a = ap.parse_args(argv)
    kho = json.loads(KHO.read_text(encoding="utf-8"))
    base = {"fid": "ALN-FID-002 v0.6", "qd": "QĐ 153 / 154 / 155", "kho": str(KHO.relative_to(ROOT)).replace("\\", "/"),
            "kho_sha256_tong": kho["sha256_tong"]}
    if a.buoc == "chia":
        v = vai_theo_video(kho)
        dem = {k: sum(1 for r in v if r["vai"] == k) for k in ("train", "nghiem_thu_09", "test_14")}
        runs = {k: sorted({r["run"] for r in v if r["vai"] == k and r["run"]}) for k in dem}
        if len(runs["train"]) != 15 or runs["nghiem_thu_09"] != [RUN_09] or runs["test_14"] != [RUN_14]:
            raise ChiaLoi(f"số video theo vai lệch 15 / 1 / 1: {runs}")
        print(json.dumps({"dem": dem, "video": runs}, ensure_ascii=False, indent=1))
        if a.khoa:
            print("sha256", _ghi(OUT / "split_linevue_v1.json", {**base, "quy_tac": "trọn video: _09 nghiệm thu · _14 test · còn lại train",
                                                                     "dem": dem, "video": runs, "anh": v}))
    elif a.buoc == "chon09":
        c = chon_khung_09(kho)
        print(json.dumps(c, ensure_ascii=False, indent=1))
        if a.khoa:
            ghi_so_doc(OUT / "so_doc_09.jsonl", "nghiem_thu_09", "chọn ~10 khung cho Andy chấm điểm (chỉ tên tệp, chưa mở ảnh)")
            print("sha256", _ghi(OUT / "chon_09_v1.json", {**base, "seed": SEED_09, "luat": "khung giữa mỗi cụm; 8 cụm anomaly + 2 cụm good, rút có seed",
                                                           "anh": c}))
    else:
        r = do_gan_trung(kho, KHO.parent)
        p = ROOT / "runs/ALN-FID-002/gan_trung_video.json"
        print(json.dumps({k: v for k, v in r.items() if k != "cap_gan_nhat"}, ensure_ascii=False, indent=1))
        print("sha256", _ghi(p, {**base, **r}))


if __name__ == "__main__":
    main()
