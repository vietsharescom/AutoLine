"""ALN-345 (T01 / FID-022 phần B, QĐ 360–362) — trang verify ĐỀ XUẤT MÁY trên ROI (EXP-113 v1.3, sau này Gold `_14` T35).

Vào:  <thu_muc>/goi_verify.json  = {"ten", "dinh_nghia": {LOP: {...Sổ v0.4}}, "roi": [{"ma", "anh" (đường dẫn TƯƠNG ĐỐI từ thư mục
      trang), "w", "h", "de_xuat": [{"id", "box": [x, y, w, h], "lop", "mask_vien": [[x, y], ...] (tuỳ chọn)}]}]}
      — KHÔNG chứa thông tin bẫy (bẫy ở `bay.json` riêng, chỉ `nhan_verify_de_xuat.py` đọc khi chấm).
Ra:   <thu_muc>/verify.html (mở thẳng trình duyệt; localStorage + nút "Tải kết quả" → verify_ket_qua.json).
Thao tác (mức box + lớp — QĐ 362 "vừa đủ"): bấm đề xuất → G giữ · 1–8 đổi lớp · Del bỏ · U không chắc · kéo thân / góc = sửa box ·
kéo chỗ trống = thêm vết (máy sót) · ← → đổi ROI. Ghi `active_seconds` (trang focus + thao tác ≤ 30 s) + nhật ký thao tác.
    python scripts/trang_verify_de_xuat.py <thu_muc>
"""
import json
import sys
from pathlib import Path

LOP_PHIM = {"1": "LONG_SCRATCH", "2": "DEPOSIT", "3": "CRUSHED", "4": "WELDED_STRAND", "5": "SPACED_STRAND",
            "6": "BENT_STRAND", "7": "BROKEN_STRAND", "8": "ABRASION"}
CAM_TRONG_GOI = ("bay", "loai_bay", "goc_bay", "trap")      # khoá bẫy — có trong gói = lỗi (bẫy lộ ra trang)


def kiem_goi(goi: dict) -> None:
    """Gói đưa lên trang không được mang thông tin bẫy (QĐ 360 mục 4)."""
    for r in goi["roi"]:
        for d in r["de_xuat"]:
            lo = [k for k in d if k.lower() in CAM_TRONG_GOI]
            if lo:
                raise ValueError(f"gói verify lộ thông tin bẫy ở {r['ma']} / {d.get('id')}: {lo}")
            if not {"id", "box", "lop"} <= set(d):
                raise ValueError(f"đề xuất thiếu id / box / lop ở {r['ma']}")


def sinh_trang(thu_muc: Path) -> Path:
    goi = json.loads((thu_muc / "goi_verify.json").read_text(encoding="utf-8"))
    kiem_goi(goi)
    html = TPL.replace("__DATA__", json.dumps(goi, ensure_ascii=False)).replace("__LOP__", json.dumps(LOP_PHIM))
    out = thu_muc / "verify.html"
    out.write_text(html, encoding="utf-8")
    return out


