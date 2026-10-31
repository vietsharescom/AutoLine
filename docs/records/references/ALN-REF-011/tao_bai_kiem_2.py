"""ALN-FID-007 §3.6: bai kiem 2 — 20 box moi, sau khi Andy doc huong_dan_phan_biet.html. Khong trung 51 o mau, khong trung nhom bai 1,
moi cau khac nhom, phu du muc tung lop (bai 1 chi phan tang theo lop). Chi doc data/raw. Do tac dung cua bang huong dan, KHONG phai do mu.
Chay: python docs/records/references/ALN-REF-011/tao_bai_kiem_2.py"""
import collections
import json
import random

from tao_bang_mau import HERE, LOP, RAW, SEED, cat, doc, load, luu


def main():
    _, boxes = load(RAW)
    frames = load(RAW)[0]
    rng = random.Random(SEED + 2)
    mau = json.loads((HERE / "mau_51.json").read_text(encoding="utf-8"))
    bai1 = json.loads((HERE / "dap_an.json").read_text(encoding="utf-8"))["bai"]
    khoa = lambda b: (b["fn"], tuple(b["bbox"]))  # noqa: E731
    dung = {(r["tep"], tuple(r["bbox"])) for r in mau}
    nhom_cu = {(int(x["tep"].split("/")[0].split("_")[1]), x["ma_vet"]) for x in bai1}
    so = {k: 3 for k in LOP}
    so["bent strand"] = 2
    bai, nhom = [], set()
    for lop, n in so.items():
        for i in range(n):
            m = LOP[lop][i % len(LOP[lop])]
            ds = sorted((b for b in boxes if b["lop"] == lop and b["muc"] == m and khoa(b) not in dung and b["g"] not in nhom_cu and b["g"] not in nhom
                         and b["bbox"][2] >= 8 and b["bbox"][3] >= 8), key=lambda b: (b["fn"], b["bbox"]))
            if not ds:                                       # bent / important chi 1 nhom: lay muc khac cung lop, ghi that
                ds = sorted((b for b in boxes if b["lop"] == lop and khoa(b) not in dung and b["g"] not in nhom_cu and b["g"] not in nhom
                             and b["bbox"][2] >= 8 and b["bbox"][3] >= 8), key=lambda b: (b["fn"], b["bbox"]))
            b = rng.choice(ds)
            nhom.add(b["g"])
            bai.append(b)
    rng.shuffle(bai)
    bk = HERE / "bai_kiem_2"
    bk.mkdir(exist_ok=True)
    js = ("<script>var LOP=" + json.dumps(LOP, ensure_ascii=False) + ";function doi(i){var l=document.getElementById('l'+i).value,m=document.getElementById('m'+i);"
          "m.innerHTML='<option value=\"\">mức</option>';(LOP[l]||[]).forEach(function(x){m.innerHTML+='<option>'+x+'</option>'});"
          "m.innerHTML+='<option value=\"khong_chac\">không chắc mức</option>';m.disabled=(l==='khong_chac')}"
          f"var N={len(bai)},K='aln_bai_kiem_2';function lay(){{var r=[];for(var i=0;i<N;i++)r.push({{q:i,lop:document.getElementById('l'+i).value,muc:document.getElementById('m'+i).value}});return r}}"
          "function giu(){try{localStorage.setItem(K,JSON.stringify(lay()))}catch(e){}}"
          "function nap(){var r=null;try{r=JSON.parse(localStorage.getItem(K))}catch(e){}if(!r)return;r.forEach(function(x){var l=document.getElementById('l'+x.q);l.value=x.lop;doi(x.q);document.getElementById('m'+x.q).value=x.muc})}"
          "function luu(){var s=JSON.stringify(lay()),t=document.getElementById('kq'),m=document.getElementById('tb');t.value=s;t.style.display='block';t.select();giu();"
          "var tay='Bấm vào ô dưới, Ctrl+A, Ctrl+C rồi dán vào chat cho Claude.';try{navigator.clipboard.writeText(s).then(function(){m.textContent='Đã chép: dán (Ctrl+V) vào chat cho Claude.'},function(){m.textContent=tay})}catch(e){m.textContent=tay}}"
          "window.addEventListener('DOMContentLoaded',function(){nap();document.body.addEventListener('change',giu)})</script>")
    q = ["<!DOCTYPE html><meta charset=utf-8><title>Bai kiem 2</title><style>body{font:14px sans-serif;margin:16px}.q{border:1px solid #bbb;padding:6px;margin:8px 0}img{width:420px;max-width:100%}select{font-size:14px;margin:4px}</style>" + js
         + "<h1>Bài kiểm 2: 20 box mới (FID-007 §3.6)</h1><p>Khung vàng = box chuyên gia. Ảnh trái: cắt sát. Ảnh phải: ngữ cảnh. Được mở <a href=huong_dan_phan_biet.html target=_blank>bảng hướng dẫn</a> và <a href=bang_mau.html target=_blank>bảng mẫu</a> bên cạnh. Không đủ thông tin thì chọn <b>không chắc</b>, đừng đoán. Không mở dap_an_2.json. Xong bấm Lưu rồi dán kết quả vào chat cho Claude. Không phải cổng đạt / trượt.</p>"]
    dap = []
    for i, b in enumerate(bai):
        im = doc(b["fn"])
        ten = f"q{i:02d}"
        luu(cat(im, b["bbox"], 40), bk / f"{ten}_cat.jpg", 420)
        luu(cat(im, b["bbox"], 260), bk / f"{ten}_nen.jpg", 420)
        dap.append({"q": ten, "lop": b["lop"], "muc": b["muc"], "tep": b["fn"], "bbox": b["bbox"], "ma_vet": b["g"][1]})
        q.append(f"<div class=q><b>Câu {i + 1}</b><br><img src=bai_kiem_2/{ten}_cat.jpg> <img src=bai_kiem_2/{ten}_nen.jpg><br><select id=l{i} onchange=doi({i})><option value=''>lớp</option>" + "".join(f"<option>{k}</option>" for k in LOP)
                 + f"<option value=khong_chac>không chắc lớp</option></select><select id=m{i}><option value=''>mức (chọn lớp trước)</option></select></div>")
    q.append("<button onclick=luu()>Lưu</button> <b id=tb></b><textarea id=kq readonly style='display:none;width:100%;height:120px;margin-top:8px'></textarea>")
    (HERE / "bai_kiem_2.html").write_text("".join(q), encoding="utf-8")
    (HERE / "dap_an_2.json").write_text(json.dumps({"seed": SEED + 2, "phan_tang": so, "bai": dap}, ensure_ascii=False, indent=0), encoding="utf-8")
    print("bai", len(bai), collections.Counter(b["lop"] for b in bai), "nhom khac", len({b["g"] for b in bai}), "trung o mau", sum(khoa(b) in dung for b in bai), "trung nhom bai 1", sum(b["g"] in nhom_cu for b in bai))
    print("muc theo lop", collections.Counter((b["lop"], b["muc"]) for b in bai).most_common(0), len({(b["lop"], b["muc"]) for b in bai}), "cap lop x muc")


if __name__ == "__main__":
    main()
