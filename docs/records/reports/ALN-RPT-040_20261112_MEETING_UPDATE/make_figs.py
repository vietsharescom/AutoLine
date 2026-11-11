"""ALN-RPT-040 — meeting update figures (English). Numbers:
- 4 Nov: ALN-RPT-019 §6 table (batch Q4, 30 images / 55 defects): GPT 9 / 104 · RF 22 / 170 · merged U2 20 / 193 (found @IoU 0.3 / boxes); @IoU 0.5 5 · 14 · 9.
- Today: EXP-092 ket_qua.json (same Q4, mean of 3 RF seeds; pilot 23 images / 76 defects, 2 seeds) · RPT-039 cong.json (human actions).
Figures: f1_q4_before_after · f2_steps · f3_metrics · f4_effort · f5_reviewer_view · f6_flow.
"""
import importlib.util
import json
import sys
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
FIG = HERE / "figs"
FIG.mkdir(exist_ok=True)
K = json.loads((ROOT / "experiments/ALN-EXP-092_20261112_GO_CHAN_HAU_XU_LY/ket_qua.json").read_text(encoding="utf-8"))
CONG = json.loads((ROOT / "docs/records/reports/ALN-RPT-039_20261112_HANG1_B3_CHI_RF/cong.json").read_text(encoding="utf-8"))


def prf(tp, box, n=55):
    p, r = tp / box, tp / n
    return p, r, 2 * p * r / (p + r)


def q4_table():
    rows = []
    for name, tp3, tp5, box in (("4 Nov · GPT + RF merged (U2)", 20, 9, 193), ("4 Nov · RF-DETR alone", 22, 14, 170)):
        p, r, f = prf(tp3, box)
        p5, r5, f5 = prf(tp5, box)
        rows.append({"name": name, "boxes_img": box / 30, "P": p, "R": r, "F1": f, "P5": p5, "R5": r5, "F15": f5, "acc": tp3 / (box + 55 - tp3)})
    for name, v in (("Today · B0 (GPT + RF, current rules)", "a_B0"), ("Today · B3 GPT + RF", "c_B3"), ("Today · RANK 1: B3 RF-only", "h_c_chi_RF")):
        x, x5 = K["q4"]["iou03"][v], K["q4"]["iou05"][v]
        rows.append({"name": name, "boxes_img": x["box_anh"], "P": x["P"], "R": x["R"], "F1": x["F1"], "P5": x5["P"], "R5": x5["R"], "F15": x5["F1"],
                     "acc": x["TP"] / (x["TP"] + x["FP"] + x["FN"])})
    (HERE / "q4_compare.json").write_text(json.dumps(rows, indent=1), encoding="utf-8")
    return rows


def f1(rows):
    f, axs = plt.subplots(1, 4, figsize=(19, 5.2))
    mau = ["#bdbdbd", "#9e9e9e", "#e15759", "#f28e2b", "#2ca02c"]
    x = np.arange(len(rows))
    for ax, (k, t) in zip(axs, (("P", "Precision @IoU 0.3"), ("R", "Recall @IoU 0.3"), ("F1", "F1 @IoU 0.3"), ("boxes_img", "Boxes sent to reviewer / image"))):
        bb = ax.bar(x, [r[k] for r in rows], color=mau, edgecolor=["k" if i == 4 else "none" for i in range(5)])
        ax.bar_label(bb, fmt="%.2f", fontsize=9)
        ax.set_xticks(x)
        ax.set_xticklabels(["4 Nov\nmerged", "4 Nov\nRF alone", "Today\nB0", "Today\nB3 GPT+RF", "Today\nRANK 1"], fontsize=9)
        ax.set_title(t)
    f.suptitle("Batch Q4 — same 30 images, same 55 defects: last meeting (4 Nov) vs today", fontsize=13)
    f.tight_layout()
    f.savefig(FIG / "f1_q4_before_after.png", dpi=80)
    plt.close(f)