TPL = r"""<!doctype html><html lang="vi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Verify đề xuất máy</title>
<style>
:root{--bg:#f6f7f9;--fg:#1d2330;--mut:#667;--card:#fff;--line:#d5d9e0;--acc:#2457c5}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]){--bg:#15181e;--fg:#e6e9ef;--mut:#99a;--card:#1f232b;--line:#333a46;--acc:#7aa2ff}}
body{margin:0;background:var(--bg);color:var(--fg);font:14px system-ui,sans-serif}
#top{display:flex;gap:10px;align-items:center;padding:8px 16px;border-bottom:1px solid var(--line);flex-wrap:wrap}
#main{display:flex;gap:16px;padding:12px 16px;flex-wrap:wrap}
#wrap{position:relative;flex:0 0 auto;align-self:flex-start;line-height:0;background:#000}
#wrap img{display:block;user-select:none}
#sv{position:absolute;left:0;top:0}
#side{flex:1;min-width:300px;max-width:420px}
#zoom{width:100%;background:#000;border-radius:6px;display:block}
#co{position:absolute;display:none;z-index:5;width:232px;background:var(--card);color:var(--fg);border:1px solid var(--line);border-radius:8px;padding:5px;line-height:normal;box-shadow:0 2px 8px rgba(0,0,0,.35)}
#co button{padding:3px 6px;font-size:12px;margin:2px}#co .on{outline:2px solid var(--acc)}
.card{background:var(--card);border:1px solid var(--line);border-radius:8px;padding:10px;margin-bottom:10px}
button{padding:5px 10px;border-radius:6px;border:1px solid var(--line);background:var(--card);color:var(--fg);cursor:pointer}
table{border-collapse:collapse;width:100%}td,th{padding:3px 5px;border-bottom:1px solid var(--line);text-align:left;font-size:12px}
.k{display:inline-block;min-width:18px;text-align:center;border:1px solid var(--line);border-radius:4px;padding:0 4px;font-family:monospace}
.mut{color:var(--mut)} .dn b{display:block;margin-top:5px}
</style></head><body>
<div id="top"><b id="tieu"></b><button onclick="go(-1)">← Trước</button><span id="pos"></span><button onclick="go(1)">Sau →</button>
<span id="tong" class="mut"></span><button onclick="tai()">⬇ Tải kết quả</button> <button onclick="lamLai()">⟲ Làm lại ROI này</button>
<span class="mut">zoom <input id="zm" type="range" min="0.25" max="4" step="0.05" oninput="ZM=+this.value;ve()"></span>
<label class="mut"><input type="checkbox" id="anvien" onchange="hop()"> ẩn viền mask</label></div>
<div id="main"><div id="wrap"><img id="im"><svg id="sv" preserveAspectRatio="none"></svg><div id="co"></div></div>
<div id="side">
<div class="card"><b>Phóng to box đang chọn</b> <span class="mut">(lề = 1 cỡ box)</span><canvas id="zoom" width="400" height="300"></canvas></div>
<div class="card"><b>Thao tác</b><br>bấm đề xuất để chọn → <span class="k">G</span> giữ · <span class="k">1</span>–<span class="k">8</span> đổi lớp · <span class="k">Del</span> bỏ · <span class="k">U</span> không chắc<br>
bấm box → <b>thanh chọn lớp hiện ngay cạnh box</b> (bấm lớp = giữ) · <b>kéo mép / góc box = giãn ngay</b> · box đã chọn: kéo thân = dời · kéo chỗ trống = <b>thêm vết máy sót</b> (rồi bấm phím lớp) · <span class="k">Ctrl+Z</span> hoàn tác · <span class="k">←</span><span class="k">→</span> đổi ROI<br>
<span class="mut">1 scratch · 2 deposit · 3 crushed · 4 welded · 5 spaced · 6 bent · 7 broken · 8 abrasion. Đề xuất chưa bấm gì = <b>chưa xét</b> (không tính là giữ).</span><br>
<span class="mut">Màu: <b style="color:#ff00ff">tím</b> chưa xét · <b style="color:#39ff14">xanh</b> giữ / sửa · <b style="color:#ffd400">vàng</b> không chắc · trắng đứt = bỏ · <b style="color:#00e5ff">xanh lơ</b> vết thêm</span></div>
<div class="card"><table id="tb"></table></div>
<div class="card dn" id="dn"></div></div></div>
<script>
const VT={LONG_SCRATCH:"SCR",DEPOSIT:"DEP",CRUSHED:"CRU",WELDED_STRAND:"WEL",SPACED_STRAND:"SPA",BENT_STRAND:"BEN",BROKEN_STRAND:"BRO",ABRASION:"ABR"};
const G=__DATA__,LOP=__LOP__,KEY="aln345_"+(G.ten||"verify");let S={};try{S=JSON.parse(localStorage.getItem(KEY)||"{}")}catch(e){}
let I=0,ZM=0,SEL=null,drag=null,UNDO=[],lastAct=Date.now();const im=document.getElementById("im"),sv=document.getElementById("sv");
function luu(){try{localStorage.setItem(KEY,JSON.stringify(S))}catch(e){}tong()}
function R(){return G.roi[I]}function st(r){return S[r.ma]||(S[r.ma]={xem:false,giay:0,dx:{},them:[],log:[]})}
function ghi(hd,id){st(R()).log.push([Math.round((Date.now()-T0)/100)/10,hd,id]);lastAct=Date.now()}const T0=Date.now();
function snap(){UNDO.push([R().ma,JSON.stringify(st(R()))]);if(UNDO.length>50)UNDO.shift()}
function hoanTac(){const u=UNDO.pop();if(!u)return;S[u[0]]=JSON.parse(u[1]);SEL=null;ghi("hoan_tac",null);luu();hop()}
function hinh(sel){const r=R(),s=st(r);if(typeof sel==="string")return s.them[+sel.slice(1)].box;const d=s.dx[r.de_xuat[sel].id];return(d&&d.box)||r.de_xuat[sel].box}
function datHinh(sel,b){const r=R(),s=st(r);b=b.map(v=>Math.round(v*10)/10);if(typeof sel==="string")s.them[+sel.slice(1)].box=b;else{const id=r.de_xuat[sel].id;(s.dx[id]||(s.dx[id]={})).box=b}}
function mau(d,x){if(!x||!x.qd)return"#ff00ff";return x.qd==="bo"?"#ffffff":x.qd==="khong_chac"?"#ffd400":"#39ff14"}
function ve(){const r=R();st(r).xem=true;luu();if(!ZM){ZM=Math.max(0.25,Math.min(4,Math.floor(Math.min((innerWidth-470)/r.w,innerHeight*0.88/r.h)*20)/20));document.getElementById("zm").value=ZM}
im.style.width=r.w*ZM+"px";im.style.height=r.h*ZM+"px";sv.style.width=r.w*ZM+"px";sv.style.height=r.h*ZM+"px";sv.setAttribute("viewBox","0 0 "+r.w+" "+r.h);im.onload=()=>phong();im.src=r.anh;
document.getElementById("pos").textContent=(I+1)+" / "+G.roi.length;document.getElementById("tieu").textContent=(G.ten||"Verify")+" · "+r.ma;hop()}
function hop(){const r=R(),s=st(r),sw=Math.max(1.5,r.w/300);let h="";const an=document.getElementById("anvien").checked;
r.de_xuat.forEach((d,i)=>{const x=s.dx[d.id],[a,b,w,hh]=hinh(i),c=mau(d,x);
if(d.mask_vien&&!an)h+=`<polyline points="${d.mask_vien.map(p=>p.join(",")).join(" ")}" fill="none" stroke="${c}" stroke-width="${sw/2}" opacity="0.7" pointer-events="none"/>`;
h+=`<rect x="${a}" y="${b}" width="${w}" height="${hh}" fill="none" stroke="#000" stroke-width="${sw*2.2}" opacity="0.8" pointer-events="none"/><rect data-i="${i}" x="${a}" y="${b}" width="${w}" height="${hh}" fill="transparent" stroke="${c}" stroke-width="${SEL===i?sw*2:sw}" ${x&&x.qd==="bo"?'stroke-dasharray="6 4"':''} style="cursor:move"/>`;
h+=`<text x="${a}" y="${Math.max(sw*4,b-3)}" fill="${c}" stroke="#000" stroke-width="${sw*1.2}" paint-order="stroke" font-size="${sw*4}" font-weight="bold" pointer-events="none">${i} ${VT[(x&&x.lop)||d.lop]||""}</text>`});
s.them.forEach((m,j)=>{const[a,b,w,hh]=m.box;h+=`<rect data-m="${j}" x="${a}" y="${b}" width="${w}" height="${hh}" fill="transparent" stroke="#00e5ff" stroke-width="${SEL==="m"+j?sw*2:sw}" style="cursor:move"/><text x="${a}" y="${Math.max(sw*4,b-3)}" fill="#00e5ff" stroke="#000" stroke-width="${sw*1.2}" paint-order="stroke" font-size="${sw*4}" font-weight="bold" pointer-events="none">+${j} ${VT[m.lop]||"?"}</text>`});
if(SEL!==null){const[a,b,w,hh]=hinh(SEL),q=sw*3;[["tl",a,b],["tr",a+w,b],["bl",a,b+hh],["br",a+w,b+hh]].forEach(([n,x,y])=>{h+=`<rect data-h="${n}" x="${x-q}" y="${y-q}" width="${2*q}" height="${2*q}" fill="#fff" stroke="#000" stroke-width="${sw/3}"/>`})}
if(drag&&drag.mode==="ve"&&drag.w)h+=`<rect x="${drag.x}" y="${drag.y}" width="${drag.w}" height="${drag.h}" fill="none" stroke="#00e5ff" stroke-dasharray="4 4" stroke-width="${sw}" pointer-events="none"/>`;
sv.innerHTML=h;let t="<tr><th>#</th><th>lớp máy</th><th>quyết định</th></tr>";
r.de_xuat.forEach((d,i)=>{const x=s.dx[d.id]||{};t+=`<tr style="${SEL===i?"font-weight:bold":""}"><td>${i}</td><td>${d.lop}</td><td>${x.qd?({giu:"giữ",bo:"bỏ",khong_chac:"không chắc"}[x.qd]||x.qd):"<span class=mut>chưa xét</span>"}${x.lop&&x.lop!==d.lop?" → "+x.lop:""}${x.box?" ✎":""}</td></tr>`});
s.them.forEach((m,j)=>{t+=`<tr><td>+${j}</td><td colspan=2>vết thêm · ${m.lop||"? (bấm phím lớp)"}</td></tr>`});document.getElementById("tb").innerHTML=t;
const lop=SEL===null?null:(typeof SEL==="string"?s.them[+SEL.slice(1)].lop:((s.dx[r.de_xuat[SEL].id]||{}).lop||r.de_xuat[SEL].lop)),dn=lop&&G.dinh_nghia?G.dinh_nghia[lop]:null,L=x=>Array.isArray(x)?x.join(" · "):(x||"—");
phong();thanhCo();document.getElementById("dn").innerHTML=dn?`<b>${lop}: ${L(dn.dinh_nghia)}</b><b>Dấu hiệu</b>${L(dn.dau_hieu_duong)}<b>Không nhầm với</b>${L(dn.khong_nham_voi)}<b>Vùng bằng chứng</b>${L(dn.pixel_bang_chung)}`:"<span class=mut>Chọn một đề xuất để xem định nghĩa Sổ</span>"}
function chonLop(L){if(SEL===null)return;snap();const r=R(),s=st(r);if(typeof SEL==="string"){s.them[+SEL.slice(1)].lop=L;ghi("lop_vet_them",null)}else{const id=r.de_xuat[SEL].id,x=s.dx[id]||(s.dx[id]={});x.lop=L;x.qd="giu";ghi("doi_lop",id)}luu();hop()}
function thanhCo(){const c=document.getElementById("co");if(SEL===null||drag){c.style.display="none";return}const[a,b,w,h]=hinh(SEL),r=R(),s=st(r);
const them=typeof SEL==="string",x=them?s.them[+SEL.slice(1)]:(s.dx[r.de_xuat[SEL].id]||{}),lop=them?x.lop:(x.lop||r.de_xuat[SEL].lop);
let h2=`<div style="font-size:12px;margin:0 2px 3px"><b>${them?"Vết thêm +"+SEL.slice(1):"Đề xuất "+SEL}</b> · chọn lớp = giữ</div>`;
Object.entries(LOP).forEach(([k,L])=>{h2+=`<button class="${L===lop&&(them||x.qd==="giu")?"on":""}" onclick="chonLop('${L}')">${k} ${VT[L]}</button>`});
if(!them)h2+=`<br><button class="${x.qd==="giu"?"on":""}" onclick="qd('giu')">✓ Giữ (${VT[lop]})</button><button class="${x.qd==="khong_chac"?"on":""}" onclick="qd('khong_chac')">? Không chắc</button>`;
h2+=`<button class="${x.qd==="bo"?"on":""}" onclick="qd('bo')">✕ ${them?"Xoá":"Không phải lỗi"}</button>`;
c.innerHTML=h2;c.style.display="block";const W=r.w*ZM;let L0=(a+w)*ZM+8;if(L0+240>W)L0=Math.max(0,a*ZM-240);c.style.left=L0+"px";c.style.top=Math.max(0,Math.min(b*ZM,r.h*ZM-c.offsetHeight))+"px"}
function phong(){const c=document.getElementById("zoom"),g=c.getContext("2d");g.fillStyle="#000";g.fillRect(0,0,c.width,c.height);if(SEL===null||!im.complete)return;
const[a,b,w,h]=hinh(SEL),r=R(),m=Math.max(w,h),x0=Math.max(0,a-m),y0=Math.max(0,b-m),x1=Math.min(r.w,a+w+m),y1=Math.min(r.h,b+h+m),s=Math.min(c.width/(x1-x0),c.height/(y1-y0));
const ox=(c.width-(x1-x0)*s)/2,oy=(c.height-(y1-y0)*s)/2;try{g.drawImage(im,x0,y0,x1-x0,y1-y0,ox,oy,(x1-x0)*s,(y1-y0)*s)}catch(err){}
g.lineWidth=2;g.strokeStyle="#39ff14";g.setLineDash([6,4]);g.strokeRect(ox+(a-x0)*s,oy+(b-y0)*s,w*s,h*s);g.setLineDash([])}
function lamLai(){if(!confirm("Xoá mọi quyết định của ROI "+R().ma+" và làm lại?"))return;delete S[R().ma];SEL=null;UNDO=[];luu();ve()}
function tong(){const n=G.roi.filter(r=>{const s=S[r.ma];return s&&r.de_xuat.every(d=>s.dx[d.id]&&s.dx[d.id].qd)}).length;document.getElementById("tong").textContent="ROI xét xong "+n+" / "+G.roi.length}
function go(d){I=Math.min(G.roi.length-1,Math.max(0,I+d));SEL=null;UNDO=[];ve()}
function pt(e){const b=sv.getBoundingClientRect(),r=R();return[(e.clientX-b.left)*r.w/b.width,(e.clientY-b.top)*r.h/b.height]}
function qd(q){if(SEL===null)return;snap();const r=R(),s=st(r);if(typeof SEL==="string"){if(q==="bo"){s.them.splice(+SEL.slice(1),1);SEL=null;ghi("xoa_vet_them",null)}}else{const id=r.de_xuat[SEL].id,x=s.dx[id]||(s.dx[id]={});x.qd=x.qd===q&&q==="bo"?null:q;ghi(q,id)}luu();hop()}
sv.addEventListener("mousedown",e=>{e.preventDefault();const t=e.target,p=pt(e);
if(t.dataset.h!==undefined&&SEL!==null){snap();drag={mode:"co",goc:t.dataset.h,b0:hinh(SEL).slice()};return}
if(t.dataset.i!==undefined||t.dataset.m!==undefined){const s2=t.dataset.i!==undefined?+t.dataset.i:"m"+t.dataset.m,c=canh(s2,p);if(c.l||c.r||c.t||c.b){SEL=s2;snap();drag={mode:"canh",c:c,s0:[e.clientX,e.clientY],b0:hinh(s2).slice(),moved:false};hop();return}if(SEL!==s2){SEL=s2;hop();return}snap();drag={mode:"dich",p0:p,s0:[e.clientX,e.clientY],b0:hinh(SEL).slice(),moved:false};return}
SEL=null;drag={mode:"ve",x0:p[0],y0:p[1],x:p[0],y:p[1],w:0,h:0};hop()});
function canh(i,p){const[a,b,w,h]=hinh(i),tx=Math.min(5,0.2*w*ZM)/ZM,ty=Math.min(5,0.2*h*ZM)/ZM;return{l:Math.abs(p[0]-a)<tx,r:Math.abs(p[0]-a-w)<tx,t:Math.abs(p[1]-b)<ty,b:Math.abs(p[1]-b-h)<ty}}
window.addEventListener("mousemove",e=>{lastAct=Date.now();if(!drag){const tg=e.target;if(tg.dataset&&(tg.dataset.i!==undefined||tg.dataset.m!==undefined)){const s2=tg.dataset.i!==undefined?+tg.dataset.i:"m"+tg.dataset.m,c=canh(s2,pt(e));sv.style.cursor=(c.l||c.r)&&(c.t||c.b)?((c.l&&c.t)||(c.r&&c.b)?"nwse-resize":"nesw-resize"):(c.l||c.r)?"ew-resize":(c.t||c.b)?"ns-resize":"pointer"}else sv.style.cursor="crosshair";return}const[x,y]=pt(e);
if(drag.mode==="ve"){drag.x=Math.min(x,drag.x0);drag.y=Math.min(y,drag.y0);drag.w=Math.abs(x-drag.x0);drag.h=Math.abs(y-drag.y0)}
else if(drag.mode==="dich"){const dx=x-drag.p0[0],dy=y-drag.p0[1];if(Math.abs(e.clientX-drag.s0[0])+Math.abs(e.clientY-drag.s0[1])>6)drag.moved=true;if(drag.moved){const[a,b,w,h]=drag.b0;datHinh(SEL,[a+dx,b+dy,w,h])}}
else if(drag.mode==="canh"){if(!drag.moved&&Math.abs(e.clientX-drag.s0[0])+Math.abs(e.clientY-drag.s0[1])<=6)return;drag.moved=true;let[a,b,w,h]=drag.b0,x1=a+w,y1=b+h;if(drag.c.l)a=x;if(drag.c.r)x1=x;if(drag.c.t)b=y;if(drag.c.b)y1=y;datHinh(SEL,[Math.min(a,x1),Math.min(b,y1),Math.max(3,Math.abs(x1-a)),Math.max(3,Math.abs(y1-b))])}
else if(drag.mode==="co"){let[a,b,w,h]=drag.b0,x1=a+w,y1=b+h;if(drag.goc[0]==="t")b=y;else y1=y;if(drag.goc[1]==="l")a=x;else x1=x;datHinh(SEL,[Math.min(a,x1),Math.min(b,y1),Math.max(3,Math.abs(x1-a)),Math.max(3,Math.abs(y1-b))])}hop()});
window.addEventListener("mouseup",()=>{if(!drag)return;const r=R(),s=st(r);
if(drag.mode==="ve"&&drag.w*ZM>6&&drag.h*ZM>6){snap();s.them.push({box:[drag.x,drag.y,drag.w,drag.h].map(v=>Math.round(v*10)/10),lop:null});SEL="m"+(s.them.length-1);ghi("them",null)}
if((drag.mode==="dich"||drag.mode==="canh")&&!drag.moved)UNDO.pop();else if(drag.mode!=="ve"){if(typeof SEL==="number"){const id=r.de_xuat[SEL].id,x=s.dx[id];if(!x.qd)x.qd="giu";ghi("sua_box",id)}else ghi("sua_box_them",null)}
drag=null;luu();hop()});
window.addEventListener("keydown",e=>{lastAct=Date.now();if(e.target.tagName==="INPUT")return;
if(e.key==="ArrowRight"){go(1);return}if(e.key==="ArrowLeft"){go(-1);return}
if((e.ctrlKey||e.metaKey)&&e.key.toLowerCase()==="z"){e.preventDefault();hoanTac();return}if(e.key==="Escape"){SEL=null;hop();return}
if(SEL===null)return;const k=e.key.toLowerCase();
if(k==="g"){qd("giu");return}if(k==="u"){qd("khong_chac");return}if(e.key==="Delete"||e.key==="Backspace"){e.preventDefault();qd("bo");return}
if(LOP[e.key]){snap();const r=R(),s=st(r);if(typeof SEL==="string"){s.them[+SEL.slice(1)].lop=LOP[e.key];ghi("lop_vet_them",null)}else{const id=r.de_xuat[SEL].id,x=s.dx[id]||(s.dx[id]={});x.lop=LOP[e.key];if(!x.qd||x.qd==="bo")x.qd="giu";ghi("doi_lop",id)}luu();hop()}});
setInterval(()=>{if(document.visibilityState==="visible"&&document.hasFocus()&&Date.now()-lastAct<30000){st(R()).giay++;if(st(R()).giay%5===0)luu()}},1000);
document.addEventListener("click",e=>{const b=e.target.closest("button");if(b)b.blur()});
function tai(){const out={loai:"ALN-345 verify đề xuất máy",goi:G.ten,luc:new Date().toISOString(),roi:{}};G.roi.forEach(r=>{const s=S[r.ma];if(s&&s.xem)out.roi[r.ma]={active_seconds:s.giay,de_xuat:r.de_xuat.map(d=>({id:d.id,box_may:d.box,lop_may:d.lop,qd:(s.dx[d.id]||{}).qd||null,lop:(s.dx[d.id]||{}).lop||null,box:(s.dx[d.id]||{}).box||null})),them:s.them,log:s.log}});
const bl=new Blob([JSON.stringify(out)],{type:"application/json"}),u=URL.createObjectURL(bl),l=document.createElement("a");l.href=u;l.download="verify_ket_qua.json";l.click()}
window.addEventListener("resize",()=>{ZM=0;ve()});ve();tong();
</script></body></html>"""

if __name__ == "__main__":
    print("→", sinh_trang(Path(sys.argv[1])))
