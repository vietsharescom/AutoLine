"""Vat khong xanh sat tren dai xanh: bao nhieu anh, cap nao. Lay moi 10 anh; dem diem anh sang khong xanh trong 60 hang tren dai."""
import collections, sys
from pathlib import Path
import numpy as np, cv2
ROOT = Path(r"D:\AutoLine")
sys.path.insert(0, str(ROOT / "experiments/ALN-EXP-012_20261030_CHIA_HYDRO_PHUONG_AN_B"))
from split_sim import load
RAW = ROOT / "data/raw/cableinspect_ad"
OUT = Path(sys.argv[1])
frames, _ = load(RAW)
names = sorted(frames)[::10]
tk = collections.Counter(); tong = collections.Counter(); top_list = []
for fn in names:
    im = cv2.imdecode(np.fromfile(str(RAW / fn), np.uint8), 1)
    v = frames[fn][0]
    tong[v] += 1
    roi = im[840:900].astype(int)   # dai cao 180 => dinh dai = 900
    B, G, R = roi[..., 0], roi[..., 1], roi[..., 2]
    trang = (R > 170) & (G > 170) & (B > 170)
    n = int(trang.sum())
    if n > 30:
        tk[v] += 1
        top_list.append((n, fn))
print("anh quet", len(names))
print({v: f"{tk[v]}/{tong[v]}" for v in sorted(tong) if tk[v]})
top_list.sort(reverse=True)
print(top_list[:6])
tt = [cv2.resize(cv2.imdecode(np.fromfile(str(RAW / f), np.uint8), 1)[740:940], (960, 100)) for _n, f in top_list[:6]]
for f in ["Cable_3/images/02/C03_A02_frame_000412.png"]:
    tt.append(cv2.resize(cv2.imdecode(np.fromfile(str(RAW / f), np.uint8), 1)[740:940], (960, 100)))
if tt:
    cv2.imwrite(str(OUT / "day.jpg"), np.vstack(tt))
