"""ALN-EXP-044 (QĐ 163): đo bề rộng sợi (px) bằng khoảng cách khe tối giữa sợi trong dải cáp + luật gộp vết dài QĐ 133 Q1.

Quy ước: cáp DỌC (LineVue) — trục cáp = trục y; đường cắt vuông góc trục cáp = hàng ảnh.
Box dạng [x0, y0, x1, y1] (box thẳng). Box xoay không xử lý ở đây (người gọi bỏ qua + gắn cờ).
"""
import numpy as np

KHE_MIN = 15          # px — khoảng cách khe nhỏ hơn coi là nhiễu kết cấu
BUOC_HANG = 4         # lấy 1 hàng / 4 hàng
GIUA = 0.6            # chỉ giữ khoảng cách có điểm giữa trong 60 % giữa dải (mép bị méo phối cảnh trụ)
MEP = 0.1             # bỏ 10 % mỗi mép khi tìm khe (mép cáp / nền)
SIGMA_NEN = 20.0      # px — trừ nền mượt (bóng đổ, độ cong) trước khi tìm khe
NHAT_QUAN = 0.5       # ≥ 50 % khoảng cách nằm trong ± 20 % trung vị → nhận; ít hơn = không có sọc đều
SO_KC_MIN = 20        # cần ≥ 20 khoảng cách (gộp các hàng)


def _doan_dai_nhat(hang_mask):
    idx = np.flatnonzero(hang_mask)
    if idx.size == 0:
        return None
    cat = np.flatnonzero(np.diff(idx) > 1)
    dau = np.r_[0, cat + 1]
    cuoi = np.r_[cat, idx.size - 1]
    k = int(np.argmax(cuoi - dau))
    return int(idx[dau[k]]), int(idx[cuoi[k]]) + 1


def _vung_giua(mask):
    """Mask chỉ giữ 60 % giữa dải theo từng hàng (tránh mép cáp dọc làm lệch hướng)."""
    m = np.asarray(mask, dtype=bool)
    g = np.zeros_like(m)
    for y in range(m.shape[0]):
        d = _doan_dai_nhat(m[y])
        if d is None:
            continue
        a, b = d
        cat = int((b - a) * (1 - GIUA) / 2)
        g[y, a + cat:b - cat] = True
    return g


def goc_soi(anh_xam, mask):
    """Góc xoắn của sợi (độ) so với trục cáp dọc, dương = sợi nghiêng sang phải khi đi xuống. None nếu không có hướng rõ.
    Tensor cấu trúc trên 60 % giữa dải: hướng gradient trội vuông góc với sợi."""
    from scipy.ndimage import gaussian_filter
    anh = gaussian_filter(np.asarray(anh_xam, dtype=np.float64), 1.5)
    gy, gx = np.gradient(anh)
    w = _vung_giua(mask)
    if w.sum() < 500:
        return None
    jxx, jyy, jxy = float((gx[w] ** 2).sum()), float((gy[w] ** 2).sum()), float((gx[w] * gy[w]).sum())
    tong = jxx + jyy
    if tong <= 1e-9:
        return None
    do_ro = np.hypot(jxx - jyy, 2 * jxy) / tong        # 0 = không hướng, 1 = một hướng
    if do_ro < 0.3:
        return None
    phi = 0.5 * np.degrees(np.arctan2(2 * jxy, jxx - jyy))   # hướng gradient so với trục x
    return round(float(-phi), 2)


