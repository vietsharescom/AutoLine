"""ALN-FID-007 §3.5 + §3.6: bang anh mau 51 o + bai kiem 20 box. Chi doc data/raw. Chay lai cung seed ra cung ket qua.
Chay: python docs/records/references/ALN-REF-011/tao_bang_mau.py"""
import collections
import html
import json
import random
import sys
from pathlib import Path

import cv2
import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
sys.path.insert(0, str(ROOT / "experiments/ALN-EXP-012_20261030_CHIA_HYDRO_PHUONG_AN_B"))
from split_sim import load  # noqa: E402

SEED = 20261030
RAW = ROOT / "data/raw/cableinspect_ad"
LOP = {"broken strand": ["partial", "complete", "extracted"], "welded strand": ["superficial", "partial", "deep"], "bent strand": ["light", "important"],
       "long scratch": ["light", "important"], "crushed": ["light", "important"], "spaced strand": ["light", "important"], "deposit": ["light", "important"]}
NGUON = "CableInspect-AD, Hydro-Québec, CC BY-NC-SA 4.0"


def doc(fn):
    return cv2.imdecode(np.fromfile(str(RAW / fn), np.uint8), cv2.IMREAD_COLOR)


def cat(im, b, le, ve=True):
    x, y, w, h = [int(v) for v in b]
    a = im.copy()
    if ve:
        cv2.rectangle(a, (x, y), (x + w, y + h), (0, 255, 255), 2)
    y1, y2, x1, x2 = max(0, y - le), min(im.shape[0], y + h + le), max(0, x - le), min(im.shape[1], x + w + le)
    return a[y1:y2, x1:x2]


def luu(a, p, rong):
    s = rong / max(a.shape[1], 1)
    cv2.imwrite(str(p), cv2.resize(a, (rong, max(1, int(a.shape[0] * s))), interpolation=cv2.INTER_AREA if s < 1 else cv2.INTER_CUBIC), [cv2.IMWRITE_JPEG_QUALITY, 88])


def chon_3(ds, rng):
    """Uu tien khac nhom, roi khac cap, khac luot."""
    ds = sorted(ds, key=lambda b: (b["fn"], b["bbox"]))
    rng.shuffle(ds)
    chon = []
    for b in ds:
        if len(chon) == 3:
            break
        if all(c["g"] != b["g"] for c in chon):
            chon.append(b)
    so_nhom = len(chon)
    for b in ds:
        if len(chon) == 3:
            break
        if b not in chon:
            chon.append(b)
    return chon, "ADEQUATE" if so_nhom == 3 else "LIMITED" if so_nhom == 2 else "INSUFFICIENT"


