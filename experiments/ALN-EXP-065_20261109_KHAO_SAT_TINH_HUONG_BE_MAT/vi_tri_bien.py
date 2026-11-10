"""ALN-EXP-065 — QĐ 215 mục 3: VỊ TRÍ NGANG của vết trong dải cáp (biên ↔ giữa). Andy: "defect thường dọc 2 biên".

Dải cáp ước lượng bằng VÂN SỢI (không cần GPU): structure tensor (σ ≈ 0,25 sợi) → pixel có độ đồng hướng > 0,35 và hướng
lệch ≤ 20° so với hướng sợi trội (chọn trong ±40° quanh trục đứng) → mỗi hàng: đoạn dài nhất → mép trái / phải → trung vị
trượt 101 hàng. KIỂM trước: so với mask Qwen + SAM 3 của 25 ảnh pilot (runs/ALN-EXP-019/dai_cap/mask) — IoU khoảng ngang.
Vị trí: pos = (tâm box − mép trái) ÷ (mép phải − mép trái); "gần biên" d = 2·min(pos, 1 − pos) (0 = biên · 1 = giữa).
Nhóm: abrasion · scratch · deposit · welded (nhóm Andy 09/11). Tấm kiểm: figs/tam_kiem_dai_cap.png (xem trước khi đọc số).
CPU, 0 USD.
"""
from __future__ import annotations

import json
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage as ndi

EXP = Path(__file__).resolve().parent
ROOT = EXP.parents[1]
sys.path.insert(0, str(EXP))
sys.path.insert(0, str(ROOT / "src"))
import nhom_andy as N  # noqa: E402
from autoline import be_rong_soi as BR  # noqa: E402

RNG = np.random.default_rng(20261109)


def dai_cap(g, soi):
    """v2: mép cáp = 2 ĐƯỜNG CẠNH DỌC dài, mạnh nhất (cáp thẳng đứng trong khung LineVue). 4 đoạn dọc → cặp đỉnh |∂x| trung bình
    theo cột, cách 150–500 px, giữa 2 mép có vân sợi (độ lệch chuẩn cao) → nội suy mép theo hàng. (v1 vân sợi: lan ra cỏ, IoU 0,73.)"""
    from scipy.signal import find_peaks
    H, W = g.shape
    gx = np.abs(ndi.sobel(ndi.gaussian_filter(g, 1.5), 1))
    sd_cot = ndi.generic_filter if False else None   # (không dùng)
    tam, L4, R4 = [], [], []
    for k in range(4):
        y0, y1 = k * H // 4, (k + 1) * H // 4
        hang = gx[y0:y1]
        # bỏ hàng có kẹp (cạnh ngang mạnh) — dùng trung vị theo cột để kẹp không lấn
        prof = ndi.uniform_filter1d(np.median(hang, axis=0), 5)
        pk, _ = find_peaks(prof, distance=20, prominence=0.3 * prof.std())
        if pk.size < 2:
            continue
        van = ndi.uniform_filter1d(g[y0:y1].std(axis=0), 9)       # cột trong cáp: sáng tối đổi nhiều (sợi)
        tot, best = -1, None
        for i in range(len(pk)):
            for j in range(i + 1, len(pk)):
                w = pk[j] - pk[i]
                if 150 <= w <= 500:
                    sc = prof[pk[i]] + prof[pk[j]] + 0.5 * float(van[pk[i]:pk[j]].mean())
                    if sc > tot:
                        tot, best = sc, (pk[i], pk[j])
        if best:
            tam.append((y0 + y1) / 2); L4.append(best[0]); R4.append(best[1])
    if len(tam) < 2:
        return None
    ys = np.arange(H)
    L = np.interp(ys, tam, ndi.median_filter(np.array(L4, float), 3, mode="nearest"))
    R = np.interp(ys, tam, ndi.median_filter(np.array(R4, float), 3, mode="nearest"))
    return L, R, 0.0


