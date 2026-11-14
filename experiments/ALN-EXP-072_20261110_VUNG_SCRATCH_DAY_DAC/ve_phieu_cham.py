"""EXP-072 — vẽ lại tấm chấm 40 ô có MÃ box (o · id · video) trên từng ô (Andy Tin #1497 "cho mã A2-001 lên hình để tránh nhầm").

  python experiments/ALN-EXP-072_20261110_VUNG_SCRATCH_DAY_DAC/ve_phieu_cham.py

Đọc figs/andy_cham_vung_roi.csv (o · id · video · anh · box xywh) → cắt ảnh gốc data/raw/linevue/<anh> quanh box, khung đỏ
→ figs/andy_cham_vung_roi.png + thay hình trong sheet "Hình" của figs/andy_cham_vung_roi_ANDY.xlsx (giữ nguyên sheet "Chấm").
"""
import csv
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import Rectangle  # noqa: E402
from PIL import Image  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
FIG = Path(__file__).resolve().parent / "figs"
RAW = ROOT / "data/raw/linevue"


def main():
    rows = list(csv.DictReader(open(FIG / "andy_cham_vung_roi.csv", encoding="utf-8")))
    n, cot = len(rows), 8
    hang = (n + cot - 1) // cot
    f, ax = plt.subplots(hang, cot, figsize=(cot * 2.6, hang * 3.3))
    for a in ax.flat:
        a.axis("off")
    for a, r in zip(ax.flat, rows):
        x, y, w, h = json.loads(r["box"])
        im = Image.open(RAW / r["anh"])
        pad = max(w, h) * 0.8 + 40
        x0, y0 = max(0, x - pad), max(0, y - pad)
        x1, y1 = min(im.width, x + w + pad), min(im.height, y + h + pad)
        a.imshow(im.crop((int(x0), int(y0), int(x1), int(y1))))
        a.add_patch(Rectangle((x - int(x0), y - int(y0)), w, h, fill=False, ec="red", lw=1.3))
        a.set_title(f"{r['o']} · {r['id']}\n{r['video'][:18]}", fontsize=10, fontweight="bold")
    f.suptitle("EXP-072 — Andy chấm: box đỏ là VÙNG li ti (V) hay VẾT RỜI (R)? Ghi vào sheet 'Chấm' theo SỐ Ô + MÃ (id)", fontsize=13)
    f.tight_layout(rect=(0, 0, 1, 0.97))
    out = FIG / "andy_cham_vung_roi.png"
    f.savefig(out, dpi=80)
    plt.close(f)
    # thay hình trong Excel, giữ sheet "Chấm"
    from openpyxl import load_workbook
    from openpyxl.drawing.image import Image as XLImage
    p = FIG / "andy_cham_vung_roi_ANDY.xlsx"
    wb = load_workbook(p)
    ws = wb["Hình"]
    ws._images = []
    ws.add_image(XLImage(str(out)), "A1")
    wb.save(p)
    print(f"ghi {out.relative_to(ROOT)} + thay hình {p.relative_to(ROOT)} ({n} ô)")


if __name__ == "__main__":
    main()
