"""Thu to nen xam ngoai mask cap (Hydro). Chi doc data/raw, ghi vao thu muc tam. Mask theo mau, giu soi chia dinh lien than cap."""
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


def mask(im):
    h = im.shape[0]
    B, G, R = [im[:, :, i].astype(int) for i in range(3)]
    solid = (np.abs(B) < 12) & (np.abs(G - 128) < 12) & (np.abs(R) < 12)
    rows = solid.mean(axis=1) > 0.95
    top = h
    while top > 0 and rows[top - 1]:
        top -= 1
    ng = (~((G > R + 12) & (G > B + 12))).astype(np.uint8)
    ng[top:] = 0
    m = cv2.morphologyEx(ng, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((31, 3), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats(m, connectivity=8)
    big = 1 + int(np.argmax(st[1:, cv2.CC_STAT_AREA]))
    m = (lab == big).astype(np.uint8)
    return cv2.dilate(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (25, 25)))  # noi 12 px nhu LVL


rng = random.Random(20261030)
bs = sorted({b["fn"] for b in boxes if b["lop"] == "broken strand"})
khac = sorted({b["fn"] for b in boxes if b["lop"] != "broken strand"})
mau = rng.sample(bs, 120) + rng.sample(khac, 60)
kq = collections.defaultdict(list)
for fn in mau:
    im = cv2.imdecode(np.fromfile(str(RAW / fn), np.uint8), 1)
    m = mask(im)
    for b in bb[fn]:
        x, y, w, h = [int(v) for v in b["bbox"]]
        lop = "broken" if b["lop"] == "broken strand" else "khac"
        tam = m[min(1079, y + h // 2), min(1919, x + w // 2)]
        phu = m[y:y + h, x:x + w].mean() if w and h else 0
        kq[lop].append((bool(tam), float(phu)))
for k, v in kq.items():
    a = np.array(v)
    print(k, "box", len(v), "tam trong mask", round(a[:, 0].mean(), 4), "phu box tb", round(a[:, 1].mean(), 3), "phu<50%", int((a[:, 1] < .5).sum()), "phu<90%", int((a[:, 1] < .9).sum()))
# 6 anh xem: 2 co thuoc, 4 broken strand
xem = ["Cable_3/images/03/C03_B03_frame_000030.png", "Cable_3/images/01/C03_B01_frame_000561.png"] + mau[:4]
tt = []
for fn in xem:
    im = cv2.imdecode(np.fromfile(str(RAW / fn), np.uint8), 1)
    m = mask(im)
    g = im.copy()
    g[m == 0] = (128, 128, 128)
    for b in bb.get(fn, []):
        x, y, w, h = [int(v) for v in b["bbox"]]
        cv2.rectangle(g, (x, y), (x + w, y + h), (0, 255, 255), 2)
    tt.append(cv2.resize(np.hstack([im, g]), (1280, 360)))
cv2.imwrite(str(OUT / "thu_nen_6.jpg"), np.vstack(tt), [cv2.IMWRITE_JPEG_QUALITY, 88])
