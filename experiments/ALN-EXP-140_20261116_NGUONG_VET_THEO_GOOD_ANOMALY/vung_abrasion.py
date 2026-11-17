"""Andy Tin #2147 / #2152: ứng viên VÙNG abrasion theo định nghĩa Sổ đặc tính V3 (ABRASION: "mài mòn làm SÁNG bề mặt · sáng + phá vân ·
đốm sáng không đều thành cụm → 1 box lớn trùm cụm"; âm: "sáng nhưng vân còn nguyên (coh ≥ 0,99) = loá").
Trên dải cáp: pixel SÁNG (L* > trung vị cột + k·MAD) → mật độ trong cửa sổ 1 × 1 sợi; độ đồng hướng vân cục bộ (tensor cấu trúc).
Vùng abrasion = mật độ sáng ≥ D và coh cục bộ < C (phá vân), gom thành phần, diện tích ≥ A sợi² → 1 box / cụm.
Kết hợp với box v3 (cạnh ≥ 88, chặn abrasion tối / nhỏ) → hình runs → RPT-049 figs/may_detect_lo2_v4.jpg. 0 USD, CPU.
    python experiments/ALN-EXP-140_…/vung_abrasion.py [D C A]
"""
import json
import sys
from collections import defaultdict
from pathlib import Path

import cv2
import numpy as np

ROOT = Path(__file__).resolve().parents[2]
R = ROOT / "runs"
KHO = ROOT / "data/raw/linevue"
SOI = 69.3
D_SANG, C_MAX, A_MIN = (float(x) for x in (sys.argv[1:4] if len(sys.argv) >= 4 else (0.13, 1.0, 2.0)))
LOC = "--v4" not in sys.argv                    # v5 (mặc định): lọc vùng chiếu sáng chung + mép cáp


