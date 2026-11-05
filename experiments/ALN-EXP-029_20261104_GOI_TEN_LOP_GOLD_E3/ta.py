"""ALN-EXP-029 tầng A (README v0.7 §2.3–§2.4): phân loại crop quanh box thước — DINOv2-small patch-pool (+ CLS phụ) → A1 kNN k = 5 ·
A2 linear probe C = 1 · A3 prototype; K5 hình học không thứ nguyên (đối chứng); mốc lớp đông nhất trong phần học.
Hàm thuần (không đọc tệp) để test được: tests/test_exp029.py. Chi tiết thực thi chốt trước khi mở thước — README §4.0."""
import math
from collections import Counter

import numpy as np

LOP = ["crushed", "deposit", "long scratch", "welded strand"]      # lớp pilot LineVue (thứ tự = id 1..4 khi dựng COCO, a.coco_dataset)
CROP = {"s10": 1.10, "s50": 1.50}                                   # sát box + 10 % · box + 50 % (hệ số phóng mỗi cạnh quanh tâm)
CROP_HOA = "s10"                                                    # README §2.3: hoà → sát box + 10 %
CROP_MIN_PX = 32                                                    # cạnh crop tối thiểu (box mảnh 10 px) — như EXP-017 crop_le_min_px
CO, PATCH = 224, 14                                                 # DINOv2-small: 224 px → 16 × 16 patch
K, C_LP = 5, 1.0                                                    # cố định trước (README §2.6)
NGUONG_DUNG, NGUONG_N = 0.80, 20                                    # cờ "kiểm kỹ": phần không cờ ≥ 0,80 với ≥ 20 box (README §2.4)
ENGINE_DINO = ("A1", "A2", "A3")


# ---------------------------------------------------------------- crop + gộp patch
def crop_xyxy(bbox, W, H, he_so, min_px=CROP_MIN_PX):
    """Crop quanh tâm box, mỗi cạnh × he_so (≥ min_px), kẹp trong ảnh → (x0, y0, x1, y1) nguyên. Crop rỗng → ValueError (dừng)."""
    x, y, w, h = bbox
    cx, cy = x + w / 2, y + h / 2
    cw, ch = max(w * he_so, min_px), max(h * he_so, min_px)
    x0, y0 = int(math.floor(max(0, cx - cw / 2))), int(math.floor(max(0, cy - ch / 2)))
    x1, y1 = int(math.ceil(min(W, cx + cw / 2))), int(math.ceil(min(H, cy + ch / 2)))
    if x1 - x0 < 2 or y1 - y0 < 2:
        raise ValueError(f"crop rỗng: bbox {bbox} trong ảnh {W}×{H}")
    return x0, y0, x1, y1


