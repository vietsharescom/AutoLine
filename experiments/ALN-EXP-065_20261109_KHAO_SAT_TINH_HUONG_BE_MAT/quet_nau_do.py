"""ALN-224 (Andy phiên 33: "loại này trong dataset cũng nhiều, vào dataset gốc kiểm tra") — QUÉT toàn bộ LineVue (ALN-DS-003,
2.241 ảnh) tìm DẢI NÂU ĐỎ trên cáp (kiểu nhóm 'khác' corrosion / bóc lớp A7-002…007).

Không có mask dải cáp cho mọi ảnh (Qwen + SAM 3 ~2 giờ GPU) → SÀNG LỌC NHANH bằng màu, CPU:
1. Dải cáp ước lượng: pixel BẠC (L* cao, độ màu thấp) → mỗi hàng lấy đoạn liền nhiều bạc nhất (đóng hình theo hàng) → dải.
2. Trong dải: pixel TỐI hơn trung vị dải ≥ 25 (L* 0–255) VÀ ngả ĐỎ + NÂU so trung vị dải (Δa* ≥ +2 và Δb* ≥ +2) — từ đặc trưng
   nhóm 'khác' (vùng tối Δa* +3, Δb* +3, ΔL* −47; deposit LV Δb* −2).
3. Thành phần liên thông dài ≥ 60 px theo trục dọc → ứng viên; điểm ảnh = tổng diện tích ứng viên.
Ra: runs/ALN-EXP-065/quet_nau_do.json (điểm từng ảnh, cờ E3 / Q4 — không dùng E3 / Q4 để đặt ngưỡng) + figs/quet_nau_do/*.png (tấm xem ứng viên
cao nhất theo video, để Andy xác nhận). Đây là SÀNG LỌC (V0) — không phải bộ dò lớp. CPU, 0 USD.
Chạy: python .../quet_nau_do.py [--thu]   (--thu: chỉ 2 khung hạt giống để chỉnh)
"""
import json
import sys
from collections import defaultdict
from pathlib import Path

import cv2
import numpy as np
from scipy import ndimage as ndi

EXP = Path(__file__).resolve().parent
ROOT = EXP.parents[1]
sys.path.insert(0, str(ROOT / "src"))
from autoline import be_rong_soi as BR  # noqa: E402

LV = ROOT / "data/raw/linevue"
OUT = ROOT / "runs/ALN-EXP-065"
GIONG = ["good/val_normal_old_old_video_1_k_655xxx_win_20240617_10_06_12_pro_unspecified_f00030960_000706.jpg",
         "good/val_normal_old_old_video_1_k_655xxx_win_20240617_10_06_12_pro_unspecified_f00020220_000442.jpg"]
TOI, DA, DB, DAI = 25, 2.0, 2.0, 60


def dai_cap(lab):
    L, a, b = lab[..., 0], lab[..., 1] - 128, lab[..., 2] - 128
    bac = (L > np.percentile(L, 60)) & (np.hypot(a, b) < 10)
    bac = cv2.morphologyEx(bac.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((5, 41), np.uint8)) > 0
    band = np.zeros_like(bac)
    for y in range(bac.shape[0]):
        lab_, n = ndi.label(bac[y])
        if n:
            s = ndi.sum(bac[y], lab_, range(1, n + 1))
            band[y] = lab_ == (int(np.argmax(s)) + 1)
    band = cv2.morphologyEx(band.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((15, 15), np.uint8)) > 0
    return band


def mask_sam(rel):
    """Mask dải cáp Qwen + SAM 3 (kho EXP-065) — ước lượng màu dai_cap() lẫn kẹp / nền (thử 2 khung hạt giống) nên KHÔNG dùng."""
    fj = OUT / "dai_cap/dai_cap.json"
    kq = json.loads(fj.read_text(encoding="utf-8"))
    r = kq.get(rel)
    if not r or "khoa" not in r:
        return None
    return cv2.imread(str(OUT / "dai_cap/mask" / f"{r['khoa']}.png"), cv2.IMREAD_GRAYSCALE) > 0


