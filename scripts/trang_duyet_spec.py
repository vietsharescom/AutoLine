"""G5 (TASK §6b0, Andy Tin #2119 / #2120): trang DUYỆT spec v0.2 — mỗi luật một dòng (đọc từ annotation_spec.yaml
`chung.spec_v0_2_qd369`) + ảnh mốc Andy chọn (good / anomaly theo lớp, `moc_lop_andy_20261117.json`) + tấm bất đồng lô 1.
Andy bấm Đồng ý / Sửa (ghi lời) từng dòng → nút "Tải kết quả" ra `duyet_spec_ket_qua.json`. Ảnh nhúng (base64), mở file là xem.
Mốc cùng cụm gold E3 / video EF bị gắn nhãn "chỉ minh hoạ".
    python scripts/trang_duyet_spec.py
"""
import base64
import html
import json
from pathlib import Path

import cv2
import numpy as np
import yaml

ROOT = Path(__file__).resolve().parents[1]
KHO = ROOT / "data/raw/linevue"
OUT = ROOT / "runs/ALN-EXP-113/spec_v02"
MINH_HOA = ("f00064368", "f00064371", "f00064377", "inspection_09")      # cụm gold E3-01 · video EF


def anh_map():
    m = {}
    for f in ("runs/ALN-EXP-140/chon_muc/danh_sach.json", "runs/STAGE1/lo_X140F/danh_sach.json", "runs/STAGE1/lo_X140A/danh_sach.json"):
        for a in json.loads((ROOT / f).read_text(encoding="utf-8"))["anh"]:
            m[a["ma"]] = a
    return m


def the(a, nhan):
    im = cv2.imdecode(np.fromfile(str(KHO / a["path"]), np.uint8), cv2.IMREAD_COLOR)
    g = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY).astype(float)
    col = np.abs(np.diff(cv2.GaussianBlur(g, (0, 0), 3).mean(0)))
    x0 = 650 + int(np.argmax(col[650:950])); x1 = 1000 + int(np.argmax(col[1000:1250]))
    c = im[:, max(0, x0 - 40):min(im.shape[1], x1 + 40)]
    c = cv2.resize(c, (int(c.shape[1] * 330 / c.shape[0]), 330))
    b64 = base64.b64encode(cv2.imencode(".jpg", c, [cv2.IMWRITE_JPEG_QUALITY, 80])[1]).decode()
    mh = any(k in a["stem"] for k in MINH_HOA)
    return (f"<figure><img src='data:image/jpeg;base64,{b64}'><figcaption>{html.escape(nhan)}"
            f"{' · <b style=color:#c62828>chỉ minh hoạ</b>' if mh else ''}<br><small>{html.escape(a['stem'][-28:])}</small></figcaption></figure>")


def nhom_anh(M, keys, A):
    o = []
    for k in keys:
        for ma in (M.get(k) or {}).get("anh", []):
            if ma in A:
                o.append(the(A[ma], f"{ma} · {k}"))
    return "".join(o)


