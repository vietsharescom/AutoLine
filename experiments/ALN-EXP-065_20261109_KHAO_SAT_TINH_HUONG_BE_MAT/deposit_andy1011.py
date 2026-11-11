"""ALN-235 (Andy phiên 34): CHỐT ĐẶC TÍNH DEPOSIT trên 354 ảnh Andy1011 (Andy tự xếp thư mục Deposit, ảnh nguyên khung, KHÔNG box).

Đầu vào: số đo pixel v3 cả dải cáp đã có (do_andy1011.py → runs/ALN-EXP-065/andy1011/<stem>.json).
Mỗi ảnh Deposit:
1. PHÁT HIỆN BÓNG (T1-15, QĐ 221, tham số bong.py): có bóng → CHUẨN HOÁ ảnh × (nắng / chiếu sáng) → đo pixel v3 LẠI trên ảnh
   chuẩn hoá → BỎ vết chạm dải ranh giới bóng ±0,3 sợi. Không bóng → dùng số đo cũ.
2. Vết TỐI thấy rõ (tỉ lệ tương phản ≥ 0,30, T2-S15) → vết LỚN NHẤT = ứng viên deposit của ảnh (ảnh không có box — giả định
   deposit là mảng tối rõ lớn nhất; KIỂM bằng mắt qua tấm hình figs/deposit_andy1011/tam_kiem.png).
3. Quy tắc T2-S16 (≥ 0,014 sợi² và rộng ≥ 0,07 sợi) → ảnh "máy thấy deposit".
4. Đặc tính vết lớn nhất: CỠ (diện tích / rộng / dài sợi) · MÀU Lab chênh nền (deposit_mau.do: ΔL*, C*, Δa*, Δb*) ·
   PHÁ VÂN (dac_tinh_be_mat.do_vung trên khung vết nới tối thiểu 1 × 1 sợi: coh, cạnh, nhám, khối tối, bão hoà).
5. Tách tập: CHỌN ngưỡng chỉ trên ảnh KHÔNG để dành; ảnh để dành (E3 · Q4 · _09 · _14) báo riêng.
Ra: runs/ALN-EXP-065/deposit_andy1011.json · runs/ALN-EXP-065/deposit_andy1011/ (ảnh chuẩn hoá, px) · figs/deposit_andy1011/*.png.
CPU (mask SAM 3 đã có), 0 USD, không train.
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
sys.path.insert(0, str(ROOT / "docs/records/references/ALN-REF-018"))
import bong as B  # noqa: E402
import dac_tinh_be_mat as BM  # noqa: E402
import deposit_mau as DM  # noqa: E402
import nen_theo_soi_v3 as V3  # noqa: E402
import quet_nau_do as Q  # noqa: E402

LV = ROOT / "data/raw/linevue"
D = ROOT / "runs/ALN-EXP-065/andy1011"
OUT = ROOT / "runs/ALN-EXP-065/deposit_andy1011"
FIG = EXP / "figs/deposit_andy1011"
TL, DT_DEP, RONG_DEP = 0.30, 0.014, 0.07          # T2-S15 · T2-S16
COH_WELDED = 0.79                                   # T2-S17
DTS = ["dien_tich_soi2", "rong_soi", "dai_soi", "tl", "z", "mep_soi", "dL", "C_vet", "da", "db",
       "coh", "canh", "do_nham", "khoi_toi", "bao_hoa", "do_toi_lom"]


def bong_anh(im, mk, soi):
    """T1-15 đúng tham số bong.xu_ly (không ghi hình)."""
    lab = cv2.cvtColor(im, cv2.COLOR_BGR2LAB).astype(np.float32)
    L, b = lab[..., 0], lab[..., 2] - 128
    I = B.chieu_sang(L, mk, soi)
    I_nang = float(np.percentile(I[mk], 90))
    bo = mk & (I < 0.75 * I_nang)
    phu = bo.sum(1) / np.maximum(1, mk.sum(1))
    bo &= (phu >= 0.6)[:, None]
    db = float(np.median(b[bo]) - np.median(b[mk & ~bo])) if bo.sum() > 100 and (mk & ~bo).sum() > 100 else 0.0
    co = bool(bo.sum() / max(1, mk.sum()) >= 0.05 and db < 0)
    if not co:
        return False, 0.0, db, None, None
    he = np.ones_like(I)
    he[mk] = np.clip(I_nang / np.maximum(I[mk], 1), 1, 4)
    im2 = np.clip(im.astype(np.float32) * he[..., None], 0, 255).astype(np.uint8)
    d_in, d_out = ndi.distance_transform_edt(bo), ndi.distance_transform_edt(~bo)
    rg = mk & (((d_in > 0) & (d_in <= 0.3 * soi)) | ((d_out > 0) & (d_out <= 0.3 * soi)))
    return True, float(bo.sum() / mk.sum()), db, im2, rg


def vet_tu_v3(k, mk, soi):
    dmep = ndi.distance_transform_edt(mk) / soi
    out = []
    for v in k["vet"]:
        x, y, w, h = v["x"]
        out.append({"loai": v["loai"], "x": v["x"], "tl": v["ti_le_tuong_phan"], "z": v["z_tb"],
                    "dien_tich_soi2": round(v["so_px"] / soi ** 2, 4), "rong_soi": round(min(w, h) / soi, 3),
                    "dai_soi": round(max(w, h) / soi, 3), "mep_soi": round(float(dmep[y:y + h, x:x + w].min()), 3)})
    return out


def khung_noi(x, y, w, h, soi, W, H):
    """Nới khung vết tối thiểu 1 × 1 sợi quanh tâm (do_vung cần đủ pixel trong / vành)."""
    cx, cy = x + w / 2, y + h / 2
    w2, h2 = max(w, soi), max(h, soi)
    x0, y0 = int(max(0, cx - w2 / 2)), int(max(0, cy - h2 / 2))
    return [x0, y0, int(min(W - x0, w2)), int(min(H - y0, h2))]


def mot_anh(r):
    rel, soi = r["anh"], r["soi_px"]
    stem = Path(rel).stem
    im = cv2.imread(str(LV / rel))
    mk = Q.mask_sam(rel)
    co, tl_bong, db_bong, im2, rg = bong_anh(im, mk, soi)
    path_do = LV / rel
    vet_truoc = r["vet"]
    if co:
        OUT.mkdir(parents=True, exist_ok=True)
        path_do = OUT / f"{stem}_chuan.png"
        cv2.imwrite(str(path_do), im2)
        V3.K = 2.0
        k = V3.do(f"{stem}_chuan", {"path": str(path_do), "box": None, "soi": soi}, mask=mk, out=OUT / "px", ve_hinh=False)
        vet = vet_tu_v3(k, mk, soi) if k else []
        for v in vet:
            x, y, w, h = v["x"]
            v["cham_ranh_gioi"] = bool(rg[y:y + h, x:x + w].any())
        vet = [v for v in vet if not v["cham_ranh_gioi"]]
        im_do = im2
    else:
        vet, im_do = vet_truoc, im

    def ro_(L):
        return sorted([v for v in L if v["loai"] == "toi" and v["tl"] >= TL], key=lambda v: -v["dien_tich_soi2"])

    def dep_(L):
        return any(v["dien_tich_soi2"] >= DT_DEP and v["rong_soi"] >= RONG_DEP for v in L)

    ro, ro_truoc = ro_(vet), ro_(vet_truoc)
    lon = dict(ro[0]) if ro else None
    if lon:
        x, y, w, h = lon["x"]
        m = DM.do(path_do, lon["x"], soi) or {}
        lon.update({kk: round(float(m[kk]), 2) for kk in ("dL", "C_vet", "da", "db") if kk in m})
        H, W = im_do.shape[:2]
        kb = khung_noi(x, y, w, h, soi, W, H)
        rgb = cv2.cvtColor(im_do, cv2.COLOR_BGR2RGB)
        g = cv2.cvtColor(rgb, cv2.COLOR_RGB2GRAY).astype(np.float32)
        f = BM.do_vung(g, rgb, tuple(kb), soi) or {}
        lon.update({kk: round(float(f[kk]), 3) for kk in ("coh", "canh", "do_nham", "khoi_toi", "bao_hoa", "do_toi_lom") if kk in f})
        lon["khung_noi"] = kb
    return {"anh": rel, "video": r["video"], "de_danh": r["de_danh"], "nhom": r["nhom"], "soi_px": soi,
            "co_bong": co, "ti_le_bong": round(tl_bong, 3), "db_bong": round(db_bong, 2),
            "so_vet_ro": len(ro), "so_vet_ro_truoc": len(ro_truoc),
            "T2S16": dep_(ro), "T2S16_truoc": dep_(ro_truoc), "lon": lon, "anh_do": str(path_do)}


def tk(L):
    a = np.asarray([v for v in L if v is not None and np.isfinite(v)], float)
    if not len(a):
        return None
    return {"n": len(a), "trung_vi": round(float(np.median(a)), 3), "p10": round(float(np.percentile(a, 10)), 3),
            "p90": round(float(np.percentile(a, 90)), 3)}


def main():
    rows = []
    fs = sorted(D.glob("*.json"))
    for i, f in enumerate(fs):
        r = json.loads(f.read_text(encoding="utf-8"))
        if "Deposit" not in r["nhom"] or "vet" not in r:
            continue
        rows.append(mot_anh(r))
        if len(rows) % 25 == 0:
            print(len(rows), flush=True)
    ket = {"n_anh": len(rows), "loi_khong_do": 354 - len(rows)}
    for ten, L in (("dung", [r for r in rows if not r["de_danh"]]), ("de_danh", [r for r in rows if r["de_danh"]])):
        lon = [r["lon"] for r in L if r["lon"]]
        dep = [r["lon"] for r in L if r["T2S16"]]
        ket[ten] = {"n": len(L), "co_bong": sum(r["co_bong"] for r in L),
                    "T2S16_sau": round(float(np.mean([r["T2S16"] for r in L])), 3) if L else None,
                    "T2S16_truoc": round(float(np.mean([r["T2S16_truoc"] for r in L])), 3) if L else None,
                    "co_vet_ro": round(float(np.mean([r["so_vet_ro"] > 0 for r in L])), 3) if L else None,
                    "so_vet_ro_trung_vi_sau": float(np.median([r["so_vet_ro"] for r in L])) if L else None,
                    "so_vet_ro_trung_vi_truoc": float(np.median([r["so_vet_ro_truoc"] for r in L])) if L else None,
                    "dac_tinh_vet_lon_nhat": {d: tk([v.get(d) for v in lon]) for d in DTS},
                    "dac_tinh_vet_T2S16": {d: tk([v.get(d) for v in dep]) for d in DTS},
                    "coh_le_welded": round(float(np.mean([v.get("coh", 9) <= COH_WELDED for v in dep])), 3) if dep else None}
        Lb = [r for r in L if r["co_bong"]]
        if Lb:
            ket[ten]["anh_bong"] = {"n": len(Lb), "T2S16_truoc": round(float(np.mean([r["T2S16_truoc"] for r in Lb])), 3),
                                    "T2S16_sau": round(float(np.mean([r["T2S16"] for r in Lb])), 3),
                                    "vet_ro_trung_vi_truoc": float(np.median([r["so_vet_ro_truoc"] for r in Lb])),
                                    "vet_ro_trung_vi_sau": float(np.median([r["so_vet_ro"] for r in Lb]))}
    by = {}
    for r in rows:
        b = by.setdefault(r["video"], {"n": 0, "T2S16": 0, "bong": 0})
        b["n"] += 1; b["T2S16"] += r["T2S16"]; b["bong"] += r["co_bong"]
    ket["theo_video"] = by
    OUT.parent.mkdir(parents=True, exist_ok=True)
    (ROOT / "runs/ALN-EXP-065/deposit_andy1011.json").write_text(json.dumps(ket | {"anh": rows}, ensure_ascii=False, indent=1, default=str), encoding="utf-8")
    print(json.dumps(ket, ensure_ascii=False, indent=1, default=str))
    ve(rows)


def ve(rows):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    FIG.mkdir(parents=True, exist_ok=True)
    dung = [r["lon"] for r in rows if r["lon"] and not r["de_danh"]]
    dd = [r["lon"] for r in rows if r["lon"] and r["de_danh"]]
    # 1. phân bố đặc tính
    ds = [("dien_tich_soi2", "diện tích (sợi², log)", DT_DEP, True), ("rong_soi", "rộng (sợi)", RONG_DEP, False),
          ("dai_soi", "dài (sợi)", None, False), ("dL", "ΔL* (âm = tối)", None, False), ("C_vet", "C* độ màu", None, False),
          ("db", "Δb* (− xanh · + vàng / nâu)", None, False), ("coh", "coh vân (≤ 0,79 = phá vân)", COH_WELDED, False),
          ("canh", "cạnh (lần vành)", None, False)]
    fig, ax = plt.subplots(2, 4, figsize=(16, 7.5))
    for a, (d, t, ng, lg) in zip(ax.ravel(), ds):
        for L, c, n in ((dung, "tab:brown", "dùng"), (dd, "tab:gray", "để dành")):
            x = np.asarray([v.get(d, np.nan) for v in L], float)
            x = x[np.isfinite(x)]
            if lg:
                x = np.log10(np.maximum(x, 1e-4))
            a.hist(x, bins=25, alpha=0.6, color=c, label=f"{n} ({len(x)})")
        if ng is not None:
            a.axvline(np.log10(ng) if lg else ng, ls=":", color="k")
        a.set_title(t, fontsize=9)
        a.legend(fontsize=7)
    fig.suptitle("Andy1011 Deposit — vết tối RÕ LỚN NHẤT mỗi ảnh, sau chuẩn hoá bóng (T1-15). Vạch chấm = ngưỡng T2-S16 / T2-S17", fontsize=11)
    fig.tight_layout()
    fig.savefig(FIG / "dac_tinh.png", dpi=90)
    plt.close(fig)
    # 2. tấm kiểm: 40 ảnh (cách đều) — crop quanh vết lớn nhất
    co = [r for r in rows if r["lon"]]
    pick = [co[i] for i in np.linspace(0, len(co) - 1, min(40, len(co))).astype(int)]
    fig, ax = plt.subplots(5, 8, figsize=(20, 13.5))
    for a, r in zip(ax.ravel(), pick):
        im = cv2.cvtColor(cv2.imread(r["anh_do"]), cv2.COLOR_BGR2RGB)
        v, s = r["lon"], r["soi_px"]
        x, y, w, h = v["x"]
        p = int(2.5 * s)
        X0, Y0 = max(0, x - p), max(0, y - p)
        a.imshow(im[Y0:y + h + p, X0:x + w + p])
        a.add_patch(plt.Rectangle((x - X0, y - Y0), w, h, fill=False, ec="red" if r["T2S16"] else "yellow", lw=1.2))
        a.set_title(f"{Path(r['anh']).stem[-22:]}{' B' if r['co_bong'] else ''}\n{v['dien_tich_soi2']:.3f} s² · ΔL {v.get('dL', np.nan):.0f} · coh {v.get('coh', np.nan):.2f}", fontsize=6.5)
        a.set_xticks([]); a.set_yticks([])
    for a in ax.ravel()[len(pick):]:
        a.axis("off")
    fig.suptitle("TẤM KIỂM — vết tối rõ lớn nhất mỗi ảnh Deposit (đỏ = qua T2-S16 · vàng = không qua · B = ảnh có bóng, đã chuẩn hoá). Andy xem: khung có trúng deposit không?", fontsize=11)
    fig.tight_layout()
    fig.savefig(FIG / "tam_kiem.png", dpi=80)
    plt.close(fig)


if __name__ == "__main__":
    main()
