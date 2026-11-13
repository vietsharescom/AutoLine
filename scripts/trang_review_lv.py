"""ALN-282 (Andy Tin #1216–#1219) — trang review box nháp RF + nhãn luật scratch trên 1.408 ảnh cắt LineVue.
Đọc 00_LINEVUE_CHUA_PHAN_NHOM/rf_nhap_luat.json (scripts/luat_scratch_rf_lv.py) → review_rf.html cùng thư mục (mở thẳng bằng trình duyệt).
Andy: bấm box → phím lớp 1–8 · 0 / Delete = xoá (không lỗi) · 9 = không chắc · kéo chuột chỗ trống = vẽ box mới · ← / → đổi ảnh.
Kết quả giữ trong trình duyệt (localStorage) + nút "Tải kết quả" → review_rf_ket_qua.json (đặt vào cùng thư mục cho Claude đọc).
    python scripts/trang_review_lv.py
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "Andy1011/KHAO_SAT_DAC_TINH/00_LINEVUE_CHUA_PHAN_NHOM"


def main():
    p = OUT / "rf_nhap_luat.json"
    if p.exists():
        d = json.loads(p.read_text(encoding="utf-8"))
    else:   # luật chưa chạy xong → chỉ box RF, nhãn luật "CHUA" (thứ tự box giữ nguyên → review đã làm không mất khi sinh lại)
        r = json.loads((OUT / "rf_nhap.json").read_text(encoding="utf-8"))
        d = {"anh": {k: [dict(b, luat="CHUA", z={}) for b in v] for k, v in r["anh"].items()}, "nguong_tang_1": "chưa áp luật", "nguong_tang_2": "", "dem": {}}
    thu_tu = {"SCRATCH": 0, "BAO_NGUOI": 1, "KHONG": 2, "KHONG_DO": 3, "CHUA": 3}
    anh = []
    for key, bs in d["anh"].items():
        anh.append({"k": key, "b": [{"x": b["bbox"], "s": b["score"], "l": b["luat"], "z": b.get("z", {})} for b in bs]})
    # anomaly trước, ảnh có box SCRATCH / BÁO trước
    anh.sort(key=lambda a: (not a["k"].startswith("anomaly"), min([thu_tu[b["l"]] for b in a["b"]] or [9]), a["k"]))
    data = {"anh": anh, "nguong1": d["nguong_tang_1"], "nguong2": d["nguong_tang_2"], "dem": d["dem"]}
    html = TPL.replace("__DATA__", json.dumps(data, ensure_ascii=False))
    (OUT / "review_rf.html").write_text(html, encoding="utf-8")
    print("→", OUT / "review_rf.html", "·", len(anh), "ảnh")


TPL = r"""<!doctype html><html lang="vi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Review box RF LineVue</title>
<style>
:root{--bg:#f6f7f9;--fg:#1d2330;--mut:#667;--card:#fff;--line:#d5d9e0}
@media (prefers-color-scheme:dark){:root{--bg:#15181e;--fg:#e6e9ef;--mut:#99a;--card:#1f232b;--line:#333a46}}
body{margin:0;background:var(--bg);color:var(--fg);font:14px system-ui,sans-serif}
#top{display:flex;gap:12px;align-items:center;padding:8px 16px;border-bottom:1px solid var(--line);flex-wrap:wrap}
#main{display:flex;gap:16px;padding:12px 16px}
#wrap{position:relative;flex:0 0 auto}
#wrap img{display:block;height:86vh;width:auto;user-select:none}
#wrap svg{position:absolute;inset:0;width:100%;height:100%}
#side{flex:1;min-width:260px;max-width:420px}
.card{background:var(--card);border:1px solid var(--line);border-radius:8px;padding:10px;margin-bottom:10px}
button{padding:5px 10px;border-radius:6px;border:1px solid var(--line);background:var(--card);color:var(--fg);cursor:pointer}
table{border-collapse:collapse;width:100%}td,th{padding:3px 5px;border-bottom:1px solid var(--line);text-align:left;font-size:12px}
.k{display:inline-block;min-width:18px;text-align:center;border:1px solid var(--line);border-radius:4px;padding:0 4px;font-family:monospace}
.mut{color:var(--mut)}
</style></head><body>
<div id="top"><b>Review box RF + luật scratch (LineVue)</b>
<button onclick="go(-1)">← Trước</button><span id="pos"></span><button onclick="go(1)">Sau →</button>
<input id="jump" size="5" placeholder="số ảnh" onkeydown="if(event.key==='Enter'){go(+this.value-1-I);this.blur()}">
<span id="tong" class="mut"></span> · Hiện box RF điểm ≥ <input id="nguong" type="range" min="0.2" max="0.8" step="0.05" style="vertical-align:middle" oninput="NG=+this.value;document.getElementById('ngv').textContent=NG.toFixed(2);try{localStorage.setItem(KEY+'_ng',NG)}catch(e){};hop()"> <b id="ngv"></b><button onclick="tai()">⬇ Tải kết quả</button></div>
<div id="main"><div id="wrap"><img id="im"><svg id="sv"></svg></div>
<div id="side">
<div class="card"><b id="ten"></b><div class="mut" id="dem1"></div></div>
<div class="card"><b>Thao tác</b><br>
Bấm box để chọn → <b>kéo thân box = di chuyển</b> · <b>kéo 4 ô vuông ở góc = chỉnh cỡ</b> · kéo chỗ trống = vẽ box mới<br>
<button onclick="xoaSel()">🗑 Xoá box đang chọn</button> <button onclick="hoanTac()">↶ Hoàn tác</button> <button onclick="goc()">⟲ Trả hình RF gốc</button><br>
<span class="k">1</span> scratch <span class="k">2</span> deposit <span class="k">3</span> crushed <span class="k">4</span> welded<br>
<span class="k">5</span> spaced <span class="k">6</span> bent <span class="k">7</span> broken <span class="k">8</span> abrasion<br>
<span class="k">0</span>/<span class="k">Del</span> xoá · <span class="k">9</span> không chắc · <span class="k">Ctrl+Z</span> hoàn tác · <span class="k">Esc</span> bỏ chọn · <span class="k">←</span><span class="k">→</span> đổi ảnh<br>
<span class="mut"><b>Màu luật chỉ là GỢI Ý</b> (EXP-098): đỏ đúng ~8 / 10, nhưng KHÔNG đỏ vẫn có thể là scratch (luật bỏ sót > 50 %). Điểm RF = độ tin "có lỗi" của RF 1 lớp, không phải lớp.</span><br><span class="mut">Box RF xoá → trắng nét đứt (bấm Xoá lần nữa = lấy lại); box anh vẽ thêm xoá → mất hẳn.</span><br>
<span class="mut">Box chưa bấm phím = giữ nguyên gợi ý luật. Màu (viền đen bao ngoài để nổi trên cáp): <b style="color:#ff00ff">hồng tím</b> RF chưa có luật · <b style="color:#ff2a2a">đỏ</b> luật = SCRATCH · <b style="color:#ffd400">vàng</b> BÁO NGƯỜI · <b style="color:#00e5ff">xanh lơ</b> KHÔNG scratch · <b style="color:#39ff14">xanh lá</b> Andy đã gán · trắng nét đứt = đã xoá</span></div>
<div class="card"><table id="tb"></table></div>
<div class="card mut" id="ng"></div></div></div>
<script>
const D=__DATA__;const LOP={1:"scratch",2:"deposit",3:"crushed",4:"welded strand",5:"spaced strand",6:"bent strand",7:"broken strand",8:"abrasion",9:"khong_chac"};
const KEY="aln282_review_v2";let NG=0.3;try{NG=+(localStorage.getItem(KEY+"_ng")||0.3)}catch(e){}let S={};try{S=JSON.parse(localStorage.getItem(KEY)||"{}")}catch(e){}
function luu(){try{localStorage.setItem(KEY,JSON.stringify(S))}catch(e){}tong()}
let I=0,SEL=null,drag=null,UNDO=[];const im=document.getElementById("im"),sv=document.getElementById("sv");
function st(k){return S[k]||(S[k]={xem:false,box:{},moi:[]})}
function snap(){const k=D.anh[I].k;UNDO.push([k,JSON.stringify(st(k))]);if(UNDO.length>50)UNDO.shift()}
function hoanTac(){const u=UNDO.pop();if(!u)return;S[u[0]]=JSON.parse(u[1]);SEL=null;luu();hop()}
function mau(b,r){if(r&&r.xoa)return"#ffffff";if(r&&r.lop)return"#39ff14";return b.l==="SCRATCH"?"#ff2a2a":b.l==="BAO_NGUOI"?"#ffd400":(b.l==="KHONG"||b.l==="KHONG_DO")?"#00e5ff":"#ff00ff"}
function khung(x,y,w,ht,c,sw,dash,attr){return `<rect x="${x}" y="${y}" width="${w}" height="${ht}" fill="none" stroke="#000" stroke-width="${sw*2.2}" opacity="0.85" pointer-events="none"/><rect ${attr} x="${x}" y="${y}" width="${w}" height="${ht}" fill="transparent" stroke="${c}" stroke-width="${sw}" ${dash?'stroke-dasharray="8 6"':''} style="cursor:move"/>`}
function chu(x,y,c,fs,t){return `<text x="${x}" y="${Math.max(fs,y-4)}" fill="${c}" stroke="#000" stroke-width="${fs/6}" paint-order="stroke" pointer-events="none" font-weight="bold" font-size="${fs}">${t}</text>`}
function hinh(sel){const a=D.anh[I],s=st(a.k);if(typeof sel==="string"){return s.moi[+sel.slice(1)].x}const r=s.box[sel];return(r&&r.x)||a.b[sel].x}
function datHinh(sel,x){const s=st(D.anh[I].k);x=x.map(v=>Math.round(v*10)/10);if(typeof sel==="string"){s.moi[+sel.slice(1)].x=x}else{(s.box[sel]||(s.box[sel]={})).x=x}}
function ve(){const a=D.anh[I],s=st(a.k);s.xem=true;luu();
document.getElementById("pos").textContent=(I+1)+" / "+D.anh.length;document.getElementById("ten").textContent=a.k;
im.onload=()=>{sv.setAttribute("viewBox","0 0 "+im.naturalWidth+" "+im.naturalHeight);hop()};im.src="anh_cat/"+a.k;hop()}
function hop(){const a=D.anh[I],s=st(a.k);let h="";const sw=Math.max(2,(im.naturalWidth||400)/200);
a.b.forEach((b,i)=>{const r=s.box[i];if(b.s<NG&&!(r&&(r.lop||r.x||r.xoa))&&SEL!==i)return;const[x,y,w,ht]=hinh(i);h+=khung(x,y,w,ht,mau(b,r),SEL===i?sw*2:sw,r&&r.xoa,`data-i="${i}"`)+chu(x,y,mau(b,r),sw*8,i+(r&&r.lop?" "+r.lop:"")+(r&&r.x?" ✎":""))});
s.moi.forEach((m,j)=>{const[x,y,w,ht]=m.x;h+=khung(x,y,w,ht,"#39ff14",SEL==="m"+j?sw*2:sw,false,`data-m="${j}"`)+chu(x,y,"#39ff14",sw*8,"+"+j+" "+(m.lop||"?"))});
if(SEL!==null){const[x,y,w,ht]=hinh(SEL),q=sw*4;[["tl",x,y],["tr",x+w,y],["bl",x,y+ht],["br",x+w,y+ht]].forEach(([n,cx,cy])=>{h+=`<rect data-h="${n}" x="${cx-q}" y="${cy-q}" width="${2*q}" height="${2*q}" fill="#fff" stroke="#000" stroke-width="${sw/2}" style="cursor:${n==="tl"||n==="br"?"nwse":"nesw"}-resize"/>`})}
if(drag&&drag.mode==="ve"&&drag.w)h+=`<rect x="${drag.x}" y="${drag.y}" width="${drag.w}" height="${drag.h}" fill="none" stroke="#39ff14" stroke-dasharray="4 4" stroke-width="${sw}" pointer-events="none"/>`;
sv.innerHTML=h;let t="<tr><th>#</th><th>RF</th><th>luật</th><th>z nhám / cạnh / b*</th><th>Andy</th></tr>";
a.b.forEach((b,i)=>{const r=s.box[i]||{};if(b.s<NG&&!(r.lop||r.x||r.xoa))return;t+=`<tr style="${SEL===i?"font-weight:bold":""}"><td>${i}</td><td>${b.s.toFixed(2)}</td><td>${b.l}</td><td>${["nham","canh","b"].map(m=>b.z[m]!==undefined?b.z[m].toFixed(1):"–").join(" / ")}</td><td>${r.xoa?"xoá":(r.lop||"")}${r.x?" ✎ sửa hình":""}</td></tr>`});
s.moi.forEach((m,j)=>{t+=`<tr style="${SEL==="m"+j?"font-weight:bold":""}"><td>+${j}</td><td colspan="3">Andy vẽ thêm</td><td>${m.lop||"?"}</td></tr>`});
document.getElementById("tb").innerHTML=t;document.getElementById("dem1").textContent=a.b.filter(b=>b.s>=NG).length+" / "+a.b.length+" box RF (điểm ≥ "+NG.toFixed(2)+") · "+s.moi.length+" box vẽ thêm";
document.getElementById("ng").textContent="Ngưỡng z (BANG_CHINH, CHUNG): tầng 1 "+JSON.stringify(D.nguong1)+" · tầng 2 "+JSON.stringify(D.nguong2)+" · bỏ cổng góc trục (LineVue không có mask)"}
function tong(){const n=Object.values(S).filter(s=>s.xem).length;document.getElementById("tong").textContent="đã xem "+n+" / "+D.anh.length}
function go(d){I=Math.min(D.anh.length-1,Math.max(0,I+d));SEL=null;UNDO=[];ve()}
function pt(e){const r=sv.getBoundingClientRect();return[(e.clientX-r.left)*im.naturalWidth/r.width,(e.clientY-r.top)*im.naturalHeight/r.height]}
function xoaSel(){if(SEL===null)return;snap();const s=st(D.anh[I].k);if(typeof SEL==="string"){s.moi.splice(+SEL.slice(1),1);SEL=null}else{const r=s.box[SEL]||(s.box[SEL]={});r.xoa=!r.xoa;if(r.xoa)r.lop=null}luu();hop()}
function goc(){if(SEL===null||typeof SEL==="string")return;const r=st(D.anh[I].k).box[SEL];if(r&&r.x){snap();delete r.x;luu();hop()}}
sv.addEventListener("mousedown",e=>{e.preventDefault();const t=e.target,p=pt(e);
if(t.dataset.h!==undefined&&SEL!==null){snap();drag={mode:"co",goc:t.dataset.h,x0:hinh(SEL).slice()};return}
if(t.dataset.i!==undefined||t.dataset.m!==undefined){SEL=t.dataset.i!==undefined?+t.dataset.i:"m"+t.dataset.m;snap();drag={mode:"dich",p0:p,x0:hinh(SEL).slice(),moved:false};hop();return}
SEL=null;drag={mode:"ve",x0:p[0],y0:p[1],x:p[0],y:p[1],w:0,h:0};hop()});
window.addEventListener("mousemove",e=>{if(!drag)return;const[x,y]=pt(e);
if(drag.mode==="ve"){drag.x=Math.min(x,drag.x0);drag.y=Math.min(y,drag.y0);drag.w=Math.abs(x-drag.x0);drag.h=Math.abs(y-drag.y0)}
else if(drag.mode==="dich"){const dx=x-drag.p0[0],dy=y-drag.p0[1];if(Math.abs(dx)+Math.abs(dy)>2)drag.moved=true;if(drag.moved){const[a,b,w,h]=drag.x0;datHinh(SEL,[a+dx,b+dy,w,h])}}
else if(drag.mode==="co"){let[a,b,w,h]=drag.x0,x1=a+w,y1=b+h;if(drag.goc[0]==="t")b=y;else y1=y;if(drag.goc[1]==="l")a=x;else x1=x;datHinh(SEL,[Math.min(a,x1),Math.min(b,y1),Math.max(4,Math.abs(x1-a)),Math.max(4,Math.abs(y1-b))])}
hop()});
window.addEventListener("mouseup",()=>{if(!drag)return;const s=st(D.anh[I].k);
if(drag.mode==="ve"&&drag.w>5&&drag.h>5){snap();s.moi.push({x:[drag.x,drag.y,drag.w,drag.h].map(v=>Math.round(v*10)/10),lop:null});SEL="m"+(s.moi.length-1)}
if(drag.mode==="dich"&&!drag.moved)UNDO.pop();
drag=null;luu();hop()});
window.addEventListener("keydown",e=>{if(e.target.tagName==="INPUT")return;if(e.key==="ArrowRight"){go(1);return}if(e.key==="ArrowLeft"){go(-1);return}
if((e.ctrlKey||e.metaKey)&&e.key.toLowerCase()==="z"){e.preventDefault();hoanTac();return}if(e.key==="Escape"){SEL=null;hop();return}
if(SEL===null)return;if(e.key==="0"||e.key==="Delete"||e.key==="Backspace"){e.preventDefault();xoaSel();return}
if(!LOP[e.key])return;snap();const s=st(D.anh[I].k);const r=typeof SEL==="string"?s.moi[+SEL.slice(1)]:(s.box[SEL]||(s.box[SEL]={}));r.lop=LOP[e.key];r.xoa=false;e.preventDefault();luu();hop()});
function tai(){const out={loai:"ALN-282 review Andy — box RF + luật scratch LineVue",luc:new Date().toISOString(),anh:{}};
D.anh.forEach(a=>{const s=S[a.k];if(!s||!s.xem)return;out.anh[a.k]={box_rf:a.b.map((b,i)=>({bbox:b.x,score:b.s,luat:b.l,andy:(s.box[i]&&s.box[i].xoa)?"xoa":((s.box[i]&&s.box[i].lop)||"giu_goi_y"),bbox_andy:(s.box[i]&&s.box[i].x)||null})),them:s.moi}});
const bl=new Blob([JSON.stringify(out,null,1)],{type:"application/json"});const u=URL.createObjectURL(bl);const l=document.createElement("a");l.href=u;l.download="review_rf_ket_qua.json";l.click()}
document.getElementById("nguong").value=NG;document.getElementById("ngv").textContent=NG.toFixed(2);ve();tong();
</script></body></html>"""

if __name__ == "__main__":
    main()
