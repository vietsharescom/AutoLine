"""ALN-FID-008 v0.2 (QĐ 141) — box → mask → OBB (U1, QĐ 140 / ALN-RPT-022).

Hàm thuần (test: tests/test_mask_obb.py, không cần SAM / GPU):
  crop_vuong · cat_vuong · dan_mask · vung_trong_anh   §3.1 crop vuông quanh box, pad (không ép méo), ánh xạ mask về ảnh gốc
  diem_truc                                             §3.2 P2: 3 điểm dương 25 / 50 / 75 % trục dài
  obb_robust                                            §3.3 OBB robust + 3 trạng thái
  gop_cung_truc · co_be_ngang                           §3.4 nhánh B (hình học, không SAM)
  loang                                                 §3.6 nhánh E loang cục bộ theo độ lệch nền (v0.4, QĐ 144, không SAM)
  xu_ly                                                 §3.5 điều phối 1 ảnh (bộ tách mask truyền vào — SAM 3 thật: Sam3Seg)
Toạ độ ảnh: x sang phải, y xuống dưới; góc trục `truc_deg` = atan2(dy, dx) theo độ, quy về [0, 180) (dọc = 90).
Ngưỡng = V3 ghi trước, PROVISIONAL (QĐ 141) — không chỉnh sau khi xem E3 / Q4; chỉ S_min / k_le / g chọn trên pilot.
"""
import math
import time

import numpy as np
from scipy import ndimage

TRANG_THAI = ("obb_generated", "obb_uncertain", "fallback_original_box")
SAM_CANH = 1008                       # SAM 3 ép ảnh về 1.008 × 1.008 (RPT-022 S1)
NGUONG = {                            # §3.3 / §3.4 — V3, PROVISIONAL
    "manh_nho": 0.05, "manh_xa": 3.0,                    # bỏ mảnh < 5 % mask VÀ xa trục > 3 × bề rộng robust
    "pct": (2, 98), "it_px": 50,                         # percentile đầu mút / bề rộng; < 50 px dùng min / max
    "min_px": 10, "dt_box": 0.02, "skel_box": 0.30,      # fallback
    "max_manh": 3, "thuon": 3.0, "goc_them": 5.0,        # uncertain
    "trong_box": 0.70, "mo_rong": 0.20, "dt_lon": 1.5, "ngan": 0.30,
    "gop_goc": 10.0, "gop_ngang": 0.5,                   # gộp cùng trục
    "co_dinh": 3.0, "co_giua": 0.80, "co_dinh2": 1.5,    # co bề ngang
    "lg_sigma": 1.0, "lg_mo": 2, "lg_gieo": 3.0, "lg_loang": 1.5, "lg_giua": 0.80,   # §3.6 loang (v0.4)
}


# ---------- §3.1 crop vuông ----------
def crop_vuong(hw, xyxy, s_min=256, k_le=1.2):
    """Crop vuông cạnh S = max(S_min, k_le × cạnh dài box) quanh tâm box; dời vào trong ảnh khi S ≤ cạnh ảnh, S lớn hơn → ảnh nằm
    trọn trong crop (phần thừa pad 0). → {goc: (x0, y0) có thể âm, S, crop_xyxy: phần nằm trong ảnh}."""
    h, w = hw
    x0b, y0b, x1b, y1b = xyxy
    S = int(math.ceil(max(s_min, k_le * max(x1b - x0b, y1b - y0b))))

    def _goc(c, n):
        lo, hi = (0, n - S) if S <= n else (n - S, 0)
        return int(min(max(math.floor(c - S / 2), lo), hi))
    gx, gy = _goc((x0b + x1b) / 2, w), _goc((y0b + y1b) / 2, h)
    if not (gx <= x0b and gy <= y0b and gx + S >= x1b and gy + S >= y1b):
        raise ValueError(f"box {xyxy} tràn crop {gx, gy, S}")
    return {"goc": (gx, gy), "S": S, "crop_xyxy": (max(0, gx), max(0, gy), min(w, gx + S), min(h, gy + S))}


