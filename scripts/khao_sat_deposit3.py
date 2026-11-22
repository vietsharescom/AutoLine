#!/usr/bin/env python3
"""Khảo sát `anomaly/Deposit 3` — deposit SỦI BỌT từ bên trong (overheat, kim loại sủi bọt) (Andy Tin #2834). CHỈ LINEVUE · 0 USD · EXPLORATORY.

Thư mục 4 ảnh: 3 ảnh inspection_14 = GOLD → BỎ, không đọc / không hiện (CA-061 / 062) → còn 1 ảnh inspection_04.
1 ảnh không đủ thống kê cấp ảnh → đo CẤP Ô: ô vuông 1,5 sợi (bước ½ ô) trong dải cáp (dải trung vị mask SAM cùng video, bỏ 10 % mép),
so mọi ô của ảnh good CÙNG video (inspection_04). Mỗi ô:
  trang   % pixel TRẮNG ĐỤC: sáng hơn nền median 41 px ≥ 10 L* và chroma ≤ 12 (bọt kim loại trắng)
  ham     % pixel LỖ TỐI nhỏ: black-hat 9 px ≥ 12 L* (bọt vỡ / rỗ)
  cap     số cặp đốm trắng + lỗ tối cách ≤ 8 px / ô (bọt nổi + bóng)
  min_bong  độ BÓNG mịn: % pixel sáng nhất (≥ p99 good) trong pixel trắng — sủi bọt MỜ (QĐ 258 f) ↔ mài mòn BÓNG
  coh     nhất quán hướng vân trong ô (vân sợi bị phá)

    python scripts/khao_sat_deposit3.py → runs/STAGE1/khao_sat_mau_andy/deposit3_soi_bot/{o.csv, tom.json, hinh.jpg}
"""
import json
import sys
from pathlib import Path

import cv2
import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import khao_sat_mau_andy as MA  # noqa: E402

KHO = ROOT / "data" / "raw" / "linevue"
X140F = ROOT / "runs" / "STAGE1" / "lo_X140F"
OUT = ROOT / "runs" / "STAGE1" / "khao_sat_mau_andy" / "deposit3_soi_bot"
SOI = MA.SOI
O = int(1.5 * SOI)
GOLD = "inspection_14"


def band_video(v, ds):
    xs = []
    for a in ds:
        if MA.video(a["path"]) == v:
            mk = cv2.imread(str(X140F / "dai_cap" / "mask" / f"{a['ma']}.png"), 0)
            if mk is not None:
                c = np.where((mk > 0).mean(0) > 0.5)[0]
                if len(c):
                    xs.append((c.min(), c.max()))
    return int(np.median([x[0] for x in xs])), int(np.median([x[1] for x in xs]))


