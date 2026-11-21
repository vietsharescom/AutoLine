#!/usr/bin/env python3
"""Khảo sát MÀU SỢI + BỀ MẶT cáp toàn kho LineVue (Andy Tin #2665 — Y143-18: "rỗ hoá bề mặt cũ + 1 sợi biến màu").

Mỗi ảnh: dải cáp (cột có độ màu C* trung vị < 14) → đo
  nau_ti      tỉ lệ pixel NÂU trong cáp (a* ≥ 3, b* ≥ 8, 15 < L* < 80)
  nau_dai     chiều dài theo trục cáp của mảng nâu lớn nhất / chiều cao ảnh (sợi biến màu chạy dài)
  nau_a/b     a* / b* trung bình mảng nâu
  mat_L/C     L* / C* trung bình mặt cáp (không tính nâu)
  nham        |Laplace| trung bình (σ 0,8) — sần / xơ
  ro          chấm tối nhỏ / sợi² (tối hơn nền 15 × 15 ≥ 12 L*, 3–150 px, không dài) — rỗ
    python scripts/khao_sat_mau_soi.py   → runs/STAGE1/khao_sat_mau_soi/do.csv + tom_tat.json + hinh.png
"""
import json
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import cv2
import numpy as np

ROOT = Path(__file__).resolve().parent.parent
KHO = ROOT / "data" / "raw" / "linevue"
OUT = ROOT / "runs" / "STAGE1" / "khao_sat_mau_soi"
SOI_BANG = ROOT / "experiments" / "ALN-EXP-044_20261107_BE_RONG_SOI_LUAT_GOP_VET_DAI" / "soi_px.json"
SOI_CAP = {69.3: "A", 56.0: "B", 43.6: "C"}
MAU = "good/val_normal_old_old_video_1_k_655xxx_win_20240617_10_06_12_pro_unspecified_f00025920_000469.jpg"  # Y143-18


def dai_cap(lab: np.ndarray, c_max: float = 14.0, rong_min: int = 60):
    """Dải cáp = dải cột có độ màu C* trung vị thấp, rộng ≥ rong_min, GẦN GIỮA ẢNH NHẤT
    (Tin #2669: Y143-18 có 3 dải xám — chọn dải rộng nhất lấy nhầm vật bên phải)."""
    C = np.hypot(lab[:, :, 1], lab[:, :, 2])
    ok = np.convolve(np.median(C, 0), np.ones(9) / 9, "same") < c_max
    dai, s0, cur = [], 0, 0
    for x, o in enumerate(list(ok) + [False]):
        if o:
            s0, cur = (x, 1) if cur == 0 else (s0, cur + 1)
        else:
            if cur >= rong_min:
                dai.append((s0, s0 + cur))
            cur = 0
    if not dai:
        return None
    giua = lab.shape[1] / 2
    return min(dai, key=lambda d: abs((d[0] + d[1]) / 2 - giua))


def loai_cap(ten: str, rong: int, bang: dict) -> str:
    for v, x in bang.items():
        if v in ten:
            return SOI_CAP.get(x["soi_px"], "?")
    return "C" if rong < 170 else ("A" if rong < 380 else "B")