def _chong(cr, hw):
    gx, gy = cr["goc"]
    x0, y0, x1, y1 = max(0, gx), max(0, gy), min(hw[1], gx + cr["S"]), min(hw[0], gy + cr["S"])
    return (slice(y0, y1), slice(x0, x1)), (slice(y0 - gy, y1 - gy), slice(x0 - gx, x1 - gx))


def vung_trong_anh(cr, hw):
    """S × S bool: ô nào của crop nằm trong ảnh gốc."""
    out = np.zeros((cr["S"], cr["S"]), bool)
    out[_chong(cr, hw)[1]] = True
    return out


def cat_vuong(arr, cr):
    """Ảnh / mask gốc → S × S (pad 0 ngoài ảnh, không co giãn)."""
    out = np.zeros((cr["S"], cr["S"]) + arr.shape[2:], arr.dtype)
    a, c = _chong(cr, arr.shape[:2])
    out[c] = arr[a]
    return out


def dan_mask(m, cr, hw):
    """Mask S × S trong hệ crop → mask H × W ảnh gốc (bỏ phần pad)."""
    out = np.zeros(hw, bool)
    a, c = _chong(cr, hw)
    out[a] = m[c]
    return out


# ---------- hình chữ nhật xoay ----------
def obb_tu_truc(cx, cy, truc_deg, dai, rong):
    """4 đỉnh OBB tâm (cx, cy), trục dài theo `truc_deg`, thứ tự p0 → p1 dọc trục."""
    t = math.radians(truc_deg)
    u, v = (math.cos(t), math.sin(t)), (-math.sin(t), math.cos(t))
    return [[cx + su * dai / 2 * u[0] + sv * rong / 2 * v[0], cy + su * dai / 2 * u[1] + sv * rong / 2 * v[1]]
            for su, sv in ((-1, -1), (1, -1), (1, 1), (-1, 1))]


def _goc(dx, dy):
    return math.degrees(math.atan2(dy, dx)) % 180.0


def goc_lech(a, b):
    d = abs(a - b) % 180.0
    return min(d, 180.0 - d)


def _hinh(goc4):
    """4 đỉnh → (tâm, truc_deg, dài, rộng, 2 đầu mút trục)."""
    p = np.asarray(goc4, float)
    e01, e12 = np.linalg.norm(p[1] - p[0]), np.linalg.norm(p[2] - p[1])
    if e01 >= e12:
        a, b, L, Wd = (p[0] + p[3]) / 2, (p[1] + p[2]) / 2, e01, e12
    else:
        a, b, L, Wd = (p[0] + p[1]) / 2, (p[3] + p[2]) / 2, e12, e01
    return p.mean(0), _goc(*(b - a)), float(L), float(Wd), (a, b)


def _xyxy_goc4(xyxy):
    x0, y0, x1, y1 = xyxy
    return [[x0, y0], [x1, y0], [x1, y1], [x0, y1]]


# ---------- §3.2 điểm dương ----------
def diem_truc(xyxy, obb=None):
    """3 điểm 25 / 50 / 75 % dọc trục dài (OBB nếu có)."""
    _, _, _, _, (a, b) = _hinh(obb if obb is not None else _xyxy_goc4(xyxy))
    return [[float(a[0] + f * (b[0] - a[0])), float(a[1] + f * (b[1] - a[1]))] for f in (0.25, 0.5, 0.75)]


# ---------- §3.3 OBB robust ----------
def _pca(P):
    c = P.mean(0)
    if len(P) < 2:
        return c, np.array([1.0, 0.0]), np.array([0.0, 1.0])
    w, V = np.linalg.eigh(np.cov((P - c).T))
    u = V[:, int(np.argmax(w))]
    return c, u, np.array([-u[1], u[0]])


def _khoang(x, it):
    if it:
        return float(x.min()), float(x.max())
    lo, hi = np.percentile(x, NGUONG["pct"])
    return float(lo), float(hi)