def dai_cap_v1(g, soi):
    """Trả (trái[y], phải[y]) mép dải cáp ước lượng bằng vân sợi."""
    s = max(2.0, 0.25 * soi)
    gx, gy = ndi.sobel(g, 1), ndi.sobel(g, 0)
    jxx, jyy, jxy = (ndi.gaussian_filter(a, s) for a in (gx * gx, gy * gy, gx * gy))
    tong = jxx + jyy + 1e-6
    coh = np.sqrt((jxx - jyy) ** 2 + 4 * jxy ** 2) / tong
    goc_grad = 0.5 * np.arctan2(2 * jxy, jxx - jyy)              # hướng gradient
    goc_van = np.degrees(goc_grad) + 90                           # hướng vân (độ, 0 = ngang)
    lech_dung = ((goc_van - 90 + 90) % 180) - 90                  # lệch so trục đứng, −90…90
    mk = (coh > 0.35) & (np.abs(lech_dung) <= 40)
    if mk.sum() < 1000:
        return None
    hist, cạnh = np.histogram(lech_dung[mk], bins=80, range=(-40, 40), weights=coh[mk])
    troi = 0.5 * (cạnh[np.argmax(hist)] + cạnh[np.argmax(hist) + 1])
    van = (coh > 0.35) & (np.abs(lech_dung - troi) <= 20)
    van = ndi.binary_closing(van, structure=np.ones((5, int(0.5 * soi) | 1)))
    van = ndi.binary_opening(van, structure=np.ones((5, 5)))
    H, W = g.shape
    L, R = np.full(H, np.nan), np.full(H, np.nan)
    for y in range(H):
        d = BR._doan_dai_nhat(van[y])
        if d is not None and d[1] - d[0] >= 2 * soi:
            L[y], R[y] = d[0], d[1]
    ok = ~np.isnan(L)
    if ok.sum() < 0.3 * H:
        return None
    L = ndi.median_filter(np.interp(np.arange(H), np.nonzero(ok)[0], L[ok]), 101, mode="nearest")
    R = ndi.median_filter(np.interp(np.arange(H), np.nonzero(ok)[0], R[ok]), 101, mode="nearest")
    return L, R, float(troi)


def kiem_pilot(soi_f):
    """So dải ước lượng với mask SAM 3 trên 25 ảnh pilot."""
    ds = {a["ma"]: a["path"] for a in N.BM.KS._r("runs/ALN-044/pilot/danh_sach.json")["anh"]}
    out = []
    for ma, p in sorted(ds.items()):
        mp = ROOT / f"runs/ALN-EXP-019/dai_cap/mask/{ma}.png"
        if not mp.exists():
            continue
        g = np.asarray(Image.open(ROOT / "data/raw/linevue" / p).convert("L"), np.float32)
        m = np.asarray(Image.open(mp)) > 0
        s = soi_f(p) or 69.3
        r = dai_cap(g, s)
        if r is None:
            out.append({"ma": ma, "iou": 0.0})
            continue
        L, R, _ = r
        ious = []
        for y in range(0, g.shape[0], 8):
            d = BR._doan_dai_nhat(m[y])
            if d is None:
                continue
            a, b = d
            inter = max(0, min(b, R[y]) - max(a, L[y]))
            uni = max(b, R[y]) - min(a, L[y])
            ious.append(inter / uni if uni > 0 else 0)
        out.append({"ma": ma, "iou": round(float(np.mean(ious)), 3), "path": p, "L": L, "R": R, "m": m})
    return out


