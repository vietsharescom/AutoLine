"""ALN-RPT-009 §3 / REF-014 buoc 3 (QĐ 71): trang ca kho — CHI nhom vet Andy DA xem (REF-011), khong dung nhom nao cua tap kiem mu T01.
Moi cap: anh chuyen gia lop A canh lop B (toi da 6 nhom vet khac nhau / lop, seed), bang S1 nguyen van (HYDRO_SOURCE),
so do EXP-016 tinh TREN CHINH cac nhom da xem (khong lo so cua nhom kiem). Andy viet luat 1 cau hoac chon "khong tach duoc -> uncertain".
Chay: python docs/records/reports/ALN-RPT-009_20261101_CHUAN_LOP_CO_BANG_CHUNG/tao_ca_kho.py"""
import collections
import html
import json
import random
import statistics

from tao_bai_kiem_mu import DAP, HERE, ROOT, X, cat, cham_nhau, doc, luu, nhom_da_xem
import yaml

SEED = 20261103
CAP = (("bent strand", "spaced strand"), ("deposit", "welded strand"), ("spaced strand", "welded strand"), ("spaced strand", "broken strand"))
TOI_DA = 6
OUT = HERE / "ca_kho"
S1 = {"welded strand": [("superficial", "Each strand is identifiable."), ("partial", "Strands are fused together."),
                        ("deep", "A strand is completely disconnected by the fusion.")],
      "broken strand": [("partial", "The strand is modified but still connected."), ("complete", "The strand is completely cut but still in place."),
                        ("extracted", "The strand is cut; part of it is seen outside of the cable.")],
      "spaced strand": [("light", "Slightly spaced, the next layer of strands cannot be seen."), ("important", "Next layer of strands can be seen.")],
      "bent strand": [("light", "Distortion smaller than the width of a strand."), ("important", "Distortion bigger than the width of a strand.")],
      "deposit": [("light", "Deposit is smaller than the width of a strand."), ("important", "Deposit is bigger than the width of a strand.")]}