def lam_manh(m):
    """Làm mảnh Zhang-Suen (8-kề) → skeleton bool cùng cỡ."""
    img = np.pad(m.astype(np.uint8), 1)
    while True:
        doi = False
        for buoc in (0, 1):
            P = [img[0:-2, 1:-1], img[0:-2, 2:], img[1:-1, 2:], img[2:, 2:], img[2:, 1:-1], img[2:, 0:-2], img[1:-1, 0:-2], img[0:-2, 0:-2]]
            B = sum(x.astype(int) for x in P)
            A = sum(((P[i] == 0) & (P[(i + 1) % 8] == 1)).astype(int) for i in range(8))
            if buoc == 0:
                c1, c2 = P[0] * P[2] * P[4], P[2] * P[4] * P[6]
            else:
                c1, c2 = P[0] * P[2] * P[6], P[0] * P[4] * P[6]
            xoa = (img[1:-1, 1:-1] == 1) & (B >= 2) & (B <= 6) & (A == 1) & (c1 == 0) & (c2 == 0)
            if xoa.any():
                img[1:-1, 1:-1][xoa] = 0
                doi = True
        if not doi:
            return img[1:-1, 1:-1].astype(bool)


def _ty_le_trong(obb, xyxy, mo):
    """Tỉ lệ diện tích OBB nằm trong box nháp mở rộng `mo` (tổng mỗi chiều, chia đều 2 bên) — lấy mẫu lưới 21 × 21."""
    x0, y0, x1, y1 = xyxy
    dx, dy = (x1 - x0) * mo / 2, (y1 - y0) * mo / 2
    p = np.asarray(obb, float)
    s = np.linspace(0.025, 0.975, 21)
    a, b = np.meshgrid(s, s)
    q = p[0] + a[..., None] * (p[1] - p[0]) + b[..., None] * (p[3] - p[0])
    return float(((q[..., 0] >= x0 - dx) & (q[..., 0] <= x1 + dx) & (q[..., 1] >= y0 - dy) & (q[..., 1] <= y1 + dy)).mean())


