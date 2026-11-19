"""Trang Andy kiểm ĐỀ XUẤT chuẩn xước (Andy Tin #2507, phiên 65): chuẩn rút từ Hydro (bề rộng 1/3 sợi) + good / anomaly
(trần = p90 bề rộng vết lớn nhất / ảnh good, QĐ 368) — KHÔNG rút từ nhãn Andy. Andy xem ảnh từng box Y143 theo 3 vùng mới,
bấm Đúng / Sai, tải `kiem_de_xuat_xuoc.json`.

  python scripts/trang_de_xuat_xuoc.py   (cần runs/STAGE1/khao_sat_xuoc/{y143_vung_moi.json, nguong_de_xuat.json})
  → runs/STAGE1/khao_sat_xuoc/de_xuat_xuoc.html
"""
import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
D = ROOT / "runs/STAGE1/khao_sat_xuoc"
O = ROOT / "runs/STAGE1/lo_Y143/review/o"
TEN = {"1_chac_chap_nhan": ("Máy tự CHẤP NHẬN", "rộng < 1/3 sợi (Hydro light)", "#2e7d32"),
       "2_nguoi_quyet": ("NGƯỜI QUYẾT", "1/3 sợi ≤ rộng < trần good", "#ef6c00"),
       "3_chac_loi": ("Máy tự gọi LỖI", "rộng ≥ trần good (vượt 90 % ảnh good)", "#c62828")}
VM = {"chac_chap_nhan": "chấp nhận", "co_nguoi_quyet": "nghi ngờ", "chac_loi": "lỗi"}


def main():
    y = json.loads((D / "y143_vung_moi.json").read_text(encoding="utf-8"))
    ng = json.loads((D / "nguong_de_xuat.json").read_text(encoding="utf-8"))
    thieu = [r["id"] for r in y if not (O / f"{r['id']}.jpg").exists()]
    if thieu:
        raise SystemExit(f"thiếu ảnh cắt: {thieu}")
    tran = {c: max(v["p90_max_anh"], 1 / 3) for c, v in ng.items()}
    p = ["<!doctype html><meta charset=utf-8><title>Đề xuất chuẩn xước</title><style>",
         "body{font-family:Segoe UI,Arial;margin:16px;background:#fafafa;color:#222}h2{margin-top:28px}",
         ".g{display:flex;flex-wrap:wrap;gap:10px}.c{background:#fff;border:3px solid #ddd;border-radius:6px;padding:6px;width:300px}",
         ".c img{width:144px;height:auto;vertical-align:top}.c.ok{border-color:#2e7d32}.c.sai{border-color:#c62828}",
         "button{margin:4px 4px 0 0;padding:4px 10px}table{border-collapse:collapse}td,th{border:1px solid #ccc;padding:4px 8px}</style>",
         "<h1>Đề xuất chuẩn xước — lô Y143 (Andy kiểm)</h1>",
         "<p><b>Nguồn chuẩn:</b> Hydro: xước <i>light</i> = rộng &lt; 1/3 sợi · <i>important</i> = rộng &gt; 1/3 sợi. "
         "Good / anomaly: <b>trần</b> = mức bề rộng mà 90 % ảnh good không vượt (khách vẫn nhận). Chiều dài và độ sáng: không dùng "
         "(Hydro không dùng · good ↔ anomaly không tách).</p><table><tr><th>Cáp</th><th>Hydro 1/3 sợi</th><th>Trần good (p90)</th><th>% vết good là light</th></tr>"]
    for c, v in ng.items():
        p.append(f"<tr><td>{c}</td><td>0,333</td><td>{tran[c]:.2f}</td><td>{v['ti_le_vet_light']:.0%}</td></tr>")
    p.append("</table><p>Mỗi box: ảnh gốc · ảnh có mask. Bấm <b>Đúng</b> nếu vùng máy đề xuất đúng, <b>Sai</b> nếu không. "
             "Xong bấm <button onclick=tai()>Tải kết quả</button> (kiem_de_xuat_xuoc.json).</p>")
    for k, (ten, luat, mau) in TEN.items():
        rs = sorted([r for r in y if r["vung_moi"] == k], key=lambda r: -r["rong_p90"])
        p.append(f"<h2 style='color:{mau}'>{ten} — {len(rs)} box <small>({luat})</small></h2><div class=g>")
        for r in rs:
            i = html.escape(r["id"])
            p.append(f"<div class=c id='{i}'><img src='../lo_Y143/review/o/{i}.jpg'><img src='../lo_Y143/review/o/{i}_m.jpg' "
                     f"onerror=\"this.style.display='none'\"><br><b>{i}</b> · cáp {r['cap']} · {r['thu_muc']}<br>"
                     f"rộng {r['rong_p90']:.2f} sợi · dài {r['dai']:.1f} sợi · sáng {r['sang']:.1f}<br>luật cũ: {VM.get(r['vung_may'], r['vung_may'])}<br>"
                     f"<button onclick=\"d('{i}','ok')\">Đúng</button><button onclick=\"d('{i}','sai')\">Sai</button></div>")
        p.append("</div>")
    p.append("<script>const K={};const V=" + json.dumps({r["id"]: r["vung_moi"] for r in y}) + ";"
             "function d(i,q){K[i]=q;const e=document.getElementById(i);e.classList.remove('ok','sai');e.classList.add(q)}"
             "function tai(){const b=new Blob([JSON.stringify({luc:new Date().toISOString(),tong:Object.keys(V).length,"
             "kiem:Object.entries(K).map(([id,q])=>({id,vung_moi:V[id],andy:q}))},null,1)],{type:'application/json'});"
             "const a=document.createElement('a');a.href=URL.createObjectURL(b);a.download='kiem_de_xuat_xuoc.json';a.click()}</script>")
    (D / "de_xuat_xuoc.html").write_text("\n".join(p), encoding="utf-8")
    print(D / "de_xuat_xuoc.html", len(y), "box")


if __name__ == "__main__":
    main()