def main():
    frames, boxes = load(RAW)
    rng = random.Random(SEED)
    fig = HERE / "mau"
    bk = HERE / "bai_kiem"
    fig.mkdir(exist_ok=True)
    bk.mkdir(exist_ok=True)
    o, dung = [], set()
    khoa = lambda b: (b["fn"], tuple(b["bbox"]))  # noqa: E731
    for lop, mm in LOP.items():
        for m in mm:
            ds = [b for b in boxes if b["lop"] == lop and b["muc"] == m and b["bbox"][2] >= 8 and b["bbox"][3] >= 8]
            chon, dv = chon_3(ds, rng)
            for b in chon:
                o.append((lop, m, b, dv, "tang lop x muc, uu tien khac nhom"))
    fn_box = collections.defaultdict(set)
    for b in boxes:
        fn_box[b["g"]].add(b["lop"])
    kem = [b for b in boxes if b["lop"] == "welded strand" and len(fn_box[b["g"]]) > 1 and khoa(b) not in {khoa(x[2]) for x in o}]
    chon, dv = chon_3(kem, rng)
    o += [("welded strand", b["muc"], b, dv, "welded di kem lop khac (D2)") for b in chon]
    rows = []
    for i, (lop, m, b, dv, ly) in enumerate(o):
        dung.add(khoa(b))
        im = doc(b["fn"])
        ten = f"o{i:02d}"
        luu(cat(im, b["bbox"], 40), fig / f"{ten}_cat.jpg", 420)
        luu(cat(im, b["bbox"], 260), fig / f"{ten}_nen.jpg", 420)
        f = frames[b["fn"]]
        rows.append({"o": ten, "lop": lop, "muc": m, "cap": f[2], "ma_vet": b["g"][1], "video": f[0], "khung": f[1], "bbox": b["bbox"], "tep": b["fn"], "diversity_status": dv, "selection_reason": ly, "permitted_use": ["human_reference", "internal_documentation"], "nguon": NGUON})
    (HERE / "mau_51.json").write_text(json.dumps(rows, ensure_ascii=False, indent=0), encoding="utf-8")
    p = ["<!DOCTYPE html><meta charset=utf-8><title>ALN-REF-011 bang anh mau</title><style>body{font:14px sans-serif;margin:16px}.h{display:flex;flex-wrap:wrap;gap:10px}.o{width:430px;border:1px solid #bbb;padding:4px}img{width:420px;display:block}h2{margin-top:24px}</style>",
         f"<h1>Bảng ảnh mẫu 7 lớp Hydro (51 ô)</h1><p>Khung vàng = box chuyên gia. Ảnh trên: cắt sát. Ảnh dưới: ngữ cảnh. Chỉ cho người đọc khi vẽ. Nguồn: {NGUON}.</p>"]
    cu = None
    for r in rows:
        k = (r["lop"], r["muc"])
        if k != cu:
            p.append(("</div>" if cu else "") + f"<h2>{r['lop']} · {r['muc']}</h2><div class=h>")
            cu = k
        p.append(f"<div class=o><img src=mau/{r['o']}_cat.jpg><img src=mau/{r['o']}_nen.jpg>cáp {r['cap']} · {r['ma_vet']} · {r['video']} khung {r['khung']} · {r['diversity_status']}<br>{html.escape(r['selection_reason'])}</div>")
    (HERE / "bang_mau.html").write_text("".join(p) + "</div>", encoding="utf-8")
    # bai kiem 20 box: ~3 / lop, khong trung 51 o, giau lop + muc
    rng2 = random.Random(SEED + 1)
    so = {k: 3 for k in LOP}
    so["bent strand"] = 2
    bai = []
    for lop, n in so.items():
        ds = sorted([b for b in boxes if b["lop"] == lop and khoa(b) not in dung and b["bbox"][2] >= 8 and b["bbox"][3] >= 8], key=lambda b: (b["fn"], b["bbox"]))
        rng2.shuffle(ds)
        nhom = set()
        for b in ds:
            if len(nhom) == n:
                break
            if b["g"] not in nhom:
                nhom.add(b["g"])
                bai.append(b)
    rng2.shuffle(bai)
    dap = []
    # FID-007 v1.1 §3.6 (QD 52): co "khong chac"; o muc chi hien muc hop le cua lop da chon
    js = ("<script>var LOP=" + json.dumps(LOP, ensure_ascii=False) + ";function doi(i){var l=document.getElementById('l'+i).value,m=document.getElementById('m'+i);"
          "m.innerHTML='<option value=\"\">mức</option>';(LOP[l]||[]).forEach(function(x){m.innerHTML+='<option>'+x+'</option>'});"
          "m.innerHTML+='<option value=\"khong_chac\">không chắc mức</option>';m.disabled=(l==='khong_chac')}"
          # luu khong phu thuoc tai tep: tu giu trong trinh duyet moi lan chon + nut Luu hien ket qua thanh chu de sao chep
          f"var N={len(bai)},K='aln_bai_kiem_20';function lay(){{var r=[];for(var i=0;i<N;i++)r.push({{q:i,lop:document.getElementById('l'+i).value,muc:document.getElementById('m'+i).value}});return r}}"
          "function giu(){try{localStorage.setItem(K,JSON.stringify(lay()))}catch(e){}}"
          "function nap(){var r=null;try{r=JSON.parse(localStorage.getItem(K))}catch(e){}if(!r)return;r.forEach(function(x){var l=document.getElementById('l'+x.q);l.value=x.lop;doi(x.q);document.getElementById('m'+x.q).value=x.muc})}"
          "function luu(){var s=JSON.stringify(lay()),t=document.getElementById('kq');t.value=s;t.style.display='block';t.select();giu();"
          "var m=document.getElementById('tb');try{navigator.clipboard.writeText(s).then(function(){m.textContent='Đã chép vào clipboard: dán (Ctrl+V) vào chat cho Claude.'},function(){m.textContent='Bấm vào ô dưới, Ctrl+A, Ctrl+C rồi dán vào chat cho Claude.'})}catch(e){m.textContent='Bấm vào ô dưới, Ctrl+A, Ctrl+C rồi dán vào chat cho Claude.'}"
          "try{var a=document.createElement('a');a.href=URL.createObjectURL(new Blob([s],{type:'application/json'}));a.download='bai_kiem_andy.json';document.body.appendChild(a);a.click();a.remove()}catch(e){}}"
          "window.addEventListener('DOMContentLoaded',function(){nap();document.body.addEventListener('change',giu)})</script>")
    q = ["<!DOCTYPE html><meta charset=utf-8><title>Bai kiem 20 box</title><style>body{font:14px sans-serif;margin:16px}.q{border:1px solid #bbb;padding:6px;margin:8px 0}img{width:420px}select{font-size:14px;margin:4px}</style>" + js
         + "<h1>Bài kiểm 20 box (FID-007 §3.6)</h1><p>Khung vàng = box chuyên gia. Ảnh trái: cắt sát. Ảnh phải: ngữ cảnh. Chọn lớp rồi mức theo bảng mẫu; không đủ thông tin thì chọn <b>không chắc</b>, đừng đoán. Không mở dap_an.json. Xong bấm Lưu, gửi tệp tải về cho Claude. Không phải cổng đạt / trượt.</p>"]
    for i, b in enumerate(bai):
        im = doc(b["fn"])
        ten = f"q{i:02d}"
        luu(cat(im, b["bbox"], 40), bk / f"{ten}_cat.jpg", 420)
        luu(cat(im, b["bbox"], 260), bk / f"{ten}_nen.jpg", 420)
        dap.append({"q": ten, "lop": b["lop"], "muc": b["muc"], "tep": b["fn"], "bbox": b["bbox"], "ma_vet": b["g"][1]})
        q.append(f"<div class=q><b>Câu {i + 1}</b><br><img src=bai_kiem/{ten}_cat.jpg> <img src=bai_kiem/{ten}_nen.jpg><br><select id=l{i} onchange=doi({i})><option value=''>lớp</option>" + "".join(f"<option>{k}</option>" for k in LOP)
                 + f"<option value=khong_chac>không chắc lớp</option></select><select id=m{i}><option value=''>mức (chọn lớp trước)</option></select></div>")
    q.append("<button onclick=luu()>Lưu</button> <b id=tb></b><textarea id=kq readonly style='display:none;width:100%;height:120px;margin-top:8px'></textarea>")
    (HERE / "bai_kiem.html").write_text("".join(q), encoding="utf-8")
    (HERE / "dap_an.json").write_text(json.dumps({"seed": SEED + 1, "phan_tang": so, "bai": dap}, ensure_ascii=False, indent=0), encoding="utf-8")
    print("o", len(rows), collections.Counter(r["diversity_status"] for r in rows), "bai", len(bai), collections.Counter(b["lop"] for b in bai), "trung", sum(khoa(b) in dung for b in bai))


if __name__ == "__main__":
    main()