def obb_robust(mask, xyxy):
    """Mask H × W + box nháp (xyxy thẳng) → {trang_thai, ly_do, obb, truc_deg, dai_px, rong_px, n_manh, n_px, skel_px}."""
    N = NGUONG
    x0, y0, x1, y1 = xyxy
    bw, bh = x1 - x0, y1 - y0
    b_dai, b_ngan, dt_box = max(bw, bh), max(1e-9, min(bw, bh)), max(1e-9, bw * bh)
    truc_box = 0.0 if bw >= bh else 90.0
    ys, xs = np.nonzero(mask)
    n = len(xs)
    r = {"trang_thai": "fallback_original_box", "ly_do": "", "obb": None, "truc_deg": None, "dai_px": None, "rong_px": None,
         "n_manh": 0, "n_px": int(n), "skel_px": 0}
    if n < N["min_px"]:
        r["ly_do"] = f"mask {n} px < {N['min_px']}"
        return r
    lab, k = ndimage.label(mask, structure=np.ones((3, 3), int))
    P = np.stack([xs, ys], 1).astype(float)
    c, u, v = _pca(P)
    it = n < N["it_px"]
    lo, hi = _khoang((P - c) @ v, it)
    w0 = max(1.0, hi - lo + 1)
    nhan = lab[ys, xs]
    dt = np.bincount(nhan, minlength=k + 1)
    giu = []
    for i in range(1, k + 1):
        sel = nhan == i
        xa = abs(float((P[sel].mean(0) - c) @ v))
        if not (dt[i] < N["manh_nho"] * n and xa > N["manh_xa"] * w0):
            giu.append(i)
    sel = np.isin(nhan, giu)
    Q = P[sel]
    r["n_manh"] = len(giu)
    c, u, v = _pca(Q)
    it = len(Q) < N["it_px"]
    a0, a1 = _khoang((Q - c) @ u, it)
    n0, n1 = _khoang((Q - c) @ v, it)
    dai, rong = a1 - a0 + 1, max(1.0, n1 - n0 + 1)
    tam = c + u * (a0 + a1) / 2 + v * (n0 + n1) / 2
    truc = _goc(u[0], u[1])
    obb = obb_tu_truc(float(tam[0]), float(tam[1]), truc, dai, rong)
    r |= {"truc_deg": truc, "dai_px": float(dai), "rong_px": float(rong)}
    # skeleton trên vùng bao mask giữ lại (nhanh hơn cả ảnh)
    m2 = np.zeros_like(mask)
    m2[ys[sel], xs[sel]] = True
    yy, xx = np.nonzero(m2)
    r["skel_px"] = int(lam_manh(m2[yy.min():yy.max() + 1, xx.min():xx.max() + 1]).sum())
    if n < N["dt_box"] * dt_box and r["skel_px"] < N["skel_box"] * b_dai:
        r["ly_do"] = f"diện tích {n} < {N['dt_box']:.0%} box và skeleton {r['skel_px']} < {N['skel_box']:.0%} cạnh dài box"
        return r
    ly = []
    if r["n_manh"] > N["max_manh"]:
        ly.append(f"{r['n_manh']} mảnh > {N['max_manh']}")
    nguong_goc = math.degrees(math.atan(b_ngan / b_dai)) + N["goc_them"]
    if dai / rong >= N["thuon"] and goc_lech(truc, truc_box) > nguong_goc:
        ly.append(f"góc lệch {goc_lech(truc, truc_box):.1f}° > {nguong_goc:.1f}°")
    tl = _ty_le_trong(obb, xyxy, N["mo_rong"])
    if tl < N["trong_box"]:
        ly.append(f"OBB trong box {tl:.0%} < {N['trong_box']:.0%}")
    if dai * rong > N["dt_lon"] * dt_box:
        ly.append(f"diện tích OBB > {N['dt_lon']} × box")
    if dai < N["ngan"] * b_dai:
        ly.append(f"cạnh dài OBB {dai:.0f} < {N['ngan']} × {b_dai:.0f}")
    r |= {"obb": obb, "trang_thai": "obb_uncertain" if ly else "obb_generated", "ly_do": " · ".join(ly)}
    return r


# ---------- §3.4 nhánh B: gộp cùng trục ----------
def _hinh_box(b):
    return _hinh(b["obb"] if b.get("obb") is not None else _xyxy_goc4(b["xyxy"]))


def _gop_duoc(A, B, g):
    N = NGUONG
    (ca, ta, La, Wa, _), (cb, tb, Lb, Wb, _) = A["h"], B["h"]
    if goc_lech(ta, tb) > N["gop_goc"]:
        return False
    (c, t, W_), khac = ((ca, ta, Wa), B) if Wa >= Wb else ((cb, tb, Wb), A)
    rad = math.radians(t)
    u, v = np.array([math.cos(rad), math.sin(rad)]), np.array([-math.sin(rad), math.cos(rad)])
    if abs(float((khac["h"][0] - c) @ v)) > N["gop_ngang"] * W_:
        return False
    pa, pb = np.asarray(A["goc4"], float) @ u, np.asarray(B["goc4"], float) @ u
    ho = max(pa.min(), pb.min()) - min(pa.max(), pb.max())
    return ho <= g * W_


