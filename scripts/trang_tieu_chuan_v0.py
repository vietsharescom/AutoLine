"""Trang Andy REVIEW tiêu chuẩn xước — CHẤM THEO CẢ ẢNH trên ảnh tổng, zoom được (Andy Tin #2632–#2636 · RPT-055 §0d).
Andy Tin #2636: quyết định đạt / không đạt là theo CẢ ẢNH, cộng nhiều lớp (cao su / bám bẩn lớn + nhiều xước + mài mòn),
không theo từng box xước → mỗi ảnh: nút ĐẠT / KHÔNG ĐẠT + lý do; box máy tô theo LỚP; Shift + bấm = đánh dấu chỗ máy BỎ SÓT.
Box xước vẫn bấm được (1 = đổi kết luận v0 · 2 = không phải xước · 3 = bỏ). v0 (RPT-055 §0d): xước mặc định chấp nhận; người
xem khi rộng ≥ 1/3 sợi hoặc cạnh ≥ p95 ảnh good — số v0 hiện cạnh box xước.
⚠ KHÔNG đưa ảnh VẼ MÙ (`ve_mu`) · KHÔNG hiện thư mục khách good / anomaly (Tin #2634 / #2635).

  python scripts/trang_tieu_chuan_v0.py   → runs/STAGE1/khao_sat_xuoc/review_tieu_chuan_v0.html
"""
import html
import json
import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
D = ROOT / "runs/STAGE1/khao_sat_xuoc"
LO = ROOT / "runs/STAGE1/lo_Y143"
HYDRO = 1 / 3
MAU_LOP = {"LONG_SCRATCH": "#2a78d6", "ABRASION": "#eda100", "DEPOSIT": "#d03b3b"}
TEN_LOP = {"LONG_SCRATCH": "xước", "ABRASION": "mài mòn", "DEPOSIT": "bám bẩn"}
LY_DO = ["cao su / bám bẩn", "xước", "mài mòn", "khác"]


def nguong_canh_p95() -> float:
    """p95 của 'cạnh lớn nhất / ảnh good' (vết xước, cáp A) — cùng cách notebook ⑨."""
    import numpy as np
    sys.path.insert(0, str(ROOT / "scripts"))
    import khao_sat_xuoc as K
    vf, _, _, ds, _ = K.nap(kiem=False)
    tm = {a["ma"]: a["thu_muc"] for a in ds}
    mx = {}
    for v in vf["vet"]:
        if v.get("lop") == "LONG_SCRATCH" and tm.get(v["ma"]) == "good" and K.loai_cap(v["ma"]) == "A":
            mx[v["ma"]] = max(mx.get(v["ma"], -1e9), float(v.get("d_canh") or 0))
    return float(np.percentile(list(mx.values()), 95))


def vung_v0(r: dict, t95: float) -> str:
    return "nguoi_xem" if (r["rong_p90"] >= HYDRO or r["d_canh"] >= t95) else "chap_nhan"


def du_lieu():
    """Box máy lô Y143 BỎ ảnh vẽ mù + số đo xước (khao_sat_xuoc.xlsx sheet 4) + đường dẫn ảnh gốc."""
    may = json.loads((LO / "may.json").read_text(encoding="utf-8"))["box"]
    mu = {b["anh"] for b in may if b.get("ve_mu")}
    ds = {a["ma"]: a for a in json.loads((LO / "danh_sach.json").read_text(encoding="utf-8"))["anh"]}
    do = {str(r["id"]): r for r in pd.read_excel(D / "khao_sat_xuoc.xlsx", "4_Y143_box_xuoc").to_dict("records")}
    return [b for b in may if b["anh"] not in mu], mu, ds, do


