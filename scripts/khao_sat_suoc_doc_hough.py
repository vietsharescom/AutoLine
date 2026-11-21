#!/usr/bin/env python3
"""Xước dọc trục (case 2, Andy Tin #2681) — lượt 2: đoạn thẳng Hough gần thẳng đứng (≤ 10°) lệch hướng sợi ≥ 15°, giữa 70 % cáp;
V = Suoc doc · R40 = good inspection_40 còn lại · Rkhac = good inspection_* khác (bỏ Vung day dac) → runs/STAGE1/khao_sat_suoc_doc/hough2.csv
"""
import sys,json,cv2,numpy as np,pandas as pd
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor
sys.path.insert(0,'scripts'); import khao_sat_vung_day_dac as KV
SOI=69.3
def huong_soi(L,m):
    gy,gx=np.gradient(cv2.GaussianBlur(L,(0,0),3)); jxx,jyy,jxy=(gx*gx)[m].mean(),(gy*gy)[m].mean(),(gx*gy)[m].mean()
    th=0.5*np.degrees(np.arctan2(2*jxy,jxx-jyy))  # huong gradient
    g=(th+90)%180   # huong van, tu truc x
    return g
def do(arg):
    p,mp,nhom=arg
    mk=cv2.imread(str(mp),0) if mp else None
    if mk is None: mk=np.zeros((1080,1920),np.uint8); mk[:,812:1086]=1
    m=mk>0
    L=cv2.GaussianBlur(cv2.cvtColor(cv2.imread(str(p)).astype(np.float32)/255,cv2.COLOR_BGR2Lab)[:,:,0],(0,0),0.8)
    c=np.where(m.mean(0)>0.5)[0]
    if len(c)<50: return {'anh':p.name,'nhom':nhom,'loi':1}
    x0,x1=c.min(),c.max(); w=x1-x0; a,b=int(x0+0.15*w),int(x1-0.15*w)
    hs=huong_soi(L,m[:, :]&(np.arange(m.shape[1])[None,:]>=a)&(np.arange(m.shape[1])[None,:]<b))
    th=L-cv2.morphologyEx(L,cv2.MORPH_OPEN,KV.K); bh=cv2.morphologyEx(L,cv2.MORPH_CLOSE,KV.K)-L
    ln=(((th>=8)|(bh>=8))).astype(np.uint8)*255; ln[:,:a]=0; ln[:,b:]=0; ln[~m]=0
    seg=cv2.HoughLinesP(ln,1,np.pi/180,threshold=30,minLineLength=int(0.5*SOI),maxLineGap=6)
    ds=[]
    if seg is not None:
        for x1_,y1_,x2_,y2_ in seg[:,0]:
            ang=np.degrees(np.arctan2(y2_-y1_,x2_-x1_))%180   # tu truc x
            lech_doc=abs(ang-90); lech_soi=min(abs(ang-hs),180-abs(ang-hs))
            if lech_doc<=10 and lech_soi>=15: ds.append(np.hypot(x2_-x1_,y2_-y1_)/SOI)
    ds=np.array(ds) if ds else np.array([0.0])
    dt=(m[:,a:b]).sum()/SOI**2
    return {'anh':p.name,'nhom':nhom,'huong_soi':round(float(hs),1),'doc_so_1soi':int((ds>=1).sum()),'doc_tong_soi':round(float(ds.sum()),2),
            'doc_mat_do':round(float(ds.sum())/dt,3),'doc_max_soi':round(float(ds.max()),2)}
if __name__=='__main__':
    ds=json.load(open('runs/STAGE1/lo_X140F/danh_sach.json',encoding='utf-8'))['anh']
    import mau_andy; V=mau_andy.ten('Suoc doc'); VD=mau_andy.ten('Vung day dac')
    viec=[]; co=set()
    for a in ds:
        if a['thu_muc']!='good' or a.get('cap','A') not in ('A',None): pass
        t=Path(a['path']).name; mp=Path(f"runs/STAGE1/lo_X140F/dai_cap/mask/{a['ma']}.png")
        if a['thu_muc']!='good': continue
        if 'inspection_40' in a['path']: viec.append((Path('data/raw/linevue/good')/t,mp,'V' if t in V else 'R40')); co.add(t)
        elif 'inspection_' in a['path'] and t not in VD: viec.append((Path('data/raw/linevue/good')/t,mp,'Rkhac'))
    viec+=[(mau_andy.duong('Suoc doc')[0].parent/t,None,'V') for t in sorted(V-co)]
    with ProcessPoolExecutor() as ex: rows=list(ex.map(do,viec,chunksize=8))
    df=pd.DataFrame(rows); df.to_csv('runs/STAGE1/khao_sat_suoc_doc/hough2.csv',index=False)
    Vd=df[df.nhom=='V']
    for g in ('R40','Rkhac'):
        R=df[df.nhom==g]; print('==',g,len(R),'anh')
        for c in ('doc_so_1soi','doc_tong_soi','doc_mat_do','doc_max_soi'):
            print(f'  {c:13s} AUC {KV.auc(Vd[c],R[c]):.3f} · V p10/p50 {Vd[c].quantile(.1):.2f}/{Vd[c].median():.2f} · R p50/p90 {R[c].median():.2f}/{R[c].quantile(.9):.2f}')
    print('huong soi V p50',Vd.huong_soi.median(),'R40',df[df.nhom=="R40"].huong_soi.median(),'Rkhac',df[df.nhom=="Rkhac"].huong_soi.median())