def _nhom(thanh_vien):
    """Hợp nhóm: box thẳng hết → AABB hợp; có OBB → OBB theo trục thành viên dài nhất, phủ mọi đỉnh."""
    tu = sorted(i for t in thanh_vien for i in t["tu"])
    nguon = sorted({s for t in thanh_vien for s in t["nguon"]})
    diem = max(t["diem"] for t in thanh_vien)
    pts = np.array([p for t in thanh_vien for p in t["goc4"]], float)
    if all(t.get("obb") is None for t in thanh_vien):
        bx = [t["xyxy"] for t in thanh_vien]
        out = {"xyxy": (min(b[0] for b in bx), min(b[1] for b in bx), max(b[2] for b in bx), max(b[3] for b in bx)), "obb": None}
    else:
        t = max(thanh_vien, key=lambda x: x["h"][2])["h"][1]
        rad = math.radians(t)
        u, v = np.array([math.cos(rad), math.sin(rad)]), np.array([-math.sin(rad), math.cos(rad)])
        a, b = pts @ u, pts @ v
        tam = u * (a.min() + a.max()) / 2 + v * (b.min() + b.max()) / 2
        obb = obb_tu_truc(float(tam[0]), float(tam[1]), t, float(a.max() - a.min()), float(b.max() - b.min()))
        q = np.array(obb)
        out = {"xyxy": (float(q[:, 0].min()), float(q[:, 1].min()), float(q[:, 0].max()), float(q[:, 1].max())), "obb": obb}
    goc4 = out["obb"] if out["obb"] is not None else _xyxy_goc4(out["xyxy"])
    return out | {"diem": diem, "nguon": nguon, "tu": tu, "goc4": goc4, "h": _hinh(goc4)}


def gop_cung_truc(boxes, g=1.0):
    """§3.4: gộp khi lệch góc ≤ 10° · lệch ngang ≤ 0,5 × bề ngang box rộng hơn · hở dọc trục ≤ g × bề ngang đó; lặp tới khi hết cặp.
    boxes: [{id, xyxy | obb, diem, nguon: [..]}] → [{xyxy, obb, diem (max), nguon (hợp), tu: [id]}] (bất biến thứ tự đầu vào)."""
    cur = []
    for b in boxes:
        goc4 = b["obb"] if b.get("obb") is not None else _xyxy_goc4(b["xyxy"])
        q = np.asarray(goc4, float)
        cur.append({"xyxy": b.get("xyxy") or (float(q[:, 0].min()), float(q[:, 1].min()), float(q[:, 0].max()), float(q[:, 1].max())),
                    "obb": b.get("obb"), "diem": b["diem"], "nguon": list(b["nguon"]), "tu": [b["id"]], "goc4": goc4, "h": _hinh(goc4)})
    cur.sort(key=lambda t: t["tu"])
    while True:
        cha = list(range(len(cur)))

        def goc(i):
            while cha[i] != i:
                cha[i] = cha[cha[i]]
                i = cha[i]
            return i
        for i in range(len(cur)):
            for j in range(i + 1, len(cur)):
                if _gop_duoc(cur[i], cur[j], g):
                    cha[goc(j)] = goc(i)
        nhom = {}
        for i in range(len(cur)):
            nhom.setdefault(goc(i), []).append(cur[i])
        if len(nhom) == len(cur):
            break
        cur = sorted((_nhom(v) if len(v) > 1 else v[0] for v in nhom.values()), key=lambda t: t["tu"])
    return [{k: t[k] for k in ("xyxy", "obb", "diem", "nguon", "tu")} for t in sorted(cur, key=lambda t: t["tu"])]


