"""Tien kiem gia dinh (CA-008), mau co dinh: vung cap nghieng co theo sat than cap khong. Chi doc data/raw."""
import collections, random, sys
from pathlib import Path
import numpy as np, cv2
ROOT = Path(r"D:\AutoLine")
sys.path.insert(0, str(ROOT / "experiments/ALN-EXP-012_20261030_CHIA_HYDRO_PHUONG_AN_B"))
from split_sim import load
RAW = ROOT / "data/raw/cableinspect_ad"
OUT = Path(sys.argv[1])
frames, boxes = load(RAW)
bb = collections.defaultdict(list)
for b in boxes:
    bb[b["fn"]].append(b)
rng = random.Random(20261030)
stra = collections.defaultdict(list)
for fn, f in frames.items():
    stra[(f[2], f[3], f[4])].append(fn)
mau = [fn for k in sorted(stra) for fn in rng.sample(sorted(stra[k]), 20)]
print("mau", len(mau), "tang", len(stra))


def fit(im):
    """Moi cot: doan khong xanh dai nhat tren dai xanh day -> mep tren/duoi; khop duong thang RANSAC (khong bi soi chia keo)."""
    h, w = im.shape[:2]
    B, G, R = [im[:, :, i].astype(int) for i in range(3)]
    solid = (np.abs(B) < 12) & (np.abs(G - 128) < 12) & (np.abs(R) < 12)
    top = h
    rows = solid.mean(axis=1) > 0.95
    while top > 0 and rows[top - 1]:
        top -= 1
    ng = ~((G > R + 12) & (G > B + 12))[:top]
    m8 = ng.astype(np.uint8)
    m8 = cv2.morphologyEx(m8, cv2.MORPH_CLOSE, np.ones((61, 1), np.uint8))   # lap ke toi giua cac soi
    m8 = cv2.morphologyEx(m8, cv2.MORPH_OPEN, np.ones((9, 9), np.uint8))     # bo nhieu nen
    n, lab, st_, _ = cv2.connectedComponentsWithStats(m8, connectivity=8)
    big = 1 + int(np.argmax(st_[1:, cv2.CC_STAT_AREA]))
    body = lab == big
    xs, up, dn = [], [], []
    for x in range(0, w, 8):
        yy = np.where(body[:, x])[0]
        if not len(yy):
            continue
        xs.append(x); up.append(yy[0]); dn.append(yy[-1] + 1)
    xs, up, dn = map(np.array, (xs, up, dn))

    def ransac(y):
        best, bm = None, -1
        r = np.random.default_rng(0)
        for _ in range(200):
            i, j = r.choice(len(xs), 2, replace=False)
            if xs[i] == xs[j]:
                continue
            m = (y[j] - y[i]) / (xs[j] - xs[i]); c = y[i] - m * xs[i]
            n = (np.abs(y - (m * xs + c)) < 8).sum()
            if n > bm:
                bm, best = n, (m, c)
        ok = np.abs(y - (best[0] * xs + best[1])) < 6
        m, c = np.polyfit(xs[ok], y[ok], 1)
        return float(m), float(c), float(ok.mean())
    return ransac(up), ransac(dn), top


tk = collections.defaultdict(list)
tiles = []
for n, fn in enumerate(mau):
    im = cv2.imdecode(np.fromfile(str(RAW / fn), np.uint8), 1)
    (mu, cu, ou), (md, cd, od), top = fit(im)
    c = frames[fn][2]
    w = im.shape[1]
    # dai ngang cu: tu mep tren nho nhat tuong duong; do do cao lech 2 dau cap = phan than cap dai ngang phai om them
    tk[c].append((abs(mu) * w, ou, od, cd + md * w / 2 - cu - mu * w / 2))
    for b in bb.get(fn, []):
        x, y, bw, bh = b["bbox"]
        cx, cy = x + bw / 2, y + bh / 2
        trong = mu * cx + cu <= cy <= md * cx + cd
        tk[("box", c)].append(trong)
        if b["lop"] != "broken strand":
            tk[("box_khong_bs", c)].append(trong)
    if n % 36 == 5 and len(tiles) < 9:
        cv2.line(im, (0, int(cu)), (w, int(mu * w + cu)), (0, 0, 255), 3)
        cv2.line(im, (0, int(cd)), (w, int(md * w + cd)), (0, 0, 255), 3)
        tiles.append(cv2.resize(im, (640, 360)))
for c in (1, 2, 3):
    a = np.array(tk[c])
    print("cap", c, "nghieng px p50/p95/max", np.percentile(a[:, 0], [50, 95, 100]).round(0), "inlier tren/duoi p5", np.percentile(a[:, 1], 5).round(2), np.percentile(a[:, 2], 5).round(2), "rong p5/50/95", np.percentile(a[:, 3], [5, 50, 95]).round(0))
    for k in ("box", "box_khong_bs"):
        v = tk[(k, c)]
        print("  ", k, len(v), round(float(np.mean(v)), 4) if v else None)
cv2.imwrite(str(OUT / "fit_9.jpg"), np.vstack([np.hstack(tiles[i:i + 3]) for i in range(0, 9, 3)]))
