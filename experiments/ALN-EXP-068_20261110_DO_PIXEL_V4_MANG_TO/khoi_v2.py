"""EXP-068 §4b — SỬA cách gom khối (Andy phiên 34: "sửa trước các hình trên tôi xem") — thử trên ô 5, 6, 7, 11 + C2:062.

Chẩn đoán (README §4b): A bỏ vết SÁNG · B khung = hộp bao cả vết, không cắt theo box · C chỉ giữ MỘT cụm (deposit loang vỡ mảnh)
· D' (thay giả thuyết D) dải deposit tối dày dọc sợi / dọc mép bị đo pixel đánh dấu là KHE nên bị che (C2:062: 41 % box là "khe").
Khối v2 = HỢP của (1) mọi vết rõ v4 (tối + màu + SÁNG, tương phản ≥ 0,30) có tâm trong box, tô theo khung vết nhưng CẮT theo box
nới 0,25 sợi · (2) MẢNG DÀY: pixel lệch mạnh so nền lớn (trung vị cửa sổ 3 sợi trong mask; |lệch| ≥ 2,5 × MAD toàn mask) rồi
MỞ hình thái bán kính 0,2 sợi (xoá vạch khe mảnh ~3–4 px, giữ mảng dày), thành phần ≥ 0,05 sợi² — tính riêng tối / sáng, trong box.
Số đo: diện tích vùng (sợi²) · vùng / box · số mảnh · khung = hộp bao vùng (đã nằm trong box). Tham số Claude đặt, CHƯA chọn trên dữ liệu.
Ra figs/sua_khoi/<ô>.png (trước / sau). CPU, 0 USD.
"""
import csv
import json
import sys
from pathlib import Path

import cv2
import numpy as np
from scipy import ndimage as ndi

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "experiments/ALN-EXP-067_20261110_DAC_TINH_VET_TRONG_BOX_CHUYEN_GIA"))
sys.path.insert(0, str(ROOT / "experiments/ALN-EXP-065_20261109_KHAO_SAT_TINH_HUONG_BE_MAT"))
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "docs/records/references/ALN-REF-018"))
import do_vet_box as D  # noqa: E402
import quet_nau_do as Q  # noqa: E402

TL, NOI, K_MANG, MO, DT_MIN = 0.30, 0.25, 2.5, 0.2, 0.05
TRE = False   # bật trễ (hysteresis) — thử phiên 34; mặc định TẮT để không đổi số đo đã chạy


def mask_khung(r):
    if r["bo"] == "Hydro":
        m = D.mask_hydro(cv2.imread(str(D.HY / r["tep"])))
        return np.ascontiguousarray(m.T)
    return Q.mask_sam(r["tep"])


