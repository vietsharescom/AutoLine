"""Chi so "bam pixel" theo lop — ALN-EXP-139 v0.3 §3a (FID-000 v1.0 M7 giao cho README nay; QD 356 / 359).

Khoa giao thuc (de hai nguoi code ra cung so):
- skeleton = thinning Zhang–Suen 2D (cung thuat toan skimage.morphology.skeletonize 2D; may Andy khong co scikit-image
  -> cai dat tai day, co canary), anh nhi phan GOC (khong resize), connectivity 8.
- KHONG xoa gi khoi Reference. Mask MAY: nhanh metric loc thanh phan < (0,1 soi)^2, bao dien tich bi loai.
- Tia nhanh cut (endpoint -> junction) co chieu dai geodesic < 0,25 soi; giu ket qua truoc / sau tia.
- skeleton_recall / precision: nearest-neighbor <= tau, bao rieng hai chieu. centerline p50 / p95: doi xung (gop hai chieu).
- fragment_recall: fragment Reference "bat" khi >= 50 % chieu dai skeleton cua no co skeleton may trong <= tau.
- false_connection_rate: % thanh phan lien thong mask may cham >= 2 instance Reference doc lap.
- Quy uoc rong: Reference rong -> loai (raise); may rong -> chat luong NOT_EVALUABLE; skeleton may rong sau loc -> recall 0,
  precision NOT_EVALUABLE.
"""
from __future__ import annotations

import cv2
import numpy as np
from scipy import ndimage as ndi

NOT_EVALUABLE = "NOT_EVALUABLE"
TAU_SOI = 0.1
TAU_MIN_PX = 2.0
TIA_NHANH_SOI = 0.25
LOC_THANH_PHAN_SOI = 0.1
NHOM_BE_RONG = ((0.0, 0.1, "<0,1 soi"), (0.1, 0.3, "0,1-0,3 soi"), (0.3, float("inf"), ">0,3 soi"))
_K8 = np.ones((3, 3), dtype=int)


def _b(m) -> np.ndarray:
    return np.asarray(m) > 0


def tau(soi_px: float) -> float:
    """tau chinh = max(2 px, 0,1 be rong soi cua video)."""
    return max(TAU_MIN_PX, TAU_SOI * float(soi_px))


# ------------------------------------------------------------------ skeleton (Zhang–Suen)
def skeleton(m) -> np.ndarray:
    """Thinning Zhang–Suen (1984), 8-lien thong; vien anh coi la 0."""
    img = np.pad(_b(m).astype(np.uint8), 1)
    while True:
        doi = False
        for buoc in (0, 1):
            p2, p3, p4 = img[:-2, 1:-1], img[:-2, 2:], img[1:-1, 2:]
            p5, p6, p7 = img[2:, 2:], img[2:, 1:-1], img[2:, :-2]
            p8, p9 = img[1:-1, :-2], img[:-2, :-2]
            nb = [p2, p3, p4, p5, p6, p7, p8, p9]
            b = sum(x.astype(int) for x in nb)
            seq = nb + [p2]
            a = sum(((seq[i] == 0) & (seq[i + 1] == 1)).astype(int) for i in range(8))
            if buoc == 0:
                c1, c2 = p2 * p4 * p6, p4 * p6 * p8
            else:
                c1, c2 = p2 * p4 * p8, p2 * p6 * p8
            xoa = (img[1:-1, 1:-1] == 1) & (b >= 2) & (b <= 6) & (a == 1) & (c1 == 0) & (c2 == 0)
            if xoa.any():
                img[1:-1, 1:-1][xoa] = 0
                doi = True
        if not doi:
            break
    return img[1:-1, 1:-1].astype(bool)


def _so_lang_gieng(sk: np.ndarray) -> np.ndarray:
    return ndi.convolve(sk.astype(int), _K8, mode="constant") - sk.astype(int)


def tia_nhanh(sk, nguong_px: float) -> np.ndarray:
    """Tia nhanh cut: tu endpoint di theo duong (nut bac 2) toi junction; chieu dai geodesic (1 · √2) < nguong -> xoa.
    Thanh phan khong co junction (mot duong) giu nguyen."""
    sk = _b(sk).copy()
    for _ in range(3):                                     # tia lap vai lan (nhanh lo ra sau lan tia dau)
        nb = _so_lang_gieng(sk) * sk
        ends = list(zip(*np.nonzero(nb == 1)))
        xoa_any = False
        for e in ends:
            duong, dai, cur, prev = [e], 0.0, e, None
            while True:
                y, x = cur
                ke = [(y + dy, x + dx) for dy in (-1, 0, 1) for dx in (-1, 0, 1)
                      if (dy or dx) and 0 <= y + dy < sk.shape[0] and 0 <= x + dx < sk.shape[1] and sk[y + dy, x + dx]
                      and (y + dy, x + dx) != prev]
                if len(ke) != 1:
                    break
                nxt = ke[0]
                if nb[nxt] >= 3:                            # cham junction
                    dai += float(np.hypot(nxt[0] - y, nxt[1] - x))
                    if dai < nguong_px:
                        for p in duong:
                            sk[p] = False
                        xoa_any = True
                    break
                dai += float(np.hypot(nxt[0] - y, nxt[1] - x))
                prev, cur = cur, nxt
                duong.append(cur)
        if not xoa_any:
            break
    return skeleton(sk)                                    # lam mong lai: bo pixel tiep giap con sot cua nhanh da tia


