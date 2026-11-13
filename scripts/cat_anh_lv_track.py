"""ALN-278 (Andy Tin #1184 "nhớ cắt gọn, có tên track") — cắt gọn 1.408 ảnh LineVue đại diện (scripts/loc_anh_lv_khong_trung.py) quanh DẢI CÁP + tên track.
Dải cáp: mask Qwen + SAM 3 kho EXP-065 nếu có; không có → cột có năng lượng gradient ≥ 40 % đỉnh (cáp LineVue dựng đứng giữa khung).
Tên track: LV<stt 4 số>_<video>_f<số khung>.jpg (stt theo video → khung) — cột ten_track trong chi_muc.csv nối về ảnh gốc.
Ghi vào Andy1011/KHAO_SAT_DAC_TINH/00_LINEVUE_CHUA_PHAN_NHOM/anh_cat/<anomaly|good>/; ảnh gốc data/raw không đụng.
    python scripts/cat_anh_lv_track.py
"""
import csv, json, sys
from pathlib import Path
import cv2
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src")); sys.path.insert(0, str(ROOT / "experiments/ALN-EXP-065_20261109_KHAO_SAT_TINH_HUONG_BE_MAT"))
import quet_nau_do as Q
OUT = ROOT / "Andy1011/KHAO_SAT_DAC_TINH/00_LINEVUE_CHUA_PHAN_NHOM"   # Tin #1186 quy hoạch


def dai_cap_bang_van(img):
    g = cv2.GaussianBlur(cv2.cvtColor(img, cv2.COLOR_BGR2GRAY).astype(np.float32), (0, 0), 2)
    e = np.abs(cv2.Sobel(g, cv2.CV_32F, 1, 0)).mean(0)
    e = np.convolve(e, np.ones(41) / 41, mode="same")
    cot = np.nonzero(e >= 0.4 * e.max())[0]
    return int(cot.min()), int(cot.max())


def main():
    kq = json.loads((Q.OUT / "dai_cap/dai_cap.json").read_text(encoding="utf-8"))
    rows = list(csv.DictReader(open(OUT / "chi_muc.csv", encoding="utf-8-sig")))
    kd = [k for k in rows[0] if k.startswith("la_dai_dien")][0]
    dd = sorted([r for r in rows if r[kd] == "1"], key=lambda r: (r["video"], int(r["so_khung"]), r["anh"]))
    ten = {}
    for i, r in enumerate(dd, 1):
        rel = f"{r['thu_muc_goc']}/{r['anh']}"; img = cv2.imread(r["duong_dan_goc"]); H, W = img.shape[:2]
        m = None
        if rel in kq and "khoa" in kq[rel]:
            m = cv2.imread(str(Q.OUT / "dai_cap/mask" / f"{kq[rel]['khoa']}.png"), cv2.IMREAD_GRAYSCALE)
        if m is not None and m.shape == (H, W) and (m > 0).sum() > 0.02 * H * W:
            xs = np.nonzero((m > 0).any(0))[0]; x0, x1, cach = int(xs.min()), int(xs.max()), "mask_SAM"
        else:
            x0, x1 = dai_cap_bang_van(img); cach = "van"
        pad = int(0.08 * (x1 - x0)) + 20; x0, x1 = max(0, x0 - pad), min(W, x1 + pad)
        t = f"LV{i:04d}_{r['video']}_f{int(r['so_khung'])}.jpg"
        d = OUT / "anh_cat" / r["thu_muc_goc"]; d.mkdir(parents=True, exist_ok=True)
        cv2.imwrite(str(d / t), img[:, x0:x1], [cv2.IMWRITE_JPEG_QUALITY, 95])
        ten[r["anh"]] = (t, x0, x1, cach)
    cols = list(rows[0]) + ["ten_track", "cat_x0", "cat_x1", "cach_cat"]
    for r in rows:
        t = ten.get(r["anh"]) if r[kd] == "1" else None
        r.update({"ten_track": t[0] if t else "", "cat_x0": t[1] if t else "", "cat_x1": t[2] if t else "", "cach_cat": t[3] if t else ""})
    with open(OUT / "chi_muc.csv", "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(rows)
    print(len(ten), "ảnh cắt ·", sum(v[3] == "mask_SAM" for v in ten.values()), "theo mask SAM ·", sum(v[3] == "van" for v in ten.values()), "theo vân")


if __name__ == "__main__":
    main()
