"""ALN-EXP-139 — phân tích lại (0 USD, Andy Tin #1994): trên CÙNG vết, box A (chuyên gia Hydro) vs box B (máy, bao sát mask máy sau lọc nhiễu)
— box nào sát "box vết thật" (bao sát mask Andy verify, rp_hy_v1.json) hơn: IoU + lệch tâm (sợi). Lưu ý: máy 2H chạy TRONG box A.
    python experiments/ALN-EXP-139_20261116_DO_BAM_PIXEL_THEO_LOP/so_box_a_b.py > runs/ALN-EXP-139/so_box_a_b.txt
"""
import sys, json, numpy as np
from pathlib import Path
R=str(Path(__file__).resolve().parents[2]); sys.path[:0]=[R+'/src']
from autoline.geometry import decode_rle
from autoline import bam_pixel as B
rp=json.load(open(R+'/runs/ALN-EXP-139/rp_hy_v1.json',encoding='utf-8'))
may={r['ma']:r for r in json.load(open(R+'/runs/ALN-EXP-139/may_hydro_v2.json',encoding='utf-8'))['ket_qua']}
def bb(m):
    ys,xs=np.nonzero(m); return (xs.min(),ys.min(),xs.max()+1,ys.max()+1)
def iou(a,b):
    ix=max(0,min(a[2],b[2])-max(a[0],b[0])); iy=max(0,min(a[3],b[3])-max(a[1],b[1])); i=ix*iy
    s=lambda r:(r[2]-r[0])*(r[3]-r[1]); return i/(s(a)+s(b)-i)
def tam(a): return np.array([(a[0]+a[2])/2,(a[1]+a[3])/2])
out={'sam':[], 'khoi':[]}
for r in rp['reference']:
    if r['trang_thai_reference']!='verified': continue
    ref=decode_rle(r['mask_rle']).astype(bool); T=bb(ref); soi=float(r['soi_px'])
    x,y,w,h=r['box_xywh']; A=(x,y,x+w,y+h)
    for n in out:
        m=may[r['ma']][n]
        if not m.get('rle') or not B.loc_nhieu_may(decode_rle(m['rle']).astype(bool),soi)[0].any(): out[n].append((r['lop'],iou(A,T),np.nan,np.linalg.norm(tam(A)-tam(T))/soi,np.nan)); continue
        mk=B.loc_nhieu_may(decode_rle(m['rle']).astype(bool),soi)[0]; Bx=bb(mk)
        out[n].append((r['lop'],iou(A,T),iou(Bx,T),np.linalg.norm(tam(A)-tam(T))/soi,np.linalg.norm(tam(Bx)-tam(T))/soi))
for n,v in out.items():
    v=[x for x in v]; a=np.array([x[1] for x in v]); b=np.array([x[2] for x in v]); ca=np.array([x[3] for x in v]); cb=np.array([x[4] for x in v])
    ok=~np.isnan(b)
    print(f"{n}: n={len(v)} | IoU với box vết thật p50: A chuyên gia {np.median(a):.2f} · B máy {np.nanmedian(b):.2f} | B thắng {np.sum(b[ok]>a[ok])}/{ok.sum()} | lệch tâm p50 (sợi): A {np.median(ca):.2f} · B {np.nanmedian(cb):.2f} | B tâm gần hơn {np.sum(cb[ok]<ca[ok])}/{ok.sum()}")
    for lop in sorted({x[0] for x in v}):
        idx=[i for i,x in enumerate(v) if x[0]==lop and ok[i]]
        print(f"   {lop:13s} A {np.median(a[idx]):.2f} · B {np.median(b[idx]):.2f} · B thắng {np.sum(b[idx]>a[idx])}/{len(idx)}")
