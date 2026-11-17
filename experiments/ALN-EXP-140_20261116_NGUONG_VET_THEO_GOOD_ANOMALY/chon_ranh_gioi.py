"""EXP-140 §2c (Andy Tin #2084 / #2086): Claude chọn sẵn ứng viên GẦN RANH GIỚI good ↔ anomaly cho SCRATCH và DEPOSIT để Andy review.
Nguồn: box Andy GIỮ ở Stage 0 lô 1 + lô 2 (verify_v1 / v2) — có lớp Andy (đổi lớp → lớp Andy). Cỡ = box Andy (nếu sửa) / box máy, theo sợi 69,3 px.
Mỗi lớp: good — 6 box TO nhất (diện tích box) · anomaly — 6 box NHỎ nhất. → runs/ALN-EXP-140/ranh_gioi/ranh_gioi.html (ảnh nhúng, mã ứng viên).
    python experiments/ALN-EXP-140_…/chon_ranh_gioi.py
"""
import base64
import json
from pathlib import Path

import cv2
import numpy as np

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "runs/ALN-EXP-140/ranh_gioi"
KHO = ROOT / "data/raw/linevue"
SOI = 69.3
N = 6


def ung_vien():
    R = []
    for lo, vd in (("X113V1", "verify_v1"), ("X113V2", "verify_v2")):
        ds = {a["ma"]: a for a in json.loads((ROOT / "runs/STAGE1" / f"lo_{lo}" / "danh_sach.json").read_text(encoding="utf-8"))["anh"]}
        vf = json.loads((ROOT / "runs/ALN-EXP-113" / vd / "verify_ket_qua.json").read_text(encoding="utf-8"))["roi"]
        for ma, v in vf.items():
            for d in v["de_xuat"]:
                if d.get("qd") != "giu":
                    continue
                b = d["box"] or d["box_may"]
                R.append({"lo": lo, "id": d["id"], "path": ds[ma]["path"], "thu_muc": ds[ma]["thu_muc"], "video": ds[ma]["run"],
                          "lop": d.get("lop") or d["lop_may"], "box": b, "rong": min(b[2], b[3]) / SOI, "dai": max(b[2], b[3]) / SOI,
                          "dt": b[2] * b[3] / SOI ** 2})
    return R


def anh(r):
    im = cv2.imdecode(np.fromfile(str(KHO / r["path"]), np.uint8), cv2.IMREAD_COLOR)
    x, y, w, h = map(int, r["box"])
    m = 80
    c = im[max(0, y - m):y + h + m, max(0, x - m):x + w + m].copy()
    cv2.rectangle(c, (x - max(0, x - m), y - max(0, y - m)), (x - max(0, x - m) + w, y - max(0, y - m) + h), (0, 0, 255), 2)
    s = min(320 / c.shape[1], 360 / c.shape[0], 3.0)
    c = cv2.resize(c, None, fx=s, fy=s)
    toan = cv2.resize(im, (240, 135)); cv2.rectangle(toan, (int(x / 8), int(y / 8)), (int((x + w) / 8), int((y + h) / 8)), (0, 0, 255), 2)
    enc = lambda z: base64.b64encode(cv2.imencode(".jpg", z, [cv2.IMWRITE_JPEG_QUALITY, 85])[1]).decode()
    return enc(c), enc(toan)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    R = ung_vien()
    chon = []
    for lop in ("LONG_SCRATCH", "DEPOSIT"):
        g = sorted([r for r in R if r["lop"] == lop and r["thu_muc"] == "good"], key=lambda r: -r["dt"])[:N]
        a = sorted([r for r in R if r["lop"] == lop and r["thu_muc"] == "anomaly"], key=lambda r: r["dt"])[:N]
        for k, r in enumerate(g):
            chon.append({**r, "nhom": f"{lop} · good — vết TO nhất", "ma_uv": f"{lop[:2]}-G{k + 1}"})
        for k, r in enumerate(a):
            chon.append({**r, "nhom": f"{lop} · anomaly — vết NHỎ nhất", "ma_uv": f"{lop[:2]}-A{k + 1}"})
    h = ["<!doctype html><meta charset=utf-8><title>Ranh giới good ↔ anomaly</title><style>body{font-family:sans-serif;margin:16px;background:#fafafa}"
         ".o{display:inline-block;vertical-align:top;margin:6px;padding:6px;background:#fff;border:1px solid #ccc;width:330px}h2{margin-top:28px}"
         ".m{font-size:13px}</style><h1>EXP-140 — ứng viên gần ranh giới (Claude chọn, Andy review)</h1>"
         "<p>Nguồn: box Andy GIỮ ở Stage 0 lô 1 + lô 2, lớp theo Andy. Good: 6 box to nhất · Anomaly: 6 box nhỏ nhất. Khung đỏ = box. "
         "Andy trả lời: mã ứng viên nào <b>đúng ranh giới</b> / nào <b>sai lớp</b> / nào <b>bỏ</b>.</p>"]
    cur = None
    for r in chon:
        if r["nhom"] != cur:
            cur = r["nhom"]; n = sum(1 for z in R if z["lop"] == r["lop"] and z["thu_muc"] in cur.split(" · ")[1].split(" ")[0])
            h.append(f"<h2>{cur} <small>(chọn từ {n} box)</small></h2>")
        c, t = anh(r)
        h.append(f"<div class=o><b>{r['ma_uv']}</b> <span class=m>{r['id']} · {r['video']}</span><br><img src='data:image/jpeg;base64,{c}'><br>"
                 f"<img src='data:image/jpeg;base64,{t}'><div class=m>{Path(r['path']).name}<br>dài {r['dai']:.2f} · rộng {r['rong']:.2f} sợi · "
                 f"box {r['dt']:.2f} sợi²</div></div>")
    (OUT / "ranh_gioi.html").write_text("".join(h), encoding="utf-8")
    (OUT / "ung_vien.json").write_text(json.dumps(chon, ensure_ascii=False, indent=1), encoding="utf-8")
    from collections import Counter
    print("ứng viên:", Counter(r["nhom"] for r in chon), "→", OUT / "ranh_gioi.html")


if __name__ == "__main__":
    main()
