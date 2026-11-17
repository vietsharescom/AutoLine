"""Andy Tin #2018: "tạo cho tôi ground truth thì làm tôi approve để chạy stage 0" — trang DUYỆT NHANH đề xuất máy.

Mỗi đề xuất = một ô ảnh phóng to (box + lề) kèm lớp máy gợi ý → Andy bấm ✓ Đúng / ✗ Sai (đổi lớp bằng ô chọn). Không kéo / giãn box.
Mỗi ảnh có 1 ô đánh dấu "ảnh còn vết máy sót". Kết quả cùng định dạng `verify_ket_qua.json` (đọc bằng nhan_verify_de_xuat.py).
Vào: <thu_muc>/goi_verify.json (như trang_verify_de_xuat.py, không chứa bẫy). Ra: <thu_muc>/duyet.html + <thu_muc>/o/*.jpg
    python scripts/trang_duyet_nhanh.py <thu_muc>
"""
import json
import sys
from pathlib import Path

from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).resolve().parent))
from trang_verify_de_xuat import LOP_PHIM, kiem_goi  # noqa: E402

VT = {"LONG_SCRATCH": "SCR", "DEPOSIT": "DEP", "CRUSHED": "CRU", "WELDED_STRAND": "WEL", "SPACED_STRAND": "SPA",
      "BENT_STRAND": "BEN", "BROKEN_STRAND": "BRO", "ABRASION": "ABR"}


MAU = (60, 255, 60)                                         # xanh lá nhạt, mảnh (Andy Tin #2019: viền dày đỏ che vết)


def goc(d, x, y, w, h, k):
    """Chỉ vẽ 4 GÓC, lùi ra ngoài box 3 px (sau thu nhỏ) → không đè lên vết."""
    g, n, lw = 3 * k, max(14 * k, 0.3 * min(w, h)), max(2, round(2.2 * k))
    x0, y0, x1, y1 = x - g, y - g, x + w + g, y + h + g
    for cx, cy, sx, sy in ((x0, y0, 1, 1), (x1, y0, -1, 1), (x0, y1, 1, -1), (x1, y1, -1, -1)):
        d.line([(cx, cy), (cx + sx * n, cy)], fill=MAU, width=lw)
        d.line([(cx, cy), (cx, cy + sy * n)], fill=MAU, width=lw)


def cat_o(im, box, ra):
    """Ô vuông quanh box (lề = 1 cạnh dài, tối thiểu 60 px), vẽ khung, thu về 260 px."""
    x, y, w, h = box
    m = max(w, h, 60)
    x0, y0, x1, y1 = max(0, x - m), max(0, y - m), min(im.width, x + w + m), min(im.height, y + h + m)
    c = im.crop((int(x0), int(y0), int(x1), int(y1))).convert("RGB")
    k = c.width / 260                                       # 1 px sau khi thu nhỏ
    goc(ImageDraw.Draw(c), x - x0, y - y0, w, h, k)
    c.thumbnail((260, 260))
    c.save(ra, quality=88)


def sinh(thu_muc: Path) -> Path:
    goi = json.loads((thu_muc / "goi_verify.json").read_text(encoding="utf-8"))
    kiem_goi(goi)
    (thu_muc / "o").mkdir(exist_ok=True)
    for r in goi["roi"]:
        im = Image.open(thu_muc / r["anh"])
        for d in r["de_xuat"]:
            cat_o(im, d["box"], thu_muc / "o" / f"{d['id']}.jpg")
        t = im.convert("RGB")
        dr = ImageDraw.Draw(t)
        for i, d in enumerate(r["de_xuat"]):
            x, y, w, h = d["box"]
            goc(dr, x, y, w, h, t.width / 520)
            dr.text((x + w + 8 * t.width / 520, y), str(i), fill=MAU)
        t.thumbnail((520, 520))
        t.save(thu_muc / "o" / f"{r['ma']}_toan.jpg", quality=85)
    html = TPL.replace("__DATA__", json.dumps(goi, ensure_ascii=False)).replace("__VT__", json.dumps(VT)).replace(
        "__LOP__", json.dumps(LOP_PHIM))
    out = thu_muc / "duyet.html"
    out.write_text(html, encoding="utf-8")
    return out


