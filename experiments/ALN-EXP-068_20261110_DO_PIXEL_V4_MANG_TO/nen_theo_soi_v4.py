"""ALN-EXP-068 (QĐ 230) — đo pixel v4 = v3 (`nen_theo_soi_v3.py`, KHÔNG sửa) + 3 thay đổi:

1. NỀN 2 LƯỢT THEO SỢI LÀNH (thấy mảng to — EXP-067: vết chỉ ~1,5 % box deposit vì v3 lấy trung vị ±2,5 sợi dọc sợi → mảng dài
   hơn ~2,5 sợi thành "nền"):
   lượt 1 = nền v3 (trung vị chuỗi trung bình hàng theo (sợi, ngăn vị trí ngang f), cửa sổ ±2,5 sợi) → z1;
   lượt 2 = tính lại nền CHỈ từ pixel lành (|z1| < 2,0, ngoài khe), cửa sổ dọc sợi ±8 sợi; (sợi, ngăn) có < 10 pixel lành →
   MƯỢN chuỗi của các (sợi khác, cùng ngăn) có tâm ngang cách ≤ 2 sợi.
2. BỎ VẠCH TRÊN ĐƯỜNG KHE: vết tối dài / rộng ≥ 3 có ≥ 70 % pixel trong dải khe nới ±0,3 sợi VÀ rộng ≤ 0,5 sợi → bỏ.
   (Fork viết code: README ghi "bất kể bề rộng", nhưng test ảnh tổng hợp cho thấy mảng deposit to bị khe cắt thành DẢI rộng ~0,85
   sợi, dải này có 69–70 % pixel trong dải khe nới → luật "bất kể bề rộng" bỏ nhầm chính mảng deposit (2 / 3 dải). Thêm giới hạn
   rộng ≤ 0,5 sợi — khe rộng thật hẹp hơn nửa sợi. Cần Claude chính / Andy duyệt lệch này. Thay luật
   "rộng < 0,25 sợi" của EXP-065 §7.4 / EXP-067 vốn để lọt khe rộng). Đếm lại số vạch bỏ (`vach_khe_bo`).
3. NHÁNH VẾT MÀU — **v0.2 BỔ SUNG ĐỀ XUẤT** theo EXP-067 (deposit vàng / cam / trắng bị bỏ vì chỉ đo vết TỐI); Andy thấy hướng
   ở QĐ 230. Nền màu a*, b* tính cùng cách lượt 2 (theo sợi, pixel lành). Pixel MÀU ⇔ ΔE_ab sắc độ = √(Δa*² + Δb*²) ≥ 12
   HOẶC C*_px − C*_nền ≥ 8 (NGƯỠNG TẠM — Claude đặt, chưa chọn trên dữ liệu). Thành phần liên thông dài ≥ 0,15 sợi → vết
   loai "mau"; `ti_le_tuong_phan` = min(1, ΔE trung bình / 50) (để luật ≥ 0,30 hiện có ⇔ ΔE ≥ 15) + `do_lech_mau` = ΔE thô.
Thêm cho KHE / MÉP (Andy: trọng tâm): mỗi vết có `mep_soi` (khoảng cách nhỏ nhất tới mép mask, sợi) + `tren_khe` (tỉ lệ pixel
trong dải khe) — vết sát mép < 0,25 sợi CHỈ gắn cờ, không bỏ (luật bỏ dải mép T2-S15 nằm ở bên dùng).
Tăng tốc: nền tính theo nhóm (sợi, ngăn) bằng bincount + pandas rolling (v3 lặp mask cả khung cho mỗi nhóm × ngăn).
Chữ ký do(...) như V3.do; thêm tra_mang. CPU, 0 USD.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from PIL import Image
from scipy import ndimage as ndi

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
E65 = ROOT / "experiments/ALN-EXP-065_20261109_KHAO_SAT_TINH_HUONG_BE_MAT"
sys.path.insert(0, str(E65))
import nen_theo_soi_v3 as V3  # noqa: E402

V2 = V3.V2
PV = V3.PV
K = 2.0                  # ứng viên |z| ≥ K (như do_vet_box: V3.K = 2,0)
NGAN, L_SOI, MIN_DAI, HO = V3.NGAN, V3.L_SOI, V3.MIN_DAI, V3.HO
Z_LANH = 2.0             # lượt 2: pixel lành |z1| < 2,0
L_SOI_2 = 16.0           # lượt 2: cửa sổ ±8 sợi
MIN_LANH = 10
MUON_SOI = 2.0           # mượn nhóm cùng ngăn trong ±2 sợi ngang
KHE_NOI, KHE_TL, VACH_DR, VACH_RONG = 0.3, 0.70, 3.0, 0.5
MAU_DE, MAU_DC = 12.0, 8.0   # TẠM (Claude đặt)


def _khe_soi(G, soi):
    """Phần dò khe + đánh số sợi + vị trí ngang f — chép y hệt v3 (dòng 69–124) để không sửa v3."""
    r = V2.tim_khe(G, soi)
    if r is None:
        return None
    khe_x, rows, kc = r
    H, W = G.shape
    khe = np.zeros((H, W), bool)
    soi_id = np.full((H, W), -1, np.int64)
    f = np.full((H, W), np.nan, np.float32)
    for yy in range(H):
        s, sd = rows[yy]
        ks = sorted(khe_x.get(yy, []))
        if ks:
            them, r15 = [], max(2, int(0.15 * kc))
            xs_ = [k[0] for k in ks]
            moc = [xs_[0] - kc * i for i in range(1, 4)] + [xs_[-1] + kc * i for i in range(1, 4)]
            for xa, xb in zip(xs_[:-1], xs_[1:]):
                n_thieu = int(round((xb - xa) / kc)) - 1
                moc += [xa + kc * (i + 1) * (xb - xa) / (kc * (n_thieu + 1)) for i in range(max(0, n_thieu))]
            for p in moc:
                lo, hi = int(p - r15), int(p + r15) + 1
                if lo < 0 or hi > W:
                    continue
                q = lo + int(np.argmin(s[lo:hi]))
                if s[q] < -0.5 * sd and all(abs(q - x_) >= 0.6 * kc for x_ in xs_ + [t[0] for t in them]):
                    them.append((q, -1))
            ks = sorted(ks + them)
        tmax = int(0.25 * kc)
        for xx, _ in ks:
            khe[yy, xx] = True
            for d in (-1, 1):
                xa_nhat, ho = xx, 0
                for j in range(xx + d, xx + d * (tmax + 1), d):
                    if not (0 <= j < W):
                        break
                    if abs(s[j]) > 1.0 * sd:
                        xa_nhat, ho = j, 0
                    else:
                        ho += 1
                        if ho > HO:
                            break
                a_, b_ = sorted((xx, xa_nhat))
                khe[yy, a_:b_ + 1] = True
        for (xa, ia), (xb, ib) in zip(ks[:-1], ks[1:]):
            if xb - xa < 0.5 * kc or xb - xa > 1.6 * kc:
                continue
            seg = slice(xa, xb + 1)
            if ia < 0 or ib < 0:
                goc = [k for k in ks if k[1] >= 0]
                if not goc:
                    continue
                gx, gi = min(goc, key=lambda k: abs(k[0] - xa))
                ia, ib = gi, int(round((xa - gx) / kc))
                ia, ib = ia * 100 + 50, ib + 50
            soi_id[yy, seg] = ia * 10000 + ib
            f[yy, seg] = (np.arange(xa, xb + 1) - xa) / (xb - xa)
    return khe, soi_id, f, kc


def _nen_nhom(V, key, dung, H, win, khoa_x=None, soi=None, muon=False):
    """Nền theo nhóm key (sợi × ngăn): chuỗi trung bình hàng từ pixel `dung` → trung vị trượt cửa sổ `win` hàng.
    muon=True: nhóm có < MIN_LANH pixel dùng chuỗi gộp các nhóm cùng ngăn, tâm ngang cách ≤ MUON_SOI sợi.
    Trả mảng nền (NaN ngoài nhóm)."""
    out = np.full(V.shape, np.nan, np.float32)
    ys_all, xs_all = np.nonzero(key >= 0)
    k_all = key[ys_all, xs_all]
    uk, inv = np.unique(k_all, return_inverse=True)
    du = dung[ys_all, xs_all]
    v = V[ys_all, xs_all]
    chuoi, so, tam = {}, {}, {}
    for gi, g in enumerate(uk):
        sel = (inv == gi) & du
        so[g] = int(sel.sum())
        tam[g] = float(xs_all[inv == gi].mean())
        if so[g] == 0:
            continue
        s = np.bincount(ys_all[sel], v[sel], minlength=H)
        c = np.bincount(ys_all[sel], minlength=H)
        with np.errstate(invalid="ignore", divide="ignore"):
            chuoi[g] = np.where(c > 0, s / np.maximum(c, 1), np.nan)
    for gi, g in enumerate(uk):
        ch = chuoi.get(g)
        if muon and so[g] < MIN_LANH:
            ngan = g % NGAN
            ban = [h for h in chuoi if h != g and h % NGAN == ngan and so[h] >= MIN_LANH and abs(tam[h] - tam[g]) <= MUON_SOI * soi]
            if ban:
                ch = np.nanmean(np.vstack([chuoi[h] for h in ban]), axis=0)
        if ch is None:
            continue
        sm = pd.Series(ch).rolling(win, center=True, min_periods=1).median().to_numpy()
        m = inv == gi
        out[ys_all[m], xs_all[m]] = sm[ys_all[m]]
    return out


def do(ma_f, c, mask, out=None, ve_hinh=False, tra_mang=False, mau=True):
    soi = float(c["soi"])
    mk_full = mask
    if c.get("box") is None:
        ys, xs = np.nonzero(mk_full)
        c["box"] = [int(xs.min()), int(ys.min()), int(np.ptp(xs) + 1), int(np.ptp(ys) + 1)]
    x, y, w, h = c["box"]
    rgb = np.asarray(Image.open(PV.ANH / c["path"]).convert("RGB"))
    g = rgb.astype(np.float32).mean(2)
    Hh, Ww = g.shape
    m = int(round(1.5 * soi))
    x0, y0, x1, y1 = max(0, int(x) - m), max(0, int(y) - m), min(Ww, int(x + w) + m), min(Hh, int(y + h) + m)
    G = g[y0:y1, x0:x1]
    MK = mk_full[y0:y1, x0:x1]
    H, W = G.shape
    r = _khe_soi(G, soi)
    if r is None:
        return None
    khe, soi_id, f, kc = r
    ngan = np.clip((np.nan_to_num(f) * NGAN).astype(int), 0, NGAN - 1)
    key = np.where((soi_id >= 0) & MK, soi_id * NGAN + ngan, -1)
    vung = np.zeros((H, W), bool)
    vung[max(0, int(y) - y0):int(y + h) - y0, max(0, int(x) - x0):int(x + w) - x0] = True
    vung &= MK
    # lượt 1 (= v3)
    nen1 = _nen_nhom(G, key, ~khe, H, int(L_SOI * soi) | 1)
    co1 = ~np.isnan(nen1)
    rr1 = np.where(co1, G - np.nan_to_num(nen1), 0.0)
    ng1 = vung & ~khe & co1
    mad1 = 1.4826 * float(np.median(np.abs(rr1[ng1] - np.median(rr1[ng1])))) if ng1.any() else 1.0
    mad1 = mad1 or 1.0
    lanh = ~khe & co1 & (np.abs(rr1 / mad1) < Z_LANH)
    # lượt 2: sợi lành, ±8 sợi, mượn nhóm bên cạnh
    win2 = int(L_SOI_2 * soi) | 1
    nen = _nen_nhom(G, key, lanh, H, win2, soi=soi, muon=True)
    co_nen = ~np.isnan(nen)
    rr = np.where(co_nen, G - np.nan_to_num(nen), 0.0)
    ngoai = vung & ~khe & co_nen
    mad = 1.4826 * float(np.median(np.abs(rr[ngoai] - np.median(rr[ngoai])))) if ngoai.any() else 1.0
    mad = mad or 1.0
    z = rr / mad
    dkhe = ndi.binary_dilation(khe, iterations=max(1, int(KHE_NOI * soi)))
    dmep = ndi.distance_transform_edt(MK) / soi
    vet, vach_bo = [], 0

    def _them(loai, p, tl, extra=None):
        ys, xs = np.nonzero(p)
        tk = float(dkhe[p].mean())
        v = {"loai": loai, "tam_xy": [round(float(xs.mean() + x0), 1), round(float(ys.mean() + y0), 1)],
             "dai_soi": round((max(np.ptp(xs), np.ptp(ys)) + 1) / soi, 3), "z_tb": round(float(z[p].mean()), 2), "so_px": int(p.sum()),
             "ti_le_tuong_phan": round(float(tl), 3), "x": [int(xs.min() + x0), int(ys.min() + y0), int(np.ptp(xs) + 1), int(np.ptp(ys) + 1)],
             "tren_khe": round(tk, 3), "mep_soi": round(float(dmep[p].min()), 3)}
        if extra:
            v.update(extra)
        vet.append(v)

    for loai, mk in (("toi", (z <= -K) & ngoai), ("sang", (z >= K) & ngoai)):
        lab, n = ndi.label(mk)
        for i in range(1, n + 1):
            p = lab == i
            ys, xs = np.nonzero(p)
            dai, rong = max(np.ptp(xs), np.ptp(ys)) + 1, min(np.ptp(xs), np.ptp(ys)) + 1
            if dai < MIN_DAI * soi:
                continue
            if loai == "toi" and dai / max(rong, 1) >= VACH_DR and rong <= VACH_RONG * soi and dkhe[p].mean() >= KHE_TL:
                vach_bo += 1
                continue
            nn = float(nen[p].mean())
            tl = (nn - float(G[p].mean())) / nn if loai == "toi" else (float(G[p].mean()) - nn) / nn
            _them(loai, p, tl)
    if mau:
        import cv2
        lab_im = cv2.cvtColor(np.ascontiguousarray(rgb[y0:y1, x0:x1]), cv2.COLOR_RGB2LAB).astype(np.float32)
        A, B = lab_im[..., 1] - 128, lab_im[..., 2] - 128
        nA = _nen_nhom(A, key, lanh, H, win2, soi=soi, muon=True)
        nB = _nen_nhom(B, key, lanh, H, win2, soi=soi, muon=True)
        co_m = ~np.isnan(nA) & ~np.isnan(nB)
        dE = np.where(co_m, np.hypot(A - np.nan_to_num(nA), B - np.nan_to_num(nB)), 0.0)
        dC = np.where(co_m, np.hypot(A, B) - np.hypot(np.nan_to_num(nA), np.nan_to_num(nB)), 0.0)
        pm = ((dE >= MAU_DE) | (dC >= MAU_DC)) & vung & co_m
        lab, n = ndi.label(pm)
        for i in range(1, n + 1):
            p = lab == i
            ys, xs = np.nonzero(p)
            if max(np.ptp(xs), np.ptp(ys)) + 1 < MIN_DAI * soi:
                continue
            de = float(dE[p].mean())
            _them("mau", p, min(1.0, de / 50.0), {"do_lech_mau": round(de, 1), "dC": round(float(dC[p].mean()), 1)})
    toi = sorted([v for v in vet if v["loai"] == "toi"], key=lambda v: v["tam_xy"][1])
    for k_, v in enumerate(toi, 1):
        v["id"] = k_
    ket = {"ma_f": ma_f, "anh": str(c["path"]), "soi_px": soi, "phien_ban": "v4", "do_nham": round(mad, 2), "do_nham_luot1": round(mad1, 2),
           "ti_le_khe_vung": round(float(khe[vung].mean()), 3), "ti_le_co_nen_vung": round(float(co_nen[vung].mean()), 3),
           "so_vet_toi": len(toi), "so_vet_sang": sum(v["loai"] == "sang" for v in vet), "so_vet_mau": sum(v["loai"] == "mau" for v in vet),
           "vach_khe_bo": vach_bo, "vet_sat_mep_025": sum(v["mep_soi"] < 0.25 for v in vet), "vet": vet}
    if out:
        Path(out).mkdir(parents=True, exist_ok=True)
        (Path(out) / f"{ma_f}.json").write_text(json.dumps(ket, ensure_ascii=False, indent=1), encoding="utf-8")
    if tra_mang:
        return ket, {"G": G, "khe": khe, "vung": vung, "o0": (x0, y0), "nen": nen, "nen1": nen1, "soi_id": soi_id}
    return ket
