"""EXP-070 §4d — tấm 22 vết broken KHÔNG có khe hở tối (v4), mỗi vết 1 box (box có đốm sáng lớn nhất, nếu có).
Andy phiên 35: "broken dạng sợi bung sáng (22 / 31 vết) Ở ĐÂU? CẦN ANDY LÀM GÌ". Đọc runs/ALN-EXP-070/khe_ho_toi_v4.json → figs/broken_khong_khe_22.png
"""
import json
from collections import defaultdict

import cv2
import numpy as np

import khe_ho_toi as V3
import khe_ho_toi_v4 as V4


def main():
    d = json.loads((V4.ROOT / "runs/ALN-EXP-070/khe_ho_toi_v4.json").read_text(encoding="utf-8"))
    G = defaultdict(list)
    for b in d["box"]:
        if b["lop"] == "broken strand":
            G[b["vet"]].append(b)
    chon = []
    for v, bs in sorted(G.items()):
        if any("H1_goc_lech" in b["f"] for b in bs):
            continue
        chon.append(max(bs, key=lambda b: b["f"].get("H8_dt_sang_soi2", 0)))
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    n = len(chon)
    f, ax = plt.subplots(4, 6, figsize=(24, 18))
    for a in ax.ravel():
        a.axis("off")
    for i, (a, x) in enumerate(zip(ax.ravel(), chon), 1):
        im, mk = V3.anh_khung(x["tep"])
        soi = x["soi"]
        bx, by, bw, bh = [int(t) for t in x["box"]]
        p = int(1.5 * soi)
        X0, Y0 = max(0, bx - p), max(0, by - p)
        crop = cv2.cvtColor(im[Y0:by + bh + p, X0:bx + bw + p], cv2.COLOR_BGR2RGB).copy()
        f4, ra = V4.khe_ho_v4(im, mk, x["box"], soi, x["th0"])
        if "sang" in ra:
            V4._to(crop, ra["sang"], ra["X0"], ra["Y0"], X0, Y0, (255, 200, 0))
        a.imshow(crop)
        a.add_patch(plt.Rectangle((bx - X0, by - Y0), bw, bh, fill=False, ec="deepskyblue", lw=1.5))
        t = f"sáng lệch {f4['H7_lech_sang']}°" if "H7_lech_sang" in f4 else "không đốm sáng"
        a.set_title(f"ô {i} · {x['vet']}\n{t}", fontsize=11)
    f.suptitle(f"EXP-070 §4d — {n} vết BROKEN (chuyên gia Hydro) máy KHÔNG thấy khe hở tối · vàng = đốm sáng máy bắt · xanh = box chuyên gia",
               fontsize=14)
    f.tight_layout()
    f.savefig(V4.HERE / "figs/broken_khong_khe_22.png", dpi=65)
    plt.close(f)
    print(n)


if __name__ == "__main__":
    main()
