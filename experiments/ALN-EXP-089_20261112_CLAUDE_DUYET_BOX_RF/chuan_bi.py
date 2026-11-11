"""EXP-089 (QĐ 247) bước 1 — ảnh để Claude DUYỆT box nháp CHỈ RF (seed 0): cắt dải cáp, lưới toạ độ gốc, thước 1 sợi, box RF đánh số R0… (tím).
KHÔNG đọc ra / vẽ nhãn. 5 ảnh Q4 đầu (theo mã) có ≥ 2 box RF, bỏ Q01–Q04 / Q06 (đã thấy nhãn ở EXP-088). → runs/ALN-EXP-089/xem/<ma>_tren|duoi.png · rf_box.json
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
OUT = ROOT / "runs/ALN-EXP-089/xem"


def main():
    sp = importlib.util.spec_from_file_location("g046", next((ROOT / "experiments").glob("ALN-EXP-046_*/g.py")))
    G6 = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(G6)
    cf, _ = G6._cau_hinh()
    bang = G6._bang_soi(cf)
    anh, _, _, G, raw, mdir, _, _ = G6.nap_tap("q4")
    rcf = {"gate": cf["rf"]["gate"], "iom": cf["rf"]["iom"], "top_k": cf["rf"]["top_k"]}
    R0 = raw(0)
    DA_THAY = {"Q01", "Q02", "Q03", "Q04", "Q06"}
    RF = {}
    for a in anh:
        m = a["ma"]
        if m in DA_THAY or not (mdir / f"{m}.png").exists():
            continue
        rf = [{"id": f"R{i}", "box": list(b["box"]), "score": b["score"]} for i, b in enumerate(R0.get(m, []))]
        kw = dict(mask=G6._mask_gian(mdir / f"{m}.png", cf["loc_dai_cap_k_px"]), khe_px=G6._khe(a, cf, bang, mdir)[0], u2="iomin")
        RF[m] = [list(f["final_xywh"]) for f in G6.truy_vet_anh([], rf, rcf, **kw)["final"]]
    G = RF
    OUT.mkdir(parents=True, exist_ok=True)
    chon = [a for a in sorted(anh, key=lambda a: a["ma"]) if len(G.get(a["ma"], [])) >= 2 and (mdir / f"{a['ma']}.png").exists() and a["ma"] in RF][:5]
    ra = {}
    for a in chon:
        m = a["ma"]
        im = cv2.imread(str(ROOT / "data/raw/linevue" / a["path"]))
        mk = cv2.imread(str(mdir / f"{m}.png"), cv2.IMREAD_GRAYSCALE) > 0
        khe = G6._khe(a, cf, bang, mdir)[0]
        so = (khe / cf["gop_vet_dai"]["khe_soi"]) if khe else 69.3
        gb = [[float(v) for v in b] for b in G.get(m, [])]
        ra[m] = {"soi_px": round(so, 1), "rf": gb}
        xs = np.nonzero(mk.any(0))[0]
        x0 = max(0, min(int(xs.min()), int(min(b[0] for b in gb))) - 60)
        x1 = min(im.shape[1], max(int(xs.max()), int(max(b[0] + b[2] for b in gb))) + 60)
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
            for i, b in enumerate(gb):
                p1 = (int((b[0] - x0) * k), int((b[1] - y0) * k))
                p2 = (int((b[0] + b[2] - x0) * k), int((b[1] + b[3] - y0) * k))
                cv2.rectangle(c, p1, p2, (255, 0, 255), 2)
                cv2.putText(c, f"R{i}", (p1[0], max(12, p1[1] - 4)), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 0, 255), 2)
            L = int(so * k)
            cv2.rectangle(c, (8, 30), (8 + L, 40), (0, 220, 255), -1)
            cv2.putText(c, f"1 soi = {so:.0f} px", (8, 58), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 220, 255), 1)
            cv2.imwrite(str(OUT / f"{m}_{ten}.png"), c)
        print(m, "rf", len(gb), "soi", round(so, 1), [[round(v) for v in b] for b in gb])
    (OUT / "rf_box.json").write_text(json.dumps(ra), encoding="utf-8")


if __name__ == "__main__":
    main()
