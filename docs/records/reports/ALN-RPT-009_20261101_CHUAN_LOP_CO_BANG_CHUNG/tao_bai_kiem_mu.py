"""ALN-RPT-009 §4 (QĐ 71): KHOA tap kiem mu noi bo T01 TRUOC khi Andy dat luat. Chi doc data/raw + REF-011 (nhom Andy da xem).
Don vi = (nhom vet, lop) Andy CHUA xem; lop thuoc 4 cap kho (bent, spaced, deposit, welded, broken); toi da 10 don vi / lop theo seed.
Moi don vi 1 box: uu tien box khong cham box lop khac cung khung; het cach -> ghi `da_nhan` (lop chong) — luat cham khoa truoc.
Chay 1 lan: python docs/records/reports/ALN-RPT-009_20261101_CHUAN_LOP_CO_BANG_CHUNG/tao_bai_kiem_mu.py  (da co dap an -> dung, khong ghi de)"""
import collections
import hashlib
import importlib.util
import json
import random
import sys
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
REF = ROOT / "docs/records/references/ALN-REF-011"
sys.path.insert(0, str(REF))
from tao_bang_mau import cat, doc, luu  # noqa: E402

_s = importlib.util.spec_from_file_location("exp016", ROOT / "experiments/ALN-EXP-016_20261101_HYDRO_DATA_CHUAN_LOP/do.py")
X = importlib.util.module_from_spec(_s)
_s.loader.exec_module(X)

MA = "T01"
SEED = 20261102
LOP_KIEM = ("bent strand", "spaced strand", "deposit", "welded strand", "broken strand")
TOI_DA = 10
LUA_CHON = ("broken strand", "welded strand", "bent strand", "long scratch", "crushed", "spaced strand", "deposit")
OUT = HERE / f"bai_kiem_mu_{MA}"
DAP = OUT / f"dap_an_{MA}.json"


def nhom_da_xem():
    s = {f"C{x['cap']}:{x['ma_vet']}" for x in json.loads((REF / "mau_51.json").read_text(encoding="utf-8"))}
    for f in ("dap_an.json", "dap_an_2.json"):
        for x in json.loads((REF / f).read_text(encoding="utf-8"))["bai"]:
            s.add(f"C{int(x['tep'].split('/')[0].split('_')[1])}:{x['ma_vet']}")
    return s


def cham_nhau(a, b):
    ax, ay, aw, ah = a
    bx, by, bw, bh = b
    return min(ax + aw, bx + bw) > max(ax, bx) and min(ay + ah, by + bh) > max(ay, by)


