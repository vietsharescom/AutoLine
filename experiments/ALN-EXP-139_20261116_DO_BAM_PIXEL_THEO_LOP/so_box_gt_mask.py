"""ALN-EXP-139 — phân tích lại (0 USD, Andy Tin #1987): box GT Hydro vs box bao sát mask chuyên gia CÙNG annotation, mọi cặp box + mask
(976) của ALN-DS-002 qua registry (kiểm sha nhãn). Câu hỏi: nếu máy trả box hoàn hảo (sát mask), thước "IoU với box GT Hydro" chấm ra sao?
    python experiments/ALN-EXP-139_20261116_DO_BAM_PIXEL_THEO_LOP/so_box_gt_mask.py > runs/ALN-EXP-139/so_box_gt_mask.txt
"""
# Andy Tin #1987 — box GT Hydro vs box bao sát mask chuyên gia cùng annotation (toàn bộ cặp box+mask, qua registry kiểm sha)
import sys, json, numpy as np
from collections import defaultdict
from pathlib import Path
R=str(Path(__file__).resolve().parents[2]); sys.path[:0]=[R+'/src', R+'/experiments/ALN-EXP-139_20261116_DO_BAM_PIXEL_THEO_LOP']
import chon_mau as CM
from pycocotools import mask as MU
base, man = CM.doc_registry(); theo = CM.doc_vet(base, man)
out = defaultdict(list)
for (lop, vet), ks in theo.items():
    for k in ks:
        r = k['rle']; r = {'size': r['size'], 'counts': r['counts'].encode() if isinstance(r['counts'], str) else r['counts']}
        x0, y0, w, h = MU.toBbox(r).tolist(); a = MU.area(r)
        if a == 0: continue
        bx, by, bw, bh = k['box']
        ix = max(0, min(x0+w, bx+bw) - max(x0, bx)); iy = max(0, min(y0+h, by+bh) - max(y0, by)); i = ix*iy
        iou = i / (w*h + bw*bh - i)
        out[lop].append((iou, 1 - a/(bw*bh), (w*h)/(bw*bh), i/(w*h)))
tong = []
print('lop | n box | IoU(box GT, box sát mask) p50 | % < 0,5 | % < 0,3 | box GT dư (không phải mask) p50 | box sát mask / box GT p50 | % mask trong box GT p50')
for lop, v in sorted(out.items()):
    v = np.array(v); tong.append(v)
    print(f"{lop} | {len(v)} | {np.median(v[:,0]):.2f} | {np.mean(v[:,0]<0.5)*100:.0f} | {np.mean(v[:,0]<0.3)*100:.0f} | {np.median(v[:,1])*100:.0f} % | {np.median(v[:,2]):.2f} | {np.median(v[:,3])*100:.0f} %")
v = np.concatenate(tong)
print(f"TỔNG | {len(v)} | {np.median(v[:,0]):.2f} | {np.mean(v[:,0]<0.5)*100:.0f} | {np.mean(v[:,0]<0.3)*100:.0f} | {np.median(v[:,1])*100:.0f} % | {np.median(v[:,2]):.2f} | {np.median(v[:,3])*100:.0f} %")