def do(p: Path, bang: dict) -> dict:
    bgr = cv2.imread(str(p))
    lab = cv2.cvtColor(bgr.astype(np.float32) / 255, cv2.COLOR_BGR2Lab)
    rel = p.relative_to(KHO).as_posix()
    dc = dai_cap(lab)
    if dc is None:
        return {"anh": rel, "thu_muc": rel.split("/")[0], "cap": None}
    x0, x1 = dc
    S = lab[:, x0:x1]
    L, a, b = S[:, :, 0], S[:, :, 1], S[:, :, 2]
    nau = (a >= 2) & (b >= 6) & (L > 15) & (L < 80)   # Y143-18 sợi nâu a* +3,9 / b* +18,3; mặt cáp −7,0 / −3,2
    n, lb, st, _ = cv2.connectedComponentsWithStats(nau.astype(np.uint8), 8)
    lon = int(np.argmax(st[1:, cv2.CC_STAT_AREA])) + 1 if n > 1 else 0
    nau_dai = float(st[lon, cv2.CC_STAT_HEIGHT]) / lab.shape[0] if lon else 0.0
    nau_hang = float((nau.sum(1) >= 8).mean())  # tỉ lệ hàng ảnh có ≥ 8 px nâu — chiều dài sợi nâu, không bị đứt mảng
    mat = ~nau
    lap = np.abs(cv2.Laplacian(cv2.GaussianBlur(L, (0, 0), 0.8), cv2.CV_32F))
    L8 = np.clip(L * 2.55, 0, 255).astype(np.uint8)
    nen = cv2.medianBlur(L8, 15).astype(np.float32) / 2.55
    toi = ((nen - L) >= 12).astype(np.uint8)
    m, lb2, st2, _ = cv2.connectedComponentsWithStats(toi, 8)
    ro = sum(1 for i in range(1, m) if 3 <= st2[i, 4] <= 150 and max(st2[i, 2], st2[i, 3]) <= 25)
    cap = loai_cap(rel, x1 - x0, bang)
    soi = {"A": 69.3, "B": 56.0, "C": 43.6}.get(cap, 69.3)
    return {"anh": rel, "thu_muc": rel.split("/")[0], "cap": cap, "rong_cap": int(x1 - x0),
            "nau_ti": round(float(nau.mean()), 4), "nau_dai": round(nau_dai, 3), "nau_hang": round(nau_hang, 3),
            "nau_a": round(float(a[nau].mean()), 2) if nau.any() else None, "nau_b": round(float(b[nau].mean()), 2) if nau.any() else None,
            "mat_L": round(float(L[mat].mean()), 2), "mat_C": round(float(np.hypot(a, b)[mat].mean()), 2),
            "nham": round(float(lap.mean()), 3), "ro": round(ro / (L.size / soi ** 2), 2)}


def _mot(p):
    return do(p, json.loads(SOI_BANG.read_text(encoding="utf-8"))["video"])


def main():
    import pandas as pd
    ds = sorted(KHO.glob("good/*.jpg")) + sorted(KHO.glob("anomaly/*.jpg"))
    with ProcessPoolExecutor() as ex:
        rows = list(ex.map(_mot, ds, chunksize=16))
    OUT.mkdir(parents=True, exist_ok=True)
    df = pd.DataFrame(rows)
    df.to_csv(OUT / "do.csv", index=False, encoding="utf-8")
    ok = df[df.cap.notna()]
    mau = df[df.anh == MAU].iloc[0].to_dict()
    tt = {"so_anh": len(df), "khong_thay_cap": int(df.cap.isna().sum()), "mau_Y143_18": mau, "phan_vi_mau": {}, "theo_cap": {}}
    for k in ("nau_ti", "nau_dai", "mat_L", "mat_C", "nham", "ro"):
        tt["phan_vi_mau"][k] = {"toan_kho": round(float((ok[k] < mau[k]).mean() * 100), 1),
                                "cung_cap": round(float((ok[ok.cap == mau["cap"]][k] < mau[k]).mean() * 100), 1)}
    for (c, t), g in ok.groupby(["cap", "thu_muc"]):
        tt["theo_cap"][f"{c}/{t}"] = {"n": len(g), **{k: [round(float(g[k].quantile(q)), 3) for q in (0.5, 0.9, 0.99)]
                                                      for k in ("nau_ti", "nau_dai", "mat_C", "nham", "ro")}}
    (OUT / "tom_tat.json").write_text(json.dumps(tt, ensure_ascii=False, indent=1, default=str), encoding="utf-8")
    print(json.dumps(tt, ensure_ascii=False, indent=1, default=str))
    return 0


if __name__ == "__main__":
    sys.exit(main())
