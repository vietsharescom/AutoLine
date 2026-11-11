"""EXP-078 — tấm ảnh đơn giản (Andy phiên 35: "image có detect được gì? có box thế nào, mask làm sao, có tên chưa?").
Vẽ đầu ra B0 (seed 0) trên 6 ảnh pilot + 6 ảnh Q4: xanh lá = vết người vẽ · xanh dương = box máy khớp · vàng = box máy lệch (kéo sửa)
· đỏ = box máy thừa (xoá) · tím đứt = vết máy bỏ sót. Chữ trên box máy = lớp RF-DETR mạnh nhất trong các box gốc (nếu có), "GPT" nếu chỉ GPT.
→ figs/anh_b0_pilot.png · figs/anh_b0_q4.png. CPU, 0 USD.
"""
import importlib.util
import sys
from pathlib import Path

import cv2
import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "src"))
LOP_RF = {0: "crushed", 1: "deposit", 2: "long scratch", 3: "welded"}   # đầu 4 lớp p23 (RPT-033 Q2)


def _mod(glob, ten):
    sp = importlib.util.spec_from_file_location(ten, next((ROOT / "experiments").glob(glob)))
    m = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)
    return m


def main():
    G6 = _mod("ALN-EXP-046_*/g.py", "g046")
    NA = _mod("ALN-EXP-065_*/nhom_andy.py", "nhom_andy")
    from autoline import score
    from autoline import tim_vung as tv
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    cf, _ = G6._cau_hinh()
    bang = G6._bang_soi(cf)
    rcf = {"gate": cf["rf"]["gate"], "iom": cf["rf"]["iom"], "top_k": cf["rf"]["top_k"]}
    for tap in ("pilot", "q4"):
        anh, refs, bd, G, raw, mdir, seeds, no = G6.nap_tap(tap)
        R = raw(seeds[0])
        rng = np.random.default_rng(20261110)
        co_vet = [a for a in anh if refs[a["ma"]]]
        chon = [co_vet[i] for i in sorted(rng.permutation(len(co_vet))[:6])]
        f, ax = plt.subplots(2, 3, figsize=(21, 13))
        for a_, x in zip(ax.ravel(), chon):
            m = x["ma"]
            p = ROOT / "data/raw/linevue" / x["path"]
            if not p.exists():
                p = Path(NA._kho()) / x["path"]
            im = cv2.cvtColor(cv2.imread(str(p)), cv2.COLOR_BGR2RGB)
            msk = G6._mask_gian(mdir / f"{m}.png", cf["loc_dai_cap_k_px"])
            khe = G6._khe(x, cf, bang, mdir)[0]
            gp = [{"id": f"G{i}", "box": list(b)} for i, b in enumerate(G.get(m, []))]
            rf = [{"id": f"R{i}", "box": list(b["box"]), "score": b["score"], "cid": b.get("cid")} for i, b in enumerate(R.get(m, []))]
            t = G6.truy_vet_anh(gp, rf, rcf, mask=msk, khe_px=khe, u2="iomin")
            ub = [tuple(q["final_xywh"]) for q in t["final"]]
            cid = {r["id"]: r.get("cid") for r in rf}
            ten = []
            for q in t["final"]:
                cs = [cid[c] for c in q["merge_parent_ids"] if c.startswith("R") and cid.get(c) is not None]
                ten.append(LOP_RF.get(max(set(cs), key=cs.count), "?") if cs else ("GPT" if any(c.startswith("G") for c in q["merge_parent_ids"]) else "?"))
            mt = score.match([score.Pred(f"u{i}", "a", "x", b) for i, b in enumerate(ub)],
                             [score.GoldBox(r["id"], "a", "x", tuple(r["box"])) for r in refs[m]], iou=0.3, by_class=False)
            khop = {p_ for p_, _, _ in mt.pairs}
            vkhop = {g for _, g, _ in mt.pairs}
            a_.imshow(im)
            for r in refs[m]:
                bx, by, bw, bh = r["box"]
                a_.add_patch(plt.Rectangle((bx, by), bw, bh, fill=False, ec="lime", lw=2.2))
            vkeo = set()
            for i, b in enumerate(ub):
                if f"u{i}" in khop:
                    c = "deepskyblue"
                else:
                    tv_ = [r for r in refs[m] if tv.tam_trong(b, r["box"], *no) and r["id"] not in vkhop and r["id"] not in vkeo]
                    if tv_:
                        vkeo.add(tv_[0]["id"])
                        c = "gold"
                    else:
                        c = "red"
                a_.add_patch(plt.Rectangle((b[0], b[1]), b[2], b[3], fill=False, ec=c, lw=1.6))
                a_.text(b[0], b[1] - 4, ten[i], color=c, fontsize=8, weight="bold")
            for r in refs[m]:
                if r["id"] not in vkhop and r["id"] not in vkeo:
                    bx, by, bw, bh = r["box"]
                    a_.add_patch(plt.Rectangle((bx, by), bw, bh, fill=False, ec="magenta", lw=2.5, ls="--"))
            a_.set_title(f"{m} · {x['video']} · người {len(refs[m])} vết · máy {len(ub)} box", fontsize=11)
            a_.axis("off")
        f.suptitle(f"EXP-078 — máy B0 detect được gì ({tap}): xanh lá = người vẽ · xanh dương = máy khớp · vàng = máy lệch (kéo) · đỏ = máy thừa (xoá) · tím đứt = máy bỏ sót\n"
                   "chữ = lớp RF-DETR (đầu ra B0 chưa gán lớp chính thức) · CHƯA có mask trong đầu ra B0", fontsize=12)
        f.tight_layout()
        (HERE / "figs").mkdir(exist_ok=True)
        f.savefig(HERE / "figs" / f"anh_b0_{tap}.png", dpi=60)
        plt.close(f)
        print(tap, "ok")


if __name__ == "__main__":
    main()