def loc_nhieu_may(m, soi_px: float):
    """Chi mask MAY: bo thanh phan lien thong (8) < (0,1 soi)^2. Tra (mask_sau, dien_tich_bi_loai_px)."""
    m = _b(m)
    lab, n = ndi.label(m, structure=_K8)
    if n == 0:
        return m, 0
    s = ndi.sum(m, lab, index=np.arange(1, n + 1))
    nguong = (LOC_THANH_PHAN_SOI * float(soi_px)) ** 2
    giu = np.isin(lab, np.arange(1, n + 1)[s >= nguong])
    return giu, int(m.sum() - giu.sum())


# ------------------------------------------------------------------ khoang cach nearest-neighbor
def _dt_toi(sk) -> np.ndarray:
    """Khoang cach Euclid tu moi pixel toi pixel skeleton gan nhat."""
    sk = _b(sk)
    if not sk.any():
        return np.full(sk.shape, np.inf)
    return ndi.distance_transform_edt(~sk)


def skeleton_metrics(may, ref, soi_px: float) -> dict:
    """skeleton_recall / precision (<= tau) + centerline_distance p50 / p95 (px va soi). Ref rong -> ValueError."""
    ref, may = _b(ref), _b(may)
    if not ref.any():
        raise ValueError("Reference rong — loai khoi mau")
    t = tau(soi_px)
    nhanh = TIA_NHANH_SOI * float(soi_px)
    sr = tia_nhanh(skeleton(ref), nhanh)
    may_loc, loai = loc_nhieu_may(may, soi_px)
    sm = tia_nhanh(skeleton(may_loc), nhanh)
    out = {"tau_px": t, "dien_tich_may_bi_loc_px": loai, "n_skel_ref": int(sr.sum()), "n_skel_may": int(sm.sum())}
    if not sm.any():
        out.update(skeleton_recall=0.0, skeleton_precision=NOT_EVALUABLE, centerline_p50_px=NOT_EVALUABLE,
                   centerline_p95_px=NOT_EVALUABLE, centerline_p50_soi=NOT_EVALUABLE)
        return out
    d_ref_toi_may = _dt_toi(sm)[sr]
    d_may_toi_ref = _dt_toi(sr)[sm]
    gop = np.concatenate([d_ref_toi_may, d_may_toi_ref])
    out.update(skeleton_recall=float((d_ref_toi_may <= t).mean()),
               skeleton_precision=float((d_may_toi_ref <= t).mean()),
               centerline_p50_px=float(np.percentile(gop, 50)), centerline_p95_px=float(np.percentile(gop, 95)),
               centerline_p50_soi=float(np.percentile(gop, 50)) / float(soi_px))
    return out


def fragment_recall(may, ref_fragments: list, soi_px: float) -> dict:
    """ref_fragments = [mask tung fragment Reference (instance_id + fragment_id)]. Bao ti le fragment + ti le chieu dai tong."""
    t = tau(soi_px)
    may_loc, _ = loc_nhieu_may(may, soi_px)
    dt = _dt_toi(skeleton(may_loc))
    bat, dai_bat, dai_tong = 0, 0, 0
    for f in ref_fragments:
        sk = skeleton(f)
        if not sk.any():
            continue
        trong = int((dt[sk] <= t).sum())
        dai_tong += int(sk.sum())
        dai_bat += trong
        bat += int(trong >= 0.5 * sk.sum())
    n = sum(1 for f in ref_fragments if skeleton(f).any())
    return {"fragment_recall": (bat / n) if n else NOT_EVALUABLE, "ti_le_chieu_dai": (dai_bat / dai_tong) if dai_tong else NOT_EVALUABLE,
            "n_fragment": n}


def false_connection_rate(may, ref_instances: list) -> float | str:
    """% thanh phan lien thong (8) cua mask may cham >= 2 instance Reference doc lap."""
    lab, n = ndi.label(_b(may), structure=_K8)
    if n == 0:
        return NOT_EVALUABLE
    sai = 0
    for i in range(1, n + 1):
        tp = lab == i
        if sum(1 for r in ref_instances if np.logical_and(tp, _b(r)).any()) >= 2:
            sai += 1
    return sai / n


