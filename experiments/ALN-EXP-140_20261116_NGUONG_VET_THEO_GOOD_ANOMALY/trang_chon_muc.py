"""ALN-EXP-140 v0.2 (Andy Tin #2035 / #2037) — trang chọn MỨC ẢNH: Andy xếp ảnh vào 4 nhóm làm mốc ngưỡng vết.
anomaly nặng · anomaly nhẹ · good có vết · good sạch (+ bỏ qua). Lấy ngẫu nhiên 60 anomaly + 60 good (seed 140) từ 1.408 ảnh đại diện
(chi_muc ALN-282), LOẠI ảnh chặn rò (gold / cách ly / vai TG · EF — gold_registry + gold_lock: `_14`, `_09`, E3, Q4 + cụm khung) và
ảnh Stage 0 lượt 1 (lo_X113V1). Ảnh đọc qua manifest ALN-DS-003 (kiểm sha), cắt dải cáp [cat_x0, cat_x1], thu nhỏ. 0 USD.
    python experiments/ALN-EXP-140_…/trang_chon_muc.py   → runs/ALN-EXP-140/chon_muc/chon_muc.html
"""
import csv
import hashlib
import json
import sys
from pathlib import Path

import numpy as np
import yaml
from PIL import Image

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "src"))
from autoline import leak_guard as G  # noqa: E402

KHO = ROOT / "data/raw/linevue"
CHI_MUC = ROOT / "Andy1011/KHAO_SAT_DAC_TINH/00_LINEVUE_CHUA_PHAN_NHOM/chi_muc.csv"
OUT = ROOT / "runs/ALN-EXP-140/chon_muc"
SEED, N_MOI = 140, 60


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def main():
    reg = yaml.safe_load((ROOT / "configs/gold_registry.yaml").read_text(encoding="utf-8"))
    R = G.load_registry()
    cam = R["gold"] | {v["video"] for v in reg["quarantined_videos"]}
    lock = G.gold_lock(R)
    man = {Path(t["path"]).stem: t for t in json.loads((KHO / "manifest_sha256.json").read_text(encoding="utf-8"))["tep"]}
    da_dung = {a["stem"] for a in json.loads((ROOT / "runs/STAGE1/lo_X113V1/danh_sach.json").read_text(encoding="utf-8"))["anh"]}
    rows = [x for x in csv.DictReader(open(CHI_MUC, encoding="utf-8-sig")) if x["la_dai_dien (đã chép)"] == "1"]
    ung, loai = {"anomaly": [], "good": []}, {}
    for x in rows:
        stem = Path(x["anh"]).stem
        t = man.get(stem)
        ly = ("không có trong manifest" if t is None else "video gold / cách ly / TG / EF" if any(v in stem for v in cam)
              else "ảnh Stage 0 lượt 1" if stem in da_dung else G.gold_hit(lock, stem, sha=t["sha256"]))
        if ly:
            loai[ly] = loai.get(ly, 0) + 1
            continue
        ung[x["thu_muc_goc"]].append((x, t))
    rng = np.random.default_rng(SEED)
    (OUT / "anh").mkdir(parents=True, exist_ok=True)
    chon = []
    for f in ("anomaly", "good"):
        for i in rng.permutation(len(ung[f]))[:N_MOI]:
            x, t = ung[f][i]
            p = KHO / t["path"]
            if sha(p) != t["sha256"]:
                raise SystemExit(f"[EXP-140] sha lệch {t['path']}")
            im = Image.open(p).convert("RGB")
            x0, x1 = int(x["cat_x0"] or 0), int(x["cat_x1"] or im.width)
            c = im.crop((x0, 0, x1, im.height))
            c.thumbnail((420, 900))
            ma = f"{f[0].upper()}{len(chon) + 1:03d}"
            c.save(OUT / "anh" / f"{ma}.jpg", quality=88)
            chon.append({"ma": ma, "thu_muc": f, "stem": Path(t["path"]).stem, "path": t["path"], "sha256": t["sha256"], "video": x["video"],
                         "cat": [x0, x1]})
    rng.shuffle(chon)                                     # trộn — Andy xếp theo mắt, không theo thứ tự thư mục
    (OUT / "danh_sach.json").write_text(json.dumps({"seed": SEED, "n_moi": N_MOI, "bi_loai": loai,
                                                     "ung_vien": {k: len(v) for k, v in ung.items()}, "anh": chon},
                                                    ensure_ascii=False, indent=1), encoding="utf-8")
    (OUT / "chon_muc.html").write_text(TPL.replace("__DATA__", json.dumps([{k: a[k] for k in ("ma", "thu_muc", "video")} for a in chon])),
                                       encoding="utf-8")
    print(f"→ {OUT / 'chon_muc.html'} · {len(chon)} ảnh · ứng viên {dict((k, len(v)) for k, v in ung.items())} · loại {loai}")


