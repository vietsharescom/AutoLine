#!/usr/bin/env python3
"""Định vị VÙNG DÀY ĐẶC trong ảnh (Andy Tin #2677 "làm tiếp phân tích"): cửa sổ 1,5 × 4 sợi, bước 1/4, ô có vạch sáng mảnh
/ sợi² ≥ T → nối ô liền thành box vùng. So 22 ảnh `Vung day dac` ↔ 73 good inspection_05 + box Andy OP03-04.
    python scripts/dinh_vi_vung_day_dac.py <thư mục hình kiểm> [T]   → runs/STAGE1/khao_sat_vung_day_dac/dinh_vi.json
"""
import sys,json,cv2,numpy as np,pandas as pd
from pathlib import Path
sys.path.insert(0,'scripts'); import khao_sat_vung_day_dac as K
SOI=69.3; T=float(sys.argv[2]) if len(sys.argv)>2 else 7.5
def ban_do(p,m):
    lab=cv2.cvtColor(cv2.imread(str(p)).astype(np.float32)/255,cv2.COLOR_BGR2Lab); L=cv2.GaussianBlur(lab[:,:,0],(0,0),0.8)
    m=cv2.erode(m.astype(np.uint8),np.ones((21,21),np.uint8)).astype(bool)
    th=L-cv2.morphologyEx(L,cv2.MORPH_OPEN,K.K); vs=K._thanh((th>=8)&m,True)
    w,h=int(1.5*SOI),int(4*SOI); iM=cv2.integral(m.astype(np.float64)); iV=cv2.integral(vs.astype(np.float64))
    o=np.zeros(m.shape,np.uint8)
    for y in range(0,L.shape[0]-h+1,h//4):
        for x in range(0,L.shape[1]-w+1,w//4):
            s=lambda ii: ii[y+h,x+w]-ii[y,x+w]-ii[y+h,x]+ii[y,x]; n=s(iM)
            if n>=0.8*w*h and s(iV)/(n/SOI**2)>=T: o[y:y+h,x:x+w]=1
    n,lb,st,_=cv2.connectedComponentsWithStats(o,8)
    return [[int(st[i,0]),int(st[i,1]),int(st[i,0]+st[i,2]),int(st[i,1]+st[i,3])] for i in range(1,n)]
ds=json.load(open('runs/STAGE1/lo_X140F/danh_sach.json',encoding='utf-8'))['anh']
ma={Path(a['path']).name:a['ma'] for a in ds}
df=pd.read_csv('runs/STAGE1/khao_sat_vung_day_dac/do.csv')
kq={}
for _,r in df.iterrows():
    p=Path('data/raw/linevue/good')/r.anh
    mp=Path(f"runs/STAGE1/lo_X140F/dai_cap/mask/{ma.get(r.anh,'_')}.png")
    m=cv2.imread(str(mp),0); m=(m>0) if m is not None else K.mask_du_phong(Path('data/raw/linevue/good')/r.anh)
    kq[r.anh]=(r.nhom,ban_do(p,m))
V=[v for v in kq.values() if v[0]=='V']; R=[v for v in kq.values() if v[0]=='R']
print('V co vung:',sum(1 for v in V if v[1]),'/',len(V),'· R co vung:',sum(1 for v in R if v[1]),'/',len(R),'· vung/anh R co:',round(np.mean([len(v[1]) for v in R if v[1]] or [0]),1))
b=kq['val_normal_new_inspection_05_unspecified_f00000998_000157.jpg'][1]; print('OP03-04 vung:',b)
A=[[894,81,960,615],[864,627,968,1071]]
def io(a,z):
    w=max(0,min(a[2],z[2])-max(a[0],z[0])); h=max(0,min(a[3],z[3])-max(a[1],z[1])); return w*h/((z[2]-z[0])*(z[3]-z[1]))
print('phu box Andy (ti le dien tich box Andy nam trong vung may):',[round(max([io(x,z) for x in b] or [0]),2) for z in A])
im=cv2.imread('data/raw/linevue/good/val_normal_new_inspection_05_unspecified_f00000998_000157.jpg')
for x in b: cv2.rectangle(im,tuple(x[:2]),tuple(x[2:]),(0,0,255),3)
for z in A: cv2.rectangle(im,tuple(z[:2]),tuple(z[2:]),(255,128,0),2)
cv2.imwrite(sys.argv[1]+'/op03_04_dinh_vi.jpg',cv2.resize(im[:,600:1350],(375,540)))
json.dump({k:v for k,v in kq.items()},open('runs/STAGE1/khao_sat_vung_day_dac/dinh_vi.json','w',encoding='utf-8'),ensure_ascii=False)
