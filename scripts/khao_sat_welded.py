#!/usr/bin/env python3
"""Khảo sát WELDED LineVue — kim loại TAN CHẢY tràn bề mặt, sợi CHƯA đứt (Andy Tin #2837; Hydro: chảy ĐỨT sợi — giai đoạn 2, không dùng, QĐ 374).
CHỈ LINEVUE · 0 USD · EXPLORATORY. Mở rộng `vung_chay.py` (Tin #2697, 2 ảnh _49) lên 4 ảnh (_19 + _49) + đặc tính ÁNH SÁNG.

Ô vuông 1,5 sợi (bước ½) trong dải cáp (dải trung vị mask SAM cùng video, bỏ 10 % mép). Mỗi ô:
 ÁNH SÁNG   L_tb      L* trung bình
            trang     % pixel TRẮNG ĐỤC (sáng hơn nền median 41 px ≥ 10 L*, chroma ≤ 12)
            bong      % pixel CHÓI (L* ≥ 95) — kim loại chảy đông lại mờ ↔ sợi lành bóng
            mo        độ MỜ: tương phản mịn (|L − blur σ1|) ÷ tương phản thô (|L − blur σ4|) — mặt sần hạt mịn ↔ vân sợi thô
 BIẾN DẠNG  ranh      % pixel RÃNH tối dài theo hướng sợi (black-hat 7 px ≥ 8, thành phần dài ≥ 40 px) — rãnh giữa sợi bị LẤP
            nut       % pixel nứt tối mảnh NGẮN, không theo sợi (black-hat ≥ 8, thành phần < 40 px)
            nham      |Laplace| trung bình · coh đồng hướng vân · entropy hướng (18 ngăn)
Mỗi ẢNH: giá trị cực trị trên các ô (max hoặc min theo chiều lỗi). So: good CÙNG video (xác nhận lỗi) · thư mục lỗi khác (gọi tên).
Bỏ inspection_14 + vẽ mù (CA-061 / 062).

    python scripts/khao_sat_welded.py → runs/STAGE1/khao_sat_mau_andy/welded_v2/{o.csv, anh.csv, tom.json}
"""
import json
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import cv2
import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import khao_sat_deposit3 as K3  # noqa: E402
import khao_sat_mau_andy as MA  # noqa: E402
from kiem_k_mai_mon_theo_video import anh_ve_mu  # noqa: E402

KHO = ROOT / "data" / "raw" / "linevue"
OUT = ROOT / "runs" / "STAGE1" / "khao_sat_mau_andy" / "welded_v2"
O = K3.O
K7 = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7))
CHIEU = {"L_tb": 1, "trang": 1, "bong": -1, "mo": 1, "ranh": -1, "nut": 1, "nham": 1, "coh": -1, "entropy": 1}


