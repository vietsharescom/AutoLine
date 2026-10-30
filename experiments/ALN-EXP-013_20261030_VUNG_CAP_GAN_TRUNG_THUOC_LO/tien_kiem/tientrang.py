"""Dem manh trang tren than cap (chan doan, lay moi 5 anh). Chi doc data/raw."""
import collections, csv, sys
from pathlib import Path
import numpy as np, cv2
ROOT = Path(r"D:\AutoLine")
sys.path.insert(0, str(ROOT / "experiments/ALN-EXP-012_20261030_CHIA_HYDRO_PHUONG_AN_B"))
from split_sim import load
RAW = ROOT / "data/raw/cableinspect_ad"
frames, boxes = load(RAW)
co_box = collections.defaultdict(list)
for b in boxes:
    co_box[b["fn"]].append(b["bbox"])
rows = {r["image_id"]: r for r in csv.DictReader(open(ROOT / "experiments/ALN-EXP-013_20261030_VUNG_CAP_GAN_TRUNG_THUOC_LO/results/bang_vung_cap.csv", encoding="utf8"))}
tk, tong, ds = collections.Counter(), collections.Counter(), []
dem = collections.Counter()
for fn in sorted(frames)[::5]:
    r = rows[fn]
    if not r["rong"]:
        continue
    im = cv2.imdecode(np.fromfile(str(RAW / fn), np.uint8), 1)
    mu, cu, md, cd = [float(r[k]) for k in ("mu", "cu", "md", "cd")]
    yy, xx = np.mgrid[0:900, 0:1920]
    than = (yy >= mu * xx + cu + 5) & (yy <= md * xx + cd - 5)
    a = im[:900].astype(int)
    tr = (a.min(axis=2) > 225) & ((a.max(axis=2) - a.min(axis=2)) < 22) & than
    tr = cv2.morphologyEx(tr.astype(np.uint8), cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats(tr, connectivity=8)
    cac = [st[i] for i in range(1, n) if st[i, cv2.CC_STAT_AREA] >= 400]
    v = frames[fn][0]
    tong[v] += 1
    kb = "co_box" if fn in co_box else "khong_box"
    dem[kb + "_tong"] += 1
    if cac:
        s = max(cac, key=lambda x: x[4])
        tk[v] += 1
        dem[kb + "_trang"] += 1
        trung = any(x <= s[0] + s[2] / 2 <= x + w and y <= s[1] + s[3] / 2 <= y + h for x, y, w, h in co_box.get(fn, []))
        dem["manh_trong_box" if trung else "manh_ngoai_box"] += 1
        ds.append((int(s[4]), fn, [int(q) for q in s[:4]]))
print(dem)
print({v: f"{tk[v]}/{tong[v]}" for v in sorted(tong) if tk[v]})
ds.sort(reverse=True)
tt = []
step = max(1, len(ds) // 9)
for a, fn, (x, y, w, h) in ds[::step][:9]:
    im = cv2.imdecode(np.fromfile(str(RAW / fn), np.uint8), 1)
    cv2.rectangle(im, (x - 12, y - 12), (x + w + 12, y + h + 12), (0, 255, 255), 3)
    for bx, by, bw, bh in co_box.get(fn, []):
        cv2.rectangle(im, (int(bx), int(by)), (int(bx + bw), int(by + bh)), (255, 0, 255), 2)
    tt.append(cv2.resize(im[:900], (640, 300)))
if len(tt) >= 3:
    m = len(tt) - len(tt) % 3
    cv2.imwrite(sys.argv[1], np.vstack([np.hstack(tt[i:i + 3]) for i in range(0, m, 3)]))