def main():
    S = yaml.safe_load((ROOT / "configs/ref018_v3/annotation_spec.yaml").read_text(encoding="utf-8"))["chung"]["spec_v0_2_qd369"]
    D = {l["node"]: l for l in yaml.safe_load((ROOT / "configs/ref018_v3/defect_spec.yaml").read_text(encoding="utf-8"))["lop"]}
    M = json.loads((ROOT / "runs/ALN-EXP-140/chon_muc/moc_lop_andy_20261117.json").read_text(encoding="utf-8"))["nhom"]
    A = anh_map()
    b1, b2, b3 = S["buoc_1_co_phai_loi"], S["buoc_2_lop_gi"], S["buoc_3_box_toi_dau"]
    N = b1["nguong_chap_nhan_tam"]
    rows = [
        ("R1", "Bước 1 · Thấy được", b1["thay_duoc"], ""),
        ("R2", "Bước 1 · Vết thấy được nhưng dưới ngưỡng", b1["chap_nhan_khach"], ""),
        ("R3", "Bước 1 · Ngưỡng SCRATCH", N["LONG_SCRATCH"], nhom_anh(M, ["good_scratch", "anomaly_scratch"], A)),
        ("R4", "Bước 1 · Ngưỡng ABRASION", N["ABRASION"], nhom_anh(M, ["good_abrasion", "anomaly_abrasion"], A)),
        ("R5", "Bước 1 · Ngưỡng DEPOSIT", N["DEPOSIT"], nhom_anh(M, ["good_deposit", "anomaly_deposit"], A)),
        ("R6", "Bước 2 · Nguyên tắc gọi lớp", b2["nguyen_tac"], ""),
        ("R7", "Bước 2 · Thẻ lớp LONG_SCRATCH", f"{b2['LONG_SCRATCH']} — Sổ: {D.get('LONG_SCRATCH', {}).get('dinh_nghia', '')}", ""),
        ("R8", "Bước 2 · Thẻ lớp ABRASION", f"{b2['ABRASION']} — Sổ: {D.get('ABRASION', {}).get('dinh_nghia', '')}", ""),
        ("R9", "Bước 2 · Thẻ lớp DEPOSIT", f"{b2['DEPOSIT']} — Sổ: {D.get('DEPOSIT', {}).get('dinh_nghia', '')}", ""),
        ("R10", "Bước 3 · Box tới đâu", b3["luat"], ""),
    ]
    tam = []
    for n in ("D3", "D5"):
        p = ROOT / "experiments/ALN-EXP-113_20261113_EXP_A_QUY_CHUAN_VE_BOX/figs/buoc_c" / f"tam_lo1_{n}.jpg"
        if p.exists():
            tam.append(f"<h3>Bất đồng lô 1 · {n}</h3><img style='max-width:100%' src='data:image/jpeg;base64,{base64.b64encode(p.read_bytes()).decode()}'>")
    h = ["<!doctype html><meta charset=utf-8><title>Duyệt spec v0.2</title><style>body{font-family:Segoe UI,Arial;margin:16px;background:#fafafa;max-width:1500px}"
         ".r{background:#fff;border:1px solid #ccc;border-radius:6px;padding:10px;margin:12px 0}.r h3{margin:0 0 6px}.luat{font-size:15px;margin:6px 0}"
         "figure{display:inline-block;margin:4px;text-align:center;font-size:11px;vertical-align:top}figure img{height:330px}"
         ".anh{white-space:nowrap;overflow-x:auto}button{margin-right:6px;padding:4px 10px}textarea{width:100%;height:40px}"
         ".ok{background:#c8e6c9}.sua{background:#ffe0b2}</style>",
         "<h1>Duyệt spec v0.2 (G5) — chốt chuẩn trước khi vẽ Gold</h1><p>Mỗi dòng: <b>Đồng ý</b> hoặc <b>Sửa</b> + ghi lời. Ảnh: dải cáp của mốc Andy chọn (good / anomaly theo lớp, số đo ở EXP-140 §2c). "
         "Xong bấm <b>Tải kết quả</b> → gửi file <code>duyet_spec_ket_qua.json</code> cho Claude.</p>"]
    for k, t, luat, img in rows:
        h.append(f"<div class=r id={k}><h3>{k} · {html.escape(t)}</h3><div class=luat>{html.escape(str(luat))}</div>"
                 f"{'<div class=anh>' + img + '</div>' if img else ''}"
                 f"<button onclick=\"chon('{k}','dong_y')\">✓ Đồng ý</button><button onclick=\"chon('{k}','sua')\">✎ Sửa</button>"
                 f"<textarea id=t_{k} placeholder='Ghi lời sửa (nếu có)'></textarea></div>")
    h += tam
    h.append("<p><button onclick='tai()' style='font-size:16px'>⬇ Tải kết quả</button></p><script>const K={};"
             "function chon(k,v){K[k]=v;const d=document.getElementById(k);d.classList.remove('ok','sua');d.classList.add(v=='dong_y'?'ok':'sua')}"
             "function tai(){const o={luc:new Date().toISOString(),dong:{}};document.querySelectorAll('.r').forEach(d=>{o.dong[d.id]={quyet:K[d.id]||null,loi:document.getElementById('t_'+d.id).value}});"
             "const a=document.createElement('a');a.href=URL.createObjectURL(new Blob([JSON.stringify(o,null,1)],{type:'application/json'}));a.download='duyet_spec_ket_qua.json';a.click()}</script>")
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "duyet_spec.html").write_text("".join(h), encoding="utf-8")
    print("→", OUT / "duyet_spec.html", "·", sum(r[3].count("<figure>") for r in rows), "ảnh mốc")


if __name__ == "__main__":
    main()