TPL = r"""<!doctype html><html lang="vi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Duyệt nhanh đề xuất</title>
<style>
:root{--bg:#f6f7f9;--fg:#1d2330;--mut:#667;--card:#fff;--line:#d5d9e0;--ok:#1a7f37;--bad:#c62828;--acc:#2457c5}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]){--bg:#15181e;--fg:#e6e9ef;--mut:#99a;--card:#1f232b;--line:#333a46;--ok:#4cc26a;--bad:#ff6b6b;--acc:#7aa2ff}}
body{margin:0;background:var(--bg);color:var(--fg);font:14px system-ui,sans-serif}
#top{position:sticky;top:0;z-index:3;display:flex;gap:12px;align-items:center;padding:8px 16px;background:var(--bg);border-bottom:1px solid var(--line);flex-wrap:wrap}
.anh{margin:14px 16px;padding:10px;background:var(--card);border:1px solid var(--line);border-radius:10px}
.dau{display:flex;gap:14px;align-items:flex-start;flex-wrap:wrap}.dau img{width:260px;border-radius:6px}
.luoi{display:flex;flex-wrap:wrap;gap:10px;margin-top:10px}
.o{width:200px;border:3px solid var(--line);border-radius:8px;padding:4px;background:var(--card)}
.o img{width:100%;display:block;border-radius:4px;cursor:zoom-in}
.o.dung{border-color:var(--ok)}.o.sai{border-color:var(--bad);opacity:.55}
.hang{display:flex;gap:4px;margin-top:4px;align-items:center}.hang button{flex:1;padding:6px 0;border-radius:6px;border:1px solid var(--line);background:var(--card);color:var(--fg);cursor:pointer;font-size:14px}
.hang button.on.d{background:var(--ok);color:#fff}.hang button.on.s{background:var(--bad);color:#fff}
#md{position:fixed;inset:0;background:rgba(0,0,0,.6);display:none;z-index:9;align-items:center;justify-content:center}
#mdk{background:var(--card);border-radius:10px;padding:10px}
#cv{display:block;cursor:crosshair;max-width:92vw;max-height:80vh}
select{width:100%;margin-top:4px;padding:3px;border-radius:6px;border:1px solid var(--line);background:var(--card);color:var(--fg)}
.mut{color:var(--mut)} button.to{padding:6px 12px;border-radius:6px;border:1px solid var(--line);background:var(--card);color:var(--fg);cursor:pointer}
</style></head><body>
<div id="top"><b>Duyệt nhanh — máy đề xuất, Andy duyệt</b><span id="tong" class="mut"></span>
<span class="mut"><b style="color:var(--bad)">Ô viền đỏ mờ có ghi "máy gợi ý Sai"</b> = cờ không thấy vết / mốc bụi (đặt sẵn Sai, xếp cuối) — chỉ bấm ✓ Đúng nếu là vết thật · Mỗi ô: <b>✓ Đúng</b> / <b>✗ Sai</b> · lớp sai → chọn lớp khác (tự tính Đúng) · bấm ảnh ô = xem to · <b>✎ Sửa box</b> = co / giãn khi cần</span>
<button class="to" onclick="tai()">⬇ Tải kết quả</button></div>
<div id="ds"></div>
<div id="md"><div id="mdk"><div style="margin-bottom:6px"><b id="mdt"></b> <span class="mut">— kéo 4 ô vuông ở góc để co / giãn box</span></div><canvas id="cv" width="640" height="640"></canvas>
<div style="margin-top:8px;display:flex;gap:8px"><button class="to" onclick="luuBox()">💾 Lưu box</button><button class="to" onclick="boBox()">↺ Trả box máy</button><button class="to" onclick="dongMd()">Đóng</button></div></div></div>
<script>
const G=__DATA__,VT=__VT__,LOP=__LOP__,KEY="duyet_"+G.ten;let S={};try{S=JSON.parse(localStorage.getItem(KEY)||"{}")}catch(e){}
let lastAct=Date.now(),cur=null;const T0=Date.now();
function luu(){try{localStorage.setItem(KEY,JSON.stringify(S))}catch(e){}tong()}
function st(ma){return S[ma]||(S[ma]={giay:0,dx:{},sot:false,log:[]})}
function ve(){let h="";G.roi.forEach((r,k)=>{const s=st(r.ma);h+=`<div class="anh" data-ma="${r.ma}"><div class="dau"><img src="o/${r.ma}_toan.jpg" title="toàn ảnh — số = đề xuất"><div><b>Ảnh ${k+1} / ${G.roi.length}</b> · ${r.ma} · ${r.de_xuat.length} đề xuất${r.anh_nghi_nang?` · <b style="color:var(--bad)">⚠ ẢNH NGHI NẶNG</b> (tổng vết ${r.tong_dt_soi2} sợi²)`:""}<br><br>
<label><input type="checkbox" ${s.sot?"checked":""} onchange="sot('${r.ma}',this.checked)"> Ảnh này <b>còn vết máy SÓT</b> (không có ô nào)</label><br><br>
<button class="to" onclick="tatCa('${r.ma}')">✓ Các ô chưa duyệt của ảnh này = Đúng</button></div></div><div class="luoi">`;
r.de_xuat.map((d,i)=>[d,i]).sort((p,q)=>(cm(p[0])-cm(q[0]))||(p[1]-q[1])).forEach(([d,i])=>{const x=s.dx[d.id]||{},q0=qdHt(d,x),lop=x.lop||d.lop,opt=Object.values(LOP).map(L=>`<option value="${L}" ${L===lop?"selected":""}>${VT[L]} ${L}</option>`).join("");
h+=`<div class="o ${q0==="giu"?"dung":q0==="bo"?"sai":""}">${x.box?`<canvas class="sua" data-ma="${r.ma}" data-id="${d.id}" width="260" height="260" style="width:100%;display:block;border-radius:4px"></canvas><div style="font-size:12px;color:var(--ok)">✎ box đã sửa (đang hiện box mới)</div>`:`<a href="o/${d.id}.jpg" target="_blank"><img src="o/${d.id}.jpg" loading="lazy"></a>`}
${d.nghi_nang?`<div style="font-size:12px;font-weight:bold;color:#fff;background:#c62828;border-radius:4px;padding:1px 5px;margin-top:3px">${d.nhan_co||"NGHI NẶNG"} · vết rộng ${d.so_do.rong_p90_soi} sợi</div>`:""}<div class="mut" style="font-size:12px">#${i} · máy: ${VT[d.lop]}${cm(d)&&!x.qd?` · <b style="color:var(--bad)">máy gợi ý Sai: ${d.co_may.map(c=>({khong_thay_vet:"không thấy vết",moc_bui:"mốc / bụi"})[c]||c).join(", ")}</b>`:""}</div><div class="hang"><button class="d ${q0==="giu"?"on":""}" onclick="qd('${r.ma}','${d.id}','giu')">✓ Đúng</button><button class="s ${q0==="bo"?"on":""}" onclick="qd('${r.ma}','${d.id}','bo')">✗ Sai</button></div>
<div class="hang"><button onclick="moBox('${r.ma}','${d.id}')">✎ Sửa box${x.box?" ✓":""}</button></div><select onchange="doiLop('${r.ma}','${d.id}',this.value)">${opt}</select></div>`});h+="</div></div>"});document.getElementById("ds").innerHTML=h;tong();veSua()}
const ANH={};function veSua(){document.querySelectorAll("canvas.sua").forEach(c=>{const ma=c.dataset.ma,id=c.dataset.id,r=G.roi.find(z=>z.ma===ma),b=st(ma).dx[id].box;
const ve_=im=>{const m=Math.max(b[2],b[3],60),x0=Math.max(0,b[0]-m),y0=Math.max(0,b[1]-m),x1=Math.min(r.w,b[0]+b[2]+m),y1=Math.min(r.h,b[1]+b[3]+m),s=Math.min(260/(x1-x0),260/(y1-y0));
c.width=Math.round((x1-x0)*s);c.height=Math.round((y1-y0)*s);const g=c.getContext("2d");g.drawImage(im,x0,y0,x1-x0,y1-y0,0,0,c.width,c.height);
const a=(b[0]-x0)*s-3,bb=(b[1]-y0)*s-3,w=b[2]*s+6,hh=b[3]*s+6,n=Math.max(10,0.3*Math.min(w,hh));g.strokeStyle="#3cff3c";g.lineWidth=2;g.beginPath();
[[a,bb,1,1],[a+w,bb,-1,1],[a,bb+hh,1,-1],[a+w,bb+hh,-1,-1]].forEach(([x,y,sx,sy])=>{g.moveTo(x+sx*n,y);g.lineTo(x,y);g.lineTo(x,y+sy*n)});g.stroke()};
if(ANH[ma]&&ANH[ma].complete)ve_(ANH[ma]);else{const im=ANH[ma]||(ANH[ma]=new Image());im.addEventListener("load",()=>ve_(im),{once:true});if(!im.src)im.src=r.anh}})}
function cm(d){return(d.co_may&&d.co_may.length)?1:0}
function qdHt(d,x){return x.qd||(cm(d)?"bo":null)}
function qd(ma,id,q){const s=st(ma),x=s.dx[id]||(s.dx[id]={});const d0=G.roi.find(r=>r.ma===ma).de_xuat.find(z=>z.id===id),ht=qdHt(d0,x);x.qd=(ht===q&&x.qd)?null:q;s.log.push([(Date.now()-T0)/1e3,q,id]);cur=ma;lastAct=Date.now();luu();ve1(ma)}
function doiLop(ma,id,L){const s=st(ma),x=s.dx[id]||(s.dx[id]={}),d=G.roi.find(r=>r.ma===ma).de_xuat.find(z=>z.id===id);x.lop=L===d.lop?null:L;x.qd="giu";s.log.push([(Date.now()-T0)/1e3,"doi_lop",id]);cur=ma;lastAct=Date.now();luu();ve1(ma)}
function sot(ma,v){st(ma).sot=v;cur=ma;lastAct=Date.now();luu()}
function tatCa(ma){const r=G.roi.find(z=>z.ma===ma),s=st(ma);r.de_xuat.forEach(d=>{const x=s.dx[d.id]||(s.dx[d.id]={});if(!x.qd&&!cm(d))x.qd="giu"});s.log.push([(Date.now()-T0)/1e3,"tat_ca_dung",null]);cur=ma;lastAct=Date.now();luu();ve1(ma)}
let E=null;const cv=()=>document.getElementById("cv");
function moBox(ma,id){const r=G.roi.find(z=>z.ma===ma),d=r.de_xuat.find(z=>z.id===id),x=(st(ma).dx[id]||{}),b=(x.box||d.box).slice(),m=Math.max(b[2],b[3],80)*1.5;
const v=[Math.max(0,b[0]-m),Math.max(0,b[1]-m)];v.push(Math.min(r.w,b[0]+b[2]+m)-v[0],Math.min(r.h,b[1]+b[3]+m)-v[1]);const im=new Image();
E={ma,id,b,v,im,keo:null};im.onload=()=>{const c=cv(),s=Math.min(640/v[2],640/v[3]);c.width=Math.round(v[2]*s);c.height=Math.round(v[3]*s);E.s=s;veMd()};im.src=r.anh;
document.getElementById("mdt").textContent="Sửa box #"+r.de_xuat.indexOf(d)+" · "+ma;document.getElementById("md").style.display="flex"}
function goc4(){const[a,b,w,h]=E.b;return[[a,b],[a+w,b],[a,b+h],[a+w,b+h]]}
function veMd(){const c=cv(),g=c.getContext("2d"),[vx,vy,vw,vh]=E.v,s=E.s;g.drawImage(E.im,vx,vy,vw,vh,0,0,c.width,c.height);const[a,b,w,h]=E.b;
g.strokeStyle="#3cff3c";g.lineWidth=1;g.setLineDash([5,4]);g.strokeRect((a-vx)*s,(b-vy)*s,w*s,h*s);g.setLineDash([]);
goc4().forEach(([x,y])=>{g.fillStyle="#fff";g.strokeStyle="#000";g.lineWidth=1;g.fillRect((x-vx)*s-6,(y-vy)*s-6,12,12);g.strokeRect((x-vx)*s-6,(y-vy)*s-6,12,12)})}
function ptc(e){const c=cv(),R=c.getBoundingClientRect(),k=c.width/R.width;return[(e.clientX-R.left)*k/E.s+E.v[0],(e.clientY-R.top)*k/E.s+E.v[1]]}
window.addEventListener("mousedown",e=>{if(!E||e.target.id!=="cv")return;const p=ptc(e),t=12/E.s;const i=goc4().findIndex(([x,y])=>Math.abs(p[0]-x)<t&&Math.abs(p[1]-y)<t);if(i>=0){E.keo=i;e.preventDefault()}});
window.addEventListener("mousemove",e=>{if(!E||E.keo===null)return;const p=ptc(e);let[a,b,w,h]=E.b,x1=a+w,y1=b+h;if(E.keo%2===0)a=p[0];else x1=p[0];if(E.keo<2)b=p[1];else y1=p[1];
E.b=[Math.min(a,x1),Math.min(b,y1),Math.max(3,Math.abs(x1-a)),Math.max(3,Math.abs(y1-b))].map(v=>Math.round(v*10)/10);veMd()});
window.addEventListener("mouseup",()=>{if(E&&E.keo!==null){E.keo=null;E.keoXong=true}});
function luuBox(){const ma=E.ma,id=E.id,s=st(ma),x=s.dx[id]||(s.dx[id]={});x.box=E.b.slice();x.qd="giu";s.log.push([(Date.now()-T0)/1e3,"sua_box",id]);cur=ma;luu();dongMd();ve1(ma)}
function boBox(){const ma=E.ma,id=E.id,s=st(ma),x=s.dx[id]||(s.dx[id]={});delete x.box;luu();dongMd();ve1(ma)}
function dongMd(){document.getElementById("md").style.display="none";E=null}
function ve1(ma){const y=window.scrollY;ve();window.scrollTo(0,y)}
function tong(){const n=G.roi.reduce((a,r)=>a+r.de_xuat.length,0),xong=G.roi.reduce((a,r)=>a+r.de_xuat.filter(d=>qdHt(d,st(r.ma).dx[d.id]||{})).length,0);document.getElementById("tong").textContent=`đã duyệt ${xong} / ${n} ô`}
["mousemove","scroll","keydown","click"].forEach(t=>window.addEventListener(t,e=>{lastAct=Date.now();const a=e.target&&e.target.closest?e.target.closest(".anh"):null;if(a)cur=a.dataset.ma},{passive:true}));
setInterval(()=>{if(cur&&document.visibilityState==="visible"&&document.hasFocus()&&Date.now()-lastAct<30000){st(cur).giay++;if(st(cur).giay%5===0)luu()}},1000);
function tai(){const out={loai:"duyệt nhanh đề xuất máy (Andy Tin #2018)",goi:G.ten,luc:new Date().toISOString(),roi:{}};G.roi.forEach(r=>{const s=st(r.ma);
out.roi[r.ma]={active_seconds:s.giay,con_vet_sot:s.sot,de_xuat:r.de_xuat.map(d=>({id:d.id,box_may:d.box,lop_may:d.lop,co_may:d.co_may||[],nguon_qd:(s.dx[d.id]||{}).qd?"andy":(cm(d)?"may_co":null),qd:qdHt(d,s.dx[d.id]||{}),lop:(s.dx[d.id]||{}).lop||null,box:(s.dx[d.id]||{}).box||null})),them:[],log:s.log}});
const bl=new Blob([JSON.stringify(out)],{type:"application/json"}),u=URL.createObjectURL(bl),l=document.createElement("a");l.href=u;l.download="verify_ket_qua.json";l.click()}
ve();
</script></body></html>"""

if __name__ == "__main__":
    print("→", sinh(Path(sys.argv[1])))