def khoi_v2_px(r, im, mk):
    """Bản PIXEL (thay tô khung vết — khung vết to làm vùng phình, ô 6): dùng bản đồ nền v4 (tra_mang) →
    pixel tối / sáng: |ảnh − nền| / nền ≥ 0,30 (cùng thước tỉ lệ tương phản QĐ 217) · pixel màu: ΔE Lab so trung vị vùng quanh box ≥ 15
    (⇔ tương phản màu 0,30 của v4) · KHE: bỏ pixel khe trừ khi thuộc mảng dày (còn sau MỞ bán kính 0,2 sợi) · trong box nới 0,25 sợi
    ∩ mask · bỏ mảnh < 0,01 sợi²."""
    sys.path.insert(0, str(HERE))
    import nen_theo_soi_v4 as V4
    soi = r["soi"]
    H, W = mk.shape
    bx, by, bw, bh = r["box"]
    p = NOI * soi
    X0, Y0, X1, Y1 = int(max(0, bx - p)), int(max(0, by - p)), int(min(W, bx + bw + p)), int(min(H, by + bh + p))
    _, M = V4.do("sua_khoi", {"path": r["anh_do"], "box": None, "soi": soi}, mask=mk, out=ROOT / "runs/ALN-EXP-068/px_sua", tra_mang=True)
    ox, oy = M["o0"]
    G, nen, khe = M["G"], M["nen"].astype(np.float32), M["khe"]
    nen = np.where(np.isfinite(nen), nen, np.nan)
    if np.isnan(nen).any():   # khe / chỗ thiếu nền → lấp bằng trung vị cửa sổ 1 sợi
        fill = ndi.generic_filter(np.nan_to_num(nen, nan=0), lambda a: np.median(a[a > 0]) if (a > 0).any() else 0, size=max(3, int(soi) | 1)) \
            if nen.size < 400_000 else np.full_like(nen, np.nanmedian(nen))
        nen = np.where(np.isnan(nen), fill, nen)
    gh, gw = G.shape
    o = np.zeros((H, W), bool)
    trong = np.zeros((H, W), bool)
    trong[Y0:Y1, X0:X1] = True
    trong &= mk
    sl = (slice(oy, oy + gh), slice(ox, ox + gw))
    t = np.zeros((H, W), np.float32)
    with np.errstate(invalid="ignore", divide="ignore"):
        t[sl] = (G - nen) / np.maximum(nen, 1)
    toi, sang = (t <= -TL) & trong, (t >= TL) & trong
    lab = cv2.cvtColor(im, cv2.COLOR_BGR2LAB).astype(np.float32)
    vv = lab[Y0:Y1, X0:X1][mk[Y0:Y1, X0:X1]]
    med = np.median(vv, axis=0) if len(vv) else np.zeros(3)
    dE = np.sqrt(((lab - med) ** 2).sum(2))
    a_ = lab[..., 1] - 128
    b_ = lab[..., 2] - 128
    C = np.sqrt(a_ ** 2 + b_ ** 2)
    Cm = float(np.sqrt((med[1] - 128) ** 2 + (med[2] - 128) ** 2))
    mau = (dE >= 15) & (C - Cm >= 8) & trong     # màu: lệch màu VÀ đậm màu hơn (không bắt chỉ tối / sáng)
    khe_full = np.zeros((H, W), bool)
    khe_full[sl] = khe
    r_mo = max(1, int(round(MO * soi)))
    ker = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r_mo + 1, 2 * r_mo + 1))
    out = np.zeros((H, W), bool)
    for m in (toi, sang, mau):
        day = cv2.morphologyEx(m.astype(np.uint8), cv2.MORPH_OPEN, ker).astype(bool)
        out |= (m & ~khe_full) | day
    out = cv2.morphologyEx(out.astype(np.uint8), cv2.MORPH_OPEN, np.ones((2, 2), np.uint8)).astype(bool)
    labl, n = ndi.label(out)
    if n:
        dt = np.bincount(labl.ravel())[1:] / soi ** 2
        out = np.isin(labl, np.nonzero(dt >= 0.01)[0] + 1)
        labl, n = ndi.label(out)
    if not out.any():
        return None, out, out
    ys, xs = np.nonzero(out)
    kh = {"x": [int(xs.min()), int(ys.min()), int(np.ptp(xs) + 1), int(np.ptp(ys) + 1)],
          "dien_tich_soi2": round(float(out.sum() / soi ** 2), 3), "vung_tren_box": round(float(out.sum() / max(1, bw * bh)), 3),
          "so_manh": int(n), "toi_sang_mau_soi2": [round(float((out & x).sum() / soi ** 2), 3) for x in (toi, sang, mau)]}
    return kh, out, out


