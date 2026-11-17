"""Andy Tin #2033 — phân tích lại 0 USD: so thư mục khách good (860 ảnh) ↔ anomaly (548) LineVue trên kết quả RF đã lưu (ALN-282
`Andy1011/KHAO_SAT_DAC_TINH/00_LINEVUE_CHUA_PHAN_NHOM/rf_nhap_luat.json`, 10.249 box) — tìm ngưỡng vết khách coi là lỗi. Đơn vị sợi = soi_px theo video.
    python experiments/ALN-EXP-113_…/so_good_anomaly.py > runs/ALN-EXP-113/so_good_anomaly.txt
"""
import json, sys, re, numpy as np
from pathlib import Path
R=str(Path(__file__).resolve().parents[2]); sys.path.insert(0, R+'/experiments/ALN-EXP-138_20261115_GOI_LOP_KHOI_PIXEL_LV')
import goi_lop_khoi as K
d=json.load(open(R+'/Andy1011/KHAO_SAT_DAC_TINH/00_LINEVUE_CHUA_PHAN_NHOM/rf_nhap_luat.json',encoding='utf-8'))['anh']
def auc(p,n):
    p=np.array(p);n=np.array(n); return float(((p[:,None]>n[None,:]).sum()+0.5*(p[:,None]==n[None,:]).sum())/(len(p)*len(n)))
img={'good':{},'anomaly':{}}; box={'good':[],'anomaly':[]}
for k,bs in d.items():
    f=k.split('/')[0]; m=re.search(r'(inspection_\d+|old_video_\d)',k); so=K.soi_px(m.group(1) if m else '')
    feats=[]
    for b in bs:
        x,y,w,h=b['bbox']; z=b.get('z',{})
        r={'score':b['score'],'dai':max(w,h)/so,'rong':min(w,h)/so,'nham':z.get('nham',np.nan),'canh':z.get('canh',np.nan)}
        feats.append(r); box[f].append(r)
    img[f][k]={q:max([r[q] for r in feats if r[q]==r[q]] or [0]) for q in ('score','dai','rong','nham','canh')} | {'n':len(feats)}
print('anh: good',len(img['good']),'anomaly',len(img['anomaly']),'| box: good',len(box['good']),'anomaly',len(box['anomaly']))
print('box/anh p50: good',np.median([v['n'] for v in img['good'].values()]),'anomaly',np.median([v['n'] for v in img['anomaly'].values()]))
print('\nMỨC ẢNH (max trong ảnh) — AUC anomaly > good · p50 good / anomaly · p95 good')
for q in ('score','dai','rong','nham','canh'):
    a=[v[q] for v in img['anomaly'].values()]; g=[v[q] for v in img['good'].values()]
    print(f'{q:6s} AUC {auc(a,g):.2f} · p50 {np.median(g):.2f} / {np.median(a):.2f} · p95 good {np.percentile(g,95):.2f}')
print('\nMỨC BOX — p50 / p90 / p95 trong GOOD (vết khách coi là không lỗi) vs ANOMALY')
for q in ('score','dai','rong','nham','canh'):
    g=np.array([r[q] for r in box['good'] if r[q]==r[q]]); a=np.array([r[q] for r in box['anomaly'] if r[q]==r[q]])
    print(f'{q:6s} good {np.percentile(g,50):.2f}/{np.percentile(g,90):.2f}/{np.percentile(g,95):.2f} · anomaly {np.percentile(a,50):.2f}/{np.percentile(a,90):.2f}/{np.percentile(a,95):.2f} · AUC {auc(a,g):.2f}')
