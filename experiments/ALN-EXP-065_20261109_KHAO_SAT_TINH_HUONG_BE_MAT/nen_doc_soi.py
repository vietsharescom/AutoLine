"""ALN-EXP-065 — đo pixel v1: CHE KHE SỢI + NỀN DỌC SỢI (sửa CA-040; Andy phiên 32 "thử").

Khác pixel_vet.py (v0, ô vuông 35 px, không che khe):
1. Hướng sợi θ = structure tensor (như v0).
2. NỀN DỌC SỢI: trung vị trên ĐOẠN THẲNG dài L = 5 sợi chạy theo hướng sợi (footprint đường thẳng) → mỗi pixel so với chính
   sợi đó đoạn trên / dưới; vết ngắn hơn ½ L không kéo được nền.
3. KHE SỢI: trung bình dọc sợi (cùng đoạn L) rồi so với trung vị NGANG 1 sợi → khe = đường tối dài suốt, vẫn tối sau khi
   lấy trung bình dọc; vết ngắn bị pha loãng. Nới khe ±2 px. Pixel trong khe không bao giờ là vết.
4. Độ nhám = MAD của (ảnh − nền) trên pixel NGOÀI khe trong vùng đo. z = lệch ÷ độ nhám. Vết tối z ≤ −2,5 · vết sáng z ≥ +2,5,
   bỏ pixel trong khe, KHÔNG lấp nối (bỏ bước closing của v0 — nó nối vết vào khe).
Kiểm (hẹn với Andy): F082 vết 1 (x 1074 · y 124, bóng khe) phải MẤT · cụm xước trái được bắt · đường mảnh x 1044 · y 124 GIỮ.
Chạy: python .../nen_doc_soi.py F082 F023 → figs/pixel/<F>/v1_so_sanh.png + runs/ALN-EXP-065/pixel_v1/<F>.json. CPU, 0 USD.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage as ndi

EXP = Path(__file__).resolve().parent
ROOT = EXP.parents[1]
sys.path.insert(0, str(EXP))
import pixel_vet as PV  # noqa: E402

L_SOI = 5.0       # đoạn nền dọc sợi (sợi)
K = 2.5           # ngưỡng z (TẠM, Claude đặt — chưa kiểm)
K_KHE = 3.0       # khe: tối hơn trung vị ngang ≥ 3 lần độ nhám, sau khi lấy trung bình dọc sợi
NOI_KHE = 2       # px
MIN_DAI = 0.15    # sợi


def footprint_duong(L, goc_doc):
    """Đoạn thẳng dài L px, lệch goc_doc (rad) so với trục đứng."""
    n = int(L) | 1
    t = np.linspace(-L / 2, L / 2, n * 2)
    xs, ys = np.round(t * np.sin(goc_doc)).astype(int), np.round(t * np.cos(goc_doc)).astype(int)
    w, h = xs.max() - xs.min() + 1, ys.max() - ys.min() + 1
    fp = np.zeros((h | 1, w | 1), bool)
    fp[ys - ys.min(), xs - xs.min()] = True
    return fp


def goc_khe(G, soi):
    """Dò góc KHE (không dùng structure tensor — bị vệt xước gần đứng kéo lệch): thử −35…+35°, chọn góc mà trung bình
    dọc đoạn L có phương sai lớn nhất (khe thẳng hàng → tương phản cao). Làm trên ảnh thu ¼ cho nhanh, tinh chỉnh 0,5°."""
    k = 4
    g4 = G[::k, ::k]
    L4 = L_SOI * soi / k

    def diem(a):
        fp = footprint_duong(L4, np.radians(a)).astype(np.float32)
        return float(ndi.correlate(g4, fp / fp.sum(), mode="reflect").var())
    tho = max(range(-35, 36), key=diem)
    tinh = max(np.arange(tho - 1, tho + 1.01, 0.5), key=diem)
    return float(np.radians(tinh))


def mat_khe(G, a, soi):
    """Khe theo MẶT CẮT NGANG sợi: s = x·cos a − y·sin a (vuông góc hướng sợi). P(s) = trung vị độ sáng theo s.
    Khe = cực tiểu SÂU NHẤT mỗi chu kỳ ~1 sợi (độ sâu ≥ ½ cực tiểu sâu nhất) — đường mảnh trong lòng sợi nông hơn → giữ.
    Mỗi khe che dải LIỀN quanh cực tiểu khi |P − mức sợi| > ngưỡng (gồm lõi tối + dải phản quang sát bên), tối đa ±0,25 sợi."""
    H, W = G.shape
    yy, xx = np.mgrid[0:H, 0:W]
    s = np.round(xx * np.cos(a) - yy * np.sin(a)).astype(int)
    s -= s.min()
    n = s.max() + 1
    P = np.array([np.median(G[s == i]) if (s == i).any() else np.nan for i in range(n)])
    P = np.where(np.isnan(P), np.nanmedian(P), P)
    Ps = ndi.uniform_filter1d(P, 3)
    chu_ky = soi * np.cos(a)
    muc = ndi.median_filter(Ps, size=int(chu_ky) | 1, mode="nearest")      # mức sợi quanh đó
    dev = Ps - muc
    mad = 1.4826 * float(np.median(np.abs(dev - np.median(dev)))) or 1.0
    # cực tiểu cục bộ
    cuc = [i for i in range(1, n - 1) if dev[i] <= dev[i - 1] and dev[i] <= dev[i + 1] and dev[i] < -2 * mad]
    if not cuc:
        return np.zeros_like(G, bool)
    sau = max(-dev[i] for i in cuc)
    cuc = [i for i in cuc if -dev[i] >= 0.5 * sau]
    # giữ 1 cực tiểu sâu nhất trong mỗi cửa sổ 0,6 chu kỳ
    giu = []
    for i in sorted(cuc, key=lambda i: dev[i]):
        if all(abs(i - j) >= 0.6 * chu_ky for j in giu):
            giu.append(i)
    band = np.zeros(n, bool)
    tmax = int(0.25 * soi)
    for i in giu:
        band[i] = True
        for d in (-1, 1):
            j = i + d
            while 0 <= j < n and abs(j - i) <= tmax and abs(dev[j]) > 1.5 * mad:
                band[j] = True
                j += d
    return band[s]


def do(ma_f):
    c = PV.o_tu_ma(ma_f)
    soi = float(c["soi"])
    x, y, w, h = c["box"]
    g = np.asarray(Image.open(PV.ANH / c["path"]).convert("RGB")).astype(np.float32).mean(2)
    H, W = g.shape
    m = int(round(1.0 * soi))
    x0, y0, x1, y1 = max(0, int(x) - m), max(0, int(y) - m), min(W, int(x + w) + m), min(H, int(y + h) + m)
    G = g[y0:y1, x0:x1]
    # hướng sợi: structure tensor (PV) cho góc của vân → lệch so trục đứng
    lech = goc_khe(G, soi)                               # 0 = đứng
    fp = footprint_duong(L_SOI * soi, lech)
    nen = ndi.median_filter(G, footprint=fp, mode="reflect")
    r = G - nen
    vung = np.zeros_like(G, bool)
    vung[int(y) - y0:int(y + h) - y0, int(x) - x0:int(x + w) - x0] = True
    khe = mat_khe(G, lech, soi)
    ngoai = vung & ~khe
    mad = 1.4826 * float(np.median(np.abs(r[ngoai] - np.median(r[ngoai])))) or 1.0
    z = r / mad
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
                        "x": [int(xs.min() + x0), int(ys.min() + y0), int(np.ptp(xs) + 1), int(np.ptp(ys) + 1)], "_lab": (loai, i)})
    toi = [v for v in vet if v["loai"] == "toi"]
    toi.sort(key=lambda v: v["tam_xy"][1])
    for k, v in enumerate(toi, 1):
        v["id"] = k
    # 3 điểm kiểm (chỉ F082)
    kiem = {}
    if ma_f == "F082":
        for ten, (px, py) in {"vet1_bong_khe": (1074, 124), "duong_manh_andy": (1044, 124)}.items():
            yy, xx = py - y0, px - x0
            o = (slice(max(0, yy - 3), yy + 4), slice(max(0, xx - 3), xx + 4))
            kiem[ten] = {"trong_khe": bool(khe[o].any()), "co_vet_toi": bool(((z <= -K) & ngoai)[o].any()),
                         "z_min": round(float(z[o].min()), 2)}
    ket = {"ma_f": ma_f, "anh": c["path"], "soi_px": soi, "lech_doc_do": round(float(np.degrees(lech)), 1),
           "do_nham_ngoai_khe": round(mad, 2), "ti_le_khe": round(float(khe[vung].mean()), 3),
           "so_vet_toi": len(toi), "so_vet_sang": sum(v["loai"] == "sang" for v in vet), "kiem": kiem,
           "vet": [{k: v for k, v in e.items() if k != "_lab"} for e in vet],
           "tham_so": {"L_soi": L_SOI, "K": K, "K_khe": K_KHE, "noi_khe_px": NOI_KHE}}
    out = ROOT / "runs/ALN-EXP-065/pixel_v1"
    out.mkdir(parents=True, exist_ok=True)
    (out / f"{ma_f}.json").write_text(json.dumps(ket, ensure_ascii=False, indent=1), encoding="utf-8")
    ve(ma_f, G, nen, z, khe, vung, toi, vet, (x0, y0), c)
    return ket


def ve(ma_f, G, nen, z, khe, vung, toi, vet, o0, c):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    x0, y0 = o0
    cu = json.loads((ROOT / f"runs/ALN-EXP-065/pixel/{ma_f}.json").read_text(encoding="utf-8")) if (ROOT / f"runs/ALN-EXP-065/pixel/{ma_f}.json").exists() else None
    fig, ax = plt.subplots(1, 5, figsize=(20, 11))
    ax[0].imshow(G, cmap="gray", vmin=0, vmax=255); ax[0].set_title("Ảnh gốc (xám)")
    ax[1].imshow(G, cmap="gray", vmin=0, vmax=255)
    ax[1].imshow(np.ma.masked_where(~khe, khe), cmap="autumn", alpha=0.55)
    ax[1].set_title("KHE SỢI bị che (cam)")
    ax[2].imshow(nen, cmap="gray", vmin=0, vmax=255); ax[2].set_title("Nền DỌC SỢI\n(trung vị đoạn 5 sợi theo hướng sợi)")
    zz = np.ma.masked_where(khe, np.clip(z, -6, 6))
    ax[3].imshow(zz, cmap="RdBu", vmin=-6, vmax=6); ax[3].set_facecolor("0.6")
    ax[3].set_title("z mới (xám = khe đã che)\nđỏ tối · xanh sáng")
    ax[4].imshow(G, cmap="gray", vmin=0, vmax=255)
    for v in vet:
        bx, by, bw, bh = v["x"]
        col = "red" if v["loai"] == "toi" else "deepskyblue"
        ax[4].add_patch(plt.Rectangle((bx - x0, by - y0), bw, bh, fill=False, ec=col, lw=1))
    for v in toi:
        ax[4].text(v["x"][0] - x0 + v["x"][2] + 2, v["x"][1] - y0 + 6, str(v["id"]), color="red", fontsize=7)
    if cu:
        for v in cu["vet"]:
            bx, by, bw, bh = v["x"]
            ax[4].add_patch(plt.Rectangle((bx - x0, by - y0), bw, bh, fill=False, ec="yellow", lw=0.6, ls="--"))
    ax[4].set_title(f"Vết MỚI: đỏ tối {len(toi)} · xanh sáng {len(vet) - len(toi)}\nvàng đứt = vết CŨ v0 ({len(cu['vet']) if cu else '-'})")
    vb = np.argwhere(vung)
    for a in ax:
        a.add_patch(plt.Rectangle((vb[:, 1].min(), vb[:, 0].min()), np.ptp(vb[:, 1]), np.ptp(vb[:, 0]), fill=False, ec="lime", lw=0.8, ls=":"))
        a.set_xticks([]); a.set_yticks([])
    if ma_f == "F082":
        for a in (ax[0], ax[4]):
            a.plot([1074 - x0], [124 - y0], "c+", ms=14, mew=2)
            a.plot([1044 - x0], [124 - y0], "m+", ms=14, mew=2)
        ax[0].set_xlabel("+ xanh = vết 1 cũ (bóng khe) · + tím = đường mảnh Andy khoanh", fontsize=8)
    fig.suptitle(f"{ma_f} — đo pixel v1: che khe + nền dọc sợi (xanh lá chấm = vùng đo) · {Path(c['path']).name}", fontsize=11)
    fig.tight_layout()
    d = EXP / "figs" / "pixel" / ma_f
    d.mkdir(parents=True, exist_ok=True)
    fig.savefig(d / "v1_so_sanh.png", dpi=95)


if __name__ == "__main__":
    for ma in sys.argv[1:] or ["F082", "F023"]:
        k = do(ma)
        print(json.dumps({kk: vv for kk, vv in k.items() if kk != "vet"}, ensure_ascii=False))