def f2(rows):
    st = [("4 Nov\nmerged U2", rows[0]), ("+ score gate 0.3,\ntop-7, cable-strip\nfilter (4 Nov)\n+ long-defect merge\n(7 Nov) = B0", rows[2]),
          ("+ 'inside ≠ duplicate'\n(IoU instead of IoMin)\n= B3 GPT + RF", rows[3]), ("+ GPT off in Stage 1\n= RANK 1\nB3 RF-only", rows[4])]
    f, axs = plt.subplots(1, 2, figsize=(15, 5.2))
    x = np.arange(len(st))
    for ax, (k, t, c) in zip(axs, (("F1", "F1 @IoU 0.3 (higher = better)", "#2ca02c"), ("boxes_img", "Boxes / image (lower = less to delete)", "#e15759"))):
        y = [s[1][k] for s in st]
        ax.plot(x, y, "o-", color=c, lw=2.5, ms=10)
        for i, v in enumerate(y):
            ax.annotate(f"{v:.2f}", (i, v), textcoords="offset points", xytext=(0, 10), ha="center", fontsize=11)
        ax.set_xticks(x)
        ax.set_xticklabels([s[0] for s in st], fontsize=8)
        ax.set_title(t)
        ax.set_ylim(0, max(y) * 1.25)
    f.suptitle("Batch Q4 — what each change contributed (cumulative)", fontsize=13)
    f.tight_layout()
    f.savefig(FIG / "f2_steps.png", dpi=80)
    plt.close(f)


def f3():
    ten = {"a_B0": "B0 (GPT + RF, current)", "b_chi_RF": "RF-only (IoMin)", "c_B3": "B3 GPT + RF", "h_c_chi_RF": "RANK 1: B3 RF-only"}
    mau = ["#9e9e9e", "#4e79a7", "#f28e2b", "#2ca02c"]
    f, axs = plt.subplots(1, 2, figsize=(16, 5))
    for ax, tap in zip(axs, ("pilot", "q4")):
        x = np.arange(4)
        for i, v in enumerate(ten):
            d = K[tap]["iou03"][v]
            acc = d["TP"] / (d["TP"] + d["FP"] + d["FN"])
            bb = ax.bar(x + (i - 1.5) * 0.2, [acc, d["P"], d["R"], d["F1"]], 0.2, color=mau[i], label=ten[v], edgecolor="k" if v == "h_c_chi_RF" else None)
            ax.bar_label(bb, fmt="%.2f", fontsize=7)
        ax.set_xticks(x)
        ax.set_xticklabels(["Accuracy", "Precision", "Recall", "F1"])
        ax.set_title(f"{'Pilot (23 images, 76 defects)' if tap == 'pilot' else 'Q4 (30 images, 55 defects)'} — IoU 0.3", fontsize=11)
        ax.set_ylim(0, 0.65)
    axs[0].legend(fontsize=8)
    f.suptitle("Today — Accuracy = TP / (TP + FP + FN) · Precision · Recall · F1 (mean over RF seeds)", fontsize=12)
    f.tight_layout()
    f.savefig(FIG / "f3_metrics.png", dpi=80)
    plt.close(f)


def f4():
    f, axs = plt.subplots(1, 2, figsize=(14, 5.2))
    for ax, tap in zip(axs, ("pilot", "q4")):
        o = CONG[tap]
        ten = ["B0\n(GPT + RF)", "RANK 1\n(B3 RF-only)", "Draw by hand\n(no draft)"]
        keo = [o["do"]["keo"], o["xanh"]["keo"], 0]
        xoa = [o["do"]["xoa"], o["xanh"]["xoa"], 0]
        ve_ = [o["do"]["ve_them"], o["xanh"]["ve_them"], o["ve_tay_tu_dau"]]
        x = np.arange(3)
        ax.bar(x, keo, color="#f2c94c", label="adjust (box off target)")
        ax.bar(x, xoa, bottom=keo, color="#e15759", label="delete (false box)")
        bb = ax.bar(x, ve_, bottom=np.array(keo) + np.array(xoa), color="#4e79a7", label="draw (missed defect)")
        ax.bar_label(bb, labels=[f"{a + b + c:.2f}" for a, b, c in zip(keo, xoa, ve_)], fontsize=10)
        ax.set_xticks(x)
        ax.set_xticklabels(ten)
        ax.set_ylabel("reviewer actions / image")
        ax.set_title(f"{'Pilot' if tap == 'pilot' else 'Q4'} ({o['anh']} images, {o['vet']} defects)")
        ax.legend(fontsize=8)
    f.suptitle("Reviewer actions per image by type (count, each action = 1; IoU 0.3)", fontsize=12)
    f.tight_layout()
    f.savefig(FIG / "f4_effort.png", dpi=80)
    plt.close(f)


