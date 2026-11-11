"""EXP-087 (QĐ 245, dùng lại chuan_bi EXP-086) bước 1 — ảnh lưới để Claude nhìn + THƯỚC 1 SỢI (vàng) và 0,25 sợi (xanh lá). KHÔNG đọc / vẽ nhãn.
5 ảnh pilot Claude chưa thấy nhãn: P18, P20–P23. → runs/ALN-EXP-087/xem/<ma>_tren|duoi.png · soi_px.json
"""
import importlib.util
import json
import sys
from pathlib import Path

import cv2
import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "src"))
ANH = ["P18", "P20", "P21", "P22", "P23"]   # đã kiểm thuộc 23 ảnh pilot có chấm
OUT = ROOT / "runs/ALN-EXP-087/xem"


def main():
    sp = importlib.util.spec_from_file_location("g046", next((ROOT / "experiments").glob("ALN-EXP-046_*/g.py")))
    G6 = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(G6)
    cf, _ = G6._cau_hinh()
    bang = G6._bang_soi(cf)
    OUT.mkdir(parents=True, exist_ok=True)
    path = {a["ma"]: a["path"] for a in json.loads((ROOT / "runs/ALN-044/pilot/danh_sach.json").read_text(encoding="utf-8"))["anh"]}
    mdir = ROOT / "runs/ALN-EXP-019/dai_cap/mask"
    soi_all = {}
    for m in ANH:
        im = cv2.imread(str(ROOT / "data/raw/linevue" / path[m]))
        mk = cv2.imread(str(mdir / f"{m}.png"), cv2.IMREAD_GRAYSCALE) > 0
        khe = G6._khe({"ma": m, "path": path[m]}, cf, bang, mdir)[0]
        so = (khe / cf["gop_vet_dai"]["khe_soi"]) if khe else 69.3
        soi_all[m] = round(float(so), 1)
        xs = np.nonzero(mk.any(0))[0]
        x0, x1 = max(0, int(xs.min()) - 60), min(im.shape[1], int(xs.max()) + 60)
        H = im.shape[0]
        for ten, (y0, y1) in (("tren", (0, H // 2 + 40)), ("duoi", (H // 2 - 40, H))):
            k = 1.5
            c = cv2.resize(im[y0:y1, x0:x1].copy(), None, fx=k, fy=k, interpolation=cv2.INTER_CUBIC)
            for X in range((x0 // 50 + 1) * 50, x1, 50):
                u = int((X - x0) * k)
                cv2.line(c, (u, 0), (u, c.shape[0]), (0, 255, 255), 1)
                cv2.putText(c, str(X), (u + 2, 14), cv2.FONT_HERSHEY_SIMPLEX, 0.45, (0, 255, 255), 1)
            for Y in range((y0 // 50 + 1) * 50, y1, 50):
                v = int((Y - y0) * k)
                cv2.line(c, (0, v), (c.shape[1], v), (0, 255, 255), 1)
                cv2.putText(c, str(Y), (2, v - 3), cv2.FONT_HERSHEY_SIMPLEX, 0.45, (0, 255, 255), 1)
            L = int(so * k)
            cv2.rectangle(c, (8, 30), (8 + L, 40), (0, 220, 255), -1)
            cv2.putText(c, f"1 soi = {so:.0f} px", (8, 58), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 220, 255), 1)
            cv2.rectangle(c, (8, 66), (8 + max(2, L // 4), 74), (0, 255, 0), -1)
            cv2.putText(c, "0,25 soi", (8, 92), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 1)
            cv2.imwrite(str(OUT / f"{m}_{ten}.png"), c)
        print(m, "soi", soi_all[m], "x", x0, x1)
    (OUT / "soi_px.json").write_text(json.dumps(soi_all), encoding="utf-8")


if __name__ == "__main__":
    main()
