"""ALN-EXP-065 — đo pixel v3 (ALN-223, Andy "ok" phiên 33 sau duyệt mắt F082 v2: "máy bắt đúng").

Giữ nguyên v2 (khe theo từng hàng · nền theo vị trí ngang trên sợi · z = lệch ÷ độ nhám MAD), đổi 3 chỗ:
1. VÙNG ĐO = box ∩ mask dải cáp Qwen + SAM 3 (dai_cap_065.py; ảnh chưa có mask → chạy GPU máy, 0 USD).
   Ảnh Andy f00082426: vùng đo = cả mask.
2. CHE KHE KHÔNG LAN: từ tâm khe che LIỀN khi |lệch hàng| > 1 sd, cho hở ≤ 2 px rồi DỪNG
   (v2 che tới điểm xa nhất trong ±0,25 khe → lan vào mép sợi sáng).
3. Mỗi vết thêm TỈ LỆ TƯƠNG PHẢN = (nền − ảnh) / nền trung bình trên pixel vết (tối; sáng: (ảnh − nền) / nền)
   — Andy: vết 5 / 6 cùng z −2,8 nhưng mắt thấy 5 đậm, 6 nhạt (đo thô phiên 33: 60 % / 22 %).
KHÔNG gộp cặp tối–sáng (chưa duyệt). Không bỏ viền bóng sát khe (Andy: vết 8 sát khe là vết thật).
Hình: figs/pixel/<F>/v3_so_sanh.png — nhãn số ngoài / cạnh box, không dấu + đè.
Chạy: python .../nen_theo_soi_v3.py [F082 F023 ANDY] → runs/ALN-EXP-065/pixel_v3/<F>.json. CPU (+ GPU nếu thiếu mask).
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
import nen_theo_soi_v2 as V2  # noqa: E402
import pixel_vet as PV  # noqa: E402

K, NGAN, L_SOI, MIN_DAI = V2.K, V2.NGAN, V2.L_SOI, V2.MIN_DAI
HO = 2                      # che khe: cho hở tối đa 2 px liên tiếp rồi dừng
ANDY = "good/val_normal_new_inspection_05_unspecified_f00082426_000403.jpg"
DC = ROOT / "runs/ALN-EXP-065/dai_cap"


def mask_cap(rel):
    """Mask dải cáp (bool, cỡ ảnh gốc). Chưa có → chạy Qwen + SAM 3 (dai_cap_065.chay)."""
    fj = DC / "dai_cap.json"
    kq = json.loads(fj.read_text(encoding="utf-8")) if fj.exists() else {}
    if rel not in kq:
        import dai_cap_065 as D
        D.chay({rel: ROOT / "data/raw/linevue" / rel})
        kq = json.loads(fj.read_text(encoding="utf-8"))
    r = kq[rel]
    if "khoa" not in r:
        print(rel, "không có mask:", r.get("co"))
        return None
    return np.asarray(Image.open(DC / "mask" / f"{r['khoa']}.png")) > 0


def do(ma_f, c=None, mask=None, out=None, ve_hinh=True, tra_mang=False):
    """mask = mask dải cáp có sẵn (bool, cỡ ảnh) — EXP-066 dùng mask pilot EXP-019; out = thư mục json (mặc định pixel_v3)."""
    c = c or PV.o_tu_ma(ma_f)
    soi = float(c["soi"])
    mk_full = mask if mask is not None else mask_cap(c["path"])
    if mk_full is None:
        return None
    if c.get("box") is None:
        ys, xs = np.nonzero(mk_full)
        c["box"] = [int(xs.min()), int(ys.min()), int(np.ptp(xs) + 1), int(np.ptp(ys) + 1)]
    x, y, w, h = c["box"]
    g = np.asarray(Image.open(PV.ANH / c["path"]).convert("RGB")).astype(np.float32).mean(2)
    Hh, Ww = g.shape
    m = int(round(1.5 * soi))
    x0, y0, x1, y1 = max(0, int(x) - m), max(0, int(y) - m), min(Ww, int(x + w) + m), min(Hh, int(y + h) + m)
    G = g[y0:y1, x0:x1]
    MK = mk_full[y0:y1, x0:x1]
    H, W = G.shape
    r = V2.tim_khe(G, soi)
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
        if ks:   # bù khe hụt theo chu kỳ — y hệt v2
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
                # v3: che LIỀN, hở ≤ HO px thì dừng (không lan vào mép sợi sáng)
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
    # nền theo (sợi, ngăn f), trung vị ±2,5 sợi — y hệt v2, nhưng chỉ lấy pixel TRONG mask cáp
    nen = np.full((H, W), np.nan, np.float32)
    ngan = np.clip((np.nan_to_num(f) * NGAN).astype(int), 0, NGAN - 1)
    win = int(L_SOI * soi) | 1
    for sid in np.unique(soi_id[soi_id >= 0]):
        msk = (soi_id == sid) & MK
        for b in range(NGAN):
            mb = msk & (ngan == b) & ~khe
            ys, xs = np.nonzero(mb)
            if ys.size < 10:
                continue
            chuoi = np.full(H, np.nan, np.float32)
            for yy in np.unique(ys):
                chuoi[yy] = float(np.mean(G[yy, xs[ys == yy]]))
            for yy in np.nonzero(~np.isnan(chuoi))[0]:
                lo, hi = max(0, yy - win // 2), min(H, yy + win // 2 + 1)
                nen[yy, msk[yy] & (ngan[yy] == b)] = np.nanmedian(chuoi[lo:hi])
    vung = np.zeros((H, W), bool)
    vung[max(0, int(y) - y0):int(y + h) - y0, max(0, int(x) - x0):int(x + w) - x0] = True
    vung &= MK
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
            nn = float(nen[p].mean())
            tl = (nn - float(G[p].mean())) / nn if loai == "toi" else (float(G[p].mean()) - nn) / nn
            vet.append({"loai": loai, "tam_xy": [round(float(xs.mean() + x0), 1), round(float(ys.mean() + y0), 1)],
                        "dai_soi": round(dai / soi, 3), "z_tb": round(float(z[p].mean()), 2), "so_px": int(p.sum()),
                        "nen_tb": round(nn, 1), "anh_tb": round(float(G[p].mean()), 1), "ti_le_tuong_phan": round(tl, 3),
                        "x": [int(xs.min() + x0), int(ys.min() + y0), int(np.ptp(xs) + 1), int(np.ptp(ys) + 1)]})
    toi = sorted([v for v in vet if v["loai"] == "toi"], key=lambda v: v["tam_xy"][1])
    for k_, v in enumerate(toi, 1):
        v["id"] = k_
    kiem = {}
    if ma_f == "F082":   # 2 vết Andy duyệt mắt là THẬT (phiên 33): đường mảnh (1044, 124) · vết nhỏ (1074, 124)
        for ten, (px, py) in {"vet_7_duong_manh": (1044, 124), "vet_8_vet_nho": (1074, 124)}.items():
            yy, xx = py - y0, px - x0
            o = (slice(max(0, yy - 3), yy + 4), slice(max(0, xx - 2), xx + 3))
            kiem[ten] = {"trong_khe": bool(khe[o].any()), "co_vet_toi": bool(((z <= -K) & ngoai)[o].any()),
                         "z_min_ngoai_khe": round(float(np.where(ngoai[o], z[o], 0).min()), 2)}
    ket = {"ma_f": ma_f, "anh": c["path"], "soi_px": soi, "do_nham": round(mad, 2),
           "ti_le_khe_vung": round(float(khe[vung].mean()), 3), "ti_le_co_nen_vung": round(float(co_nen[vung].mean()), 3),
           "ti_le_mask_trong_box": round(float(vung.sum() / max(1, ((min(H, int(y + h) - y0) - max(0, int(y) - y0)) *
                                                                   (min(W, int(x + w) - x0) - max(0, int(x) - x0))))), 3),
           "so_vet_toi": len(toi), "so_vet_sang": len(vet) - len(toi), "kiem": kiem, "vet": vet}
    out = Path(out) if out else ROOT / "runs/ALN-EXP-065/pixel_v3"
    out.mkdir(parents=True, exist_ok=True)
    (out / f"{ma_f}.json").write_text(json.dumps(ket, ensure_ascii=False, indent=1), encoding="utf-8")
    if ve_hinh:
        ve(ma_f, G, z, khe, vung, co_nen, toi, vet, (x0, y0))
    if tra_mang:   # phiên 33: trả mảng để đo KHE (vết dơ giữa 2 sợi) — mặc định không đổi
        return ket, {"G": G, "khe": khe, "vung": vung, "o0": (x0, y0), "nen": nen, "soi_id": soi_id}
    return ket


def ve(ma_f, G, z, khe, vung, co_nen, toi, vet, o0):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    x0, y0 = o0
    H, W = G.shape
    fig, ax = plt.subplots(1, 4, figsize=(18, 11))
    ax[0].imshow(G, cmap="gray", vmin=0, vmax=255); ax[0].set_title("1. Ảnh gốc (xám, không dấu)")
    ax[1].imshow(G, cmap="gray", vmin=0, vmax=255)
    ax[1].imshow(np.ma.masked_where(~khe, khe), cmap="autumn", alpha=0.55)
    ax[1].imshow(np.ma.masked_where(vung, np.ones_like(G)), cmap="Greys", alpha=0.45, vmin=0, vmax=1)
    ax[1].set_title("2. Khe che (cam) · ngoài vùng đo (mờ)\nvùng đo = box ∩ mask SAM")
    ax[2].imshow(np.ma.masked_where(khe | ~co_nen | ~vung, np.clip(z, -6, 6)), cmap="RdBu", vmin=-6, vmax=6)
    ax[2].set_facecolor("0.6"); ax[2].set_title("3. z v3 (xám = khe / ngoài vùng)\nđỏ tối · xanh sáng")
    ax[3].imshow(G, cmap="gray", vmin=0, vmax=255)
    for v in vet:
        bx, by, bw, bh = v["x"]
        ax[3].add_patch(plt.Rectangle((bx - x0 - 1.5, by - y0 - 1.5), bw + 2, bh + 2, fill=False,
                                      ec="red" if v["loai"] == "toi" else "deepskyblue", lw=1))
    for v in toi:   # nhãn ngay BÊN PHẢI box đỏ, cùng hàng tâm box: "id · tl %"
        bx, by, bw, bh = v["x"]
        ax[3].text(bx - x0 + bw + 2, by - y0 + bh / 2, f"{v['id']}·{100 * v['ti_le_tuong_phan']:.0f}%", color="red",
                   fontsize=6.5, va="center", bbox=dict(fc="white", ec="none", alpha=0.6, pad=0.3))
    ax[3].set_title(f"4. Vết v3: đỏ tối {len(toi)} · xanh sáng {len(vet) - len(toi)}\nnhãn = số vết · tỉ lệ tương phản")
    for a in ax:
        a.set_xticks([]); a.set_yticks([])
    fig.suptitle(f"{ma_f} — đo pixel v3: vùng đo theo mask SAM · che khe không lan · tỉ lệ tương phản (nền − ảnh) / nền",
                 fontsize=11)
    fig.tight_layout()
    d = EXP / "figs" / "pixel" / ma_f
    d.mkdir(parents=True, exist_ok=True)
    fig.savefig(d / "v3_so_sanh.png", dpi=95)
    plt.close(fig)


def chay(ma):
    if ma == "ANDY":
        import yaml
        from autoline import be_rong_soi as BR
        cf = yaml.safe_load((ROOT / "configs/stage1_nhap.yaml").read_text(encoding="utf-8"))["gop_vet_dai"]
        p = ROOT / cf["bang_soi"]
        bang = json.loads(p.read_text(encoding="utf-8"))["video"] if p.exists() else {}
        soi = (bang.get(BR.khoa_video(ANDY)) or {}).get("soi_px", 69.3)
        return do("ANDY_f00082426", {"path": ANDY, "box": None, "soi": soi})
    return do(ma)


if __name__ == "__main__":
    sys.path.insert(0, str(ROOT / "src"))
    for ma in sys.argv[1:] or ["F082", "F023", "ANDY"]:
        k = chay(ma)
        if k:
            print(json.dumps({kk: vv for kk, vv in k.items() if kk != "vet"}, ensure_ascii=False))