def main():
    cfg = yaml.safe_load((ROOT / "experiments/ALN-EXP-016_20261101_HYDRO_DATA_CHUAN_LOP/config.yaml").read_text(encoding="utf-8"))
    kq = json.loads((ROOT / "experiments/ALN-EXP-016_20261101_HYDRO_DATA_CHUAN_LOP/results/hydro_data.json").read_text(encoding="utf-8"))
    ti_le = {int(c): m["ti_le_tv"] for c, m in kq["M1"]["theo_cap"].items()}
    D = X.nap(cfg)
    da_xem = nhom_da_xem()
    kiem = {r["nhom"] for r in json.loads(DAP.read_text(encoding="utf-8"))["bai"]}
    assert not (da_xem & kiem), "nhom ca kho trung tap kiem T01"
    D["boxes"] = [b for b in D["boxes"] if b["nhom"] in da_xem]
    boxes = X.chay_box(D, 0)
    nh = X.bang_nhom(boxes, ti_le)
    lop_nhom = collections.defaultdict(set)
    for b in boxes:
        lop_nhom[b["nhom"]].add(b["lop"])
    theo_khung = collections.defaultdict(list)
    for b in boxes:
        theo_khung[b["khung"]].append(b)
    rng = random.Random(SEED)
    OUT.mkdir(exist_ok=True)
    css = ("body{font:14px sans-serif;margin:16px;background:#fcfcfb;color:#0b0b0b;max-width:1500px}h2{margin-top:28px;border-top:2px solid #888;padding-top:10px}"
           ".hang{display:flex;gap:16px;flex-wrap:wrap}.cot{flex:1;min-width:320px}.anh{display:inline-block;margin:4px;vertical-align:top;font-size:12px;color:#52514e}"
           "img{width:300px;max-width:100%;display:block}table{border-collapse:collapse;font-size:13px}td,th{border:1px solid #ccc;padding:3px 6px}"
           "textarea{width:100%;height:60px;font-size:14px}.luat{background:#f0efec;padding:8px;margin-top:8px}")
    js = ("<script>var CAP=" + json.dumps([f"{a} | {b}" for a, b in CAP]) + ",K='aln_ca_kho';"
          "function lay(){return CAP.map(function(c,i){return{cap:c,luat:document.getElementById('t'+i).value,khong_tach:document.getElementById('u'+i).checked}})}"
          "function giu(){try{localStorage.setItem(K,JSON.stringify(lay()))}catch(e){}}"
          "function nap(){var r=null;try{r=JSON.parse(localStorage.getItem(K))}catch(e){}if(!r)return;r.forEach(function(x,i){document.getElementById('t'+i).value=x.luat;document.getElementById('u'+i).checked=x.khong_tach})}"
          "function luu(){var s=JSON.stringify(lay()),t=document.getElementById('kq'),m=document.getElementById('tb');t.value=s;t.style.display='block';t.select();giu();"
          "var tay='Bấm vào ô dưới, Ctrl+A, Ctrl+C rồi dán vào chat cho Claude.';try{navigator.clipboard.writeText(s).then(function(){m.textContent='Đã chép: dán (Ctrl+V) vào chat cho Claude.'},function(){m.textContent=tay})}catch(e){m.textContent=tay}}"
          "window.addEventListener('DOMContentLoaded',function(){nap();document.body.addEventListener('input',giu);document.body.addEventListener('change',giu)})</script>")
    q = [f"<!DOCTYPE html><meta charset=utf-8><meta name=viewport content='width=device-width'><title>Ca kho ALN-126</title><style>{css}</style>{js}",
         "<h1>Trang ca khó — ALN-126 bước 3 (4 cặp)</h1>"
         f"<p>Ảnh = box chuyên gia Hydro (khung vàng), chỉ từ <b>{len(da_xem)} nhóm vết Andy đã xem</b> ở REF-011 (QĐ 71) — không trùng bài kiểm mù. "
         "Mỗi ảnh ghi lớp · mức · mã nhóm vết; dưới ảnh cắt sát là ảnh ngữ cảnh. Số đo = EXP-016 tính <b>trên chính các nhóm này</b> (đơn vị: bề rộng sợi; box là khung bao nên lớn hơn vết).</p>"
         "<p><b>Andy làm:</b> mỗi cặp viết <b>luật 1 câu</b> phân biệt A với B mà người khác áp được khi chỉ nhìn ảnh, "
         "hoặc tick <b>không tách được → uncertain</b>. Không cần luật cho mức. Xong bấm Lưu và dán vào chat. Luật sẽ khoá trước khi mở bài kiểm mù.</p>"]
    for i, (a, b) in enumerate(CAP):
        hai = sum(1 for s in lop_nhom.values() if a in s and b in s)
        q.append(f"<h2>Cặp {i + 1}: {a} ↔ {b}</h2><p>Trong {len(da_xem)} nhóm đã xem: {sum(a in s for s in lop_nhom.values())} nhóm có {a}, "
                 f"{sum(b in s for s in lop_nhom.values())} nhóm có {b}, <b>{hai} nhóm có cả hai</b>.</p><div class=hang>")
        for lop in (a, b):
            rs = [r for r in nh if r["lop"] == lop]
            so = (f"dài dọc cáp trung vị {statistics.median(r['dai'] for r in rs):.1f} sợi · cao ngang cáp {statistics.median(r['cao'] for r in rs):.1f} sợi "
                  f"({len({r['nhom'] for r in rs})} nhóm)") if rs else "—"
            q.append(f"<div class=cot><h3>{html.escape(lop)}</h3><table><tr><th>mức</th><th>S1 nguyên văn (HYDRO_SOURCE)</th></tr>"
                     + "".join(f"<tr><td>{m}</td><td>{html.escape(t)}</td></tr>" for m, t in S1[lop]) + f"</table><p>EXP-016: {so}</p>")
            ds = sorted(g for g, s in lop_nhom.items() if lop in s)
            for g in rng.sample(ds, min(TOI_DA, len(ds))):
                bs = sorted((x for x in boxes if x["nhom"] == g and x["lop"] == lop and x["bbox"][2] >= 8 and x["bbox"][3] >= 8), key=lambda x: (x["khung"], x["bbox"]))
                if not bs:
                    continue
                x = rng.choice(bs)
                chong = sorted({o["lop"] for o in theo_khung[x["khung"]] if o["lop"] != lop and cham_nhau(o["bbox"], x["bbox"])})
                ten = f"c{i}_{lop.split()[0]}_{g.replace(':', '_')}"
                im = doc(D["khung"][x["khung"]]["tep"])
                luu(cat(im, x["bbox"], 40), OUT / f"{ten}_cat.jpg", 300)
                luu(cat(im, x["bbox"], 200), OUT / f"{ten}_nen.jpg", 300)
                q.append(f"<div class=anh><img src=ca_kho/{ten}_cat.jpg><img src=ca_kho/{ten}_nen.jpg>{html.escape(lop)} · {x['muc']} · {g}"
                         + (f" · chồng box: {', '.join(chong)}" if chong else "") + "</div>")
            q.append("</div>")
        q.append(f"</div><div class=luat><b>Luật 1 câu ({html.escape(a)} vs {html.escape(b)}):</b><textarea id=t{i}></textarea>"
                 f"<label><input type=checkbox id=u{i}> không tách được → uncertain</label></div>")
    q.append("<p><button onclick=luu()>Lưu</button> <b id=tb></b></p><textarea id=kq readonly style='display:none;width:100%;height:120px'></textarea>")
    (HERE / "ca_kho.html").write_text("".join(q), encoding="utf-8")
    print("ca kho:", len(list(OUT.glob("*_cat.jpg"))), "anh ·", len(da_xem), "nhom da xem · 0 trung T01")


if __name__ == "__main__":
    main()