def do_soi(anh_xam, mask):
    """Trả {"soi_px": bề rộng sợi VUÔNG GÓC với sợi = kc_ngang × cos(góc xoắn), "kc_ngang_px", "goc_do", "nhat_quan", "so_kc", "rong_dai_px"}.

    Mỗi hàng (vuông góc trục cáp dọc): đoạn mask dài nhất → trừ nền mượt (Gauss σ 20 px) → bỏ 10 % mỗi mép
    → tìm cực tiểu nổi (khe tối giữa sợi, cách ≥ 15 px) → khoảng cách giữa 2 khe liền nhau, chỉ giữ cặp có điểm giữa trong 60 % giữa dải.
    Gộp mọi hàng: trung vị khoảng cách = bề rộng sợi biểu kiến; nhận khi ≥ 20 khoảng cách và ≥ 50 % nằm trong ± 20 % trung vị.
    """
    from scipy.ndimage import gaussian_filter1d
    from scipy.signal import find_peaks
    anh = np.asarray(anh_xam, dtype=np.float64)
    m = np.asarray(mask, dtype=bool)
    kcs, rongs = [], []
    for y in range(0, anh.shape[0], BUOC_HANG):
        d = _doan_dai_nhat(m[y])
        if d is None:
            continue
        a, b = d
        rongs.append(b - a)
        if b - a < 4 * KHE_MIN:
            continue
        s = anh[y, a:b]
        s = gaussian_filter1d(s, 1.5) - gaussian_filter1d(s, SIGMA_NEN)
        mep = int((b - a) * MEP)
        s = s[mep:(b - a) - mep]
        sd = float(s.std())
        if sd <= 1e-9:
            continue
        pk, _ = find_peaks(-s, distance=KHE_MIN, prominence=1.0 * sd)
        if pk.size < 2:
            continue
        tam = (b - a) / 2 - mep                              # tâm dải trong toạ độ s
        nua = (b - a) * GIUA / 2
        for p1, p2 in zip(pk[:-1], pk[1:]):
            if abs((p1 + p2) / 2 - tam) <= nua:              # chỉ khoảng cách nằm ở 60 % giữa dải
                kcs.append(int(p2 - p1))
    rong = float(np.median(rongs)) if rongs else None
    if len(kcs) < SO_KC_MIN:
        return {"soi_px": None, "nhat_quan": 0.0, "so_kc": len(kcs), "rong_dai_px": rong}
    kc = np.asarray(kcs, dtype=float)
    med = float(np.median(kc))
    nq = float(np.mean(np.abs(kc - med) <= 0.2 * med))
    if nq < NHAT_QUAN:
        return {"soi_px": None, "nhat_quan": round(nq, 3), "so_kc": len(kcs), "rong_dai_px": rong}
    g = goc_soi(anh, m)
    soi = med * np.cos(np.radians(g)) if g is not None else med
    return {"soi_px": round(float(soi), 1), "kc_ngang_px": round(med, 1), "goc_do": g,
            "nhat_quan": round(nq, 3), "so_kc": len(kcs), "rong_dai_px": rong}


def _gop_duoc(a, b, khe_px):
    chong_ngang = min(a[2], b[2]) - max(a[0], b[0])
    if chong_ngang < 0.5 * min(a[2] - a[0], b[2] - b[0]):
        return False
    khe = max(b[1] - a[3], a[1] - b[3])                    # âm = chồng theo trục cáp
    return khe <= khe_px


def gop_vet_dai(boxes, khe_px):
    """Luật QĐ 133 Q1: gộp box cùng trục vết (chồng ngang ≥ 50 % box hẹp) có khe dọc trục cáp ≤ khe_px → box bao. Lặp tới khi ổn định."""
    bs = [list(b) for b in boxes]
    doi = True
    while doi:
        doi = False
        for i in range(len(bs)):
            for j in range(i + 1, len(bs)):
                if _gop_duoc(bs[i], bs[j], khe_px):
                    a, b = bs[i], bs[j]
                    bs[i] = [min(a[0], b[0]), min(a[1], b[1]), max(a[2], b[2]), max(a[3], b[3])]
                    del bs[j]
                    doi = True
                    break
            if doi:
                break
    return bs


def khoa_video(path):
    """Khoá video theo TÊN TỆP gốc LineVue (new_inspection_NN → inspection_NN · old_old_video_N); không khớp → tên tệp."""
    import re
    from pathlib import Path
    m = re.search(r"(new_inspection_\d+|old_old_video_\d+)", str(path))
    return m.group(1).replace("new_", "") if m else Path(str(path)).stem


def soi_cho_anh(anh_xam, mask, video, bang_video, loai_cap):
    """QĐ 164 — bề rộng 1 sợi (px) cho ảnh: (1) bảng video đã khoá (EXP-044) → (2) đo trên ảnh → (3) theo loại cáp suy từ bề rộng dải.
    Trả (soi_px, nguon). loai_cap = [{loai, dai_min, dai_max, soi_px}]."""
    if video in bang_video:
        return bang_video[video], "bang_video"
    kq = do_soi(anh_xam, mask)
    if kq["soi_px"] is not None:
        return kq["soi_px"], "do_anh"
    rong = kq["rong_dai_px"]
    if rong is not None:
        for x in loai_cap:
            if x["dai_min"] <= rong < x["dai_max"]:
                return x["soi_px"], f"loai_cap_{x['loai']}"
    return None, "khong_xac_dinh"