TPL = r"""<!doctype html><html lang="vi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Chọn mức ảnh</title><style>
:root{--bg:#f6f7f9;--fg:#1d2330;--mut:#667;--card:#fff;--line:#d5d9e0}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]){--bg:#15181e;--fg:#e6e9ef;--mut:#99a;--card:#1f232b;--line:#333a46}}
body{margin:0;background:var(--bg);color:var(--fg);font:14px system-ui,sans-serif}
#top{position:sticky;top:0;z-index:2;background:var(--bg);display:flex;gap:12px;align-items:center;flex-wrap:wrap;padding:8px 16px;border-bottom:1px solid var(--line)}
#ds{display:flex;flex-wrap:wrap;gap:12px;padding:12px 16px;align-items:flex-start}
.o{width:230px;background:var(--card);border:3px solid var(--line);border-radius:8px;padding:5px}
.o img{width:100%;display:block;border-radius:4px;cursor:zoom-in}
.n{display:grid;grid-template-columns:1fr 1fr;gap:4px;margin-top:5px}.n button{padding:6px 2px;border-radius:6px;border:1px solid var(--line);background:var(--card);color:var(--fg);cursor:pointer;font-size:12px}
.n button.on{color:#fff}.c0.on{background:#c62828}.c1.on{background:#ef8a17}.c2.on{background:#2e7d32}.c3.on{background:#1565c0}.c4.on{background:#777}
.o.m0{border-color:#c62828}.o.m1{border-color:#ef8a17}.o.m2{border-color:#2e7d32}.o.m3{border-color:#1565c0}.o.m4{opacity:.45}
.mut{color:var(--mut)} button.to{padding:6px 12px;border-radius:6px;border:1px solid var(--line);background:var(--card);color:var(--fg);cursor:pointer}
</style></head><body>
<div id="top"><b>Xếp mức ảnh (mốc ngưỡng vết)</b><span id="tong" class="mut"></span>
<span class="mut">Chọn khoảng <b>20 ảnh mỗi nhóm</b> là đủ — không cần xếp hết · bấm ảnh = xem to</span><button class="to" onclick="tai()">⬇ Tải kết quả</button></div>
<div id="ds"></div><script>
const A=__DATA__,TEN=["Lỗi NẶNG","Lỗi NHẸ","Có vết, CHẤP NHẬN","SẠCH","Bỏ qua"],MA=["nang","nhe","vet_chap_nhan","sach","bo_qua"],KEY="aln140_chon_muc";
let S={};try{S=JSON.parse(localStorage.getItem(KEY)||"{}")}catch(e){}
function ve(){document.getElementById("ds").innerHTML=A.map(a=>{const m=S[a.ma];return`<div class="o ${m!==undefined?"m"+m:""}"><a href="anh/${a.ma}.jpg" target="_blank"><img src="anh/${a.ma}.jpg" loading="lazy"></a>
<div style="font-size:12px"><b style="color:${a.thu_muc==="anomaly"?"#c62828":"#2e7d32"}">thư mục khách: ${a.thu_muc}</b> <span class="mut">${a.ma}</span></div><div class="n">${TEN.map((t,i)=>`<button class="c${i} ${m===i?"on":""}" onclick="chon('${a.ma}',${i})">${t}</button>`).join("")}</div></div>`}).join("");tong()}
function chon(ma,i){if(S[ma]===i)delete S[ma];else S[ma]=i;try{localStorage.setItem(KEY,JSON.stringify(S))}catch(e){}const y=scrollY;ve();scrollTo(0,y)}
function tong(){const c=[0,0,0,0,0];Object.values(S).forEach(i=>c[i]++);document.getElementById("tong").textContent=TEN.map((t,i)=>t+" "+c[i]).join(" · ")}
function tai(){const out={loai:"ALN-EXP-140 chọn mức ảnh (Andy Tin #2035)",luc:new Date().toISOString(),muc:{}};A.forEach(a=>{if(S[a.ma]!==undefined)out.muc[a.ma]=MA[S[a.ma]]});
const b=new Blob([JSON.stringify(out)],{type:"application/json"}),u=URL.createObjectURL(b),l=document.createElement("a");l.href=u;l.download="chon_muc_ket_qua.json";l.click()}
ve();</script></body></html>"""

if __name__ == "__main__":
    main()