def main():
    if DAP.exists():
        raise SystemExit(f"{DAP} da co — tap {MA} da khoa, khong tao lai")
    cfg = yaml.safe_load((ROOT / "experiments/ALN-EXP-016_20261101_HYDRO_DATA_CHUAN_LOP/config.yaml").read_text(encoding="utf-8"))
    D = X.nap(cfg)
    da_xem = nhom_da_xem()
    theo_khung = collections.defaultdict(list)
    for b in D["boxes"]:
        theo_khung[b["khung"]].append(b)
    don_vi = collections.defaultdict(list)
    for b in D["boxes"]:
        if b["nhom"] not in da_xem and b["lop"] in LOP_KIEM and b["bbox"][2] >= 8 and b["bbox"][3] >= 8:
            don_vi[(b["nhom"], b["lop"])].append(b)
    rng = random.Random(SEED)
    bai = []
    for lop in LOP_KIEM:
        ds = sorted(k for k in don_vi if k[1] == lop)
        for k in sorted(rng.sample(ds, min(TOI_DA, len(ds)))):
            bs = sorted(don_vi[k], key=lambda b: (b["khung"], b["bbox"]))
            sach = [b for b in bs if not any(o["lop"] != b["lop"] and cham_nhau(o["bbox"], b["bbox"]) for o in theo_khung[b["khung"]])]
            b = rng.choice(sach or bs)
            chong = sorted({o["lop"] for o in theo_khung[b["khung"]] if o["lop"] != b["lop"] and cham_nhau(o["bbox"], b["bbox"])})
            bai.append(dict(b, da_nhan=chong))
    rng.shuffle(bai)
    OUT.mkdir(parents=True, exist_ok=False)
    dap = []
    q = ["<!DOCTYPE html><meta charset=utf-8><meta name=viewport content='width=device-width'><title>Bai kiem mu T01</title>"
         "<style>body{font:14px sans-serif;margin:16px;background:#fcfcfb;color:#0b0b0b}.q{border:1px solid #bbb;padding:6px;margin:8px 0}"
         "img{width:420px;max-width:100%}select{font-size:14px;margin:4px}</style>"
         f"<script>var N={len(bai)},K='aln_bai_kiem_mu_{MA}';function lay(){{var r=[];for(var i=0;i<N;i++)r.push({{q:i,lop:document.getElementById('l'+i).value}});return r}}"
         "function giu(){try{localStorage.setItem(K,JSON.stringify(lay()))}catch(e){}}"
         "function nap(){var r=null;try{r=JSON.parse(localStorage.getItem(K))}catch(e){}if(!r)return;r.forEach(function(x){document.getElementById('l'+x.q).value=x.lop})}"
         "function luu(){var s=JSON.stringify(lay()),t=document.getElementById('kq'),m=document.getElementById('tb');t.value=s;t.style.display='block';t.select();giu();"
         "var tay='Bấm vào ô dưới, Ctrl+A, Ctrl+C rồi dán vào chat cho Claude.';try{navigator.clipboard.writeText(s).then(function(){m.textContent='Đã chép: dán (Ctrl+V) vào chat cho Claude.'},function(){m.textContent=tay})}catch(e){m.textContent=tay}}"
         "window.addEventListener('DOMContentLoaded',function(){nap();document.body.addEventListener('change',giu)})</script>"
         f"<h1>Bài kiểm mù nội bộ {MA} — {len(bai)} vết (ALN-RPT-009 §4)</h1>"
         "<p>Khung vàng = box chuyên gia. Ảnh trái: cắt sát. Ảnh phải: ngữ cảnh. Áp <b>luật 1 câu Andy đã đặt</b> ở trang ca khó (mở bên cạnh). "
         "Luật không quyết được thì chọn <b>không chắc (uncertain)</b>, đừng đoán. <b>Không mở thư mục bai_kiem_mu_T01/ hay dap_an_T01.json.</b> "
         "Xong bấm Lưu rồi dán kết quả vào chat cho Claude.</p>"]
    for i, b in enumerate(bai):
        im = doc(D["khung"][b["khung"]]["tep"])
        ten = f"q{i:02d}"
        luu(cat(im, b["bbox"], 40), OUT / f"{ten}_cat.jpg", 420)
        luu(cat(im, b["bbox"], 260), OUT / f"{ten}_nen.jpg", 420)
        dap.append({"q": ten, "nhom": b["nhom"], "lop": b["lop"], "muc": b["muc"], "khung": b["khung"], "bbox": b["bbox"], "da_nhan": b["da_nhan"]})
        q.append(f"<div class=q><b>Câu {i + 1}</b><br><img src=bai_kiem_mu_{MA}/{ten}_cat.jpg> <img src=bai_kiem_mu_{MA}/{ten}_nen.jpg><br>"
                 f"<select id=l{i}><option value=''>lớp</option>" + "".join(f"<option>{k}</option>" for k in LUA_CHON)
                 + "<option value=uncertain>không chắc (uncertain)</option></select></div>")
    q.append("<button onclick=luu()>Lưu</button> <b id=tb></b><textarea id=kq readonly style='display:none;width:100%;height:120px;margin-top:8px'></textarea>")
    (HERE / f"bai_kiem_mu_{MA}.html").write_text("".join(q), encoding="utf-8")
    DAP.write_text(json.dumps({"ma": MA, "seed": SEED, "lop_kiem": LOP_KIEM, "toi_da_moi_lop": TOI_DA, "nhom_da_xem_loai": len(da_xem), "bai": dap},
                              ensure_ascii=False, indent=0), encoding="utf-8")
    print("bai", len(bai), dict(collections.Counter(b["lop"] for b in bai)), "da_nhan", sum(bool(b["da_nhan"]) for b in bai),
          "trung nhom da xem", sum(b["nhom"] in da_xem for b in bai), "sha dap_an", hashlib.sha256(DAP.read_bytes()).hexdigest())


if __name__ == "__main__":
    main()