def v4_maps(path, mk, soi, cache_dir):
    """Bản đồ nền v4 cả khung — tính 1 lần / khung, lưu npz (QĐ 227 dùng lại giữa các lớp)."""
    cache_dir = Path(cache_dir)
    f = cache_dir / f"{Path(path).stem}.npz"
    if f.exists():
        z = np.load(f)
        return {"G": z["G"], "nen": z["nen"], "khe": z["khe"], "o0": tuple(z["o0"])}
    sys.path.insert(0, str(HERE))
    import nen_theo_soi_v4 as V4
    _, M = V4.do("maps", {"path": str(path), "box": None, "soi": soi}, mask=mk, out=cache_dir / "px", tra_mang=True)
    nen = M["nen"].astype(np.float32)
    if np.isnan(nen).any():
        nen = np.where(np.isnan(nen), np.nanmedian(nen), nen)
    cache_dir.mkdir(parents=True, exist_ok=True)
    np.savez_compressed(f, G=M["G"].astype(np.float32), nen=nen, khe=M["khe"], o0=np.array(M["o0"]))
    return {"G": M["G"], "nen": nen, "khe": M["khe"], "o0": M["o0"]}


def vung_box(maps, im, mk, box, soi):
    """Vùng vết PIXEL trong 1 box (luật khoi_v2_px, dùng bản đồ có sẵn) → (khối dict | None, vùng bool, t)."""
    H, W = mk.shape
    bx, by, bw, bh = box
    p = NOI * soi
    X0, Y0, X1, Y1 = int(max(0, bx - p)), int(max(0, by - p)), int(min(W, bx + bw + p)), int(min(H, by + bh + p))
    trong = np.zeros((H, W), bool)
    trong[Y0:Y1, X0:X1] = True
    trong &= mk
    ox, oy = maps["o0"]
    G, nen, khe = maps["G"], maps["nen"], maps["khe"]
    gh, gw = G.shape
    sl = (slice(oy, oy + gh), slice(ox, ox + gw))
    t = np.zeros((H, W), np.float32)
    with np.errstate(invalid="ignore", divide="ignore"):
        t[sl] = (G - nen) / np.maximum(nen, 1)
    toi, sang = (t <= -TL) & trong, (t >= TL) & trong
    lab = cv2.cvtColor(im[Y0:Y1, X0:X1], cv2.COLOR_BGR2LAB).astype(np.float32)
    mloc = mk[Y0:Y1, X0:X1]
    med = np.median(lab[mloc], axis=0) if mloc.any() else np.array([128, 128, 128], np.float32)
    dE = np.sqrt(((lab - med) ** 2).sum(2))
    C = np.sqrt((lab[..., 1] - 128) ** 2 + (lab[..., 2] - 128) ** 2)
    Cm = float(np.sqrt((med[1] - 128) ** 2 + (med[2] - 128) ** 2))
    mau = np.zeros((H, W), bool)
    mau[Y0:Y1, X0:X1] = (dE >= 15) & (C - Cm >= 8)
    mau &= trong
    khe_full = np.zeros((H, W), bool)
    khe_full[sl] = khe
    r_mo = max(1, int(round(MO * soi)))
    ker = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r_mo + 1, 2 * r_mo + 1))
    out = np.zeros((H, W), bool)
    for m in (toi, sang, mau):
        day = cv2.morphologyEx(m.astype(np.uint8), cv2.MORPH_OPEN, ker).astype(bool)
        out |= (m & ~khe_full) | day
    out = cv2.morphologyEx(out.astype(np.uint8), cv2.MORPH_OPEN, np.ones((2, 2), np.uint8)).astype(bool)
    labl, n = ndi.label(out)
    if n:
        dt = np.bincount(labl.ravel())[1:] / soi ** 2
        out = np.isin(labl, np.nonzero(dt >= 0.01)[0] + 1)
        labl, n = ndi.label(out)
    if TRE and out.any():
        # TRỄ (hysteresis, Andy phiên 34: C1:003 "khung trúng nhưng không phủ hết vết"): lõi đạt ngưỡng 0,30 / ΔE 15 → LAN sang pixel
        # LIỀN KỀ yếu hơn (|t| ≥ 0,15 hoặc ΔE ≥ 8) trong box — lấy cả viền nhạt quanh lõi; pixel yếu đứng riêng không lấy.
        # v2 (bản 1 lan trùm cả box: |t| 0,15 / ΔE 8 ≈ lệch sáng tự nhiên của mặt sợi) → siết: |t| ≥ 0,22 hoặc ΔE ≥ 12,
        # và chỉ trong vòng 0,5 sợi quanh lõi
        yeu = (np.abs(t) >= 0.22) & trong
        yeu_mau = np.zeros((H, W), bool)
        yeu_mau[Y0:Y1, X0:X1] = dE >= 12
        gan = ndi.binary_dilation(out, iterations=max(1, int(0.5 * soi)))
        yeu = (yeu | yeu_mau) & trong & gan & ~(khe_full & ~out)
        out = ndi.binary_propagation(out, mask=yeu | out)
        labl, n = ndi.label(out)
    if not out.any():
        return None, out, t
    ys, xs = np.nonzero(out)
    w_, h_ = int(np.ptp(xs) + 1), int(np.ptp(ys) + 1)
    kh = {"x": [int(xs.min()), int(ys.min()), w_, h_], "so_px": int(out.sum()), "so_manh": int(n),
          "tl_tb": float(np.abs(t[out]).mean()),
          "toi_sang_mau_px": [int((out & x).sum()) for x in (toi, sang, mau)]}
    return kh, out, t


