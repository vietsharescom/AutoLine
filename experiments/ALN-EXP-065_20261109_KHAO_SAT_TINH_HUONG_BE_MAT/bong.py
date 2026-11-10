"""ALN-224 (Andy phiên 33: "trong cùng image có shadow và defect thì có ngưỡng tách shadow ra khỏi làm confuse được không" → "làm luôn").

Bước PHÁT HIỆN + CHUẨN HOÁ BÓNG trước khi đo vết (đo pixel v3):
1. Bản đồ CHIẾU SÁNG I: trong mask dải cáp, phân vị 80 % độ sáng L* trong cửa sổ ~2 × 2 sợi (bỏ khe / vết nhỏ — chúng tối cục bộ,
   không kéo phân vị 80 %), làm mượt Gauss ½ sợi. Bóng = vùng rộng → I giảm; vết ≤ ~1 sợi → I gần như không đổi.
2. VÙNG BÓNG = I < 0,75 × I_nắng (I_nắng = phân vị 90 % của I trong mask) VÀ Δb* vùng < 0 (bóng nắng ngả xanh)
   VÀ theo hàng phủ ≥ 60 % bề rộng cáp. Cờ ảnh "có bóng" nếu vùng bóng ≥ 5 % mask.
3. CHUẨN HOÁ: ảnh' = ảnh × (I_nắng / I) (bóng là giảm sáng theo TỈ LỆ → chia ra thì phẳng lại; vết cục bộ vẫn còn).
4. Đo pixel v3 trên ảnh' (ứng viên z ≥ 2,0) → bỏ vết chạm DẢI RANH GIỚI BÓNG ±0,3 sợi.
So TRƯỚC / SAU: số vết tối rõ (≥ 0,30), số vết sát ranh giới bóng, vết lớn nhất, quy tắc T2-S16 (trong cả dải — chỉ để so).
Ảnh thử: 5 ảnh Andy xếp CẢ Deposit lẫn Shadow (inspection_14 f00080353…365) + 5 ảnh chỉ Shadow (_14) — _14 để dành → CHẨN ĐOÁN, không đặt ngưỡng.
Ra: runs/ALN-EXP-065/bong/*.json + figs/bong/<stem>.png. CPU, 0 USD.
"""
import json
import sys
from pathlib import Path

import cv2
import numpy as np
from scipy import ndimage as ndi

EXP = Path(__file__).resolve().parent
ROOT = EXP.parents[1]
sys.path.insert(0, str(EXP))
sys.path.insert(0, str(ROOT / "src"))
import nen_theo_soi_v3 as V3  # noqa: E402
import quet_nau_do as Q  # noqa: E402

LV = ROOT / "data/raw/linevue"
OUT = ROOT / "runs/ALN-EXP-065/bong"
FIG = EXP / "figs/bong"
SOI = 69.3
CA = ["inspection_14_unspecified_f00080353_000815", "inspection_14_unspecified_f00080356_001096",
      "inspection_14_unspecified_f00080359_000458", "inspection_14_unspecified_f00080362_001141",
      "inspection_14_unspecified_f00080365_000905"]


def chieu_sang(L, mk, soi):
    """Phân vị 80 % trong cửa sổ ~2 sợi (tính trên ảnh thu nhỏ ¼ cho nhanh), chỉ trong mask."""
    s = 4
    Ls, ms = L[::s, ::s].copy(), mk[::s, ::s]
    Ls[~ms] = np.nan
    w = max(3, int(2 * soi / s)) | 1
    I = ndi.generic_filter(Ls, lambda a: np.nanpercentile(a, 80) if np.isfinite(a).sum() > 5 else np.nan, size=w, mode="nearest")
    I = np.where(np.isfinite(I), I, np.nanmedian(I))
    I = cv2.resize(I.astype(np.float32), (L.shape[1], L.shape[0]), interpolation=cv2.INTER_LINEAR)
    return cv2.GaussianBlur(I, (0, 0), soi / 2)


