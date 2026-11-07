#!/usr/bin/env python3
"""ALN-RPT-030 — trang đánh dấu nhanh (ALN-200): Andy bấm lớp đúng ngay dưới từng ảnh GPT; tự lưu trong trình duyệt;
nút "Tải kết quả" xuất danh_dau_andy.csv (ID · lớp Andy · tên GPT · nhóm · bộ). Không sửa cột tên GPT (giữ bằng chứng gốc).

  python docs/records/reports/ALN-RPT-030_20261106_BANG_QUAN_SAT_TEN_GPT/danh_dau.py
Ra: danh_dau.html (mở bằng trình duyệt, dùng ảnh crop/<ID>.jpg cùng thư mục)."""
import csv
import json
from pathlib import Path

from openpyxl import load_workbook

HERE = Path(__file__).resolve().parent
LOP = [("long scratch", "1"), ("gouge-nick", "2"), ("crushed", "3"), ("deposit", "4"), ("broken strand", "5"),
       ("spaced strand", "6"), ("bent strand", "7"), ("welded strand", "8"), ("abrasion (mòn bề mặt)", "a"), ("khác (corrosion / bóc lớp)", "k"),("không lỗi", "9"), ("không rõ", "0")]


def main():
    ws = load_workbook(HERE / "bang_quan_sat.xlsx").active
    hdr = [c.value for c in ws[1]]
    ix = {h: i for i, h in enumerate(hdr)}
    rows = []
    for r in ws.iter_rows(min_row=2, values_only=True):
        rows.append({"id": r[ix["ID"]], "nhom": r[ix["Nhóm lỗi"]].split(" (")[0], "ten": r[ix["Tên con (chuẩn hoá)"]], "goc": r[ix["Tên GPT nguyên văn"]],
                     "bo": r[ix["Nguồn"]], "anh": r[ix["Mã ảnh gốc"]], "cg": r[ix["Lớp chuyên gia tại box (Hydro)"]] or "",
                     "co": f"{r[ix['Rộng px']]}×{r[ix['Dài px']]}", "net": r[ix["Độ nét"]]})
    nhom = []
    for r in rows:
        if r["nhom"] not in nhom:
            nhom.append(r["nhom"])
    # nhãn Andy đã tải về (danh_dau_andy.csv) nạp sẵn → trang không mất nhãn khi trình duyệt xoá bộ nhớ
    da = {}
    # bản mới nhất theo tên: danh_dau_andy_vN_<ngày>.csv (bản Andy tải về được chép thành vN; danh_dau_andy.csv = bản đầu)
    ds = sorted(HERE.glob("danh_dau_andy_v*_*.csv"), key=lambda x: int(x.stem.split("_v")[1].split("_")[0]))
    f = ds[-1] if ds else HERE / "danh_dau_andy.csv"
    print("nạp nhãn từ", f.name)
    if f.exists():
        with open(f, encoding="utf-8-sig", newline="") as fh:
            da = {r["ID"]: r["lop_andy"] for r in csv.DictReader(fh) if r.get("lop_andy")}
    html = TPL.replace("__DA__", json.dumps(da, ensure_ascii=False)).replace("__DATA__", json.dumps(rows, ensure_ascii=False)).replace("__LOP__", json.dumps(LOP, ensure_ascii=False)) \
              .replace("__NHOM__", json.dumps(nhom, ensure_ascii=False))
    (HERE / "danh_dau.html").write_text(html, encoding="utf-8")
    print(len(rows), "ảnh ·", len(da), "nhãn nạp sẵn từ CSV →", HERE / "danh_dau.html")