def f5():
    import cv2
    sys.path.insert(0, str(ROOT / "src"))
    sp = importlib.util.spec_from_file_location("g", next((ROOT / "experiments").glob("ALN-EXP-046_*/g.py")))
    G6 = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(G6)
    cf, _ = G6._cau_hinh()
    bang = G6._bang_soi(cf)
    rcf = {"gate": cf["rf"]["gate"], "iom": cf["rf"]["iom"], "top_k": cf["rf"]["top_k"]}
    o = []
    for tap, ms in (("pilot", ["P03", "P12"]), ("q4", ["Q23", "Q10"])):
        anh, refs, bd, G, raw, mdir, seeds, no = G6.nap_tap(tap)
        A = {a["ma"]: a for a in anh}
        R0 = raw(seeds[0])
        for m in ms:
            gp = [{"id": f"G{i}", "box": list(b)} for i, b in enumerate(G.get(m, []))]
            rf = [{"id": f"R{i}", "box": list(b["box"]), "score": b["score"]} for i, b in enumerate(R0.get(m, []))]
            kw = dict(mask=G6._mask_gian(mdir / f"{m}.png", cf["loc_dai_cap_k_px"]), khe_px=G6._khe(A[m], cf, bang, mdir)[0])
            b0 = [f["final_xywh"] for f in G6.truy_vet_anh(gp, rf, rcf, nms="iomin", u2="iomin", **kw)["final"]]
            h1 = [f["final_xywh"] for f in G6.truy_vet_anh([], rf, rcf, nms="iou", u2="iou", **kw)["final"]]
            mk = cv2.imread(str(mdir / f"{m}.png"), cv2.IMREAD_GRAYSCALE) > 0
            o.append((m, A[m]["path"], b0, h1, refs[m], mk))
    f, axs = plt.subplots(2, 4, figsize=(17, 13))
    for j, (m, p, b0, h1, rf_, mk) in enumerate(o):
        im0 = cv2.cvtColor(cv2.imread(str(ROOT / "data/raw/linevue" / p)), cv2.COLOR_BGR2RGB)
        xs = np.nonzero(mk.any(0))[0]
        x0, x1 = max(0, int(xs.min()) - 60), min(im0.shape[1], int(xs.max()) + 60)
        for i, (ub, ten, c) in enumerate(((b0, "B0 (GPT + RF, current)", (230, 0, 0)), (h1, "RANK 1 (B3 RF-only)", (0, 190, 0)))):
            im = im0.copy()
            for r in rf_:
                x, y, w, h = [int(t) for t in r["box"]]
                cv2.rectangle(im, (x, y), (x + w, y + h), (255, 255, 255), 3)
            for b in ub:
                x, y, w, h = [int(t) for t in b]
                cv2.rectangle(im, (x, y), (x + w, y + h), c, 4)
            axs[i][j].imshow(im[:, x0:x1])
            axs[i][j].set_title(f"{m} — {ten}\n{len(ub)} boxes to review", fontsize=10)
            axs[i][j].axis("off")
    f.suptitle("Same images: top = current draft B0 (red) · bottom = RANK 1 (green) · white = labeller's answer key (not shown to the reviewer)", fontsize=12)
    f.tight_layout()
    f.savefig(FIG / "f5_reviewer_view.png", dpi=65)
    plt.close(f)