def xu_ly(rel, soi=SOI):
    stem = Path(rel).stem
    im = cv2.imread(str(LV / rel))
    mk = Q.mask_sam(rel)
    lab = cv2.cvtColor(im, cv2.COLOR_BGR2LAB).astype(np.float32)
    L, b = lab[..., 0], lab[..., 2] - 128
    I = chieu_sang(L, mk, soi)
    I_nang = float(np.percentile(I[mk], 90))
    bong = mk & (I < 0.75 * I_nang)
    # theo hàng: phủ ≥ 60 % bề rộng cáp
    phu = bong.sum(1) / np.maximum(1, mk.sum(1))
    bong &= (phu >= 0.6)[:, None]
    db_bong = float(np.median(b[bong]) - np.median(b[mk & ~bong])) if bong.sum() > 100 and (mk & ~bong).sum() > 100 else 0.0
    co_bong = bong.sum() / max(1, mk.sum()) >= 0.05 and db_bong < 0
    if not co_bong:
        bong[:] = False
    # chuẩn hoá: nhân hệ số I_nắng / I trong mask (kênh BGR cùng tỉ lệ)
    he = np.ones_like(I)
    he[mk] = np.clip(I_nang / np.maximum(I[mk], 1), 1, 4)
    im2 = np.clip(im.astype(np.float32) * he[..., None], 0, 255).astype(np.uint8)
    OUT.mkdir(parents=True, exist_ok=True)
    p2 = OUT / f"{stem}_chuan.png"
    cv2.imwrite(str(p2), im2)
    # ranh giới bóng ±0,3 sợi
    rg = np.zeros_like(bong)
    if co_bong:
        d_in = ndi.distance_transform_edt(bong)
        d_out = ndi.distance_transform_edt(~bong)
        rg = mk & (((d_in > 0) & (d_in <= 0.3 * soi)) | ((d_out > 0) & (d_out <= 0.3 * soi)))
    V3.K = 2.0
    kq = {}
    for ten, path in (("truoc", rel), ("sau", str(p2))):
        k = V3.do(f"{stem}_{ten}", {"path": path, "box": None, "soi": soi}, mask=mk, out=OUT / "px", ve_hinh=False)
        ro = [v for v in k["vet"] if v["loai"] == "toi" and v["ti_le_tuong_phan"] >= 0.30]
        for v in ro:
            x, y, w, h = v["x"]
            v["cham_ranh_gioi"] = bool(rg[y:y + h, x:x + w].any())
            v["trong_bong"] = bool(bong[y:y + h, x:x + w].mean() > 0.5)
            v["dt_soi2"] = v["so_px"] / soi ** 2
        giu = [v for v in ro if not (ten == "sau" and v["cham_ranh_gioi"])]
        dep = [v for v in giu if v["dt_soi2"] >= 0.014 and min(v["x"][2], v["x"][3]) / soi >= 0.07]
        kq[ten] = {"vet_ro": len(ro), "vet_ro_cham_ranh_gioi": sum(v["cham_ranh_gioi"] for v in ro), "vet_ro_giu": len(giu),
                   "vet_ro_trong_bong": sum(v["trong_bong"] for v in giu), "T2S16": len(dep),
                   "lon_nhat": sorted([{"x": v["x"], "dt": round(v["dt_soi2"], 3), "tl": v["ti_le_tuong_phan"], "trong_bong": v["trong_bong"]}
                                       for v in giu], key=lambda u: -u["dt"])[:5], "_vet": giu}
    ket = {"anh": rel, "co_bong": bool(co_bong), "ti_le_bong": round(float(bong.sum() / max(1, mk.sum())), 3), "db_bong": round(db_bong, 2),
           "I_nang": round(I_nang, 1), "truoc": {k: v for k, v in kq["truoc"].items() if k != "_vet"},
           "sau": {k: v for k, v in kq["sau"].items() if k != "_vet"}}
    (OUT / f"{stem}.json").write_text(json.dumps(ket, ensure_ascii=False, indent=1), encoding="utf-8")
    ve(stem, im, im2, mk, bong, rg, kq)
    return ket


def ve(stem, im, im2, mk, bong, rg, kq):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    ys, xs = np.nonzero(mk)
    x0, x1 = max(0, xs.min() - 30), min(im.shape[1], xs.max() + 30)
    sl = (slice(None), slice(x0, x1))
    fig, ax = plt.subplots(1, 4, figsize=(16, 9))
    ax[0].imshow(cv2.cvtColor(im[sl], cv2.COLOR_BGR2RGB)); ax[0].set_title("1. Ảnh gốc")
    ov = cv2.cvtColor(im[sl], cv2.COLOR_BGR2RGB).copy()
    ov[bong[sl]] = (0.5 * ov[bong[sl]] + 0.5 * np.array([60, 120, 255])).astype(np.uint8)
    ov[rg[sl]] = (255, 200, 0)
    ax[1].imshow(ov); ax[1].set_title("2. Vùng bóng (xanh) · ranh giới ±0,3 sợi (vàng)")
    for a, ten, anh in ((ax[2], "truoc", im), (ax[3], "sau", None)):
        a.imshow(cv2.cvtColor((im if ten == "truoc" else im2)[sl], cv2.COLOR_BGR2RGB))
        for v in kq[ten]["_vet"]:
            x, y, w, h = v["x"]
            c = "orange" if v.get("cham_ranh_gioi") and ten == "truoc" else "red"
            a.add_patch(plt.Rectangle((x - x0, y), w, h, fill=False, ec=c, lw=0.9))
        k = kq[ten]
        a.set_title(f"{'3. TRƯỚC' if ten == 'truoc' else '4. SAU chuẩn hoá bóng'}: vết rõ {k['vet_ro_giu']}\n"
                    f"(cam = chạm ranh giới bóng: {k['vet_ro_cham_ranh_gioi']})", fontsize=9)
    for a in ax:
        a.set_xticks([]); a.set_yticks([])
    fig.suptitle(stem, fontsize=10)
    fig.tight_layout()
    FIG.mkdir(parents=True, exist_ok=True)
    fig.savefig(FIG / f"{stem}.png", dpi=75)
    plt.close(fig)


def main():
    raw = {p.stem: str(p.relative_to(LV)).replace("\\", "/") for p in LV.rglob("*.jpg")}
    ds = [next(v for k, v in raw.items() if k.endswith(c)) for c in CA]
    # 5 ảnh chỉ Shadow (_14), cách đều
    sh = sorted(p.stem for p in (ROOT / "Andy1011/Shadow/Bid strand").glob("*.jpg"))
    sh = [s for s in sh if not any(s.endswith(c) for c in CA) and "inspection_14" in s]
    ds += [raw[sh[i]] for i in np.linspace(0, len(sh) - 1, 5).astype(int)]
    for rel in ds:
        k = xu_ly(rel)
        print(Path(rel).stem[-24:], "bóng", k["co_bong"], k["ti_le_bong"], "Δb", k["db_bong"],
              "| TRƯỚC rõ", k["truoc"]["vet_ro"], "chạm rg", k["truoc"]["vet_ro_cham_ranh_gioi"], "T2S16", k["truoc"]["T2S16"],
              "| SAU giữ", k["sau"]["vet_ro_giu"], "trong bóng", k["sau"]["vet_ro_trong_bong"], "T2S16", k["sau"]["T2S16"], flush=True)


if __name__ == "__main__":
    main()