def o_cua(p, band):
    im = cv2.imdecode(np.fromfile(str(p), np.uint8), cv2.IMREAD_COLOR)
    lab = cv2.cvtColor(im.astype(np.float32) / 255, cv2.COLOR_BGR2Lab)
    L, a, b = lab[:, :, 0], lab[:, :, 1], lab[:, :, 2]
    L8 = np.clip(L * 2.55, 0, 255).astype(np.uint8)
    nen = cv2.medianBlur(L8, 41).astype(np.float32) / 2.55
    trang = ((L - nen) >= 10) & (np.hypot(a, b) <= 12)
    bh = cv2.morphologyEx(L, cv2.MORPH_BLACKHAT, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9)))
    ham = bh >= 12
    ham_d = cv2.dilate(ham.astype(np.uint8), np.ones((17, 17), np.uint8)).astype(bool)   # lỗ tối trong 8 px
    n, lb, st, _ = cv2.connectedComponentsWithStats(trang.astype(np.uint8), 8)
    # TRẮNG TRÒN: thành phần trắng ≥ 15 px, không dài mảnh (trục phụ / trục chính ≥ 0,4) — bọt tròn ↔ vệt chói dọc sợi
    tron = np.zeros(n, bool)
    for i in range(1, n):
        if st[i, 4] >= 15:
            ys_, xs_ = np.nonzero(lb[st[i, 1]:st[i, 1] + st[i, 3], st[i, 0]:st[i, 0] + st[i, 2]] == i)
            ev = np.linalg.eigvalsh(np.cov(np.vstack([xs_, ys_]).astype(float)) + 1e-6 * np.eye(2))
            tron[i] = np.sqrt(ev[0] / ev[1]) >= 0.4
    trang_tron = tron[lb] & trang
    gx, gy = cv2.Sobel(L, cv2.CV_32F, 1, 0, ksize=3), cv2.Sobel(L, cv2.CV_32F, 0, 1, ksize=3)
    H, W = L.shape
    x0, x1 = band
    c = int(0.10 * (x1 - x0))
    x0, x1 = x0 + c, x1 - c
    rows = []
    for y in range(0, H - O + 1, O // 2):
        for x in range(x0, x1 - O + 1, O // 2):
            s = (slice(y, y + O), slice(x, x + O))
            ids = np.unique(lb[s][trang[s]])
            cap = sum(1 for i in ids if i and st[i, 4] >= 4 and (ham_d[s] & (lb[s] == i)).any())
            jxx, jyy, jxy = (gx[s] ** 2).mean(), (gy[s] ** 2).mean(), (gx[s] * gy[s]).mean()
            rows.append({"x": x, "y": y, "trang": float(trang[s].mean() * 100), "tron": float(trang_tron[s].mean() * 100), "ham": float(ham[s].mean() * 100), "cap": cap,
                         "L_trang_p90": float(np.percentile(L[s][trang[s]], 90)) if trang[s].sum() > 20 else 0.0,
                         "coh": float(np.sqrt((jxx - jyy) ** 2 + 4 * jxy ** 2) / (jxx + jyy + 1e-6))})
    return im, rows


def main() -> int:
    import pandas as pd
    vdir = KHO / "anomaly" / "Deposit 3"
    tat_ca = sorted(p.name for p in vdir.glob("*.jpg"))
    V = [t for t in tat_ca if GOLD not in t]            # CA-061 / 062: bỏ Gold _14 trước khi đọc
    ds = json.loads((X140F / "danh_sach.json").read_text(encoding="utf-8"))["anh"]
    import yaml
    ds_mau = yaml.safe_load((ROOT / "configs" / "mau_andy_v0.yaml").read_text(encoding="utf-8"))["nhom"]
    bo = set().union(*[set(v["anh"]) for v in ds_mau.values()])
    out = []
    for v in sorted({MA.video(t) for t in V}):
        band = band_video(v, ds)
        for t in [t for t in V if MA.video(t) == v]:
            im, r = o_cua(vdir / t, band)
            out += [x | {"anh": t, "nhom": "V"} for x in r]
        for a in ds:
            if a["thu_muc"] == "good" and MA.video(a["path"]) == v and Path(a["path"]).name not in bo:
                _, r = o_cua(KHO / a["path"], band)
                out += [x | {"anh": Path(a["path"]).name, "nhom": "R"} for x in r]
    df = pd.DataFrame(out)
    OUT.mkdir(parents=True, exist_ok=True)
    df.to_csv(OUT / "o.csv", index=False, encoding="utf-8")
    R, Vd = df[df.nhom == "R"], df[df.nhom == "V"]
    tom = {"anh_bo_gold_14": len(tat_ca) - len(V), "anh_dung": V, "o_V": len(Vd), "o_good": len(R), "anh_good": int(R.anh.nunique()),
           "good_p99": {k: round(float(R[k].quantile(0.99)), 2) for k in ("trang", "tron", "ham", "cap", "coh")},
           "good_max": {k: round(float(R[k].max()), 2) for k in ("trang", "tron", "ham", "cap")}, "good_coh_min": round(float(R.coh.min()), 3),
           "V_top5_trang": Vd.sort_values("trang", ascending=False).head(5)[["x", "y", "trang", "tron", "ham", "cap", "L_trang_p90", "coh"]].round(2).to_dict("records")}
    (OUT / "tom.json").write_text(json.dumps(tom, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(tom, ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