TPL = r"""<!DOCTYPE html><html lang="vi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Đánh dấu lớp</title><style>
:root{--bg:#fff;--fg:#1d1d1f;--mu:#6b6b70;--bd:#d5d5da;--ac:#1f5fbf;--ok:#1e8a3c;--lv:#c06000;--hy:#1f5fbf}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]){--bg:#17181a;--fg:#e8e8ea;--mu:#a0a0a8;--bd:#3a3b40;--ac:#6fa0ff;--ok:#4cc46f;--lv:#ff9d3a;--hy:#6fa0ff}}
body{margin:0;background:var(--bg);color:var(--fg);font:13px/1.35 Arial,sans-serif}
header{position:sticky;top:0;z-index:5;background:var(--bg);border-bottom:1px solid var(--bd);padding:8px 12px}
h1{font-size:16px;margin:0 0 6px}.row{display:flex;flex-wrap:wrap;gap:6px;align-items:center;margin:4px 0}
button,select{font:inherit;padding:5px 9px;border:1px solid var(--bd);border-radius:6px;background:var(--bg);color:var(--fg);cursor:pointer}
button.on{background:var(--ac);color:#fff;border-color:var(--ac)}.mu{color:var(--mu)}
#grid{display:flex;flex-wrap:wrap;gap:8px;padding:12px}
.c{width:176px;border:2px solid var(--bd);border-radius:8px;padding:4px;cursor:pointer;position:relative}
.c img{width:166px;height:166px;display:block;border-radius:4px}.c.done{border-color:var(--ok)}
.c .lab{position:absolute;top:8px;left:8px;background:var(--ok);color:#fff;padding:2px 6px;border-radius:4px;font-weight:bold;font-size:12px}
.lv{color:var(--lv);font-weight:bold}.hy{color:var(--hy);font-weight:bold}.g{font-weight:bold;width:100%;margin:10px 0 0;font-size:15px}
</style></head><body>
<header><h1>Đánh dấu lớp đúng cho ảnh GPT (ALN-200) — chọn lớp ở hàng nút, rồi bấm ảnh để gán</h1>
<div class="row" id="lop"></div>
<div class="row"><span class="mu">Lọc:</span><select id="fbo"><option value="">mọi bộ</option><option>LineVue</option><option>Hydro</option></select>
<select id="fxep"><option value="andy">xếp theo lớp Andy</option><option value="gpt">xếp theo tên GPT</option></select>
<select id="flop"></select><select id="fnh"></select><select id="fst"><option value="">mọi trạng thái</option><option value="chua">chưa đánh dấu</option><option value="roi">đã đánh dấu</option></select>
<button id="all">Gán lớp đang chọn cho MỌI ảnh đang hiện (chưa đánh dấu)</button>
<button id="vecsv">↺ Về bản CSV đã lưu</button><button id="xuat">⬇ Tải kết quả (CSV)</button><span id="dem" class="mu"></span></div>
<div class="mu">Phím tắt: 1–9, a, k, 0 chọn lớp · bấm ảnh = gán (đổi lớp) · bấm lại ảnh đã gán cùng lớp = bỏ. Nhãn trong danh_dau_andy.csv đã nạp sẵn; sửa thêm tự lưu trong trình duyệt; xong bấm "Tải kết quả" rồi gửi file cho Claude.</div></header>
<div id="grid"></div>
<script>
const D=__DATA__, LOP=__LOP__, NHOM=__NHOM__, KEY="aln200_danh_dau_v4";
let M=Object.assign({},__DA__); try{Object.assign(M,JSON.parse(localStorage.getItem(KEY)||"{}"))}catch(e){}
let cur=LOP[0][0];
const save=()=>{try{localStorage.setItem(KEY,JSON.stringify(M))}catch(e){}};
const el=(t,a={},h="")=>{const e=document.createElement(t);Object.assign(e,a);e.innerHTML=h;return e};
const lop=document.getElementById("lop");
function veLop(){lop.innerHTML="";LOP.forEach(([n,k])=>{const b=el("button",{className:n===cur?"on":""},`${k} · ${n}`);b.onclick=()=>{cur=n;veLop()};lop.append(b)})}
const fnh=document.getElementById("fnh");fnh.append(el("option",{value:""},"mọi nhóm"));NHOM.forEach(n=>fnh.append(el("option",{value:n},n)));
const flop=document.getElementById("flop");flop.append(el("option",{value:""},"mọi lớp Andy"));LOP.forEach(([n])=>flop.append(el("option",{value:n},"lớp Andy: "+n)));
const thu=n=>{const i=LOP.findIndex(x=>x[0]===n);return i<0?99:i};
function loc(){const b=fbo.value,n=fnh.value,s=fst.value,l=flop.value;let xs=D.filter(r=>(!b||r.bo===b)&&(!n||r.nhom===n)&&(!l||M[r.id]===l)&&(!s||(s==="chua"?!M[r.id]:!!M[r.id])));
 if(fxep.value==="andy")xs=xs.map((r,i)=>[r,i]).sort((a,b)=>thu(M[a[0].id])-thu(M[b[0].id])||a[1]-b[1]).map(x=>x[0]);return xs}
function ve(){const g=document.getElementById("grid");g.innerHTML="";let last="";const A=fxep.value==="andy";
 loc().forEach(r=>{const k=A?(M[r.id]||"chưa đánh dấu"):r.nhom+" · "+r.ten+" · "+r.bo;if(k!==last){g.append(el("div",{className:"g"},A?`Lớp Andy: ${k}`:`${r.nhom} — ${r.ten} — <span class="${r.bo==="LineVue"?"lv":"hy"}">${r.bo}</span>`));last=k}
  const c=el("div",{className:"c"+(M[r.id]?" done":"")},`<img loading="lazy" src="crop/${r.id}.jpg">${M[r.id]?`<span class="lab">${M[r.id]}</span>`:""}
  <b>${r.id}</b> · <i>${r.goc}</i><br><span class="mu">${r.co} px${r.cg?" · chuyên gia: "+r.cg:""}</span>`);
  c.onclick=()=>{if(M[r.id]===cur)delete M[r.id];else M[r.id]=cur;save();ve()};g.append(c)});
 document.getElementById("dem").textContent=`đã đánh dấu ${Object.keys(M).length} / ${D.length}`}
["fbo","fnh","fst","fxep","flop"].forEach(i=>document.getElementById(i).onchange=ve);
document.getElementById("all").onclick=()=>{const xs=loc().filter(r=>!M[r.id]);if(!xs.length)return;if(!confirm(`Gán "${cur}" cho ${xs.length} ảnh chưa đánh dấu đang hiện?`))return;xs.forEach(r=>M[r.id]=cur);save();ve()};
document.getElementById("vecsv").onclick=()=>{if(!confirm("Bỏ mọi lần bấm sau bản CSV đã lưu, quay về đúng bản CSV?"))return;try{localStorage.removeItem(KEY)}catch(e){}M=Object.assign({},__DA__);ve()};
document.getElementById("xuat").onclick=()=>{const q=s=>'"'+String(s??"").replace(/"/g,'""')+'"';
 const L=["ID,lop_andy,ten_gpt_goc,ten_chuan,nhom,bo,anh_goc,chuyen_gia"].concat(D.filter(r=>M[r.id]).map(r=>[r.id,M[r.id],r.goc,r.ten,r.nhom,r.bo,r.anh,r.cg].map(q).join(",")));
 const a=el("a",{href:URL.createObjectURL(new Blob(["﻿"+L.join("\n")],{type:"text/csv"})),download:"danh_dau_andy.csv"});document.body.append(a);a.click();a.remove()};
document.addEventListener("keydown",e=>{if(e.target.tagName==="SELECT")return;const f=LOP.find(([n,k])=>k===e.key);if(f){cur=f[0];veLop()}});
veLop();ve();
</script></body></html>"""

if __name__ == "__main__":
    main()