# ---------- §3.4 nhánh B: co bề ngang ----------
def co_be_ngang(img, xyxy, m=2):
    """Box thẳng thuôn (cạnh dài ≥ 3 × ngắn): mặt cắt độ sáng ngang box → đỉnh lệch nền → FWHM + lề m px. → {xyxy, co, ly_do}."""
    N = NGUONG
    g = img.mean(2) if img.ndim == 3 else img.astype(float)
    x0, y0, x1, y1 = (int(round(v)) for v in xyxy)
    w, h = x1 - x0, y1 - y0
    giu = {"xyxy": tuple(xyxy), "co": False}
    if h >= 3 * w:
        doc = True
        prof = g[y0:y1, x0:x1].mean(0)
        nen = float(np.median(g[y0:y1, max(0, x0 - w):min(g.shape[1], x1 + w)]))
    elif w >= 3 * h:
        doc = False
        prof = g[y0:y1, x0:x1].mean(1)
        nen = float(np.median(g[max(0, y0 - h):min(g.shape[0], y1 + h), x0:x1]))
    else:
        return giu | {"ly_do": "box không thuôn"}
    dev = np.abs(prof - nen)
    n = len(dev)
    k = int(np.argmax(dev))
    if dev[k] < N["co_dinh"]:
        return giu | {"ly_do": f"đỉnh {dev[k]:.1f} < {N['co_dinh']} mức xám"}
    le = (1 - N["co_giua"]) / 2
    if not (le * n <= k < (1 - le) * n):
        return giu | {"ly_do": "đỉnh ngoài phần giữa 80 % (khe sợi / mép)"}
    lo = k
    while lo > 0 and dev[lo - 1] >= dev[k] / 2:
        lo -= 1
    hi = k
    while hi < n - 1 and dev[hi + 1] >= dev[k] / 2:
        hi += 1
    ngoai = np.concatenate([dev[:lo], dev[hi + 1:]])
    if len(ngoai) and dev[k] < N["co_dinh2"] * ngoai.max():
        return giu | {"ly_do": f"đỉnh không vượt đỉnh thứ hai {N['co_dinh2']} lần"}
    a, b = max(0, lo - m), min(n, hi + 1 + m)
    moi = (x0 + a, y0, x0 + b, y1) if doc else (x0, y0 + a, x1, y0 + b)
    return {"xyxy": moi, "co": True, "ly_do": f"FWHM {hi - lo + 1} px + lề {m}"}


# ---------- §3.6 nhánh E: loang cục bộ (v0.4, QĐ 144) ----------
def loang(img, xyxy, cfg=None):
    """Ngưỡng trễ từ điểm gieo trong box (mở rộng lg_mo px): Gauss σ → nền = trung vị box, σₙ = 1,4826 × MAD box (≥ 1),
    d = |xám − nền| · gieo tại 25 / 50 / 75 % trục dài, pixel d lớn nhất trong phần giữa 80 % mặt cắt ngang, khi d ≥ lg_gieo × σₙ
    · giữ thành phần 8-kề của {d ≥ lg_loang × σₙ} chứa điểm gieo. → (mask H × W bool, {nen, sigma_n, n_gieo, d_max})."""
    N = NGUONG | (cfg or {})
    g = img.mean(2) if img.ndim == 3 else img.astype(float)
    H_, W_ = g.shape
    x0, y0, x1, y1 = (int(round(v)) for v in xyxy)
    x0, y0, x1, y1 = max(0, x0), max(0, y0), min(W_, x1), min(H_, y1)
    out = np.zeros((H_, W_), bool)
    meta = {"nen": None, "sigma_n": None, "n_gieo": 0, "d_max": None}
    if x1 - x0 < 2 or y1 - y0 < 2:
        return out, meta
    mo, le = int(N["lg_mo"]), int(math.ceil(4 * N["lg_sigma"]))
    px0, py0, px1, py1 = max(0, x0 - mo - le), max(0, y0 - mo - le), min(W_, x1 + mo + le), min(H_, y1 + mo + le)
    s = ndimage.gaussian_filter(g[py0:py1, px0:px1].astype(float), N["lg_sigma"])
    hop = s[y0 - py0:y1 - py0, x0 - px0:x1 - px0]
    nen = float(np.median(hop))
    sig = max(1.0, 1.4826 * float(np.median(np.abs(hop - nen))))
    rx0, ry0, rx1, ry1 = max(0, x0 - mo), max(0, y0 - mo), min(W_, x1 + mo), min(H_, y1 + mo)
    d = np.abs(s[ry0 - py0:ry1 - py0, rx0 - px0:rx1 - px0] - nen)
    ngang = (x1 - x0) >= (y1 - y0)                       # trục dài ngang → mặt cắt là cột
    n = (y1 - y0) if ngang else (x1 - x0)
    bien = (1 - N["lg_giua"]) / 2
    k0, k1 = int(math.ceil(bien * n)), max(int(math.ceil(bien * n)) + 1, int(math.floor((1 - bien) * n)))
    gieo, d_max = [], 0.0
    for f in (0.25, 0.5, 0.75):
        if ngang:
            cx = min(x1 - 1, x0 + int(f * (x1 - x0)))
            cat = d[y0 - ry0 + k0:y0 - ry0 + k1, cx - rx0]
            k = int(np.argmax(cat))
            p = (y0 - ry0 + k0 + k, cx - rx0)
        else:
            cy = min(y1 - 1, y0 + int(f * (y1 - y0)))
            cat = d[cy - ry0, x0 - rx0 + k0:x0 - rx0 + k1]
            k = int(np.argmax(cat))
            p = (cy - ry0, x0 - rx0 + k0 + k)
        d_max = max(d_max, float(cat[k]))
        if cat[k] >= N["lg_gieo"] * sig:
            gieo.append(p)
    meta = {"nen": nen, "sigma_n": sig, "n_gieo": len(gieo), "d_max": d_max}   # d_max: số phụ phân tầng (EXP-030 v0.6), không đổi hành vi
    if not gieo:
        return out, meta
    lab, _ = ndimage.label(d >= N["lg_loang"] * sig, structure=np.ones((3, 3), int))
    giu = {int(lab[p]) for p in gieo} - {0}
    out[ry0:ry1, rx0:rx1] = np.isin(lab, list(giu))
    return out, meta