def be_rong_vet(ref, soi_px: float, sampling_scale: float = 1.0) -> dict:
    """2 x distance transform − 1 (quy uoc tam pixel) tai skeleton Reference (bo endpoint / junction / khoang cach 0)
    -> median + p10 / p90."""
    ref = _b(ref)
    sk = skeleton(ref)
    nb = _so_lang_gieng(sk) * sk
    lo = sk & (nb == 2)
    d = ndi.distance_transform_edt(ref)[lo]
    d = d[d > 0]
    if d.size == 0:
        return {"width_px": NOT_EVALUABLE}
    w = 2.0 * d - 1.0                                      # quy uoc tam pixel: dai 1 px -> d = 1 -> 1; 3 px -> d = 2 -> 3
    med = float(np.median(w))
    nhom = next(t for lo_, hi, t in NHOM_BE_RONG if lo_ <= med / soi_px < hi)
    return {"width_px": med, "width_px_p10": float(np.percentile(w, 10)), "width_px_p90": float(np.percentile(w, 90)),
            "width_strand_ratio": med / float(soi_px), "sampling_scale": sampling_scale, "nhom_be_rong": nhom,
            "ultra_thin_px": bool(1.0 <= med <= 3.0)}


def bien(m) -> np.ndarray:
    """Pixel bien = pixel mask co >= 1 lan can 4 ngoai mask."""
    m = _b(m)
    er = cv2.erode(m.astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_CROSS, (3, 3)), borderType=cv2.BORDER_CONSTANT,
                   borderValue=0).astype(bool)
    return m & ~er


def boundary_f_tau(may, ref, tau_px: float) -> float | str:
    """F1 giua bien may va bien Reference, khop khi khoang cach <= tau."""
    bm, br = bien(may), bien(ref)
    if not br.any():
        raise ValueError("Reference rong — loai khoi mau")
    if not bm.any():
        return NOT_EVALUABLE
    p = float((_dt_toi(br)[bm] <= tau_px).mean())
    r = float((_dt_toi(bm)[br] <= tau_px).mean())
    return 2 * p * r / (p + r) if p + r else 0.0


def iou(may, ref) -> float | str:
    may, ref = _b(may), _b(ref)
    if not ref.any():
        raise ValueError("Reference rong — loai khoi mau")
    if not may.any():
        return NOT_EVALUABLE
    return float(np.logical_and(may, ref).sum() / np.logical_or(may, ref).sum())


DUNG_SAI_TI_LE = 0.2      # Andy Tin #1986: "đường biên của mask cho tolerance +/- 20 % vẫn là ok để tính IoU"


def be_rong_ref_px(ref) -> float:
    """Bề rộng điển hình của vết Reference = trung vị (2 × distance transform − 1) trên skeleton (cùng quy ước be_rong_vet)."""
    ref = _b(ref)
    sk = skeleton(ref)
    d = ndi.distance_transform_edt(ref)[sk]
    d = d[d > 0]
    return float(np.median(2.0 * d - 1.0)) if d.size else 1.0


def iou_dung_sai(may, ref, ti_le: float = DUNG_SAI_TI_LE) -> dict:
    """IoU có dung sai mép (Andy Tin #1986). d = max(1 px, ti_le × bề rộng vết Reference).
    Dải mép ±d quanh biên Reference = vùng BỎ QUA (không cộng, không trừ). Ngoài dải: lõi = Reference co vào d;
    iou_dung_sai = |máy ∩ lõi| / (|lõi| + |máy cách mép Reference > d|). Lệch mép ≤ d → 1; máy chỉ tô một chấm → thấp
    (bản đầu "1 − sai/hợp" cho chấm nhỏ 0,44 vì miễn cả dải mép — đã bỏ). Lõi rỗng (vết quá mảnh) → dùng skeleton làm lõi."""
    may, ref = _b(may), _b(ref)
    if not ref.any():
        raise ValueError("Reference rong — loai khoi mau")
    if not may.any():
        return {"iou_dung_sai": NOT_EVALUABLE}
    w = be_rong_ref_px(ref)
    d = max(1.0, ti_le * w)
    ngoai = ndi.distance_transform_edt(~ref) <= d          # Reference nở ra d
    loi = ndi.distance_transform_edt(ref) > d              # lõi Reference (co vào d)
    if not loi.any():
        loi = skeleton(ref)
    thua = int((may & ~ngoai).sum())
    thieu = int((loi & ~may).sum())
    trung = int((may & loi).sum())
    return {"iou_dung_sai": trung / (int(loi.sum()) + thua), "dung_sai_px": d, "be_rong_ref_px": w,
            "px_thua_ro": thua, "px_thieu_ro": thieu}


