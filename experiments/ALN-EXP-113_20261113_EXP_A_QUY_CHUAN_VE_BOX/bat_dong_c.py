"""ALN-EXP-113 Bước C (TASK §6b0 G5, QĐ 362): danh mục bất đồng máy (nháp B) ↔ Andy verify Stage 0 lô 1 + lô 2
→ `runs/ALN-EXP-113/buoc_c/disagreement_catalog.csv` (README §3.8: D1 có lỗi hay không · D3 lớp · D5 hình học box)
+ tấm ảnh từng nhóm (để Andy duyệt spec v0.2) + tom_tat.json. Lô 2 Andy chấm theo chuẩn good / anomaly khách (Tin #2059) → gắn cờ `chuan`.
    python experiments/ALN-EXP-113_…/bat_dong_c.py
"""
import json
from collections import Counter
from pathlib import Path

import cv2
import numpy as np

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "runs/ALN-EXP-113/buoc_c"
KHO = ROOT / "data/raw/linevue"
LO = {"X113V1": ("verify_v1", "andy_v1 (lô 1, chuẩn vết)"), "X113V2": ("verify_v2", "good_anomaly (lô 2, chuẩn thư mục khách)")}


def iou(a, b):
    ax, ay, aw, ah = a; bx, by, bw, bh = b
    ix = max(0, min(ax + aw, bx + bw) - max(ax, bx)); iy = max(0, min(ay + ah, by + bh) - max(ay, by))
    u = aw * ah + bw * bh - ix * iy
    return ix * iy / u if u else 0.0


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    rows = []
    for lo, (vd, chuan) in LO.items():
        ds = {a["ma"]: a for a in json.loads((ROOT / "runs/STAGE1" / f"lo_{lo}" / "danh_sach.json").read_text(encoding="utf-8"))["anh"]}
        vf = json.loads((ROOT / "runs/ALN-EXP-113" / vd / "verify_ket_qua.json").read_text(encoding="utf-8"))["roi"]
        for ma, v in vf.items():
            a = ds[ma]
            for d in v["de_xuat"]:
                if not d.get("qd"):
                    continue
                ma_d = []
                if d["qd"] == "bo":
                    ma_d.append("D1")
                doi = bool(d.get("lop")) and d["lop"] != d["lop_may"]
                if doi:
                    ma_d.append("D3")
                sua = bool(d.get("box"))
                j = iou(d["box_may"], d["box"]) if sua else 1.0
                if sua:
                    ma_d.append("D5")
                bm = d["box_may"]; ba = d["box"] or bm
                rows.append({"lo": lo, "chuan": chuan, "ma": ma, "id": d["id"], "path": a["path"], "thu_muc": a.get("thu_muc", a["path"].split("/")[0]),
                             "video": a.get("run"), "qd": d["qd"], "lop_may": d["lop_may"], "lop_andy": d.get("lop") or d["lop_may"],
                             "co_may": "|".join(d.get("co_may") or []), "ma_bat_dong": "|".join(ma_d) or "DONG_Y",
                             "iou_box": round(j, 3), "box_may": [round(x, 1) for x in bm], "box_andy": [round(x, 1) for x in ba],
                             "rong_may": round(min(bm[2], bm[3]), 1), "dai_may": round(max(bm[2], bm[3]), 1),
                             "rong_andy": round(min(ba[2], ba[3]), 1), "dai_andy": round(max(ba[2], ba[3]), 1)})
    import pandas as pd
    pd.DataFrame(rows).to_csv(OUT / "disagreement_catalog.csv", index=False, encoding="utf-8-sig")
    tom = {}
    for lo in LO:
        R = [r for r in rows if r["lo"] == lo]
        D5 = [r for r in R if "D5" in r["ma_bat_dong"]]
        tom[lo] = {"xet": len(R), "dong_y": sum(r["ma_bat_dong"] == "DONG_Y" for r in R),
                   "D1_bo": sum("D1" in r["ma_bat_dong"] for r in R), "D3_doi_lop": sum("D3" in r["ma_bat_dong"] for r in R),
                   "D5_sua_box": len(D5),
                   "D1_theo_lop_may": dict(Counter(r["lop_may"] for r in R if "D1" in r["ma_bat_dong"])),
                   "D3_chuyen": dict(Counter(f"{r['lop_may']}→{r['lop_andy']}" for r in R if "D3" in r["ma_bat_dong"])),
                   "D5_iou_p50": float(np.median([r["iou_box"] for r in D5])) if D5 else None,
                   "D5_dai_andy_chia_may_p50": float(np.median([r["dai_andy"] / max(r["dai_may"], 1) for r in D5])) if D5 else None,
                   "D5_rong_andy_chia_may_p50": float(np.median([r["rong_andy"] / max(r["rong_may"], 1) for r in D5])) if D5 else None,
                   "D1_theo_thu_muc": dict(Counter(r["thu_muc"] for r in R if "D1" in r["ma_bat_dong"])),
                   "xet_theo_thu_muc": dict(Counter(r["thu_muc"] for r in R))}
    (OUT / "tom_tat.json").write_text(json.dumps(tom, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(tom, ensure_ascii=False, indent=1))
    for nhom in ("D1", "D3", "D5"):
        ve_tam([r for r in rows if r["lo"] == "X113V1" and nhom in r["ma_bat_dong"]], OUT / f"tam_lo1_{nhom}.jpg")


def ve_tam(R, ra, o_w=260, o_h=300):
    o = []
    cache = {}
    for r in R:
        if r["path"] not in cache:
            cache = {r["path"]: cv2.imdecode(np.fromfile(str(KHO / r["path"]), np.uint8), cv2.IMREAD_COLOR)}
        im = cache[r["path"]]
        x, y, w, h = r["box_andy"]; mx, my, mw, mh = r["box_may"]
        X0, Y0 = int(max(0, min(x, mx) - 60)), int(max(0, min(y, my) - 60))
        X1, Y1 = int(min(im.shape[1], max(x + w, mx + mw) + 60)), int(min(im.shape[0], max(y + h, my + mh) + 60))
        c = im[Y0:Y1, X0:X1].copy()
        cv2.rectangle(c, (int(mx - X0), int(my - Y0)), (int(mx + mw - X0), int(my + mh - Y0)), (0, 0, 255), 2)          # đỏ = máy
        if r["box_andy"] != r["box_may"]:
            cv2.rectangle(c, (int(x - X0), int(y - Y0)), (int(x + w - X0), int(y + h - Y0)), (0, 200, 0), 2)           # xanh = Andy
        s = min(o_w / c.shape[1], (o_h - 30) / c.shape[0])
        c = cv2.resize(c, None, fx=s, fy=s)
        t = np.full((o_h, o_w, 3), 255, np.uint8); t[:c.shape[0], :c.shape[1]] = c
        cv2.putText(t, f"{r['id'][-6:]} {r['lop_may'][:6]}>{r['lop_andy'][:6]} {r['qd']}", (3, o_h - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.4, (0, 0, 160), 1)
        o.append(t)
    if not o:
        return
    while len(o) % 8:
        o.append(np.full((o_h, o_w, 3), 255, np.uint8))
    cv2.imwrite(str(ra), np.vstack([np.hstack(o[i:i + 8]) for i in range(0, len(o), 8)]), [cv2.IMWRITE_JPEG_QUALITY, 85])
    print("tấm:", ra, len(R))


if __name__ == "__main__":
    main()