def f6():
    def hop(ax, x, y, w, h, t, c, b=False):
        ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.04", fc=c, ec="k", lw=1.6 if b else 1))
        ax.text(x + w / 2, y + h / 2, t, ha="center", va="center", fontsize=10, weight="bold" if b else None)

    def ar(ax, a, b):
        ax.annotate("", b, a, arrowprops=dict(arrowstyle="->", lw=1.5))
    f, ax = plt.subplots(figsize=(15, 6))
    ax.axis("off")
    ax.set_xlim(0, 15)
    ax.set_ylim(-0.4, 6.2)
    ax.text(0.2, 5.85, "COLD START (James slide 1) — first batch, no labels yet", fontsize=11, weight="bold", color="#8a5a00")
    for x, t, c in ((0.2, "New images\n(batch 1)", "#eeeeee"), (2.8, "GPT zero-shot\n(no training)", "#f8cbad"), (5.8, "Reviewer edits\n(CVAT)", "#ffe699"),
                    (8.6, "Labels\nbatch 1", "#e2efda"), (11.4, "Train RF-DETR\n(Hydro start)", "#bdd7ee")):
        hop(ax, x, 4.5, 2.2 if x < 11 else 2.8, 0.9, t, c)
    for a in (2.4, 5.0, 8.0, 10.8):
        ar(ax, (a, 4.95), (a + 0.4 if a != 5.0 else 5.8, 4.95))
    hop(ax, 11.6, 3.0, 2.4, 0.9, "Good enough?\n(score on gold)", "#fff2cc", True)
    ar(ax, (12.8, 4.5), (12.8, 3.9))
    ax.text(0.2, 2.45, "STAGE 1 / 2 (James slides 2–3) — RANK 1: RF-only + B3 rules, GPT off", fontsize=11, weight="bold", color="#1f4e79")
    hop(ax, 0.2, 0.9, 1.6, 0.9, "New images\n(batch 2, 3 …)", "#eeeeee")
    hop(ax, 2.3, 0.9, 2.3, 0.9, "RF-DETR\n(cable-strip tiles)", "#bdd7ee", True)
    hop(ax, 5.1, 0.9, 3.1, 0.9, "B3: gate 0.3 · NMS IoU 0.5\n· top-7 · strip · long merge", "#c5e0b4", True)
    hop(ax, 8.7, 0.9, 2.0, 0.9, "Reviewer edits\n(CVAT)", "#ffe699")
    hop(ax, 11.2, 0.9, 1.6, 0.9, "New labels", "#e2efda")
    for a, b in (((1.8, 1.35), (2.3, 1.35)), ((4.6, 1.35), (5.1, 1.35)), ((8.2, 1.35), (8.7, 1.35)), ((10.7, 1.35), (11.2, 1.35)), ((12.8, 3.0), (12.8, 1.8))):
        ar(ax, a, b)
    ax.annotate("", (3.45, 0.9), (12.0, 0.9), arrowprops=dict(arrowstyle="->", lw=1.2, connectionstyle="arc3,rad=-0.12", ls="--"))
    ax.text(7.7, -0.3, "retrain RF-DETR on new labels (loop)", fontsize=8, ha="center")
    ax.text(13.1, 2.3, "NO → more labels,\nretrain", fontsize=8)
    f.suptitle("Where RANK 1 sits in James's flow: GPT only at cold start; Stage 1 / 2 = RF-DETR + B3 rules", fontsize=12)
    f.tight_layout()
    f.savefig(FIG / "f6_flow.png", dpi=80)
    plt.close(f)


if __name__ == "__main__":
    rows = q4_table()
    for r in rows:
        print({k: (round(v, 3) if isinstance(v, float) else v) for k, v in r.items()})
    f1(rows)
    f2(rows)
    f3()
    f4()
    f5()
    f6()