def khoi_v2(r, vet, im, mk):
    soi = r["soi"]
    H, W = mk.shape
    bx, by, bw, bh = r["box"]
    p = NOI * soi
    X0, Y0, X1, Y1 = int(max(0, bx - p)), int(max(0, by - p)), int(min(W, bx + bw + p)), int(min(H, by + bh + p))
    trong = np.zeros((H, W), bool)
    trong[Y0:Y1, X0:X1] = True
    trong &= mk
    vung = np.zeros((H, W), bool)
    # (1) vết rõ v4: tối + màu + SÁNG (sửa A), tâm trong box, tô theo khung vết rồi cắt theo box (sửa B), lấy HẾT (sửa C)
    for v in vet:
        if v["ti_le_tuong_phan"] < TL or v["loai"] not in ("toi", "mau", "sang"):
            continue
        cx, cy = v["tam_xy"]
        if not (X0 <= cx <= X1 and Y0 <= cy <= Y1):
            continue
        x, y, w, h = v["x"]
        vung[y:y + h, x:x + w] = True
    # (2) mảng dày tối / sáng (sửa D': không phụ thuộc dò khe)
    g = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY).astype(np.float32)
    gm = np.where(mk, g, np.nan)
    s = max(3, int(3 * soi / 4)) | 1
    small = cv2.resize(np.nan_to_num(gm, nan=float(np.nanmedian(gm))), (W // 4, H // 4), interpolation=cv2.INTER_AREA)
    nen = cv2.resize(ndi.median_filter(small, size=s), (W, H), interpolation=cv2.INTER_LINEAR)
    lech = g - nen
    mad = 1.4826 * float(np.median(np.abs(lech[mk] - np.median(lech[mk])))) or 1.0
    r_mo = max(1, int(round(MO * soi)))
    ker = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r_mo + 1, 2 * r_mo + 1))
    mang = np.zeros((H, W), bool)
    for dau in (-1, 1):
        m = (dau * lech >= K_MANG * mad) & trong
        m = cv2.morphologyEx(m.astype(np.uint8), cv2.MORPH_OPEN, ker).astype(bool)
        lab, n = ndi.label(m)
        if n:
            dt = np.bincount(lab.ravel())[1:] / soi ** 2
            mang |= np.isin(lab, np.nonzero(dt >= DT_MIN)[0] + 1)
    vung = (vung | mang) & trong
    lab, n = ndi.label(vung)
    if not vung.any():
        return None, vung, mang
    ys, xs = np.nonzero(vung)
    kh = {"x": [int(xs.min()), int(ys.min()), int(np.ptp(xs) + 1), int(np.ptp(ys) + 1)],
          "dien_tich_soi2": round(float(vung.sum() / soi ** 2), 3), "vung_tren_box": round(float(vung.sum() / max(1, bw * bh)), 3),
          "so_manh": int(n), "mang_day_soi2": round(float(mang.sum() / soi ** 2), 3)}
    return kh, vung, mang