def quet(rel):
    im = cv2.imread(str(LV / rel))
    if im is None:
        return None
    mk = mask_sam(rel)
    if mk is None:
        return None
    sm = cv2.resize(im, (im.shape[1] // 2, im.shape[0] // 2))           # nửa cỡ cho nhanh
    lab = cv2.cvtColor(sm, cv2.COLOR_BGR2LAB).astype(np.float32)
    band = cv2.resize(mk.astype(np.uint8), (sm.shape[1], sm.shape[0]), interpolation=cv2.INTER_NEAREST) > 0
    band = cv2.erode(band.astype(np.uint8), np.ones((3, 3), np.uint8)) > 0   # bỏ viền mask 1–2 px (9 px làm mất dải nâu sát mép cáp mảnh — thử hạt giống)
    if band.sum() < 2000:
        return {"diem": 0.0, "ung_vien": []}
    L, a, b = lab[..., 0], lab[..., 1], lab[..., 2]
    mL, ma, mb = np.median(L[band]), np.median(a[band]), np.median(b[band])
    nghi = band & (L < mL - TOI) & (a - ma >= DA) & (b - mb >= DB)
    nghi = cv2.morphologyEx(nghi.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((7, 3), np.uint8)) > 0
    lab_, n = ndi.label(nghi)
    uv = []
    for i, sl in enumerate(ndi.find_objects(lab_), 1):
        h, w = sl[0].stop - sl[0].start, sl[1].stop - sl[1].start
        if h * 2 >= DAI and h >= 2 * w:
            m = lab_[sl] == i
            uv.append({"x": int(sl[1].start * 2), "y": int(sl[0].start * 2), "w": int(w * 2), "h": int(h * 2), "dien_tich": int(m.sum() * 4),
                       "da": round(float(np.median(a[sl][m] - ma)), 1), "db": round(float(np.median(b[sl][m] - mb)), 1),
                       "dL": round(float(np.median(L[sl][m] - mL)), 1)})
    return {"diem": float(sum(u["dien_tich"] for u in uv)), "ung_vien": sorted(uv, key=lambda u: -u["dien_tich"])[:5]}


def tap_cam():
    e3 = {x["path"] for x in json.loads((ROOT / "runs/ALN-135/e2_e3_danh_sach.json").read_text(encoding="utf-8"))["e3"]}
    q4 = {x["path"] for x in json.loads((ROOT / "runs/ALN-EXP-032/lo_quyet_dinh.json").read_text(encoding="utf-8"))["anh"]}
    return e3, q4


def tap_mau():
    """Mẫu sàng lọc: MỌI ảnh 4 video cũ (old_old_video_1…4 — nơi có hạt giống) + 12 ảnh / video inspection (chia đều theo khung)
    + 20 ảnh old_defect_folder. Seed 20261110. Toàn bộ 2.241 ảnh cần ~2 giờ GPU tạo mask → làm sau nếu Andy cần."""
    tat = sorted(str(p.relative_to(LV)).replace("\\", "/") for p in LV.rglob("*.jpg"))
    vid = defaultdict(list)
    for r in tat:
        vid[BR.khoa_video(r)].append(r)
    rng = np.random.default_rng(20261110)
    ds, le = [], []
    for v, L in vid.items():
        if v.startswith("old_old_video"):
            ds += L
        elif v.startswith("inspection"):
            ds += [L[i] for i in np.linspace(0, len(L) - 1, min(12, len(L))).astype(int)]
        else:
            le += L
    ds += list(rng.choice(le, min(20, len(le)), replace=False))
    return sorted(set(ds))


def main():
    thu = "--thu" in sys.argv
    ds = GIONG if thu else tap_mau()
    sys.path.insert(0, str(EXP))
    import dai_cap_065 as D
    D.chay({r: LV / r for r in ds})           # tạo mask thiếu (GPU máy, 0 USD) — 1 lần nạp model
    e3, q4 = tap_cam()
    kq = {}
    for i, rel in enumerate(ds):
        r = quet(rel)
        if r is None:
            continue
        kq[rel] = r | {"video": BR.khoa_video(rel), "e3": rel in e3, "q4": rel in q4}
        if thu or i % 200 == 0:
            print(i, rel[-50:], round(r["diem"]), len(r["ung_vien"]), flush=True)
    if thu:
        print(json.dumps(kq, ensure_ascii=False, indent=1)[:3000])
        return
    (OUT / "quet_nau_do.json").write_text(json.dumps(kq, ensure_ascii=False), encoding="utf-8")
    tom(kq)


def tom(kq):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    co = {k: v for k, v in kq.items() if v["diem"] > 0}
    theo_vid = defaultdict(list)
    for k, v in co.items():
        theo_vid[v["video"]].append((v["diem"], k))
    print("ảnh có ứng viên:", len(co), "/", len(kq))
    for vid, L in sorted(theo_vid.items(), key=lambda x: -len(x[1])):
        print(f"  {vid}: {len(L)} ảnh")
    # tấm xem: top 24 ảnh điểm cao nhất (≤ 4 / video), không E3
    top = sorted(((v["diem"], k) for k, v in co.items() if not v["e3"]), reverse=True)
    chon, dem = [], defaultdict(int)
    for d, k in top:
        if dem[kq[k]["video"]] < 4:
            chon.append(k); dem[kq[k]["video"]] += 1
        if len(chon) == 24:
            break
    (EXP / "figs/quet_nau_do").mkdir(parents=True, exist_ok=True)
    fig, ax = plt.subplots(4, 6, figsize=(20, 14))
    for a_ in ax.flat:
        a_.axis("off")
    for a_, k in zip(ax.flat, chon):
        u = kq[k]["ung_vien"][0]
        im = cv2.cvtColor(cv2.imread(str(LV / k)), cv2.COLOR_BGR2RGB)
        H, W = im.shape[:2]
        cx, cy = u["x"] + u["w"] // 2, u["y"] + u["h"] // 2
        r = max(120, u["h"] // 2 + 40)
        x0, x1, y0, y1 = max(0, cx - r), min(W, cx + r), max(0, cy - r), min(H, cy + r)
        a_.imshow(im[y0:y1, x0:x1])
        a_.add_patch(plt.Rectangle((u["x"] - x0 - 3, u["y"] - y0 - 3), u["w"] + 6, u["h"] + 6, fill=False, ec="cyan", lw=1.2))
        a_.set_title(f"{kq[k]['video']} · {'Q4 · ' if kq[k]['q4'] else ''}Δa {u['da']} Δb {u['db']}\n{Path(k).stem[-22:]}", fontsize=7)
    fig.suptitle("Sàng lọc dải NÂU ĐỎ trên cáp (kiểu nhóm 'khác' corrosion / bóc lớp) — ứng viên điểm cao nhất, ≤ 4 / video, không E3. Andy xác nhận.", fontsize=11)
    fig.tight_layout()
    fig.savefig(EXP / "figs/quet_nau_do/ung_vien_top24.png", dpi=80)


if __name__ == "__main__":
    main()
