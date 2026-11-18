"""EXP-141 B11 — HỎI LẠI (Andy Tin #2357 "andy không hiểu ý … box trắng là máy dự báo nên tôi sửa lại"): ✓ trên box trắng có thể là
"máy tìm đúng vết" chứ không phải "khách gọi lỗi" → trang nhỏ chỉ gồm 31 box Andy đã chấm ✓, hỏi MỘT câu: khách (James) gọi LỖI hay CHẤP NHẬN?
Không hiện cờ / ngưỡng / lớp máy (tránh neo). Ra: runs/ALN-EXP-141/review/hoi_lai.html → Andy tải hoi_lai_ket_qua.json.
    python experiments/ALN-EXP-141_…/trang_hoi_lai.py
"""
import json
import random
from pathlib import Path

OUT = Path(__file__).resolve().parents[2] / "runs/ALN-EXP-141/review"


def main():
    vf = json.loads((OUT / "verify_ket_qua.json").read_text(encoding="utf-8"))
    o = []
    for ma, r in vf["roi"].items():
        for d in r["de_xuat"]:
            if d["qd"] == "giu":
                o.append({"id": d["id"], "anh": ma, "lop": d["lop"] or d["lop_may"], "mask": (OUT / "o" / f"{d['id']}_m.jpg").exists()})
    random.Random(20261357).shuffle(o)                       # trộn thứ tự — không theo ảnh / cờ
    html = TPL.replace("__DATA__", json.dumps(o, ensure_ascii=False))
    (OUT / "hoi_lai.html").write_text(html, encoding="utf-8")
    print(len(o), "box →", OUT / "hoi_lai.html")


TPL = r"""<!doctype html><html lang="vi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Hỏi lại X141</title><style>
:root{--bg:#f6f7f9;--fg:#1d2330;--mut:#667;--card:#fff;--line:#d5d9e0;--ok:#c62828;--cn:#2f7d8c}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]){--bg:#15181e;--fg:#e6e9ef;--mut:#99a;--card:#1f232b;--line:#333a46}}
body{margin:0;background:var(--bg);color:var(--fg);font:15px system-ui,sans-serif}
#top{position:sticky;top:0;background:var(--bg);padding:10px 16px;border-bottom:1px solid var(--line);z-index:2}
.luoi{display:flex;flex-wrap:wrap;gap:12px;padding:16px}.o{width:340px;background:var(--card);border:3px solid var(--line);border-radius:10px;padding:6px}
.o.loi{border-color:var(--ok)}.o.cn{border-color:var(--cn)}.cap{display:flex;gap:4px}.cap img{width:100%;border-radius:4px}.cap a{flex:1}
.h{display:flex;gap:6px;margin-top:6px}.h button{flex:1;padding:10px 0;font-size:14px;border-radius:8px;border:1px solid var(--line);background:var(--card);color:var(--fg);cursor:pointer}
.h button.on.l{background:var(--ok);color:#fff}.h button.on.c{background:var(--cn);color:#fff}.mut{color:var(--mut)}
</style></head><body><div id="top"><b>Hỏi lại — chỉ 1 câu cho mỗi box Andy đã chấm ✓:</b> theo chuẩn KHÁCH (James chia good / anomaly), vết này là
<b style="color:var(--ok)">LỖI</b> (khách để anomaly) hay <b style="color:var(--cn)">CHẤP NHẬN</b> (khách để good)? <span id="dem" class="mut"></span>
<button onclick="tai()" style="margin-left:12px;padding:6px 12px">⬇ Tải kết quả</button></div><div class="luoi" id="ds"></div>
<script>const D=__DATA__,K="hoi_lai_x141";let S={};try{S=JSON.parse(localStorage.getItem(K)||"{}")}catch(e){}
function ve(){document.getElementById("ds").innerHTML=D.map((d,i)=>`<div class="o ${S[d.id]==="loi"?"loi":S[d.id]==="chap_nhan"?"cn":""}"><div class="cap"><a href="o/${d.id}.jpg" target="_blank"><img src="o/${d.id}.jpg"></a>${d.mask?`<a href="o/${d.id}_m.jpg" target="_blank"><img src="o/${d.id}_m.jpg"></a>`:""}</div>
<div class="mut" style="font-size:12px">${i+1} / ${D.length} · ${d.anh} · lớp Andy: ${d.lop}</div><div class="h"><button class="l ${S[d.id]==="loi"?"on":""}" onclick="c('${d.id}','loi')">LỖI</button><button class="c ${S[d.id]==="chap_nhan"?"on":""}" onclick="c('${d.id}','chap_nhan')">CHẤP NHẬN</button></div></div>`).join("");
document.getElementById("dem").textContent=`· đã trả lời ${Object.keys(S).length} / ${D.length}`}
function c(id,v){S[id]=v;try{localStorage.setItem(K,JSON.stringify(S))}catch(e){}const y=scrollY;ve();scrollTo(0,y)}
function tai(){const b=new Blob([JSON.stringify({loai:"EXP-141 hỏi lại ✓ (Andy Tin #2357)",luc:new Date().toISOString(),tra_loi:S})],{type:"application/json"}),a=document.createElement("a");a.href=URL.createObjectURL(b);a.download="hoi_lai_ket_qua.json";a.click()}
ve()</script></body></html>"""

if __name__ == "__main__":
    main()
