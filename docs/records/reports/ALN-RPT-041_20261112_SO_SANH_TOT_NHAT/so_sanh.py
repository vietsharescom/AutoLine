"""ALN-RPT-041 — best draft at the 4 Nov meeting vs best draft today, same batch Q4 (30 images, 55 defects), SAME scorer.
4 Nov settings re-run exactly as ALN-RPT-019 make_combine.py: RF-DETR p23_hydro1 → S0.lay_nhap(gate=DIEM gate, IoMin 0.5, top_k=10), no strip filter,
no long merge; merged = TP.gop(G, R) (U2). Today best = RANK 1 (B3 RF-only, EXP-092 h). Scorer = gop_moi.cham (1–1 match, as EXP-078 / 092), mean of 3 seeds.
→ so_sanh.json · figs/chi_so.png · figs/anh.png
"""
import importlib.util
import json
import sys
from collections import Counter
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
sys.path.insert(0, str(ROOT / "src"))
FIG = HERE / "figs"
FIG.mkdir(exist_ok=True)


def _mod(p, t):
    sp = importlib.util.spec_from_file_location(t, p)
    m = importlib.util.module_from_spec(sp)
    sys.path.insert(0, str(Path(p).parent))
    sp.loader.exec_module(m)
    return m


def main():
    X82 = _mod(next((ROOT / "experiments").glob("ALN-EXP-082_*/gop_moi.py")), "x82")
    G6 = X82._mod("ALN-EXP-046_*/g.py", "g046")
    TP = _mod(next((ROOT / "experiments").glob("ALN-EXP-032_*/tp.py")), "tp032")
    from autoline import score
    from autoline import tim_vung as tv
    cf, _ = G6._cau_hinh()
    bang = G6._bang_soi(cf)
    rcf = {"gate": cf["rf"]["gate"], "iom": cf["rf"]["iom"], "top_k": cf["rf"]["top_k"]}
    anh, refs, bd, G, raw, mdir, seeds, no = G6.nap_tap("q4")
    gate4 = TP.DIEM["gate"]
    C = {k: {0.3: [], 0.5: []} for k in ("nov4_rf", "nov4_merged", "today")}
    keep, per = {}, {}
    for s in seeds:
        R = raw(s)
        c = {(k, t): Counter() for k in C for t in (0.3, 0.5)}
        for a in anh:
            m = a["ma"]
            r4 = TP.S0.lay_nhap(R.get(m, []), gate=gate4, iom=0.5, top_k=10)
            u4 = TP.gop({m: [tuple(b) for b in G.get(m, [])]}, {m: r4})[m]
            rf = [{"id": f"R{i}", "box": list(b["box"]), "score": b["score"]} for i, b in enumerate(R.get(m, []))]
            kw = dict(mask=G6._mask_gian(mdir / f"{m}.png", cf["loc_dai_cap_k_px"]), khe_px=G6._khe(a, cf, bang, mdir)[0])
            h1 = [f["final_xywh"] for f in G6.truy_vet_anh([], rf, rcf, nms="iou", u2="iou", **kw)["final"]]
            for k, ub in (("nov4_rf", [list(b) for b in r4]), ("nov4_merged", [list(b) for b in u4]), ("today", h1)):
                for t in (0.3, 0.5):
                    x, _ = X82.cham(ub, refs[m], bd[m], no, score, tv, t)
                    c[(k, t)] += x
                    c[(k, t)]["box"] += len(ub)
                    if t == 0.3:
                        per.setdefault((k, m), []).append((x["TP"], len(ub)))
                if s == seeds[0]:
                    keep[(k, m)] = ub
        for (k, t), x in c.items():
            C[k][t].append(x)
    out = {"ve_tay_tu_dau": round(sum(len(refs[a["ma"]]) for a in anh) / len(anh), 2),
           "theo_anh": {f"{k}|{m}": [round(float(np.mean([v[0] for v in L])), 2), round(float(np.mean([v[1] for v in L])), 2)] for (k, m), L in per.items()},
           "vet_anh": {a["ma"]: len(refs[a["ma"]]) for a in anh}}
    for k in C:
        for t in (0.3, 0.5):
            L = C[k][t]
            tp, fp, vet, box = (float(np.mean([x.get(f, 0) for x in L])) for f in ("TP", "keo", "vet", "box"))
            fp += float(np.mean([x.get("xoa", 0) for x in L]))
            P, R_ = tp / max(tp + fp, 1e-9), tp / vet
            kx, xx, vx = (float(np.mean([x.get(f, 0) for x in L])) / len(anh) for f in ("keo", "xoa", "ve_them"))
            out[f"{k}|{t}"] = {"keo_anh": round(kx, 2), "xoa_anh": round(xx, 2), "ve_them_anh": round(vx, 2), "thao_tac_anh": round(kx + xx + vx, 2), "box_img": round(box / len(anh), 2), "TP": round(tp, 1), "FP": round(fp, 1), "FN": round(vet - tp, 1),
                               "Acc": round(tp / (tp + fp + vet - tp), 3), "P": round(P, 3), "R": round(R_, 3), "F1": round(2 * P * R_ / max(P + R_, 1e-9), 3)}
    (HERE / "so_sanh.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    for k, v in out.items():
        if "|" in k:
            print(k, v)
    ve(out)
    ve_them(out)
    for tr in range(3):
        anh_minh_hoa(keep, refs, {a["ma"]: a for a in anh}, tr)


def ve(out):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    best4 = max(("nov4_rf", "nov4_merged"), key=lambda k: out[f"{k}|0.3"]["F1"])
    ten = {"nov4_rf": "4 Nov best: RF-DETR alone", "nov4_merged": "4 Nov best: GPT + RF merged"}[best4]
    f, axs = plt.subplots(1, 2, figsize=(14, 5))
    for ax, t in zip(axs, (0.3, 0.5)):
        x = np.arange(3)
        for i, (k, lab, c) in enumerate(((best4, ten, "#9e9e9e"), ("today", "Today best: RF-only + new rules", "#2ca02c"))):
            d = out[f"{k}|{t}"]
            bb = ax.bar(x + (i - 0.5) * 0.38, [d["P"], d["R"], d["F1"]], 0.38, color=c, label=lab)
            ax.bar_label(bb, fmt="%.2f", fontsize=10)
        ax.set_xticks(x)
        ax.set_xticklabels(["Precision", "Recall", "F1"])
        ax.set_title(f"IoU {t}" + (" (main)" if t == 0.3 else ""), fontsize=12)
        ax.set_ylim(0, 0.5)
    axs[0].legend(fontsize=10)
    f.suptitle("Batch Q4 (30 images, 55 defects) — best draft last meeting vs today, same scorer", fontsize=13)
    f.tight_layout()
    f.savefig(FIG / "chi_so.png", dpi=85)
    plt.close(f)



def ve_them(out):
    """Effort chart + per-image chart (4 Nov best = RF alone, today best)."""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    a, b = out["nov4_rf|0.3"], out["today|0.3"]
    f, ax = plt.subplots(figsize=(8, 5.5))
    x = np.arange(3)
    keo = [a["keo_anh"], b["keo_anh"], 0]
    xoa = [a["xoa_anh"], b["xoa_anh"], 0]
    ve_ = [a["ve_them_anh"], b["ve_them_anh"], out["ve_tay_tu_dau"]]
    ax.bar(x, keo, color="#f2c94c", label="adjust (box off target)")
    ax.bar(x, xoa, bottom=keo, color="#e15759", label="delete (false box)")
    bb = ax.bar(x, ve_, bottom=np.array(keo) + np.array(xoa), color="#4e79a7", label="draw (missed defect)")
    ax.bar_label(bb, labels=[f"{p + q + r:.2f}" for p, q, r in zip(keo, xoa, ve_)], fontsize=11)
    ax.set_xticks(x)
    ax.set_xticklabels(["4 Nov best\n(RF-DETR alone)", "Today best\n(RF + new rules)", "Draw by hand\n(no draft)"])
    ax.set_ylabel("reviewer actions / image")
    ax.legend(fontsize=9)
    ax.set_title("Batch Q4 — reviewer actions per image (count; IoU 0.3)", fontsize=12)
    f.tight_layout()
    f.savefig(FIG / "cong.png", dpi=85)
    plt.close(f)
    ma = sorted(out["vet_anh"], key=lambda m: (-out["vet_anh"][m], m))
    f, axs = plt.subplots(2, 1, figsize=(16, 8), sharex=True)
    x = np.arange(len(ma))
    for ax, j, tt in ((axs[0], 1, "Boxes sent to reviewer"), (axs[1], 0, "Defects hit (IoU ≥ 0.3)")):
        ax.bar(x - 0.2, [out["theo_anh"][f"nov4_rf|{m}"][j] for m in ma], 0.4, color="#9e9e9e", label="4 Nov best")
        ax.bar(x + 0.2, [out["theo_anh"][f"today|{m}"][j] for m in ma], 0.4, color="#2ca02c", label="Today best")
        if j == 0:
            ax.plot(x, [out["vet_anh"][m] for m in ma], "k_", ms=14, mew=2, label="defects in answer key")
        ax.set_title(tt, fontsize=11)
        ax.legend(fontsize=9)
    axs[1].set_xticks(x)
    axs[1].set_xticklabels(ma, fontsize=8)
    f.suptitle("Batch Q4 — per image (mean of 3 seeds), images sorted by number of defects", fontsize=12)
    f.tight_layout()
    f.savefig(FIG / "theo_anh.png", dpi=80)
    plt.close(f)

def anh_minh_hoa(keep, refs, A, trang=0):
    import cv2
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    best4 = "nov4_rf"
    chon = sorted((m for m in refs if refs[m]), key=lambda m: (-len(refs[m]), m))[3 * trang:3 * trang + 3]   # trang 0 = same neutral pick as ALN-RPT-019
    f, axs = plt.subplots(2, 3, figsize=(13, 13))
    for j, m in enumerate(chon):
        im0 = cv2.cvtColor(cv2.imread(str(ROOT / "data/raw/linevue" / A[m]["path"])), cv2.COLOR_BGR2RGB)
        allb = keep[(best4, m)] + keep[("today", m)] + [r["box"] for r in refs[m]]
        x0 = max(0, int(min(b[0] for b in allb)) - 80)
        x1 = min(im0.shape[1], int(max(b[0] + b[2] for b in allb)) + 80)
        for i, (k, lab, col) in enumerate(((best4, "4 Nov best", (230, 0, 0)), ("today", "Today best", (0, 190, 0)))):
            im = im0.copy()
            for r in refs[m]:
                x, y, w, h = [int(v) for v in r["box"]]
                cv2.rectangle(im, (x, y), (x + w, y + h), (255, 255, 255), 4)
            for b in keep[(k, m)]:
                x, y, w, h = [int(v) for v in b]
                cv2.rectangle(im, (x, y), (x + w, y + h), col, 4)
            axs[i][j].imshow(im[:, x0:x1])
            axs[i][j].set_title(f"{m} — {lab}: {len(keep[(k, m)])} boxes · {len(refs[m])} defects", fontsize=11)
            axs[i][j].axis("off")
    f.suptitle("Same 3 images as the 4 Nov report (most defects). White = answer key · red = 4 Nov best · green = today best (RF seed 0)", fontsize=12)
    f.tight_layout()
    f.savefig(FIG / ("anh.png" if trang == 0 else f"anh_{trang + 1}.png"), dpi=65)
    plt.close(f)


if __name__ == "__main__":
    if sys.argv[1:] == ["ve"]:
        ve(json.loads((HERE / "so_sanh.json").read_text(encoding="utf-8")))
    else:
        main()