# ---------- §3.5 điều phối ----------
def xu_ly(anh, boxes, che_do, prompt, cfg, seg):
    """1 ảnh: mỗi box → SAM (qua `seg.segment(img, xyxy, points)` → (mask, điểm, meta)) → mask ảnh gốc → obb_robust.
    che_do: full (cả ảnh) · crop (B: crop vuông trong khung max(S, 1008), không phóng — v0.3) · crop_zoom (C: crop → phóng, he_so = 1008 / S)
    · loang (E: §3.6, không SAM — `seg` bỏ qua, prompt bỏ qua) · prompt: P1 (box) · P2 (box + 3 điểm trục).
    → (bản ghi theo box, {id: mask H × W}). do_lan_px: định nghĩa ở FID-000 N12 (chưa viết) → None."""
    if che_do not in ("full", "crop", "crop_zoom", "loang") or prompt not in ("P1", "P2"):
        raise ValueError(f"che_do / prompt lạ: {che_do} / {prompt}")
    hw = anh.shape[:2]
    out, masks = [], {}
    for b in boxes:
        t0 = time.perf_counter()
        x0, y0, x1, y1 = b["xyxy"]                     # box người vẽ có thể lố mép ảnh vài px → kẹp trong ảnh (box_goc giữ nguyên)
        xyxy = (min(max(x0, 0), hw[1]), min(max(y0, 0), hw[0]), min(max(x1, 0), hw[1]), min(max(y1, 0), hw[0]))
        pts = diem_truc(xyxy, b.get("obb")) if prompt == "P2" and che_do != "loang" else None
        cr, lg = None, None
        if che_do == "loang":
            m, lg = loang(anh, xyxy, cfg.get("loang"))
            diem, meta = None, {}
        elif che_do == "full":
            m, diem, meta = seg.segment(anh, xyxy, pts)
        else:
            cr = crop_vuong(hw, xyxy, cfg.get("s_min", 256), cfg.get("k_le", 1.2))
            gx, gy = cr["goc"]
            S = cr["S"]
            c = cat_vuong(anh, cr)
            if che_do == "crop":                       # v0.3 (QĐ 143): B — khung K = max(S, 1.008), crop góc trên-trái, không phóng
                K = max(S, SAM_CANH)
                khung = np.zeros((K, K) + c.shape[2:], c.dtype)
                khung[:S, :S] = c
                c = khung
            mc, diem, meta = seg.segment(c, (xyxy[0] - gx, xyxy[1] - gy, xyxy[2] - gx, xyxy[3] - gy),
                                         None if pts is None else [[x - gx, y - gy] for x, y in pts])
            m = dan_mask(np.asarray(mc, bool)[:S, :S], cr, hw)
        m = np.asarray(m, bool)
        r = obb_robust(m, xyxy)
        if lg is not None and lg["n_gieo"] == 0:
            r["ly_do"] = f"không có điểm lệch nền ≥ {NGUONG['lg_gieo']} σₙ"
        moi = r["trang_thai"] == "obb_generated"
        q = np.asarray(r["obb"]) if moi else None
        out.append({"id": b["id"], "box_goc": b["xyxy"], "obb_moi": r["obb"] if moi else None,
                    "box_moi": (float(q[:, 0].min()), float(q[:, 1].min()), float(q[:, 0].max()), float(q[:, 1].max())) if moi else b["xyxy"],
                    "trang_thai": r["trang_thai"], "ly_do": r["ly_do"], "n_manh": r["n_manh"], "n_px": r["n_px"], "skel_px": r["skel_px"],
                    "truc_deg": r["truc_deg"], "dai_px": r["dai_px"], "rong_px": r["rong_px"], "do_lan_px": None,
                    "che_do": che_do, "prompt": None if che_do == "loang" else prompt, "diem_sam": diem, "loang": lg,
                    "crop_xyxy": cr["crop_xyxy"] if cr else None, "S": cr["S"] if cr else None,
                    "he_so": None if not cr else (SAM_CANH / max(cr["S"], SAM_CANH) if che_do == "crop" else SAM_CANH / cr["S"]),
                    "tensor_hw": meta.get("tensor_hw"), "mask_lowres_hw": meta.get("mask_lowres_hw"), "mask_hw": list(m.shape),
                    "t_ms": (time.perf_counter() - t0) * 1000})
        masks[b["id"]] = m
    return out, masks