def o_anh(arg):
    p, band, nhom = arg
    im = cv2.imdecode(np.fromfile(str(p), np.uint8), cv2.IMREAD_COLOR)
    lab = cv2.cvtColor(im.astype(np.float32) / 255, cv2.COLOR_BGR2Lab)
    L, a, b = lab[:, :, 0], lab[:, :, 1], lab[:, :, 2]
    nen = cv2.medianBlur(np.clip(L * 2.55, 0, 255).astype(np.uint8), 41).astype(np.float32) / 2.55
    trang = ((L - nen) >= 10) & (np.hypot(a, b) <= 12)
    bong = L >= 95
    Ls = cv2.GaussianBlur(L, (0, 0), 0.8)
    bh = (cv2.morphologyEx(Ls, cv2.MORPH_CLOSE, K7) - Ls) >= 8
    n, lb, st, _ = cv2.connectedComponentsWithStats(bh.astype(np.uint8), 8)
    dai = np.maximum(st[:, 2], st[:, 3]) >= 40
    dai[0] = False
    ranh = dai[lb] & bh
    nut = bh & ~ranh
    min_ = np.abs(L - cv2.GaussianBlur(L, (0, 0), 1))
    tho = np.abs(L - cv2.GaussianBlur(L, (0, 0), 4))
    hp = L - cv2.GaussianBlur(L, (0, 0), 3)
    gx, gy = cv2.Sobel(hp, cv2.CV_32F, 1, 0), cv2.Sobel(hp, cv2.CV_32F, 0, 1)
    e = gx ** 2 + gy ** 2
    ang = np.degrees(np.arctan2(gy, gx)) % 180
    lap = np.abs(cv2.Laplacian(Ls, cv2.CV_32F))
    H, W = L.shape
    x0, x1 = band
    c = int(0.10 * (x1 - x0))
    x0, x1 = x0 + c, x1 - c
    out = []
    for y in range(0, H - O + 1, O // 2):
        for x in range(x0, x1 - O + 1, O // 2):
            R = (slice(y, y + O), slice(x, x + O))
            h, _ = np.histogram(ang[R], bins=18, range=(0, 180), weights=e[R])
            pr = h / max(h.sum(), 1e-9)
            jxx, jyy, jxy = (gx * gx)[R].mean(), (gy * gy)[R].mean(), (gx * gy)[R].mean()
            out.append({"anh": p.name, "nhom": nhom, "video": MA.video(p.name), "x": x, "y": y,
                        "L_tb": float(L[R].mean()), "trang": float(trang[R].mean() * 100), "bong": float(bong[R].mean() * 100),
                        "mo": float(min_[R].mean() / (tho[R].mean() + 1e-6)), "ranh": float(ranh[R].mean() * 100),
                        "nut": float(nut[R].mean() * 100), "nham": float(lap[R].mean()),
                        "coh": float(np.sqrt((jxx - jyy) ** 2 + 4 * jxy ** 2) / (jxx + jyy + 1e-9)),
                        "entropy": float(-(pr * np.log(pr + 1e-12)).sum() / np.log(18)),
                        "b_p90": float(np.percentile(b[R], 90))})   # màu (Tin #2848: welded trắng xám ↔ mép cặn nâu)
    return out


def main() -> int:
    import pandas as pd
    mu = anh_ve_mu()
    ds = json.loads((K3.X140F / "danh_sach.json").read_text(encoding="utf-8"))["anh"]
    band = {}

    def bd(v):
        if v not in band:
            try:
                band[v] = K3.band_video(v, ds)
            except (ValueError, IndexError):
                band[v] = None
        return band[v]
    W_ = sorted((KHO / "anomaly" / "Welded").glob("*.jpg"))
    vids = {MA.video(p.name) for p in W_}
    viec = [(p, bd(MA.video(p.name)), "welded") for p in W_]
    viec += [(KHO / a["path"], bd(MA.video(a["path"])), "good") for a in ds
             if a["thu_muc"] == "good" and MA.video(a["path"]) in vids and Path(a["path"]).name not in mu]
    for d, nh in (("Deposit", "deposit"), ("Abrassion", "abrasion"), ("Abrasion 3", "abrasion"), ("Srcatch", "scratch"), ("Deposit 2", "bang_keo")):
        for p in sorted((KHO / "anomaly" / d).glob("*.jpg")):
            if "inspection_14" in p.name or p.name in mu or bd(MA.video(p.name)) is None:
                continue
            viec.append((p, bd(MA.video(p.name)), nh))
    with ProcessPoolExecutor() as ex:
        df = pd.DataFrame([r for rs in ex.map(o_anh, viec, chunksize=2) for r in rs])
    OUT.mkdir(parents=True, exist_ok=True)
    df.to_csv(OUT / "o.csv", index=False, encoding="utf-8")
    # mức ảnh: cực trị theo chiều lỗi
    agg = {k: ("max" if s > 0 else "min") for k, s in CHIEU.items()}
    A = df.groupby(["anh", "nhom", "video"]).agg(agg).reset_index()
    A.to_csv(OUT / "anh.csv", index=False, encoding="utf-8")
    Wd = A[A.nhom == "welded"]
    tom = {"so_anh": A.nhom.value_counts().to_dict(), "welded": Wd.round(3).to_dict("records"), "so_sanh": {}}
    for k, s in CHIEU.items():
        row = {"welded": [round(float(v), 2) for v in sorted(Wd[k])]}
        for nh in ("good", "deposit", "abrasion", "scratch", "bang_keo"):
            x = A[A.nhom == nh][k]
            if nh == "good":
                x = A[(A.nhom == "good") & A.video.isin(vids)][k]
            lim = Wd[k].min() if s > 0 else Wd[k].max()                 # ngưỡng = welded yếu nhất
            row[nh] = {"p50": round(float(x.median()), 2), "vuot_nguong_welded_yeu_nhat": f"{int((x >= lim).sum() if s > 0 else (x <= lim).sum())} / {len(x)}"}
        tom["so_sanh"][k] = row
    (OUT / "tom.json").write_text(json.dumps(tom, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(tom["so_anh"], ensure_ascii=False))
    for k, r in tom["so_sanh"].items():
        print(k, r)
    return 0


if __name__ == "__main__":
    sys.exit(main())
