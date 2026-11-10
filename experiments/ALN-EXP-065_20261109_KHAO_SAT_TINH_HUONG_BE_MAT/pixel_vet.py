"""ALN-EXP-065 — đo PIXEL vết trên ẢNH GỐC (Andy phiên 32: "phải tách pixel bề mặt có nhận dạng").

Một vùng (box, đơn vị sợi) → bản đồ lệch sáng chuẩn hoá theo ĐỘ NHÁM nền → từng vết tối liền
→ đặc tính: độ sâu (lần độ nhám) · dài / rộng (sợi) · độ sắc mép · viền sáng · độ liền theo hướng sợi.
CPU, 0 USD. Không dùng nhãn LineVue v1.5 (QĐ 92). Chỉ đo — không đặt ngưỡng từ 1 ảnh.

Chạy: python experiments/ALN-EXP-065_20261109_KHAO_SAT_TINH_HUONG_BE_MAT/pixel_vet.py F023
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage as ndi

ROOT = Path(__file__).resolve().parents[2]
EXP = Path(__file__).resolve().parent
F1_DIR = ROOT / "experiments/ALN-EXP-045_20261107_F1_NGUYEN_NHAN_FP_FN_AUDIT"
ANH = ROOT / "data/raw/linevue"
OUT = ROOT / "runs/ALN-EXP-065/pixel"

K_TOI = 2.5        # vết tối: lệch ≤ −2,5 lần độ nhám nền (MAD)
K_SANG = 2.5       # viền sáng: lệch ≥ +2,5 lần độ nhám
MIN_DAI_SOI = 0.15  # bỏ chấm nhỏ hơn 0,15 sợi


def o_tu_ma(ma_f: str) -> dict:
    """Mã ô F (đã xáo) → ô gốc EXP-045 (path ảnh gốc, box, sợi)."""
    sys.path.insert(0, str(F1_DIR))
    import f1  # noqa: E402
    o = json.loads((ROOT / "runs/ALN-EXP-045/o.json").read_text(encoding="utf-8"))
    _, bang = f1.ma_hoa(o["o_luot1"], f1.SEED, "F")
    theo = {x["id_noi"]: x for x in o["o_luot1"]}
    return theo[bang[ma_f][1]]


def huong_soi(g: np.ndarray, sigma: float) -> float:
    """Góc (rad) hướng vân trội (structure tensor) — hướng chạy dọc sợi."""
    gx, gy = ndi.sobel(g, 1), ndi.sobel(g, 0)
    jxx, jyy, jxy = (ndi.gaussian_filter(a, sigma).mean() for a in (gx * gx, gy * gy, gx * gy))
    goc_grad = 0.5 * np.arctan2(2 * jxy, jxx - jyy)
    return float(goc_grad + np.pi / 2)


def do(ma_f: str) -> dict:
    c = o_tu_ma(ma_f)
    soi = float(c["soi"])
    x, y, w, h = c["box"]
    im = np.asarray(Image.open(ANH / c["path"]).convert("RGB")).astype(np.float32)
    H, W = im.shape[:2]
    m = int(round(0.5 * soi))
    x0, y0 = max(0, int(x) - m), max(0, int(y) - m)
    x1, y1 = min(W, int(x + w) + m), min(H, int(y + h) + m)
    rgb = im[y0:y1, x0:x1]
    g = rgb.mean(axis=2)

    # nền = trung vị cục bộ cỡ 0,5 sợi (giữ bóng sợi, bỏ vết nhỏ) → lệch r
    nen = ndi.median_filter(g, size=max(5, int(0.5 * soi) | 1))
    r = g - nen
    trong = np.zeros_like(g, bool)
    trong[int(y) - y0:int(y + h) - y0, int(x) - x0:int(x + w) - x0] = True
    mad = float(np.median(np.abs(r[trong] - np.median(r[trong]))) * 1.4826) or 1.0
    z = r / mad                                   # lệch tính bằng "lần độ nhám nền"

    goc = huong_soi(g, 0.15 * soi)
    u = np.array([np.cos(goc), np.sin(goc)])      # dọc sợi
    v = np.array([-u[1], u[0]])                   # ngang sợi
    grad = np.hypot(ndi.sobel(g, 1), ndi.sobel(g, 0)) / 8.0

    toi = (z <= -K_TOI) & trong
    toi = ndi.binary_closing(toi, structure=np.ones((3, 3)))
    nhan, n = ndi.label(toi)
    vet = []
    for i in range(1, n + 1):
        mk = nhan == i
        ys, xs = np.nonzero(mk)
        P = np.stack([xs, ys], 1).astype(float)
        a, b = P @ u, P @ v
        dai, rong = a.max() - a.min() + 1, b.max() - b.min() + 1
        if dai < MIN_DAI_SOI * soi:
            continue
        # hướng riêng của vết (PCA) — độ lệch so với trục cáp (đứng) và khe xoắn
        cv = np.cov(P.T) if len(P) > 2 else np.eye(2)
        ev, evec = np.linalg.eigh(cv)
        d0 = evec[:, -1]
        goc_truc = float(np.degrees(np.arctan2(abs(d0[0]), abs(d0[1]))))   # 0 = dọc trục cáp
        thon = float(np.sqrt(ev[-1] / max(ev[0], 1e-6)))
        # khe giữa 2 sợi (cấu trúc, không phải lỗi): dài ≥ 3 sợi, rộng ≥ 0,3 sợi, nghiêng theo đường xoắn.
        # TẠM (heuristic 1 khung hẹp) — bản đầy đủ dùng mask dải + dò khe tuần hoàn.
        khe = (dai >= 3 * soi) and (rong >= 0.3 * soi) and (8 <= goc_truc <= 25)
        vien = ndi.binary_dilation(mk, iterations=3) & ~ndi.binary_dilation(mk, iterations=1)
        bien = ndi.binary_dilation(mk, iterations=1) & ~ndi.binary_erosion(mk, iterations=1)
        sau_tb = float(-z[mk].mean())
        vet.append({
            "id": len(vet) + 1, "nhan": i,
            "tam_xy": [round(float(xs.mean() + x0), 1), round(float(ys.mean() + y0), 1)],
            "dai_soi": round(dai / soi, 3), "rong_soi": round(rong / soi, 3),
            "dai_tren_rong": round(dai / rong, 2),
            "sau_tb": round(sau_tb, 2), "sau_max": round(float(-z[mk].min()), 2),
            "sac_mep": round(float(grad[bien].mean() / (sau_tb * mad + 1e-6)), 3),
            "vien_sang": round(float((z[vien] >= K_SANG).mean()), 3),
            "goc_truc": round(goc_truc, 1), "khe_soi": bool(khe),
            "dien_tich_soi2": round(mk.sum() / soi ** 2, 4),
            "nang": round(sau_tb * mk.sum() / soi ** 2, 4),   # mức nặng = độ sâu × diện tích
            "x": [int(xs.min() + x0), int(ys.min() + y0), int(xs.max() - xs.min() + 1), int(ys.max() - ys.min() + 1)],
        })
    may_trong = [b for b in c["may"] if _iou_min(b, c["box"]) > 0.5]
    for e in vet:
        e["may_bat"] = any(_iou_min(e["x"], b) > 0.3 for b in may_trong)
    khe = [e for e in vet if e["khe_soi"]]
    vet = [e for e in vet if not e["khe_soi"]]
    for k, e in enumerate(vet, 1):
        e["id"] = k
    ket = {"ma_f": ma_f, "anh": c["path"], "bo": c["bo"], "ma": c["ma"], "box": c["box"], "soi_px": soi,
           "do_nham_mad": round(mad, 2), "huong_soi_do": round(float(np.degrees(goc)), 1),
           "ti_le_pixel_toi": round(float(toi[trong].mean()), 4), "so_vet": len(vet),
           "so_box_may_trong": len(may_trong), "so_khe_soi_bo": len(khe), "vet": vet,
           "nguong_do": {"K_TOI": K_TOI, "K_SANG": K_SANG, "MIN_DAI_SOI": MIN_DAI_SOI}}
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / f"{ma_f}.json").write_text(json.dumps(ket, ensure_ascii=False, indent=1), encoding="utf-8")
    _ve(ma_f, rgb, z, nhan, vet, (x0, y0), c, may_trong, soi)
    return ket


def _iou_min(a, b) -> float:
    ax, ay, aw, ah = a
    bx, by, bw, bh = b
    ix = max(0, min(ax + aw, bx + bw) - max(ax, bx))
    iy = max(0, min(ay + ah, by + bh) - max(ay, by))
    return ix * iy / max(1e-6, min(aw * ah, bw * bh))


def _luu_tach(ma_f, rgb, z, vet, o0, may, nhan, vung, phong=3):
    """Ảnh rời, độ phân giải gốc × phong: 1 cắt gốc · 2 chuẩn hoá (lệch ÷ độ nhám) · 3 đánh số vết."""
    import matplotlib
    from PIL import ImageDraw, ImageFont
    d = EXP / "figs" / "pixel" / ma_f
    d.mkdir(parents=True, exist_ok=True)
    H, W = rgb.shape[:2]
    to = (W * phong, H * phong)
    goc = Image.fromarray(rgb.astype(np.uint8)).resize(to, Image.NEAREST)
    goc.save(d / "1_cat_goc.png")
    cm = matplotlib.colormaps["RdBu"]
    chuan = (cm((np.clip(z, -6, 6) + 6) / 12)[..., :3] * 255).astype(np.uint8)
    Image.fromarray(chuan).resize(to, Image.NEAREST).save(d / "2_chuan_hoa_do_nham.png")
    so = goc.copy()
    dr = ImageDraw.Draw(so)
    try:
        ft = ImageFont.truetype("arial.ttf", 22)
    except OSError:
        ft = None
    x0, y0 = o0
    for b in may:
        dr.rectangle([(b[0] - x0) * phong, (b[1] - y0) * phong, (b[0] + b[2] - x0) * phong, (b[1] + b[3] - y0) * phong],
                     outline=(0, 170, 255), width=2)
    # vùng ĐO (box ô) — nét trắng đứt; ngoài vùng này không đánh số
    bx0, by0, bw0, bh0 = vung
    for yy in range(int((by0 - y0) * phong), int((by0 + bh0 - y0) * phong), 12):
        for xx in ((bx0 - x0) * phong, (bx0 + bw0 - x0) * phong):
            dr.line([xx, yy, xx, yy + 6], fill=(255, 255, 255), width=2)
    # mỗi vết = TÔ ĐÚNG PIXEL của vết (không vẽ hình chữ nhật bao)
    so_np = np.asarray(so).copy()
    for e in vet:
        col = (255, 0, 0) if e["sau_tb"] >= 4 else (255, 150, 0)
        mk = np.kron(nhan == e["nhan"], np.ones((phong, phong), bool))
        vien_mk = mk & ~ndi.binary_erosion(mk, iterations=2)
        so_np[vien_mk] = col
    so = Image.fromarray(so_np)
    dr = ImageDraw.Draw(so)
    for e in vet:
        col = (255, 0, 0) if e["sau_tb"] >= 4 else (255, 150, 0)
        bx, by, bw, bh = e["x"]
        dr.text(((bx + bw - x0) * phong + 4, (by - y0) * phong), str(e["id"]), fill=col, font=ft)
    so.save(d / "3_danh_so_vet.png")


def _ve(ma_f, rgb, z, nhan, vet, o0, c, may, soi):
    _luu_tach(ma_f, rgb, z, vet, o0, may, nhan, c["box"])
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.patches import Rectangle
    x0, y0 = o0
    fig, ax = plt.subplots(1, 4, figsize=(15, 9), gridspec_kw={"width_ratios": [1, 1, 1, 1.6]})
    ax[0].imshow(rgb.astype(np.uint8)); ax[0].set_title("Ảnh GỐC (không nét vẽ)")
    im1 = ax[1].imshow(np.clip(z, -6, 6), cmap="RdBu", vmin=-6, vmax=6)
    ax[1].set_title("Lệch sáng ÷ độ nhám nền\n(đỏ = tối hơn · xanh = sáng hơn)")
    fig.colorbar(im1, ax=ax[1], fraction=0.05)
    ax[2].imshow(rgb.astype(np.uint8), alpha=0.6)
    for e in vet:
        bx, by, bw, bh = e["x"]
        col = "red" if e["sau_tb"] >= 4 else "orange"
        ax[2].add_patch(Rectangle((bx - x0, by - y0), bw, bh, fill=False, ec=col, lw=1.5))
        ax[2].text(bx - x0 + bw + 1, by - y0 + bh / 2, str(e["id"]), color=col, fontsize=8)
    for b in may:
        ax[2].add_patch(Rectangle((b[0] - x0, b[1] - y0), b[2], b[3], fill=False, ec="deepskyblue", lw=0.8, ls="--"))
    ax[2].set_title("Vết tối (đã bỏ khe sợi)\nđỏ sâu ≥ 4 · cam < 4 · xanh đứt = box máy")
    for a in ax[:3]:
        a.set_xticks([]); a.set_yticks([])
    if vet:
        s = np.array([e["sau_tb"] for e in vet]); d = np.array([e["dai_soi"] for e in vet])
        vs = np.array([e["vien_sang"] for e in vet]); mb = np.array([e["may_bat"] for e in vet])
        sc = ax[3].scatter(d, s, c=vs, cmap="viridis", s=60, edgecolors=np.where(mb, "k", "none"))
        for e in vet:
            ax[3].annotate(str(e["id"]), (e["dai_soi"], e["sau_tb"]), fontsize=8, xytext=(3, 2), textcoords="offset points")
        fig.colorbar(sc, ax=ax[3], fraction=0.05, label="tỉ lệ viền sáng")
    ax[3].set_xlabel("dài (sợi)"); ax[3].set_ylabel("độ sâu TB (lần độ nhám nền)")
    ax[3].set_title("Mỗi vết: dài × sâu (viền đen = máy đã bắt)")
    ax[3].grid(alpha=0.3)
    fig.suptitle(f"{ma_f} · {c['ma']} ({c['bo']}) · {Path(c['path']).name} · sợi {soi:.0f} px", fontsize=10)
    fig.tight_layout()
    (EXP / "figs").mkdir(exist_ok=True)
    fig.savefig(EXP / "figs" / f"pixel_{ma_f}.png", dpi=110)
    plt.close(fig)


if __name__ == "__main__":
    for ma in sys.argv[1:] or ["F023"]:
        k = do(ma)
        print(json.dumps({kk: vv for kk, vv in k.items() if kk != "vet"}, ensure_ascii=False))
        for e in k["vet"]:
            print(e["id"], e["dai_soi"], e["rong_soi"], e["sau_tb"], e["sac_mep"], e["vien_sang"], e["goc_truc"], e["nang"], e["may_bat"])
