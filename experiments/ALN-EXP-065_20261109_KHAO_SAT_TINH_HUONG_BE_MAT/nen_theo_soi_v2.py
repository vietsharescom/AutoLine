"""ALN-EXP-065 — đo pixel v2: khe theo TỪNG HÀNG (cách EXP-044 be_rong_soi) + nền theo VỊ TRÍ NGANG TRÊN SỢI (Andy "ok", phiên 32).

1. Mỗi hàng: trừ nền mượt (Gauss σ 20 px) → cực tiểu nổi (find_peaks, cách ≥ 0,6 khoảng khe, prominence ≥ 1 sd hàng).
2. Nối điểm khe giữa các hàng (lệch ≤ 3 px / hàng) thành ĐƯỜNG KHE; giữ đường dài ≥ 1 sợi và độ sâu trung vị ≥ ½ đường sâu nhất
   → vệt xước ngắn / nông không thành khe. Khe tự đi theo độ CONG (không dùng 1 góc chung — lỗi v1).
3. Pixel giữa 2 khe liền nhau trên hàng → (sợi = cặp đường khe, f = vị trí ngang 0…1).
4. NỀN = trung vị các pixel CÙNG SỢI, CÙNG f (20 ngăn), trong ±2,5 sợi theo hàng → "chính chỗ đó trên sợi lành".
5. CHE KHE = lõi tối + dải phản quang sát bên trên từng hàng (liền quanh khe khi |lệch hàng| > 1 sd, tối đa ±0,25 khoảng khe).
6. z = (ảnh − nền) ÷ độ nhám (MAD pixel ngoài khe trong vùng đo). Vết tối z ≤ −2,5 / sáng ≥ +2,5, ngoài khe, không lấp nối.
Kiểm F082: vết 1 (x 1074 · y 124) phải MẤT · đường mảnh x 1044 · y 124 GIỮ · cụm xước trái được bắt.
Chạy: python .../nen_theo_soi_v2.py F082 F023 → figs/pixel/<F>/v2_so_sanh.png · runs/ALN-EXP-065/pixel_v2/<F>.json. CPU, 0 USD.
"""
from __future__ import annotations

import json
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage as ndi
from scipy.ndimage import gaussian_filter1d
from scipy.signal import find_peaks

EXP = Path(__file__).resolve().parent
ROOT = EXP.parents[1]
sys.path.insert(0, str(EXP))
import pixel_vet as PV  # noqa: E402

K = 2.5
PROM = 1.2        # độ nổi khe theo sd CỤC BỘ (vòng 2)
SAU_TL = 0.35     # giữ đường khe có độ sâu trung vị ≥ 35 % đường sâu nhất
L_SOI = 5.0
NGAN = 20
MIN_DAI = 0.15


def tim_khe(G, soi):
    H, W = G.shape
    kc = soi * 1.05                                   # khoảng khe theo hàng ≈ sợi / cos(góc nhỏ)
    diem = []                                         # (y, x, độ sâu)
    rows = []
    for yy in range(H):
        s = gaussian_filter1d(G[yy], 1.5) - gaussian_filter1d(G[yy], 20)
        sd = float(s.std()) or 1.0
        # sd CỤC BỘ (cửa sổ 1 khoảng khe) — nửa tối của cáp có khe nông hơn
        sdl = np.sqrt(np.maximum(ndi.uniform_filter1d(s * s, int(kc)) - ndi.uniform_filter1d(s, int(kc)) ** 2, 1e-6))
        pk, pr = find_peaks(-s / sdl, distance=max(8, int(0.6 * kc)), prominence=PROM)
        rows.append((s, sd))
        for p, d in zip(pk, pr["prominences"]):
            diem.append((yy, int(p), float(d)))
    # nối thành đường: ảnh điểm → giãn ±3 px ngang, ±1 hàng → nhãn liên thông
    im = np.zeros((H, W), bool)
    sau = np.zeros((H, W), np.float32)
    for yy, xx, d in diem:
        im[yy, xx] = True
        sau[yy, xx] = d
    lab, n = ndi.label(ndi.binary_dilation(im, structure=np.ones((3, 7), bool)))
    duong = {}
    for i in range(1, n + 1):
        m = (lab == i) & im
        ys = np.nonzero(m)[0]
        if ys.size == 0 or np.ptp(ys) < soi:
            continue
        duong[i] = float(np.median(sau[m]))
    if not duong:
        return None
    nguong = SAU_TL * max(duong.values())
    giu = {i for i, d in duong.items() if d >= nguong}
    khe_x = defaultdict(list)                         # hàng → [(x, nhãn đường)]
    for yy, xx, _ in diem:
        i = lab[yy, xx]
        if i in giu:
            khe_x[yy].append((xx, i))
    return khe_x, rows, kc


