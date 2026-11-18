"""EXP-143 mắt xích 2 "đo đúng pixel" (TASK v0.2 §9 S1): trang một câu — mask SAM 3 có ôm đúng vết không?
Mẫu: 40 box X141 có mask, phân tầng theo lớp Andy (ưu tiên box Andy ✓ / ◐ = vết thật), seed cố định, trộn thứ tự. Không hiện cờ / lớp máy.
Ra: runs/ALN-EXP-143/mask/cham_mask.html (ảnh dùng lại runs/ALN-EXP-141/review/o/) → Andy tải cham_mask_ket_qua.json. 0 USD.
    python experiments/ALN-EXP-143_…/trang_mask.py
"""
import json
import random
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
R141 = ROOT / "runs/ALN-EXP-141/review"
OUT = ROOT / "runs/ALN-EXP-143/mask"
N, SEED = 40, 20261143


def main():
    vf = json.loads((R141 / "verify_ket_qua.json").read_text(encoding="utf-8"))
    nhom = defaultdict(list)
    for r in vf["roi"].values():
        for d in r["de_xuat"]:
            if d["qd"] in ("giu", "chap_nhan") and (R141 / "o" / f"{d['id']}_m.jpg").exists():
                nhom[d["lop"] or d["lop_may"]].append(d["id"])
    rng = random.Random(SEED)
    chon = []
    lops = sorted(nhom)
    while len(chon) < N and any(nhom.values()):                 # xoay vòng theo lớp → phân tầng
        for l in lops:
            if nhom[l] and len(chon) < N:
                chon.append(nhom[l].pop(rng.randrange(len(nhom[l]))))
    rng.shuffle(chon)
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "cham_mask.html").write_text(TPL.replace("__DATA__", json.dumps(chon)), encoding="utf-8")
    (OUT / "mau.json").write_text(json.dumps({"seed": SEED, "n": len(chon), "id": chon}, ensure_ascii=False, indent=1), encoding="utf-8")
    print(len(chon), "mask →", OUT / "cham_mask.html")


TPL = r"""<!doctype html><html lang="vi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Chấm mask</title>
<style>:root{--bg:#f6f7f9;--fg:#1d2330;--mut:#667;--card:#fff;--line:#d5d9e0}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]){--bg:#15181e;--fg:#e6e9ef;--mut:#99a;--card:#1f232b;--line:#333a46}}
body{margin:0;background:var(--bg);color:var(--fg);font:15px system-ui,sans-serif}#top{position:sticky;top:0;background:var(--bg);padding:10px 16px;border-bottom:1px solid var(--line);z-index:2}
.luoi{display:flex;flex-wrap:wrap;gap:12px;padding:16px}.o{width:360px;background:var(--card);border:3px solid var(--line);border-radius:10px;padding:6px}.o.xong{border-color:#2e7d32}
.cap{display:flex;gap:4px}.cap img{width:100%;border-radius:4px}.cap a{flex:1}.h{display:flex;gap:4px;margin-top:6px;flex-wrap:wrap}
.h button{flex:1 1 40%;padding:8px 0;border-radius:8px;border:1px solid var(--line);background:var(--card);color:var(--fg);cursor:pointer}.h button.on{background:#2e7d32;color:#fff}.mut{color:var(--mut)}
</style></head><body><div id="top"><b>CÂU HỎI CHẤM (khoá):</b> vùng tô màu (ảnh phải) có ôm đúng VẾT trong ảnh gốc (trái) không?
<b>ĐẠT</b> · <b>TO QUÁ</b> (lấn sang nền) · <b>NHỎ QUÁ</b> (thiếu phần vết) · <b>LỆCH / SAI VẾT</b> <span id="dem" class="mut"></span>
<button onclick="tai()" style="margin-left:10px;padding:6px 12px">⬇ Tải kết quả</button></div><div class="luoi" id="ds"></div>
<script>const D=__DATA__,K="cham_mask_x141",T0=Date.now();let S={};try{S=JSON.parse(localStorage.getItem(K)||"{}")}catch(e){}
const L=[["dat","ĐẠT"],["to","TO QUÁ"],["nho","NHỎ QUÁ"],["lech","LỆCH / SAI VẾT"]],P="../../ALN-EXP-141/review/o/";
function ve(){document.getElementById("ds").innerHTML=D.map((id,i)=>`<div class="o ${S[id]?"xong":""}"><div class="cap"><a href="${P}${id}.jpg" target="_blank"><img src="${P}${id}.jpg"></a><a href="${P}${id}_m.jpg" target="_blank"><img src="${P}${id}_m.jpg"></a></div>
<div class="mut" style="font-size:12px">${i+1} / ${D.length}</div><div class="h">${L.map(([k,t])=>`<button class="${S[id]&&S[id][0]===k?"on":""}" onclick="c('${id}','${k}')">${t}</button>`).join("")}</div></div>`).join("");
document.getElementById("dem").textContent=`· ${Object.keys(S).length} / ${D.length}`}
function c(id,k){S[id]=[k,Math.round((Date.now()-T0)/1000)];try{localStorage.setItem(K,JSON.stringify(S))}catch(e){}const y=scrollY;ve();scrollTo(0,y)}
function tai(){const b=new Blob([JSON.stringify({loai:"EXP-143 chấm mask (mắt xích 2)",luc:new Date().toISOString(),tra_loi:S})],{type:"application/json"}),a=document.createElement("a");a.href=URL.createObjectURL(b);a.download="cham_mask_ket_qua.json";a.click()}
ve()</script></body></html>"""

if __name__ == "__main__":
    main()
