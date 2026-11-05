"""ALN-EXP-029 tầng B (README v0.7 §2.3): RF-DETR Small ô dải — K3 (khởi tạo Hydro 1 lớp, đầu 4 lớp mới) · R7k (khởi tạo Hydro 7 lớp,
GIỮ đầu 7 lớp: lớp pilot ánh xạ sang id Hydro). Train theo 5 nhóm lượt quay, 1 seed; dự đoán trên crop quanh box thước, giữ class_id.
Hàm thuần (ánh xạ lớp, crop, chọn box khớp) có test: tests/test_exp029.py."""
import math

from ta import LOP

# thứ tự lớp checkpoint Hydro 7 (args.class_names của models/rfdetr_hydro_lvl_exp010/box_s0/checkpoint_best_total.pth;
# categories id 1..7 trong LVL-EXP-010 _annotations.coco.json — đọc chỉ đọc 04/11)
HYDRO7 = ["bent_strand", "broken_strand", "crushed", "deposit", "long_scratch", "spaced_strand", "welded_strand"]
CROP_B_MIN = 512                                   # = cỡ ô train (EXP-021 tile.size) — crop vuông quanh tâm box thước
CROP_B_LE = 1.10                                   # box dài hơn ô → cạnh crop = 1,1 × cạnh dài box
IOU_KHOP = 0.3                                     # README §2.6: box detector ↔ box thước IoU ≥ 0,3 trong crop


def sang_hydro(lop):
    """Tên lớp pilot LineVue → tên lớp Hydro 7 (chỉ đổi dấu cách thành gạch dưới). Không có trong Hydro 7 → ValueError."""
    h = lop.replace(" ", "_")
    if h not in HYDRO7:
        raise ValueError(f"lớp {lop!r} không có trong Hydro 7")
    return h


def tu_hydro(h):
    """Tên Hydro 7 → tên lớp thước LineVue (bent / broken / spaced giữ tên — luôn sai trên thước LineVue)."""
    return h.replace("_", " ")


def ten_tu_class_id(engine, cid, ten_rfdetr=None):
    """class_id RF-DETR 1.8.3 model fine-tune = chỉ số 0-based vào class_names (category id COCO 1..N dồn về 0..N−1 — rfdetr/detr.py
    dòng 1944; thử khô 029C 04/11 gặp class_id 0). K3: LOP[cid] · R7k: HYDRO7[cid]. ten_rfdetr (class_name RF-DETR gắn kèm) lệch → ValueError."""
    bang = LOP if engine == "K3" else HYDRO7
    if int(cid) == len(bang):                      # ô no-object (detr.py dòng 2017: "__background__") → không phải lớp, bỏ box
        return None
    if not 0 <= int(cid) < len(bang):
        raise ValueError(f"{engine}: class_id {cid} ngoài 0..{len(bang)}")
    t = bang[int(cid)]
    if ten_rfdetr is not None and ten_rfdetr != t:
        raise ValueError(f"{engine}: class_id {cid} → {t!r} nhưng RF-DETR gắn {ten_rfdetr!r}")
    return t if engine == "K3" else tu_hydro(t)


def crop_b(bbox, W, H):
    """Crop vuông cạnh S = max(512, 1,1 × cạnh dài box) quanh tâm box, dời vào trong ảnh (S > cạnh ảnh → kẹp)."""
    x, y, w, h = bbox
    S = max(CROP_B_MIN, CROP_B_LE * max(w, h))
    sw, sh = min(S, W), min(S, H)
    x0 = min(max(0.0, x + w / 2 - sw / 2), W - sw)
    y0 = min(max(0.0, y + h / 2 - sh / 2), H - sh)
    return int(round(x0)), int(round(y0)), int(round(x0 + sw)), int(round(y0 + sh))


def iou(a, b):
    ix0, iy0 = max(a[0], b[0]), max(a[1], b[1])
    ix1, iy1 = min(a[0] + a[2], b[0] + b[2]), min(a[1] + a[3], b[1] + b[3])
    i = max(0.0, ix1 - ix0) * max(0.0, iy1 - iy0)
    u = a[2] * a[3] + b[2] * b[3] - i
    return i / u if u > 0 else 0.0


def chon_khop(gold_box, dets, thr=IOU_KHOP):
    """dets: [{box [x, y, w, h] toạ độ ảnh, score, lop}] → (box khớp điểm cao nhất | None, số box khớp).
    Không box khớp → tầng (iii) tính SAI (README §2.3)."""
    k = [d for d in dets if iou(gold_box, d["box"]) >= thr]
    if not k:
        return None, 0
    return max(k, key=lambda d: (d["score"], -abs(math.log(max(d["box"][2] * d["box"][3], 1e-6) / max(gold_box[2] * gold_box[3], 1e-6))))), len(k)