def do(ma_f, c=None):
    """ma_f = mã ô F EXP-045, hoặc tên tuỳ ý kèm c = {"path": đường dẫn trong data/raw/linevue, "box": [x, y, w, h], "soi": px}."""
    c = c or PV.o_tu_ma(ma_f)
    soi = float(c["soi"])
    x, y, w, h = c["box"]
    g = np.asarray(Image.open(PV.ANH / c["path"]).convert("RGB")).astype(np.float32).mean(2)
    Hh, Ww = g.shape
    m = int(round(1.5 * soi))
    x0, y0, x1, y1 = max(0, int(x) - m), max(0, int(y) - m), min(Ww, int(x + w) + m), min(Hh, int(y + h) + m)
    G = g[y0:y1, x0:x1]
    H, W = G.shape
    r = tim_khe(G, soi)
    if r is None:
        print(ma_f, "không tìm được khe")
        return None
    khe_x, rows, kc = r
    khe = np.zeros((H, W), bool)
    soi_id = np.full((H, W), -1, np.int64)
    f = np.full((H, W), np.nan, np.float32)
    for yy in range(H):
        s, sd = rows[yy]
        ks = sorted(khe_x.get(yy, []))
        # BÙ khe hụt theo CHU KỲ: khoảng trống > 1,6 khe → dò cực tiểu s quanh vị trí dự đoán (±0,15 khe); thêm cả 2 đầu hàng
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
                # che LIỀN từ tâm khe tới điểm |lệch| > 1 sd XA NHẤT trong ±0,25 khoảng khe (gồm dải phản quang sát khe,
                # kể cả khi giữa lõi tối và dải sáng có đoạn chuyển tiếp lệch ít)
                xa_nhat = xx
                for j in range(xx + d, xx + d * (tmax + 1), d):
                    if not (0 <= j < W):
                        break
                    if abs(s[j]) > 1.0 * sd:
                        xa_nhat = j
                a_, b_ = sorted((xx, xa_nhat))
                khe[yy, a_:b_ + 1] = True
        for (xa, ia), (xb, ib) in zip(ks[:-1], ks[1:]):
            if xb - xa < 0.5 * kc or xb - xa > 1.6 * kc:
                continue
            seg = slice(xa, xb + 1)
            # khe bù không có nhãn đường → đặt mã sợi theo thứ tự trên hàng so với khe có nhãn gần nhất (ổn định giữa hàng)
            if ia < 0 or ib < 0:
                goc = [k for k in ks if k[1] >= 0]
                if not goc:
                    continue
                gx, gi = min(goc, key=lambda k: abs(k[0] - xa))
                ia, ib = gi, int(round((xa - gx) / kc))
                ia, ib = ia * 100 + 50, ib + 50
            soi_id[yy, seg] = ia * 10000 + ib
            f[yy, seg] = (np.arange(xa, xb + 1) - xa) / (xb - xa)
    # nền theo (sợi, ngăn f), trung vị ±2,5 sợi theo hàng
    nen = np.full((H, W), np.nan, np.float32)
    ngan = np.clip((np.nan_to_num(f) * NGAN).astype(int), 0, NGAN - 1)
    win = int(L_SOI * soi) | 1
    for sid in np.unique(soi_id[soi_id >= 0]):
        msk = soi_id == sid
        for b in range(NGAN):
            mb = msk & (ngan == b) & ~khe
            ys, xs = np.nonzero(mb)
            if ys.size < 10:
                continue
            chuoi = np.full(H, np.nan, np.float32)
            for yy in np.unique(ys):
                chuoi[yy] = float(np.mean(G[yy, xs[ys == yy]]))
            co = ~np.isnan(chuoi)
            idx = np.nonzero(co)[0]
            for yy in idx:
                lo, hi = max(0, yy - win // 2), min(H, yy + win // 2 + 1)
                v = chuoi[lo:hi]
                med = np.nanmedian(v)
                sel = msk[yy] & (ngan[yy] == b)
                nen[yy, sel] = med
    vung = np.zeros((H, W), bool)
    vung[int(y) - y0:int(y + h) - y0, int(x) - x0:int(x + w) - x0] = True
    co_nen = ~np.isnan(nen)
    rr = np.where(co_nen, G - np.nan_to_num(nen), 0.0)
    ngoai = vung & ~khe & co_nen
    mad = 1.4826 * float(np.median(np.abs(rr[ngoai] - np.median(rr[ngoai])))) or 1.0
    z = rr / mad
    vet = []
    for loai, mk in (("toi", (z <= -K) & ngoai), ("sang", (z >= K) & ngoai)):
        lab, n = ndi.label(mk)
        for i in range(1, n + 1):
            p = lab == i
            ys, xs = np.nonzero(p)
            dai = max(np.ptp(xs), np.ptp(ys)) + 1
            if dai < MIN_DAI * soi:
                continue
            vet.append({"loai": loai, "tam_xy": [round(float(xs.mean() + x0), 1), round(float(ys.mean() + y0), 1)],
                        "dai_soi": round(dai / soi, 3), "z_tb": round(float(z[p].mean()), 2), "so_px": int(p.sum()),
                        "x": [int(xs.min() + x0), int(ys.min() + y0), int(np.ptp(xs) + 1), int(np.ptp(ys) + 1)]})
    toi = sorted([v for v in vet if v["loai"] == "toi"], key=lambda v: v["tam_xy"][1])
    for k_, v in enumerate(toi, 1):
        v["id"] = k_
    kiem = {}
    if ma_f == "F082":
        for ten, (px, py) in {"vet1_bong_khe": (1074, 124), "duong_manh_andy": (1044, 124)}.items():
            yy, xx = py - y0, px - x0
            o = (slice(max(0, yy - 3), yy + 4), slice(max(0, xx - 2), xx + 3))
            kiem[ten] = {"trong_khe": bool(khe[o].any()), "co_vet_toi": bool(((z <= -K) & ngoai)[o].any()),
                         "z_min_ngoai_khe": round(float(np.where(ngoai[o], z[o], 0).min()), 2)}
    ket = {"ma_f": ma_f, "soi_px": soi, "do_nham": round(mad, 2), "ti_le_khe_vung": round(float(khe[vung].mean()), 3),
           "ti_le_co_nen_vung": round(float(co_nen[vung].mean()), 3), "so_vet_toi": len(toi),
           "so_vet_sang": len(vet) - len(toi), "kiem": kiem, "vet": vet}
    out = ROOT / "runs/ALN-EXP-065/pixel_v2"
    out.mkdir(parents=True, exist_ok=True)
    (out / f"{ma_f}.json").write_text(json.dumps(ket, ensure_ascii=False, indent=1), encoding="utf-8")
    ve(ma_f, G, nen, z, khe, vung, co_nen, toi, vet, (x0, y0), c, f)
    return ket


def ve(ma_f, G, nen, z, khe, vung, co_nen, toi, vet, o0, c, f):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    x0, y0 = o0
    fig, ax = plt.subplots(1, 5, figsize=(21, 11))
    ax[0].imshow(G, cmap="gray", vmin=0, vmax=255); ax[0].set_title("Ảnh gốc (xám)")
    ax[1].imshow(G, cmap="gray", vmin=0, vmax=255)
    ax[1].imshow(np.ma.masked_where(~khe, khe), cmap="autumn", alpha=0.6)
    ax[1].set_title("KHE theo từng hàng (cam)")
    ax[2].imshow(np.ma.masked_invalid(f), cmap="viridis"); ax[2].set_facecolor("0.6")
    ax[2].set_title("Vị trí ngang trên sợi f (0 → 1)\nxám = không xác định")
    ax[3].imshow(np.ma.masked_where(khe | ~co_nen, np.clip(z, -6, 6)), cmap="RdBu", vmin=-6, vmax=6); ax[3].set_facecolor("0.6")
    ax[3].set_title("z v2 (xám = khe / không có nền)\nđỏ tối · xanh sáng")
    ax[4].imshow(G, cmap="gray", vmin=0, vmax=255)
    for v in vet:
        bx, by, bw, bh = v["x"]
        ax[4].add_patch(plt.Rectangle((bx - x0, by - y0), bw, bh, fill=False, ec="red" if v["loai"] == "toi" else "deepskyblue", lw=1))
    for v in toi:
        ax[4].text(v["x"][0] - x0 + v["x"][2] + 2, v["x"][1] - y0 + 6, str(v["id"]), color="red", fontsize=7)
    ax[4].set_title(f"Vết v2: đỏ tối {len(toi)} · xanh sáng {len(vet) - len(toi)}")
    vb = np.argwhere(vung)
    for a in ax:
        a.add_patch(plt.Rectangle((vb[:, 1].min(), vb[:, 0].min()), np.ptp(vb[:, 1]), np.ptp(vb[:, 0]), fill=False, ec="lime", lw=0.8, ls=":"))
        a.set_xticks([]); a.set_yticks([])
    if ma_f == "F082":
        for a in (ax[0], ax[1], ax[4]):
            a.plot([1074 - x0], [124 - y0], "c+", ms=14, mew=2)
            a.plot([1044 - x0], [124 - y0], "m+", ms=14, mew=2)
        ax[0].set_xlabel("+ xanh = vết 1 (bóng khe — phải mất) · + tím = đường mảnh Andy (phải giữ)", fontsize=8)
    fig.suptitle(f"{ma_f} — đo pixel v2: khe theo từng hàng + nền theo vị trí ngang trên sợi (±2,5 sợi) · xanh lá chấm = vùng đo", fontsize=11)
    fig.tight_layout()
    d = EXP / "figs" / "pixel" / ma_f
    d.mkdir(parents=True, exist_ok=True)
    fig.savefig(d / "v2_so_sanh.png", dpi=95)


if __name__ == "__main__":
    for ma in sys.argv[1:] or ["F082", "F023"]:
        k = do(ma)
        if k:
            print(json.dumps({kk: vv for kk, vv in k.items() if kk != "vet"}, ensure_ascii=False))