def patch_trong_box(bbox, crop, co=CO, patch=PATCH):
    """Chỉ số patch (hàng × cột lưới co / patch) có tâm nằm trong box sau khi crop được co về co × co. Không patch nào → patch gần tâm box."""
    x, y, w, h = bbox
    x0, y0, x1, y1 = crop
    sx, sy = co / (x1 - x0), co / (y1 - y0)
    bx0, by0, bx1, by1 = (x - x0) * sx, (y - y0) * sy, (x + w - x0) * sx, (y + h - y0) * sy
    n = co // patch
    tam = (np.arange(n) + 0.5) * patch
    cot = np.where((tam >= bx0) & (tam <= bx1))[0]
    hang = np.where((tam >= by0) & (tam <= by1))[0]
    if len(cot) and len(hang):
        return [int(r * n + c) for r in hang for c in cot]
    c = min(n - 1, max(0, int(((bx0 + bx1) / 2) // patch)))
    r = min(n - 1, max(0, int(((by0 + by1) / 2) // patch)))
    return [r * n + c]


# ---------------------------------------------------------------- K5 hình học (không pixel)
def _canh_obb(obb):
    p = np.asarray(obb, float)
    s = [float(np.linalg.norm(p[(i + 1) % 4] - p[i])) for i in range(4)]
    return (s[0] + s[2]) / 2, (s[1] + s[3]) / 2


def k5_dac_trung(bbox, W, H, obb=None):
    """4 đặc trưng không thứ nguyên: tỉ lệ cạnh dài / ngắn · ngắn ÷ H · dài ÷ H · diện tích ÷ (W·H). OBB có → cạnh thật của OBB."""
    a, b = _canh_obb(obb) if obb else (bbox[2], bbox[3])
    dai, ngan = max(a, b), max(min(a, b), 1e-6)
    return [dai / ngan, ngan / H, dai / H, a * b / (W * H)]


# ---------------------------------------------------------------- bộ phân loại (dự đoán + tin cậy)
def l2n(X):
    X = np.asarray(X, float)
    return X / np.maximum(np.linalg.norm(X, axis=1, keepdims=True), 1e-12)


def moc(ytr):
    """Lớp đông nhất trong phần học; hoà → tên nhỏ nhất (như EXP-017 m0_theo_fold)."""
    c = Counter(ytr)
    return min(c, key=lambda l: (-c[l], l))


def knn(Xtr, ytr, Xte, k=K):
    """Cosine kNN: lớp phiếu nhiều nhất trong k láng giềng; hoà phiếu → tổng cosine lớn hơn → tên nhỏ hơn.
    Tin cậy = tỉ lệ phiếu lớp chọn. Thêm: margin phiếu top-1 − top-2 · khoảng cách láng giềng gần nhất (1 − cos)."""
    A, B = l2n(Xtr), l2n(Xte)
    S = B @ A.T
    ytr = list(ytr)
    k = min(k, len(ytr))
    out = []
    for s in S:
        idx = np.argsort(-s, kind="stable")[:k]
        phieu, tong = Counter(), Counter()
        for i in idx:
            phieu[ytr[i]] += 1
            tong[ytr[i]] += float(s[i])
        xep = sorted(phieu, key=lambda l: (-phieu[l], -tong[l], l))
        p2 = phieu[xep[1]] if len(xep) > 1 else 0
        out.append({"lop": xep[0], "tin": phieu[xep[0]] / k, "margin": (phieu[xep[0]] - p2) / k, "nn_dist": float(1 - s[idx[0]])})
    return out


def _logistic(Xtr, ytr, Xte):
    from sklearn.linear_model import LogisticRegression
    lops = sorted(set(ytr))
    if len(lops) == 1:
        return [{"lop": lops[0], "tin": 1.0} for _ in range(len(Xte))]
    m = LogisticRegression(C=C_LP, class_weight="balanced", max_iter=5000).fit(Xtr, list(ytr))
    P = m.predict_proba(Xte)
    return [{"lop": str(m.classes_[int(np.argmax(p))]), "tin": float(np.max(p))} for p in P]


def linear_probe(Xtr, ytr, Xte):
    """Logistic cân lớp, L2 cố định C = 1, trên embedding chuẩn L2. Tin cậy = xác suất lớp chọn."""
    return _logistic(l2n(Xtr), ytr, l2n(Xte))


def prototype(Xtr, ytr, Xte):
    """Trung bình embedding (chuẩn L2) mỗi lớp → cosine. Tin cậy = margin cos top-1 − top-2 (1 lớp → 1). Thêm: khoảng cách tới prototype."""
    A, B = l2n(Xtr), l2n(Xte)
    ytr = np.asarray(list(ytr))
    lops = sorted(set(ytr.tolist()))
    P = l2n(np.stack([A[ytr == l].mean(0) for l in lops]))
    out = []
    for s in B @ P.T:
        o = np.argsort(-s, kind="stable")
        m = float(s[o[0]] - s[o[1]]) if len(lops) > 1 else 1.0
        out.append({"lop": lops[o[0]], "tin": m, "dist": float(1 - s[o[0]])})
    return out


def k5(Ftr, ytr, Fte):
    """Logistic trên 4 đặc trưng hình học, chuẩn hoá z fit TRÊN PHẦN HỌC. Tin cậy = xác suất lớp chọn."""
    Ftr, Fte = np.asarray(Ftr, float), np.asarray(Fte, float)
    mu, sd = Ftr.mean(0), Ftr.std(0)
    sd[sd < 1e-12] = 1.0
    return _logistic((Ftr - mu) / sd, ytr, (Fte - mu) / sd)


def du_doan(engine, tr, te, feat, crop, loai="patch"):
    """tr / te: list mục {id, lop, k5}; feat[(id, crop)][loai] = vector. → list {lop, tin, ...} theo thứ tự te."""
    ytr = [x["lop"] for x in tr]
    if engine == "moc":
        m = moc(ytr)
        return [{"lop": m, "tin": None} for _ in te]
    if engine == "K5":
        return k5([x["k5"] for x in tr], ytr, [x["k5"] for x in te])
    Xtr = np.stack([feat[(x["id"], crop)][loai] for x in tr])
    Xte = np.stack([feat[(x["id"], crop)][loai] for x in te])
    return {"A1": knn, "A2": linear_probe, "A3": prototype}[engine](Xtr, ytr, Xte)


# ---------------------------------------------------------------- chọn cấu hình trong phần học (CV lồng để-một-lượt-quay-ra)
def oof_theo_luot(engine, tr, feat, crop, loai="patch"):
    """Dự đoán ngoài fold lồng: mỗi lượt quay của phần học bị giữ ra một lần. Lượt duy nhất → không có OOF (trả [])."""
    runs = sorted({x["run"] for x in tr})
    if len(runs) < 2:
        return []
    out = {}
    for r in runs:
        a = [x for x in tr if x["run"] != r]
        b = [x for x in tr if x["run"] == r]
        for x, p in zip(b, du_doan(engine, a, b, feat, crop, loai)):
            out[x["id"]] = {**p, "that": x["lop"]}
    return [out[x["id"]] for x in tr]


def macro_f1(y_true, y_pred, lops=LOP):
    """Như score.class_metrics (N5): trung bình F1 trên lớp có trong y_true; lớp có mặt mà 0 đúng → F1 0."""
    f1s = []
    for c in lops:
        n_t = sum(t == c for t in y_true)
        if not n_t:
            continue
        n_p = sum(p == c for p in y_pred)
        d = sum(t == c and p == c for t, p in zip(y_true, y_pred))
        pr, rc = (d / n_p if n_p else 0.0), d / n_t
        f1s.append(2 * pr * rc / (pr + rc) if pr and rc else 0.0)
    return float(np.mean(f1s)) if f1s else None


def chon_crop(macro_theo_crop):
    """{crop: macro-F1 OOF} → crop cao nhất; hoà (hoặc None) → CROP_HOA."""
    v = {c: m for c, m in macro_theo_crop.items() if m is not None}
    if not v:
        return CROP_HOA
    best = max(v.values())
    top = [c for c in v if abs(v[c] - best) < 1e-12]
    return CROP_HOA if CROP_HOA in top or len(top) > 1 else top[0]


def chon_nguong(oof, nguong_dung=NGUONG_DUNG, nguong_n=NGUONG_N):
    """Ngưỡng tin cậy THẤP NHẤT t sao cho box có tin ≥ t: ≥ nguong_n box và độ đúng ≥ nguong_dung. Không t nào đạt → None (cờ mọi box)."""
    xs = [(p["tin"], p["lop"] == p["that"]) for p in oof if p.get("tin") is not None]
    for t in sorted({t for t, _ in xs}):
        giu = [ok for v, ok in xs if v >= t]
        if len(giu) >= nguong_n and sum(giu) / len(giu) >= nguong_dung:
            return float(t)
    return None


def co_kiem_ky(tin, nguong):
    """Cờ "kiểm kỹ": ngưỡng None (không đạt) hoặc tin None (mốc) → luôn cờ; còn lại cờ khi tin < ngưỡng."""
    return nguong is None or tin is None or tin < nguong


def da_so(vals, hoa=CROP_HOA):
    """Cấu hình triển khai: giá trị gặp nhiều nhất qua 5 nhóm; hoà → `hoa`."""
    c = Counter(vals)
    best = max(c.values())
    top = sorted(v for v in c if c[v] == best)
    return hoa if hoa in top or len(top) > 1 else top[0]


def trung_vi_nguong(ts):
    """Trung vị ngưỡng 5 nhóm; nhóm không đạt (None) tính là +∞ (cờ mọi box) — trung vị = +∞ → None."""
    v = sorted(math.inf if t is None else t for t in ts)
    if not v:
        return None
    n = len(v)
    m = v[n // 2] if n % 2 else (v[n // 2 - 1] + v[n // 2]) / 2
    return None if math.isinf(m) else float(m)
