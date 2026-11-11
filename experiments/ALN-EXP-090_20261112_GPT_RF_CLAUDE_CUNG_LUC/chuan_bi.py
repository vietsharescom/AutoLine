"""EXP-090 (QĐ 248) bước 1 — ứng viên = hợp (bỏ trùng toạ độ) box cuối nháp B0 (GPT ∪ RF) + nháp chỉ RF, RF seed 0.
Mỗi box đánh số C0… kèm nguồn: g (chỉ ở B0, cha GPT) · r (chỉ ở nháp chỉ RF) · b (có ở cả 2 nháp). Ảnh lưới + thước 1 sợi, KHÔNG vẽ nhãn.
5 ảnh Q4 đầu theo mã Claude chưa thấy nhãn (bỏ Q01–Q06, Q08–Q11). → runs/ALN-EXP-090/xem/ · ung_vien.json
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
OUT = ROOT / "runs/ALN-EXP-090/xem"
DA_THAY = {"Q01", "Q02", "Q03", "Q04", "Q05", "Q06", "Q08", "Q09", "Q10", "Q11"}


def ung_vien(G6, a, G, R0, cf, bang, rcf, mdir):
    m = a["ma"]
    rf = [{"id": f"R{i}", "box": list(b["box"]), "score": b["score"]} for i, b in enumerate(R0.get(m, []))]
    kw = dict(mask=G6._mask_gian(mdir / f"{m}.png", cf["loc_dai_cap_k_px"]), khe_px=G6._khe(a, cf, bang, mdir)[0], u2="iomin")
    b0 = [tuple(round(v, 1) for v in f["final_xywh"]) for f in G6.truy_vet_anh([{"id": f"G{i}", "box": list(b)} for i, b in enumerate(G.get(m, []))], rf, rcf, **kw)["final"]]
    ro = [tuple(round(v, 1) for v in f["final_xywh"]) for f in G6.truy_vet_anh([], rf, rcf, **kw)["final"]]
    uv = []
    for b in b0:
        uv.append({"box": list(b), "nguon": "b" if b in ro else "g"})
    for b in ro:
        if b not in b0:
            uv.append({"box": list(b), "nguon": "r"})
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
    OUT.mkdir(parents=True, exist_ok=True)
    chon = [a for a in sorted(anh, key=lambda a: a["ma"]) if a["ma"] not in DA_THAY and (mdir / f"{a['ma']}.png").exists()][:5]
    ra = {}
    for a in chon:
        m = a["ma"]
        uv = ung_vien(G6, a, G, R0, cf, bang, rcf, mdir)
        im = cv2.imread(str(ROOT / "data/raw/linevue" / a["path"]))
        mk = cv2.imread(str(mdir / f"{m}.png"), cv2.IMREAD_GRAYSCALE) > 0
        khe = G6._khe(a, cf, bang, mdir)[0]
        so = (khe / cf["gop_vet_dai"]["khe_soi"]) if khe else 69.3
        ra[m] = {"soi_px": round(so, 1), "ung_vien": uv}
        xs = np.nonzero(mk.any(0))[0]
        x0 = max(0, min([int(xs.min())] + [int(u["box"][0]) for u in uv]) - 60)
        x1 = min(im.shape[1], max([int(xs.max())] + [int(u["box"][0] + u["box"][2]) for u in uv]) + 60)
        H = im.shape[0]
        mau = {"g": (255, 0, 255), "r": (255, 160, 0), "b": (0, 255, 0)}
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
            for i, u in enumerate(uv):
                b = u["box"]
                p1 = (int((b[0] - x0) * k), int((b[1] - y0) * k))
                p2 = (int((b[0] + b[2] - x0) * k), int((b[1] + b[3] - y0) * k))
                cv2.rectangle(c, p1, p2, mau[u["nguon"]], 2)
                cv2.putText(c, f"C{i}{u['nguon']}", (p1[0], max(12, p1[1] - 4)), cv2.FONT_HERSHEY_SIMPLEX, 0.6, mau[u["nguon"]], 2)
            L = int(so * k)
            cv2.rectangle(c, (8, 30), (8 + L, 40), (0, 220, 255), -1)
            cv2.putText(c, f"1 soi = {so:.0f} px", (8, 58), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 220, 255), 1)
            cv2.imwrite(str(OUT / f"{m}_{ten}.png"), c)
        print(m, len(uv), [(i, u["nguon"], [round(v) for v in u["box"]]) for i, u in enumerate(uv)])
    (OUT / "ung_vien.json").write_text(json.dumps(ra), encoding="utf-8")


if __name__ == "__main__":
    main()
