"""ALN-EXP-120 — hình cho báo cáo thử nghiệm (Andy Tin #1591): hệ số logistic · xoá theo video · 2 ảnh mẫu top-7 RF ↔ A.
Không chấm lại: đọc ket_qua.json; ảnh mẫu tính lại điểm A bỏ-1-video bằng đúng hàm tv120.diem_lovo trên cache EXP-106.

    python experiments/ALN-EXP-120_20261114_XEP_HANG_A_TREN_B/ve_bao_cao.py
"""
import json
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import tv120 as V  # noqa: E402

FIG = HERE / "figs"
d = json.loads((HERE / "ket_qua.json").read_text(encoding="utf-8"))


def he_so():
    f, ax = plt.subplots(figsize=(8, 3.8))
    ks = d["dac_trung"]
    for j, (b, c) in enumerate((("B-A", "tab:orange"), ("B-A1", "tab:green"))):
        m = [np.mean([x["he_so"][k] for x in d["luot"][b]]) for k in ks]
        sd = [np.std([x["he_so"][k] for x in d["luot"][b]]) for k in ks]
        ax.bar([i + j * 0.4 for i in range(len(ks))], m, 0.4, yerr=sd, color=c, label=b, capsize=3)
    ax.axhline(0, c="k", lw=0.6)
    ax.set_xticks([i + 0.2 for i in range(len(ks))]); ax.set_xticklabels(ks, fontsize=8)
    ax.set_ylabel("hệ số (đã chuẩn hoá)"); ax.legend(fontsize=8)
    ax.set_title("Hệ số logistic trung bình 15 lượt bỏ-1-video (vạch = độ lệch chuẩn)", fontsize=9)
    f.tight_layout(); f.savefig(FIG / "he_so.png", dpi=90)


def theo_video():
    tv = d["pilot"]["goc"]["theo_video"]
    vids = sorted(tv["B-RF"])
    f, ax = plt.subplots(figsize=(10, 3.8))
    for j, (b, c) in enumerate((("B-A", "tab:orange"), ("B-A1", "tab:green"))):
        ax.bar([i + j * 0.4 for i in range(len(vids))], [tv[b][v] - tv["B-RF"][v] for v in vids], 0.4, color=c, label=f"{b} − B-RF")
    ax.axhline(0, c="k", lw=0.6)
    ax.set_xticks([i + 0.2 for i in range(len(vids))]); ax.set_xticklabels([v.replace("new_inspection_", "ni_").replace("old_old_video_", "ov_") for v in vids], rotation=45, fontsize=7)
    ax.set_ylabel("chênh box xoá / ảnh"); ax.legend(fontsize=8)
    ax.set_title("Pilot theo video: âm = bớt xoá so điểm RF (dương = xoá nhiều hơn)", fontsize=9)
    f.tight_layout(); f.savefig(FIG / "xoa_theo_video.png", dpi=90)


def anh_mau():
    from PIL import Image
    import tv104 as T
    import xh106 as X6
    X82 = T._nap(next((V.ROOT / "experiments").glob("ALN-EXP-082_*/gop_moi.py")), "x082")
    G6 = X82._mod("ALN-EXP-046_*/g.py", "g046")
    from autoline import tim_vung as tv
    cf, _ = G6._cau_hinh()
    D = X6.nap_bo(G6, None, tv, cf, G6._bang_soi(cf), "pilot")
    V.gan_nhan(D, D["refs"], {})
    H = D["hang"]
    diemA, _, _ = V.diem_lovo(D, "yA", [r["video"] for r in H])
    by = {}
    for r in H:
        if r["seed"] == 0:
            by.setdefault(r["ma"], []).append(r)
    chon = []
    for m, rs in by.items():
        mk = D["masks"][m]
        rs = [r for r in rs if mk is None or V._tam(r["box"], mk)]
        top = {b: V.thu_tu([r["id"] for r in rs], dm)[:7] for b, dm in (("RF", {r["id"]: r["rf"] for r in rs}), ("A", diemA))}
        tp = {b: sum(any(V._iou(next(r["box"] for r in rs if r["id"] == i), v["box"]) >= 0.3 for v in D["refs"][m]) for i in ids) for b, ids in top.items()}
        chon.append((tp["A"] - tp["RF"], m, rs, top, tp))
    chon.sort(key=lambda x: x[0])
    mau = [chon[-1], chon[0]]                                   # 1 ảnh A tốt hơn nhiều nhất · 1 ảnh A kém hơn nhiều nhất
    f, ax = plt.subplots(2, 2, figsize=(12, 9))
    path = {a["ma"]: a["path"] for a in D["anh"]}
    for i, (_, m, rs, top, tp) in enumerate(mau):
        im = Image.open(V.ROOT / "data/raw/linevue" / path[m]).convert("RGB")
        rid = {r["id"]: r for r in rs}
        xs = [r["box"][0] for r in rs] + [v["box"][0] for v in D["refs"][m]]
        ys = [r["box"][1] for r in rs] + [v["box"][1] for v in D["refs"][m]]
        xe = [r["box"][0] + r["box"][2] for r in rs] + [v["box"][0] + v["box"][2] for v in D["refs"][m]]
        ye = [r["box"][1] + r["box"][3] for r in rs] + [v["box"][1] + v["box"][3] for v in D["refs"][m]]
        crop = (max(0, min(xs) - 40), max(0, min(ys) - 40), min(im.size[0], max(xe) + 40), min(im.size[1], max(ye) + 40))
        for j, b in enumerate(("RF", "A")):
            a = ax[i][j]
            a.imshow(im.crop(crop))
            for v in D["refs"][m]:
                x, y, w, h = v["box"]
                a.add_patch(plt.Rectangle((x - crop[0], y - crop[1]), w, h, fill=False, ec="lime", lw=2))
            for k, bid in enumerate(top[b]):
                x, y, w, h = rid[bid]["box"]
                dung = any(V._iou(rid[bid]["box"], v["box"]) >= 0.3 for v in D["refs"][m])
                a.add_patch(plt.Rectangle((x - crop[0], y - crop[1]), w, h, fill=False, ec="deepskyblue" if dung else "red", lw=1.5, ls="-" if dung else "--"))
                a.text(x - crop[0], y - crop[1] - 3, str(k + 1), color="yellow", fontsize=7)
            a.set_title(f"{m} · xếp theo điểm {b}: {tp[b]} / 7 box đúng · {len(D['refs'][m])} vết", fontsize=9)
            a.axis("off")
    f.suptitle("Ảnh mẫu (seed 0): xanh lá = vết người vẽ · xanh dương liền = box đúng · đỏ đứt = box phải xoá · số = hạng", fontsize=10)
    f.tight_layout(); f.savefig(FIG / "anh_mau_top7.png", dpi=80)
    return [(m, tp) for _, m, _, _, tp in mau]


if __name__ == "__main__":
    he_so()
    theo_video()
    print(anh_mau())
