"""EXP-093 (QĐ 251) bước 1 — ứng viên = hợp (bỏ trùng toạ độ) box cuối 3 nháp B0 trên cùng ảnh: chỉ GPT · chỉ RF (seed 0) · GPT ∪ RF.
Mỗi ứng viên ghi thuộc nháp nào (G / R / U). Ảnh lưới + thước 1 sợi, box đánh số C0… (màu theo nguồn), KHÔNG vẽ nhãn.
5 ảnh Q4 đầu (Q16–Q30) có ≥ 2 ứng viên — Claude chưa thấy nhãn. → runs/ALN-EXP-093/xem/ · ung_vien.json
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
OUT = ROOT / "runs/ALN-EXP-093/xem"
MOI = [f"Q{i:02d}" for i in range(16, 31)]


def ung_vien(G6, a, G, R0, cf, bang, rcf, mdir):
    m = a["ma"]
    rf = [{"id": f"R{i}", "box": list(b["box"]), "score": b["score"]} for i, b in enumerate(R0.get(m, []))]
    gp = [{"id": f"G{i}", "box": list(b)} for i, b in enumerate(G.get(m, []))]
    kw = dict(mask=G6._mask_gian(mdir / f"{m}.png", cf["loc_dai_cap_k_px"]), khe_px=G6._khe(a, cf, bang, mdir)[0], u2="iomin")
    nhap = {"G": G6.truy_vet_anh(gp, [], rcf, **kw)["final"], "R": G6.truy_vet_anh([], rf, rcf, **kw)["final"], "U": G6.truy_vet_anh(gp, rf, rcf, **kw)["final"]}
    uv = []
    for k in ("U", "G", "R"):
        for f in nhap[k]:
            b = [round(v, 1) for v in f["final_xywh"]]
            hit = next((u for u in uv if u["box"] == b), None)
            if hit:
                hit["thuoc"] = "".join(sorted(set(hit["thuoc"] + k)))
            else:
                uv.append({"box": b, "thuoc": k})
    return uv


def main():
    sp = importlib.util.spec_from_file_location("g046", next((ROOT / "experiments").glob("ALN-EXP-046_*/g.py")))
    G6 = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(G6)
    cf, _ = G6._cau_hinh()
    bang = G6._bang_soi(cf)
    rcf = {"gate": cf["rf"]["gate"], "iom": cf["rf"]["iom"], "top_k": cf["rf"]["top_k"]}
    anh, _, _, G, raw, mdir, _, _ = G6.nap_tap("q4")
    R0 = raw(0)
    A = {a["ma"]: a for a in anh}
    OUT.mkdir(parents=True, exist_ok=True)
    ra = {}
    for m in MOI:
        if len(ra) == 5:
            break
        a = A[m]
        if not (mdir / f"{m}.png").exists():
            continue
        uv = ung_vien(G6, a, G, R0, cf, bang, rcf, mdir)
        if len(uv) < 2:
            continue
        im = cv2.imread(str(ROOT / "data/raw/linevue" / a["path"]))
        mk = cv2.imread(str(mdir / f"{m}.png"), cv2.IMREAD_GRAYSCALE) > 0
        khe = G6._khe(a, cf, bang, mdir)[0]
        so = (khe / cf["gop_vet_dai"]["khe_soi"]) if khe else 69.3
        ra[m] = {"soi_px": round(so, 1), "ung_vien": uv}
        xs = np.nonzero(mk.any(0))[0]
        x0 = max(0, min([int(xs.min())] + [int(u["box"][0]) for u in uv]) - 60)
        x1 = min(im.shape[1], max([int(xs.max())] + [int(u["box"][0] + u["box"][2]) for u in uv]) + 60)
        H = im.shape[0]
        for ten, (y0, y1) in (("tren", (0, H // 2 + 40)), ("duoi", (H // 2 - 40, H))):
            k = 1.5
            c = cv2.resize(im[y0:y1, x0:x1].copy(), None, fx=k, fy=k, interpolation=cv2.INTER_CUBIC)
            for X in range((x0 // 50 + 1) * 50, x1, 50):
                u_ = int((X - x0) * k)
                cv2.line(c, (u_, 0), (u_, c.shape[0]), (0, 255, 255), 1)
                cv2.putText(c, str(X), (u_ + 2, 14), cv2.FONT_HERSHEY_SIMPLEX, 0.45, (0, 255, 255), 1)
            for Y in range((y0 // 50 + 1) * 50, y1, 50):
                v = int((Y - y0) * k)
                cv2.line(c, (0, v), (c.shape[1], v), (0, 255, 255), 1)
                cv2.putText(c, str(Y), (2, v - 3), cv2.FONT_HERSHEY_SIMPLEX, 0.45, (0, 255, 255), 1)
            for i, u in enumerate(uv):
                b = u["box"]
                p1 = (int((b[0] - x0) * k), int((b[1] - y0) * k))
                p2 = (int((b[0] + b[2] - x0) * k), int((b[1] + b[3] - y0) * k))
                cv2.rectangle(c, p1, p2, (255, 0, 255), 2)
                cv2.putText(c, f"C{i}", (p1[0], max(12, p1[1] - 4)), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 0, 255), 2)
            L = int(so * k)
            cv2.rectangle(c, (8, 30), (8 + L, 40), (0, 220, 255), -1)
            cv2.putText(c, f"1 soi = {so:.0f} px", (8, 58), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 220, 255), 1)
            cv2.imwrite(str(OUT / f"{m}_{ten}.png"), c)
        print(m, len(uv), [(i, u["thuoc"], [round(v) for v in u["box"]]) for i, u in enumerate(uv)], flush=True)
    (OUT / "ung_vien.json").write_text(json.dumps(ra), encoding="utf-8")


if __name__ == "__main__":
    main()