BOX_PHU_MIN = 0.9         # Andy Tin #1993 / #1999: box phủ ≥ 90 % pixel vết GT
BOX_TO_MAX = 2.0          # box máy ≤ 2 × box bao sát vết GT (ngưỡng đề xuất, chưa hiệu chuẩn)


def _aabb(m):
    ys, xs = np.nonzero(m)
    return None if not len(xs) else (int(xs.min()), int(ys.min()), int(xs.max()) + 1, int(ys.max()) + 1)


def box_3_cau(may, ref, phu_min: float = BOX_PHU_MIN, to_max: float = BOX_TO_MAX) -> dict:
    """Thước định vị mức BOX theo mask GT đã verify (Andy Tin #1993 / #1999). Box máy = khung bao sát mask máy.
    (1) cham_vet: mask máy chạm mask GT · (2) box_phu: % pixel GT nằm trong box máy ≥ phu_min ·
    (3) box_to: diện tích box máy / box bao sát GT ≤ to_max. dat_box = cả 3. Máy rỗng → không đạt."""
    may, ref = _b(may), _b(ref)
    if not ref.any():
        raise ValueError("Reference rong — loai khoi mau")
    if not may.any():
        return {"cham_vet": False, "box_phu": 0.0, "box_to": NOT_EVALUABLE, "dat_box": False}
    a, g = _aabb(may), _aabb(ref)
    trong = np.zeros_like(ref)
    trong[a[1]:a[3], a[0]:a[2]] = True
    phu = float((ref & trong).sum() / ref.sum())
    to = ((a[2] - a[0]) * (a[3] - a[1])) / ((g[2] - g[0]) * (g[3] - g[1]))
    cham = bool((may & ref).any())
    return {"cham_vet": cham, "box_phu": phu, "box_to": float(to), "dat_box": cham and phu >= phu_min and to <= to_max}


def do_nhay_tau(may, ref, soi_px: float, muc=(None, 0.05, 0.1, 0.2)) -> dict:
    """Bao skeleton_recall / precision tai tau ∈ {2 px · 0,05 · 0,1 · 0,2 soi} (None = 2 px)."""
    ref, may = _b(ref), _b(may)
    nhanh = TIA_NHANH_SOI * float(soi_px)
    sr = tia_nhanh(skeleton(ref), nhanh)
    sm = tia_nhanh(skeleton(loc_nhieu_may(may, soi_px)[0]), nhanh)
    out = {}
    for k in muc:
        t = 2.0 if k is None else k * float(soi_px)
        ten = "2px" if k is None else f"{k}soi"
        if not sm.any():
            out[ten] = {"recall": 0.0, "precision": NOT_EVALUABLE}
            continue
        out[ten] = {"recall": float((_dt_toi(sm)[sr] <= t).mean()), "precision": float((_dt_toi(sr)[sm] <= t).mean())}
    return out


NHOM_LOP = {"AREA_MASK": ("ABRASION", "DEPOSIT", "CRUSHED", "WELDED_STRAND", "BROKEN_STRAND"),
            "THIN_STRUCTURE": ("LONG_SCRATCH",),
            "RELATIONAL_GEOMETRY": ("SPACED_STRAND", "BENT_STRAND")}


def nhom_lop(lop: str) -> str:
    for k, v in NHOM_LOP.items():
        if lop in v:
            return k
    raise ValueError(f"lop khong co trong cay 8 lop: {lop}")


def chat_luong(lop: str, may, ref, soi_px: float) -> dict:
    """Chat luong co dieu kien theo nhom lop. RELATIONAL_GEOMETRY -> Q2 NOT_EVALUABLE (thieu chi so dac thu, v0.3)."""
    g = nhom_lop(lop)
    if g == "RELATIONAL_GEOMETRY":
        return {"nhom": g, "q2": NOT_EVALUABLE, "ly_do": "RELATIONAL_GEOMETRY — chi so hinh hoc dac thu o backlog",
                **(box_3_cau(may, ref) if _b(ref).any() else {})}
    if not _b(may).any():
        return {"nhom": g, "q2": NOT_EVALUABLE, "ly_do": "NO_VALID_MASK"}
    out = {"nhom": g, "iou": iou(may, ref), "boundary_f_tau": boundary_f_tau(may, ref, tau(soi_px))}
    out.update(iou_dung_sai(may, ref))
    out.update(box_3_cau(may, ref))
    if g == "THIN_STRUCTURE":
        out.update(skeleton_metrics(may, ref, soi_px))
    return out
