"""EXP-085 (QĐ 243) bước 1 — ảnh để Claude NHÌN: cắt dải cáp, lưới toạ độ gốc mỗi 50 px, chia trên / dưới, phóng ×1,5.
KHÔNG đọc / vẽ nhãn. 5 ảnh pilot Claude chưa xem nhãn: P07–P11 (bỏ P01–P06 đã thấy ở EXP-084, P13 ở EXP-083).
→ runs/ALN-EXP-085/xem/<ma>_tren.png · <ma>_duoi.png
"""
import json
from pathlib import Path

import cv2
import numpy as np

ROOT = Path(__file__).resolve().parents[2]
ANH = ["P07", "P08", "P09", "P10", "P11"]
OUT = ROOT / "runs/ALN-EXP-085/xem"


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    path = {a["ma"]: a["path"] for a in json.loads((ROOT / "runs/ALN-044/pilot/danh_sach.json").read_text(encoding="utf-8"))["anh"]}
    for m in ANH:
        im = cv2.imread(str(ROOT / "data/raw/linevue" / path[m]))
        mk = cv2.imread(str(ROOT / f"runs/ALN-EXP-019/dai_cap/mask/{m}.png"), cv2.IMREAD_GRAYSCALE) > 0
        xs = np.nonzero(mk.any(0))[0]
        x0, x1 = max(0, int(xs.min()) - 60), min(im.shape[1], int(xs.max()) + 60)
        H = im.shape[0]
        for ten, (y0, y1) in (("tren", (0, H // 2 + 40)), ("duoi", (H // 2 - 40, H))):
            c = im[y0:y1, x0:x1].copy()
            k = 1.5
            c = cv2.resize(c, None, fx=k, fy=k, interpolation=cv2.INTER_CUBIC)
            for X in range((x0 // 50 + 1) * 50, x1, 50):
                u = int((X - x0) * k)
                cv2.line(c, (u, 0), (u, c.shape[0]), (0, 255, 255), 1)
                cv2.putText(c, str(X), (u + 2, 14), cv2.FONT_HERSHEY_SIMPLEX, 0.45, (0, 255, 255), 1)
            for Y in range((y0 // 50 + 1) * 50, y1, 50):
                v = int((Y - y0) * k)
                cv2.line(c, (0, v), (c.shape[1], v), (0, 255, 255), 1)
                cv2.putText(c, str(Y), (2, v - 3), cv2.FONT_HERSHEY_SIMPLEX, 0.45, (0, 255, 255), 1)
            cv2.imwrite(str(OUT / f"{m}_{ten}.png"), c)
        print(m, "x", x0, x1, "kich thuoc", im.shape[1], H)


if __name__ == "__main__":
    main()
