import csv, json, collections, random, sys
from pathlib import Path
import numpy as np, cv2
ROOT = Path(r"D:\AutoLine")
E = ROOT / "experiments/ALN-EXP-012_20261030_CHIA_HYDRO_PHUONG_AN_B/results"
RAW = ROOT / "data/raw/cableinspect_ad"
OUT = Path(sys.argv[1])
rows = list(csv.DictReader(open(E / "bang_anh.csv", encoding="utf8")))
print("cot", list(rows[0].keys()))
by = collections.defaultdict(list)
for r in rows:
    by[r["image_id"].split("/")[0]].append(r)
for c, rr in sorted(by.items()):
    h = np.array([int(r["roi_b"]) - int(r["roi_a"]) for r in rr])
    print(c, len(rr), "cao roi p5/50/95", np.percentile(h, [5, 50, 95]), "a p50", np.median([int(r["roi_a"]) for r in rr]))
cand = json.load(open(E / "ung_vien_gan_trung.json", encoding="utf8"))
c = collections.Counter()
for p in cand:
    if p["loai"] != "UNRESOLVED":
        c["ke"] += 1
        continue
    va, vb = p["video_a"], p["video_b"]
    c[("cung_video" if va == vb else "cung_cap_mat" if va[:5] == vb[:5] else "cung_cap_khac_mat" if va[:3] == vb[:3] else "khac_cap")] += 1
print(c)
s = sorted(x.get("ssim_can_chinh", 0) for x in cand if x["loai"] == "UNRESOLVED")
print("ssim p0/25/50/75/100", np.percentile(s, [0, 25, 50, 75, 100]).round(3))
print("hamming", collections.Counter(x["hamming"] for x in cand if x["loai"] == "UNRESOLVED"))
# 9 anh + vung ROI, chon deu, de xem hinh dang vung
rng = random.Random(20261030)
tiles = []
for cap, rr in sorted(by.items()):
    for r in rng.sample(rr, 3):
        im = cv2.imdecode(np.fromfile(str(RAW / r["image_id"]), np.uint8), 1)
        a, b = int(r["roi_a"]), int(r["roi_b"])
        cv2.line(im, (0, a), (im.shape[1], a), (0, 0, 255), 4)
        cv2.line(im, (0, b), (im.shape[1], b), (0, 0, 255), 4)
        print(r["image_id"], im.shape, a, b)
        tiles.append(cv2.resize(im, (640, 360)))
sheet = np.vstack([np.hstack(tiles[i:i + 3]) for i in range(0, 9, 3)])
cv2.imwrite(str(OUT / "roi_9.jpg"), sheet)
# 3 cap SSIM cao nhat khac video
top = sorted([x for x in cand if x["loai"] == "UNRESOLVED"], key=lambda x: -x.get("ssim_can_chinh", 0))[:3]
tt = []
for p in top:
    print(p)
    a, b = [cv2.resize(cv2.imdecode(np.fromfile(str(RAW / p[k]), np.uint8), 1), (640, 360)) for k in "ab"]
    tt.append(np.hstack([a, b]))
cv2.imwrite(str(OUT / "cap_3.jpg"), np.vstack(tt))
