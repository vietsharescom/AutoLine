#!/usr/bin/env python3
"""Case 2 (Andy Tin #2657, phiên 68): đo KHE giữa các box xước liên tiếp trên Y143-04 (cáp A, 69,3 px / sợi) + cạnh dọc TRONG khe
(vết còn liền qua khe hay đứt). Box = bản Andy đã sửa (runs/STAGE1/khao_sat_xuoc/cvat_xuoc_v0.json).
    python scripts/do_khe_box_xuoc.py
"""
import json, cv2, numpy as np
SOI = 69.3  # cáp A, configs/chuan_v02_khoa.yaml soi_px_theo_cap
d = json.load(open('runs/STAGE1/khao_sat_xuoc/cvat_xuoc_v0.json', encoding='utf-8'))['anh']['Y143-04']
ds = {a['ma']: a for a in json.load(open('runs/STAGE1/lo_Y143/danh_sach.json', encoding='utf-8'))['anh']}
g = cv2.cvtColor(cv2.imread('data/raw/linevue/' + ds['Y143-04']['path']), cv2.COLOR_BGR2GRAY).astype(np.float32)
gx = np.abs(cv2.Sobel(g, cv2.CV_32F, 1, 0, ksize=3))
B = [x['xyxy'] for x in d['box']]
trai = sorted([b for b in B if b[0] < 1000], key=lambda b: b[1])
phai = sorted([b for b in B if b[0] >= 1000], key=lambda b: b[1])


def vach(x0, x1, y0, y1):
    """cạnh dọc mạnh nhất trong dải x (vết xước = vạch sáng / tối dọc) — trung bình top-3 cột"""
    if y1 <= y0:
        return None
    c = gx[int(y0):int(y1), int(x0):int(x1)].mean(0)
    return float(np.sort(c)[-3:].mean())


nen = vach(960, 1060, 0, 1080)  # giữa cáp, không vết
print(f'soi_px {SOI} -> 0,5 soi = {SOI/2:.1f} px · nen canh doc {nen:.1f}')
for ten, L in (('TRAI', trai), ('PHAI', phai)):
    print(f'== {ten}: {len(L)} box')
    for b in L:
        print(f'   box y {b[1]:.0f}-{b[3]:.0f} x {b[0]:.0f}-{b[2]:.0f} · canh {vach(b[0], b[2], b[1], b[3]):.1f}')
    for a, b in zip(L, L[1:]):
        khe_y = b[1] - a[3]
        khe_x = max(0.0, max(a[0], b[0]) - min(a[2], b[2]))
        khe = (max(khe_y, 0) ** 2 + khe_x ** 2) ** 0.5 if khe_y > 0 else khe_x
        x0, x1 = min(a[0], b[0]), max(a[2], b[2])
        v = vach(x0, x1, a[3], b[1]) if khe_y > 0 else None
        print(f'   khe {a[3]:.0f}->{b[1]:.0f}: {khe:.1f} px = {khe/SOI:.2f} soi · {"GOP" if khe <= SOI/2 else "TACH"} theo luat 0,5 · '
              f'canh trong khe {v if v is None else round(v,1)}')