def main():
    soi_f = N.BM._soi()
    kp = kiem_pilot(soi_f)
    iou = [x["iou"] for x in kp]
    print("KIỂM dải vs SAM 3 (25 pilot): IoU trung vị", round(float(np.median(iou)), 3), "· min", min(iou), "· < 0,8:", sum(i < 0.8 for i in iou))
    dong, _ = N.khoa()
    kho = N._kho()
    nhom = {"abrasion": "abrasion", "long_scratch": "scratch", "gouge_nick": "scratch", "deposit": "deposit", "welded_strand": "welded"}
    theo_anh = defaultdict(list)
    for x in dong:
        if x["nhom_andy"] in nhom:
            p = (ROOT / "data/raw/linevue" / x["anh_goc"]) if x["nguon"].startswith("EXP-045") else (kho / x["anh_goc"])
            theo_anh[(str(p), float(x["soi_px_goc"]))].append(x)
    ket, ve_ds = [], []
    # ƯU TIÊN mask Qwen + SAM 3 (dai_cap_065.py); không có → bỏ (không dùng ước lượng nhanh — IoU 0,73 / 0,80)
    fj = ROOT / "runs/ALN-EXP-065/dai_cap/dai_cap.json"
    sam = json.loads(fj.read_text(encoding="utf-8")) if fj.exists() else {}
    rel_cua = {}
    for x in dong:
        if x["nhom_andy"] in nhom:
            rel_cua[x["id"]] = x["anh_goc"]
    bo_qua = 0
    for (p, s), xs in theo_anh.items():
        g = np.asarray(Image.open(p).convert("L"), np.float32)
        rec = sam.get(rel_cua[xs[0]["id"]])
        if not rec or not rec.get("khoa") or rec.get("co"):
            bo_qua += len(xs)
            continue
        m = np.asarray(Image.open(ROOT / f"runs/ALN-EXP-065/dai_cap/mask/{rec['khoa']}.png")) > 0
        H = g.shape[0]
        L, R = np.full(H, np.nan), np.full(H, np.nan)
        for yy in range(H):
            d = BR._doan_dai_nhat(m[yy])
            if d is not None:
                L[yy], R[yy] = d[0], d[1]
        ok = ~np.isnan(L)
        if ok.sum() < 0.3 * H:
            bo_qua += len(xs)
            continue
        L = np.interp(np.arange(H), np.nonzero(ok)[0], L[ok])
        R = np.interp(np.arange(H), np.nonzero(ok)[0], R[ok])
        for x in xs:
            b = json.loads(x["box"])
            cx, cy = b[0] + b[2] / 2, int(min(g.shape[0] - 1, max(0, b[1] + b[3] / 2)))
            pos = (cx - L[cy]) / max(1.0, R[cy] - L[cy])
            ket.append({"id": x["id"], "lop": nhom[x["nhom_andy"]], "pos": round(float(pos), 3),
                        "d_bien": round(float(2 * min(max(pos, 0), max(1 - pos, 0))), 3), "vid": BR.khoa_video(x["anh_goc"])})
            if nhom[x["nhom_andy"]] == "abrasion":
                ve_ds.append((p, g, L, R, b, x["id"], pos))
    tom = {}
    for l in ("abrasion", "scratch", "deposit", "welded"):
        v = [k["d_bien"] for k in ket if k["lop"] == l]
        if v:
            tom[l] = {"n": len(v), "tv_d_bien": round(float(np.median(v)), 3), "ti_le_sat_bien_lt_0_3": round(float(np.mean(np.array(v) < 0.3)), 3),
                      "ti_le_ngoai_dai": round(float(np.mean([k["pos"] < 0 or k["pos"] > 1 for k in ket if k["lop"] == l])), 3)}
    cap = {}
    A = [k["d_bien"] for k in ket if k["lop"] == "abrasion"]
    for l in ("scratch", "deposit", "welded"):
        B = [k["d_bien"] for k in ket if k["lop"] == l]
        cap[f"abrasion vs {l}"] = round(float(N.TC.auc(B, A)), 3)   # P(lớp kia ở giữa hơn abrasion)
    print("bỏ qua (không có mask SAM 3 / có cờ):", bo_qua)
    out = {"nguon_dai": "Qwen + SAM 3 (dai_cap_065.py)", "bo_qua": bo_qua, "kiem_pilot_iou_uoc_luong_nhanh": {x["ma"]: x["iou"] for x in kp}, "theo_lop": tom, "auc_abrasion_sat_bien_hon": cap, "muc": ket}
    (ROOT / "runs/ALN-EXP-065/vi_tri_bien.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps({"theo_lop": tom, "auc": cap}, ensure_ascii=False, indent=1))
    ve(kp, ve_ds)


def ve(kp, ve_ds):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.patches import Rectangle
    chon = [x for x in kp if "m" in x][:8]
    ab = [ve_ds[i] for i in RNG.choice(len(ve_ds), min(16, len(ve_ds)), replace=False)]
    fig, axs = plt.subplots(3, 8, figsize=(22, 16))
    for ax, x in zip(axs[0], chon):
        g = np.asarray(Image.open(ROOT / "data/raw/linevue" / x["path"]).convert("L"))
        ax.imshow(g, cmap="gray")
        ax.contour(x["m"], levels=[0.5], colors="lime", linewidths=1)
        ys = np.arange(g.shape[0])
        ax.plot(x["L"], ys, "r-", lw=1); ax.plot(x["R"], ys, "r-", lw=1)
        ax.set_title(f"pilot {x['ma']} · IoU {x['iou']}", fontsize=8)
        ax.set_xticks([]); ax.set_yticks([])
    for ax, (p, g, L, R, b, i, pos) in zip(axs[1:].ravel(), ab):
        ax.imshow(g, cmap="gray")
        ys = np.arange(g.shape[0])
        ax.plot(L, ys, "r-", lw=1); ax.plot(R, ys, "r-", lw=1)
        ax.add_patch(Rectangle((b[0], b[1]), b[2], b[3], fill=False, ec="orange", lw=1.5))
        ax.set_title(f"{i} · vị trí {pos:.2f}", fontsize=8)
        ax.set_xticks([]); ax.set_yticks([])
    fig.suptitle("TẤM KIỂM — hàng 1: ước lượng nhanh (đỏ, KHÔNG dùng) vs SAM 3 (xanh lá) trên pilot · hàng 2–3: ảnh abrasion, mép dải = mask SAM 3 (đỏ), cam = box, vị trí 0 = mép trái · 1 = mép phải", fontsize=11)
    fig.tight_layout()
    fig.savefig(EXP / "figs" / "tam_kiem_dai_cap.png", dpi=80)


if __name__ == "__main__":
    main()