def main():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    K = json.loads((ROOT / "runs/ALN-EXP-068/ket_qua.json").read_text(encoding="utf-8"))["viec"]
    rows = {int(r["o"]): r for r in csv.DictReader(open(HERE / "figs/tam_kiem_50.csv", encoding="utf-8"))}
    ca = [(f"o{o}", rows[o]["vet"], rows[o]["tep"]) for o in (5, 6, 7, 11)] + [("C2_062", "C2:062_01", "Cable_2/images/02/C02_B02_frame_000074.png")]
    out = HERE / "figs/sua_khoi"
    out.mkdir(parents=True, exist_ok=True)
    ket = {}
    for ten, vet_id, tep in ca:
        r = next(x for x in K if x.get("vet") == vet_id and x.get("tep") == tep)
        im = cv2.imread(r["anh_do"])
        mk = mask_khung(r)
        px = json.loads((ROOT / "runs/ALN-EXP-068/px" / f"{Path(r['anh_do']).stem}.json").read_text(encoding="utf-8"))
        kh, vung, mang = khoi_v2_px(r, im, mk)
        ket[ten] = {"vet": vet_id, "truoc_v4": r["v4"]["khoi"], "sau": kh}
        rgb = cv2.cvtColor(im, cv2.COLOR_BGR2RGB)
        bx, by, bw, bh = [int(v) for v in r["box"]]
        p = int(1.5 * r["soi"])
        X0, Y0, X1, Y1 = max(0, bx - p), max(0, by - p), bx + bw + p, by + bh + p
        f, ax = plt.subplots(1, 3, figsize=(13, 6))
        for a in ax:
            a.imshow(rgb[Y0:Y1, X0:X1])
            a.add_patch(plt.Rectangle((bx - X0, by - Y0), bw, bh, fill=False, ec="deepskyblue", lw=2))
            a.set_xticks([]); a.set_yticks([])
        if r["v4"]["khoi"]:
            x, y, w, h = r["v4"]["khoi"]
            ax[0].add_patch(plt.Rectangle((x - X0, y - Y0), w, h, fill=False, ec="red", lw=2))
        ov = rgb[Y0:Y1, X0:X1].copy()
        vv = vung[Y0:Y1, X0:X1]
        ov[vv] = (0.45 * ov[vv] + 0.55 * np.array([255, 0, 255])).astype(np.uint8)
        ax[1].imshow(ov)
        ax[1].add_patch(plt.Rectangle((bx - X0, by - Y0), bw, bh, fill=False, ec="deepskyblue", lw=2))
        if kh:
            x, y, w, h = kh["x"]
            ax[2].add_patch(plt.Rectangle((x - X0, y - Y0), w, h, fill=False, ec="lime", lw=2.5))
        ax[0].set_title("TRƯỚC: khối v4 (đỏ)", fontsize=10)
        ax[1].set_title("SAU: vùng vết máy đếm (tím)", fontsize=10)
        ax[2].set_title(f"SAU: khung vùng (xanh lá)\nvùng / box {kh['vung_tren_box'] if kh else 0} · {kh['so_manh'] if kh else 0} mảnh", fontsize=10)
        f.suptitle(f"{ten} — {vet_id} · xanh dương = box người", fontsize=11)
        f.tight_layout()
        f.savefig(out / f"{ten}.png", dpi=80)
        plt.close(f)
        print(ten, ket[ten])
    (ROOT / "runs/ALN-EXP-068/sua_khoi_thu.json").write_text(json.dumps(ket, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