CSS = """body{font-family:Segoe UI,Arial;margin:0;background:#fcfcfb;color:#0b0b0b}
#bar{position:sticky;top:0;z-index:9;background:#0b0b0b;color:#fff;padding:8px 14px;display:flex;gap:16px;align-items:center;font-size:13px;flex-wrap:wrap}
#bar button{padding:6px 14px;font-weight:bold;cursor:pointer}.ch{display:inline-block;width:12px;height:12px;border-radius:2px;margin:0 3px 0 6px;vertical-align:middle}
.anh{display:flex;gap:12px;padding:12px 14px;border-bottom:1px solid #c9c8c3}
.khung{position:relative;width:960px;height:540px;overflow:hidden;background:#222;cursor:grab;flex:none;border-radius:4px}
.khung .lop{position:absolute;left:0;top:0;transform-origin:0 0}.khung img,.khung svg{position:absolute;left:0;top:0;width:960px;height:540px}
.ben{width:430px}.ds{display:flex;flex-wrap:wrap;gap:6px;margin-top:8px}
.c{width:96px;cursor:pointer;border:3px solid transparent;border-radius:4px;background:#fff;font-size:11px;text-align:center;user-select:none}
.c img{width:100%;display:block}.c.sai{border-color:#d03b3b}.c.kx{border-color:#52514e;opacity:.45}
.kl button{font-size:15px;font-weight:bold;padding:8px 18px;margin-right:6px;border:2px solid #52514e;background:#fff;cursor:pointer;border-radius:4px}
.kl button.dat.on{background:#0ca30c;color:#fff;border-color:#0ca30c}.kl button.ko.on{background:#d03b3b;color:#fff;border-color:#d03b3b}
.ld{margin-top:6px}.ld label{margin-right:10px;font-size:13px;cursor:pointer}
.so{margin:4px 0 8px}.sb{display:inline-block;min-width:22px;padding:2px 4px;margin:2px;border:3px solid;border-radius:4px;background:#fff;text-align:center;font-weight:bold;cursor:pointer;user-select:none}
.sb.sai{background:#ffd9d9}.sb.kx{background:#ddd;border-style:dashed}g.bx.sang rect{stroke:#fff!important;stroke-width:6px}
g.bx:hover rect{stroke:#fff!important;stroke-width:5px}g.bx:hover text{fill:#fff}
h3{margin:0 0 6px;font-size:14px}.goi{font-size:12px;color:#52514e}"""