def vung(im, cap):
    L = cv2.cvtColor(im, cv2.COLOR_BGR2LAB)[:, :, 0].astype(np.float32)
    g = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY).astype(np.float32)
    Lc = np.where(cap, L, np.nan)
    med = np.nanmedian(Lc, axis=0); mad = np.nanmedian(np.abs(Lc - med), axis=0) + 1e-3
    sang = (L > med + 2.0 * mad) & cap
    k = int(SOI) | 1
    kw = int(3 * SOI) | 1                                      # mật độ sáng trong cửa sổ 3 × 3 sợi (vùng, không vạch)
    dens = cv2.boxFilter(sang.astype(np.float32), -1, (kw, kw))
    gx, gy = cv2.Sobel(g, cv2.CV_32F, 1, 0), cv2.Sobel(g, cv2.CV_32F, 0, 1)
    jxx, jyy, jxy = (cv2.GaussianBlur(v, (0, 0), SOI / 3) for v in (gx * gx, gy * gy, gx * gy))
    coh = np.sqrt((jxx - jyy) ** 2 + 4 * jxy ** 2) / (jxx + jyy + 1e-6)
    m = (dens >= D_SANG) & (coh < C_MAX) & cap
    m = cv2.morphologyEx(m.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((k // 2, k // 2), np.uint8)) > 0
    n, lab, st, _ = cv2.connectedComponentsWithStats(m.astype(np.uint8), 8)
    out = [tuple(int(v) for v in s[:4]) for s in st[1:] if s[4] / SOI ** 2 >= A_MIN]
    if not LOC:
        return out
    # Andy Tin #2153 (v5): bỏ vùng chỉ là MẶT CÁP ĐƯỢC CHIẾU SÁNG (vùng sáng hơn cả cáp > +5 L* = loá / chiếu sáng, không phải đốm mài mòn)
    # và vùng sát MÉP cáp (≤ 0,15 sợi = viền phản sáng). Mài mòn = đốm sáng nổi trên nền KHÔNG sáng hơn chung.
    xs = np.nonzero(cap.any(0))[0]; Lmed = float(np.nanmedian(Lc))
    keep = []
    for x, y, w, h in out:
        mm = cap[y:y + h, x:x + w]
        dL = float(np.nanmean(L[y:y + h, x:x + w][mm])) - Lmed if mm.any() else 99
        canh = min(abs(x - xs.min()), abs(xs.max() - (x + w))) / SOI
        if dL <= 5 and canh > 0.15:
            keep.append((x, y, w, h))
    return keep


def main():
    lo = "X113V2"
    ds = sorted(json.loads((R / f"STAGE1/lo_{lo}/danh_sach.json").read_text(encoding="utf-8"))["anh"], key=lambda a: (a["thu_muc"] != "anomaly", a["ma"]))
    nh = json.loads((R / f"STAGE1/lo_{lo}/nhap.json").read_text(encoding="utf-8")); theo = defaultdict(list)
    for b in nh["box"]:
        theo[b["frame"]].append(b)
    vet = json.loads((R / f"ALN-EXP-140/vet_{lo}.json").read_text(encoding="utf-8"))["vet"]; B = defaultdict(list)
    for r in vet:
        B[r["box"]].append(r)
    MAU = {"LONG_SCRATCH": (0, 200, 255), "DEPOSIT": (60, 60, 230), "ABRASION": (230, 120, 30)}

    def lop3(big):
        lop = big["lop"]; L = big.get("d_L_tb") or 0; s = big.get("d_ti_sang") or 0
        if lop == "ABRASION" and not ((s >= 0.1 or L >= 3) and big["dt"] >= 0.1):
            return "DEPOSIT" if L <= -8 else "LONG_SCRATCH"
        return lop
    o, tong = [], 0
    for k_, a in enumerate(ds, 1):
        im = cv2.imdecode(np.fromfile(str(KHO / a["path"]), np.uint8), 1)
        q = R / f"STAGE1/lo_{lo}/dai_cap/mask/{a['ma']}.png"
        cap = (cv2.imread(str(q), 0) > 0) if q.exists() else np.ones(im.shape[:2], bool)
        cap = cv2.erode(cap.astype(np.uint8), np.ones((15, 15), np.uint8)) > 0
        ve = im.copy(); n = 0
        for i, b in enumerate(theo[a["ma"]]):
            vs = B.get(f"{a['ma']}#{i}", [])
            if not vs or max(r.get("d_canh") or 0 for r in vs) < 88:
                continue
            lop = lop3(max(vs, key=lambda r: r["dt"]))
            if lop == "ABRASION":
                continue                                   # abrasion lấy theo VÙNG (dưới), không theo vạch
            x1, y1, x2, y2 = map(int, b["points"]); cv2.rectangle(ve, (x1, y1), (x2, y2), MAU[lop], 5)
            cv2.putText(ve, lop[:4], (x1, max(30, y1 - 8)), cv2.FONT_HERSHEY_SIMPLEX, 1.4, MAU[lop], 4); n += 1
        for x, y, w, h in vung(im, cap):
            cv2.rectangle(ve, (x, y), (x + w, y + h), MAU["ABRASION"], 6)
            cv2.putText(ve, "ABRA", (x, max(30, y - 8)), cv2.FONT_HERSHEY_SIMPLEX, 1.4, MAU["ABRASION"], 4); n += 1; tong += 1
        g = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY).astype(float); col = np.abs(np.diff(cv2.GaussianBlur(g, (0, 0), 3).mean(0)))
        x0 = 650 + int(np.argmax(col[650:950])); x1_ = 1000 + int(np.argmax(col[1000:1250]))
        c = ve[:, max(0, x0 - 120):min(ve.shape[1], x1_ + 120)]; c = cv2.resize(c, (int(c.shape[1] * 520 / c.shape[0]), 520))
        t = np.full((560, 300, 3), 255, np.uint8); t[:520, :min(300, c.shape[1])] = c[:, :300]
        cv2.putText(t, f"{k_}. {a['thu_muc'].upper()} - {n} loi", (4, 548), cv2.FONT_HERSHEY_SIMPLEX, .55, (0, 0, 160) if a["thu_muc"] == "anomaly" else (0, 120, 0), 2)
        o.append(t)
    while len(o) % 10:
        o.append(np.full((560, 300, 3), 255, np.uint8))
    hd = np.full((40, 3000, 3), 255, np.uint8)
    cv2.putText(hd, f"{'v5' if LOC else 'v4'}: scratch/deposit nhu v3 + ABRASION theo VUNG (So: sang + pha van, cum -> 1 box) D{D_SANG} C{C_MAX} A{A_MIN}", (10, 28),
                cv2.FONT_HERSHEY_SIMPLEX, .8, (0, 0, 0), 2)
    p = ROOT / "docs/records/reports/ALN-RPT-049_20261117_KIEM_TRA_GOOD_ANOMALY_LINEVUE/figs" / ("may_detect_lo2_v5.jpg" if LOC else "may_detect_lo2_v4.jpg")
    cv2.imwrite(str(p), np.vstack([hd] + [np.hstack(o[i:i + 10]) for i in range(0, len(o), 10)]), [cv2.IMWRITE_JPEG_QUALITY, 85])
    print(p, "· vùng abrasion:", tong)


if __name__ == "__main__":
    main()