class Sam3Seg:
    """SAM 3 tracker cho xu_ly: box (+ điểm dương P2) → 1 mask (multimask_output=False, như dai_cap.Sam3Box).
    CHƯA chạy thật — kiểm ở T7 (thử khô EXP-030 v0.4 bước 1, README Andy duyệt riêng)."""

    def __init__(self, model_dir):
        from .dai_cap import POSTPROCESS, Sam3Box
        self._b, self._pp = Sam3Box(model_dir), POSTPROCESS

    def segment(self, img, xyxy, points=None):
        from PIL import Image
        b = self._b
        torch = b.torch
        im = Image.fromarray(np.asarray(img, np.uint8))
        pv = b.proc(images=im, return_tensors="pt")
        with torch.no_grad():
            emb = b.model.get_image_embeddings(pv["pixel_values"].to("cuda", torch.float16))
        orig = pv["original_sizes"].tolist()
        kw = {"input_boxes": [[list(map(float, xyxy))]], "original_sizes": orig, "return_tensors": "pt"}
        if points is not None:
            kw |= {"input_points": [[[list(map(float, p)) for p in points]]], "input_labels": [[[1] * len(points)]]}
        inp = b.proc(**kw)
        arg = {"image_embeddings": emb, "input_boxes": inp["input_boxes"].to("cuda", torch.float16), "multimask_output": False}
        if points is not None:
            arg |= {"input_points": inp["input_points"].to("cuda", torch.float16), "input_labels": inp["input_labels"].to("cuda")}
        with torch.no_grad():
            out = b.model(**arg)
        masks = b.proc.post_process_masks(out.pred_masks.float().cpu(), orig, mask_threshold=self._pp["mask_threshold"],
                                          binarize=self._pp["binarize"])[0][0].numpy().astype(bool)
        sc = out.iou_scores[0, 0].float().cpu().numpy().ravel()
        j = int(np.argmax(sc))
        return masks[j], float(sc[j]), {"tensor_hw": list(pv["pixel_values"].shape[-2:]), "mask_lowres_hw": list(out.pred_masks.shape[-2:])}

    def close(self):
        self._b.close()