def main():
    may, mu, ds, do = du_lieu()
    t95 = nguong_canh_p95()
    from PIL import Image
    theo_anh, v0 = {}, {}
    for b in may:
        theo_anh.setdefault(b["anh"], []).append(b)
        if b["lop_may"] == "LONG_SCRATCH" and b["id"] in do:
            v0[b["id"]] = vung_v0(do[b["id"]], t95)
    leg = "".join(f"<span class=ch style='background:{m}'></span>{TEN_LOP[l]}" for l, m in MAU_LOP.items())
    p = [f"<!doctype html><meta charset=utf-8><title>Review xước — theo cả ảnh</title><style>{CSS}</style>",
         "<div id=bar><span><b>Mỗi ảnh: bấm ĐẠT / KHÔNG ĐẠT</b> (+ lý do) · <b>Shift + bấm</b> lên ảnh = chỗ máy <b>BỎ SÓT</b> (✕, bấm ✕ để xoá) · "
         "<b>bấm box</b> (mọi màu, không bắt buộc): 1 lần = <b>LỖI</b> (viền dày + tô mờ, giữ màu lớp) · 2 = <b>không phải lỗi</b> (xám đứt) · 3 = bỏ · <b>chuột phải</b> box = đổi lớp (dấu *)</span>"
         f"<span>box máy:{leg}<span class=ch style='background:#ff00ff'></span>máy bỏ sót (Andy)</span>"
         "<span>lăn chuột = zoom · kéo = di chuyển · bấm đúp = về gốc</span><span id=dem></span><button onclick=tai()>Tải kết quả</button></div>"]
    for ma in sorted(theo_anh):
        a = ds[ma]
        src = f"../../../data/raw/linevue/{a['path']}"
        W, H = Image.open(ROOT / "data/raw/linevue" / a["path"]).size
        bs = sorted(theo_anh[ma], key=lambda b: b["box_xyxy"][1])
        so = {b["id"]: k + 1 for k, b in enumerate(bs)}
        svg = [f"<svg viewBox='0 0 {W} {H}' preserveAspectRatio='none' data-anh='{ma}'>"]
        # Tin #2643: 37 cặp box nằm trong nhau → vẽ box TO trước, box NHỎ đè lên trên để bấm được
        dien_tich = lambda b: (b["box_xyxy"][2] - b["box_xyxy"][0]) * (b["box_xyxy"][3] - b["box_xyxy"][1])
        for b in sorted(bs, key=dien_tich, reverse=True):
            x0, y0, x1, y1 = b["box_xyxy"]
            m = MAU_LOP.get(b["lop_may"], "#aaa")
            # Tin #2640: mọi box (xước · mài mòn · bám bẩn) đều bấm được, cùng một quy ước 1 lỗi · 2 không phải lỗi · 3 bỏ
            svg.append(f"<g class=bx data-id='{b['id']}' data-mau='{m}'><rect x={x0:.0f} y={y0:.0f} width={x1 - x0:.0f} height={y1 - y0:.0f} fill='none' "
                       f"stroke='{m}' stroke-width=3 vector-effect=non-scaling-stroke style='pointer-events:all;cursor:pointer'/>"
                       f"<text x={x1 + 6:.0f} y={y0 + 22:.0f} fill='{m}' font-size=24 font-weight=bold stroke='#000' stroke-width=0.8>{so[b['id']]}</text></g>")
        svg.append("<g class=diem></g></svg>")
        dem_lop = {TEN_LOP.get(l, l): sum(b["lop_may"] == l for b in bs) for l in MAU_LOP}
        p.append(f"<div class=anh><div><h3>{ma} · cáp {a.get('cap')} · máy khoanh: " + " · ".join(f"{k} {v}" for k, v in dem_lop.items()) + "</h3>"
                 f"<div class=khung><div class=lop><img src='{src}'>{''.join(svg)}</div></div></div><div class=ben>"
                 f"<div class=kl data-anh='{ma}'><button class=dat onclick=\"kl('{ma}','dat')\">ĐẠT</button>"
                 f"<button class=ko onclick=\"kl('{ma}','khong_dat')\">KHÔNG ĐẠT</button></div><div class=ld>"
                 + "".join(f"<label><input type=checkbox data-anh='{ma}' value='{l}' onchange=ld(this)> {l}</label>" for l in LY_DO)
                 + "</div><div class=goi>Box theo số (bấm = như bấm box · chuột phải = đổi lớp — dùng khi box bị box khác che):</div><div class=so>"
                 + "".join(f"<span class=sb data-id='{html.escape(b['id'])}' style='border-color:{MAU_LOP.get(b['lop_may'], '#aaa')}'>{so[b['id']]}</span>" for b in bs)
                 + f"</div><div class=goi>v0 xước: số trên ảnh cắt = rộng (sợi) · cạnh; viền cam = v0 đưa người xem</div><div class=ds>")
        for b in bs:
            if b["id"] not in v0:
                continue
            r = do[b["id"]]
            i = html.escape(b["id"])
            vien = "#eb6834" if v0[b["id"]] == "nguoi_xem" else "transparent"
            p.append(f"<div class=c id='c-{i}' data-id='{i}' style='outline:2px solid {vien}'><img loading=lazy src='../lo_Y143/review/o/{i}.jpg'>"
                     f"<b>{so[b['id']]}</b> · {r['rong_p90']:.2f} · {r['d_canh']:.0f}</div>")
        p.append("</div></div></div>")
    lop_box = {b["id"]: b["lop_may"] for b in may if b["anh"] in theo_anh}
    p.append("<script>const V=" + json.dumps(v0) + ",LOP=" + json.dumps(lop_box) + f",ANH={json.dumps(sorted(theo_anh))},T95={t95:.1f},KEY='review_xuoc_ca_anh';" + r"""
let S={box:{},anh:{}};try{S=Object.assign(S,JSON.parse(localStorage.getItem(KEY)||'{}'))}catch(e){}
const luu=()=>{try{localStorage.setItem(KEY,JSON.stringify(S))}catch(e){}};
const A=m=>S.anh[m]||(S.anh[m]={ket_luan:null,ly_do:[],bo_sot:[]});
S.lop=S.lop||{};const MAU=""" + json.dumps(MAU_LOP) + r""",THU=Object.keys(MAU);
/* Tin #2642: chuột phải lên box = đổi lớp (xước → mài mòn → bám bẩn → về lớp máy) */
function doiLop(i){const cu=S.lop[i]||LOP[i],moi=THU[(THU.indexOf(cu)+1)%THU.length];if(moi===LOP[i])delete S.lop[i];else S.lop[i]=moi;luu();veBox(i)}
function veBox(i){const q=S.box[i]||0,mau=MAU[S.lop[i]||LOP[i]]||'#aaa';document.querySelectorAll(`[data-id="${i}"]`).forEach(e=>{
 if(e.tagName==='g'){e.dataset.mau=mau;e.querySelector('text').setAttribute('fill',mau);e.querySelector('text').textContent=e.querySelector('text').textContent.replace(/\*$/,'')+(S.lop[i]?'*':'');
  const r=e.querySelector('rect');r.setAttribute('stroke',q===2?'#888':e.dataset.mau);r.setAttribute('stroke-width',q?7:3);
 /* Tin #2641: LỖI trước tô đỏ #ff2d2d trùng màu bám bẩn → nay giữ màu lớp, viền dày + tô nền mờ */
 r.setAttribute('fill',q===1?e.dataset.mau:'none');r.setAttribute('fill-opacity',q===1?0.35:0);r.setAttribute('stroke-dasharray',q===2?'10 6':'')}
 else{if(e.classList.contains('sb'))e.style.borderColor=mau;e.classList.toggle('sai',q===1);e.classList.toggle('kx',q===2)}})}
function veAnh(m){const a=A(m);document.querySelectorAll(`.kl[data-anh="${m}"] button`).forEach(b=>b.classList.toggle('on',(b.classList.contains('dat')&&a.ket_luan==='dat')||(b.classList.contains('ko')&&a.ket_luan==='khong_dat')));
 document.querySelectorAll(`input[data-anh="${m}"]`).forEach(c=>c.checked=a.ly_do.includes(c.value));
 const g=document.querySelector(`svg[data-anh="${m}"] g.diem`);g.innerHTML='';
 a.bo_sot.forEach(([x,y],k)=>{const t=document.createElementNS('http://www.w3.org/2000/svg','text');t.setAttribute('x',x);t.setAttribute('y',y);
  t.setAttribute('fill','#ff00ff');t.setAttribute('font-size',56);t.setAttribute('font-weight','bold');t.setAttribute('text-anchor','middle');t.setAttribute('dominant-baseline','middle');
  t.setAttribute('stroke','#000');t.setAttribute('stroke-width',1.5);t.style.cursor='pointer';t.textContent='✕';t.dataset.k=k;t.classList.add('x');g.appendChild(t)})}
function dem(){const n=ANH.filter(m=>A(m).ket_luan).length;document.getElementById('dem').textContent=`Đã chấm ${n} / ${ANH.length} ảnh · box LỖI ${Object.values(S.box).filter(x=>x===1).length} · không phải lỗi ${Object.values(S.box).filter(x=>x===2).length}`}
function kl(m,v){const a=A(m);a.ket_luan=a.ket_luan===v?null:v;luu();veAnh(m);dem()}
function ld(c){const a=A(c.dataset.anh);a.ly_do=c.checked?[...new Set([...a.ly_do,c.value])]:a.ly_do.filter(x=>x!==c.value);luu()}
function bBox(i){S.box[i]=((S.box[i]||0)+1)%3;if(!S.box[i])delete S.box[i];luu();veBox(i);dem()}
document.querySelectorAll('.c').forEach(e=>e.onclick=()=>bBox(e.dataset.id));
document.querySelectorAll('.sb').forEach(e=>{const g=()=>document.querySelector(`g.bx[data-id="${e.dataset.id}"]`);
 e.onclick=()=>bBox(e.dataset.id);e.oncontextmenu=ev=>{ev.preventDefault();doiLop(e.dataset.id)};
 e.onmouseenter=()=>g().classList.add('sang');e.onmouseleave=()=>g().classList.remove('sang')});
document.querySelectorAll('.khung').forEach(k=>{const L=k.querySelector('.lop'),sv=k.querySelector('svg'),m=sv.dataset.anh;let s=1,x=0,y=0,keo=null,di=0;
 const ap=()=>L.style.transform=`translate(${x}px,${y}px) scale(${s})`;
 k.addEventListener('wheel',ev=>{ev.preventDefault();const R=k.getBoundingClientRect(),mx=ev.clientX-R.left,my=ev.clientY-R.top,s2=Math.min(12,Math.max(1,s*(ev.deltaY<0?1.25:0.8)));
  x=mx-(mx-x)*s2/s;y=my-(my-y)*s2/s;s=s2;if(s===1){x=0;y=0}ap()},{passive:false});
 // Tin #2638: trước đây đếm số lần mousemove (≥ 3 = kéo) → tay rung 1 px cũng thành kéo, bấm box không ăn. Nay: kéo khi đi > 6 px.
 let goc0=null;
 k.addEventListener('mousedown',ev=>{keo=[ev.clientX-x,ev.clientY-y];goc0=[ev.clientX,ev.clientY];di=0});
 window.addEventListener('mousemove',ev=>{if(!keo)return;if(!di&&Math.hypot(ev.clientX-goc0[0],ev.clientY-goc0[1])<=6)return;
  di=1;k.style.cursor='grabbing';x=ev.clientX-keo[0];y=ev.clientY-keo[1];ap()});
 window.addEventListener('mouseup',ev=>{if(!keo)return;keo=null;k.style.cursor='grab';if(di)return;
  const xx=ev.target.closest&&ev.target.closest('text.x');
  if(xx){A(m).bo_sot.splice(+xx.dataset.k,1);luu();veAnh(m);return}
  if(ev.shiftKey){const P=sv.createSVGPoint();P.x=ev.clientX;P.y=ev.clientY;const q=P.matrixTransform(sv.getScreenCTM().inverse());
   A(m).bo_sot.push([Math.round(q.x),Math.round(q.y)]);luu();veAnh(m);return}
  const g=ev.target.closest&&ev.target.closest('g.bx');if(g)bBox(g.dataset.id)});
 k.addEventListener('dblclick',()=>{s=1;x=0;y=0;ap()});
 k.addEventListener('contextmenu',ev=>{const g=ev.target.closest&&ev.target.closest('g.bx');if(!g)return;ev.preventDefault();doiLop(g.dataset.id)})});
Object.keys(S.box).forEach(veBox);Object.keys(S.lop).forEach(veBox);ANH.forEach(veAnh);dem();
function tai(){const box=Object.keys(LOP).map(id=>{const q=S.box[id]||0;
 return{id,lop_may:LOP[id],lop_andy:S.lop[id]||null,v0:V[id]||null,andy:q===1?'loi':q===2?'khong_phai_loi':'chua_danh_dau'}});
 const anh=ANH.map(ma=>({ma,...A(ma)}));
 const blob=new Blob([JSON.stringify({luc:new Date().toISOString(),trang:'review theo cả ảnh (Tin #2636)',canh_p95:T95,bo_anh_ve_mu:true,anh,box},null,1)],{type:'application/json'});
 const a=document.createElement('a');a.href=URL.createObjectURL(blob);a.download='review_xuoc_ca_anh.json';a.click()}
</script>""")
    out = D / "review_tieu_chuan_v0.html"
    out.write_text("\n".join(p), encoding="utf-8")
    print(out, f"{len(theo_anh)} ảnh (bỏ {len(mu)} ảnh vẽ mù) · {len(v0)} box xước · cạnh p95 = {t95:.0f}")


if __name__ == "__main__":
    main()
