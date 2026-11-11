"""ALN-RPT-039 v1.1 — báo cáo chuẩn theo chỉ số: (1) biểu đồ Accuracy / P / R / F1 @IoU 0,3 và 0,5 · (2) ảnh minh hoạ B0 ↔ Hạng 1 trên cùng ảnh.
Số đọc từ EXP-092 ket_qua.json. Accuracy (phát hiện) = TP / (TP + FP + FN) — không có TN trong bài toán tìm box.
Ảnh minh hoạ: dựng lại B0 và B3 chỉ RF bằng truy_vet_anh (seed 0), cùng cách EXP-092; 2 ảnh pilot + 2 ảnh Q4 có nhiều box nhất.
"""
import importlib.util
import json
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
sys.path.insert(0, str(ROOT / "src"))
K = json.loads((ROOT / "experiments/ALN-EXP-092_20261112_GO_CHAN_HAU_XU_LY/ket_qua.json").read_text(encoding="utf-8"))
TEN = {"a_B0": "B0 hiện hành", "b_chi_RF": "Chỉ RF (IoMin)", "c_B3": "B3 GPT + RF", "h_c_chi_RF": "HẠNG 1: B3 chỉ RF"}


def acc(x):
    return x["TP"] / max(x["TP"] + x["FP"] + x["FN"], 1e-9)


def bang():
    out = {}
    for tap in ("pilot", "q4"):
        for iou in ("iou03", "iou05"):
            for v in TEN:
                x = K[tap][iou][v]
                out[f"{tap}|{iou}|{v}"] = {"TP": x["TP"], "FP": x["FP"], "FN": x["FN"], "Acc": round(acc(x), 3), "P": x["P"], "R": x["R"], "F1": x["F1"],
                                           "thao_tac_anh": x["thao_tac_anh"]}
    (HERE / "chi_so.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    return out


def bieu_do(B):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    mau = ["#9e9e9e", "#4e79a7", "#f28e2b", "#2ca02c"]
    f, axs = plt.subplots(2, 2, figsize=(16, 9))
    for r, tap in enumerate(("pilot", "q4")):
        for c, iou in enumerate(("iou03", "iou05")):
            ax = axs[r][c]
            x = np.arange(4)
            for i, v in enumerate(TEN):
                y = [B[f"{tap}|{iou}|{v}"][m] for m in ("Acc", "P", "R", "F1")]
                bb = ax.bar(x + (i - 1.5) * 0.2, y, 0.2, color=mau[i], label=TEN[v], edgecolor="k" if v == "h_c_chi_RF" else None)
                ax.bar_label(bb, fmt="%.2f", fontsize=7)
            ax.set_xticks(x)
            ax.set_xticklabels(["Accuracy", "Precision", "Recall", "F1"])
            ax.set_ylim(0, max(0.7, ax.get_ylim()[1]))
            ax.set_title(f"{'pilot (23 ảnh, 76 vết)' if tap == 'pilot' else 'Q4 (30 ảnh, 55 vết)'} — IoU {'0,3' if iou == 'iou03' else '0,5'}", fontsize=11)
    h, l = axs[0][0].get_legend_handles_labels()
    f.legend(h, l, loc="lower center", ncol=4, fontsize=10)
    f.suptitle("ALN-RPT-039 — Accuracy · Precision · Recall · F1 (trung bình seed, EXP-092). Accuracy = TP / (TP + FP + FN)", fontsize=12)
    f.tight_layout(rect=(0, 0.05, 1, 1))
    f.savefig(HERE / "figs" / "chi_so_acc_p_r_f1.png", dpi=75)
    plt.close(f)
    # P–R: mỗi cách một điểm, đường F1 bằng nhau
    f, axs = plt.subplots(1, 2, figsize=(13, 5.5))
    for ax, tap in zip(axs, ("pilot", "q4")):
        for p_ in np.arange(0.1, 0.8, 0.1):
            rr = np.linspace(0.01, 1, 200)
            pp = p_ * rr / (2 * rr - p_)
            ok = (pp > 0) & (pp <= 1)
            ax.plot(rr[ok], pp[ok], color="#dddddd", lw=0.8)
            ax.text(0.98, p_ * 0.98 / (2 * 0.98 - p_), f"F1 {p_:.1f}", fontsize=7, color="#999999")
        for i, v in enumerate(TEN):
            x = B[f"{tap}|iou03|{v}"]
            ax.scatter(x["R"], x["P"], s=140, color=mau[i], edgecolor="k", zorder=3, label=TEN[v])
            ax.annotate(f"F1 {x['F1']:.2f}", (x["R"], x["P"]), textcoords="offset points", xytext=(6, 6), fontsize=8)
        ax.set_xlim(0.3, 0.65)
        ax.set_ylim(0.1, 0.5)
        ax.set_xlabel("Recall @IoU 0,3")
        ax.set_ylabel("Precision @IoU 0,3")
        ax.set_title(f"{tap} — Precision ↔ Recall (lên trên = ít box rác, sang phải = ít sót vết)", fontsize=10)
        ax.legend(fontsize=8, loc="upper right")
    f.tight_layout()
    f.savefig(HERE / "figs" / "p_r.png", dpi=75)
    plt.close(f)


def minh_hoa():
    import cv2
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from autoline import score
    sp = importlib.util.spec_from_file_location("g046", next((ROOT / "experiments").glob("ALN-EXP-046_*/g.py")))
    G6 = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(G6)
    cf, _ = G6._cau_hinh()
    bang_soi = G6._bang_soi(cf)
    o = []
    for tap in ("pilot", "q4"):
        anh, refs, bd, G, raw, mdir, seeds, no = G6.nap_tap(tap)
        R0 = raw(seeds[0])
        ung = []
        for a in anh:
            m = a["ma"]
            gp = [{"id": f"G{i}", "box": list(b)} for i, b in enumerate(G.get(m, []))]
            rf = [{"id": f"R{i}", "box": list(b["box"]), "score": b["score"]} for i, b in enumerate(R0.get(m, []))]
            mk = G6._mask_gian(mdir / f"{m}.png", cf["loc_dai_cap_k_px"])
            kh = G6._khe(a, cf, bang_soi, mdir)[0]
            rcf = {"gate": cf["rf"]["gate"], "iom": cf["rf"]["iom"], "top_k": cf["rf"]["top_k"]}
            b0 = [f["final_xywh"] for f in G6.truy_vet_anh(gp, rf, rcf, mask=mk, khe_px=kh, nms="iomin", u2="iomin")["final"]]
            h1 = [f["final_xywh"] for f in G6.truy_vet_anh([], rf, rcf, mask=mk, khe_px=kh, nms="iou", u2="iou")["final"]]
            if not refs[m]:
                continue

            def tp(ub):
                return len(score.match([score.Pred(f"u{i}", "a", "x", tuple(b)) for i, b in enumerate(ub)],
                                       [score.GoldBox(r["id"], "a", "x", tuple(r["box"])) for r in refs[m]], iou=0.3, by_class=False).pairs)
            ung.append((len(b0) - len(h1), a, b0, h1, refs[m], tp(b0), tp(h1)))
        ung.sort(key=lambda x: -x[0])
        o += [(tap,) + u[1:] for u in ung[:2]]
    f, axs = plt.subplots(2, len(o), figsize=(4.2 * len(o), 13))
    for j, (tap, a, b0, h1, rf_, t0, t1) in enumerate(o):
        im0 = cv2.cvtColor(cv2.imread(str(ROOT / "data/raw/linevue" / a["path"])), cv2.COLOR_BGR2RGB)
        xs = [b[0] for b in b0 + h1] + [r["box"][0] for r in rf_]
        xe = [b[0] + b[2] for b in b0 + h1] + [r["box"][0] + r["box"][2] for r in rf_]
        x0, x1 = max(0, int(min(xs)) - 80), min(im0.shape[1], int(max(xe)) + 80)
        for i, (ub, ten, c, tpn) in enumerate(((b0, "B0 hiện hành", (230, 0, 0), t0), (h1, "HẠNG 1: B3 chỉ RF", (0, 190, 0), t1))):
            im = im0.copy()
            for r in rf_:
                x, y, w, h = [int(t) for t in r["box"]]
                cv2.rectangle(im, (x, y), (x + w, y + h), (255, 255, 255), 4)
            for b in ub:
                x, y, w, h = [int(t) for t in b]
                cv2.rectangle(im, (x, y), (x + w, y + h), c, 3)
            axs[i][j].imshow(im[:, x0:x1])
            axs[i][j].set_title(f"{a['ma']} · {ten}\n{len(ub)} box · trúng {tpn} / {len(rf_)} vết · rác {len(ub) - tpn}", fontsize=9)
            axs[i][j].axis("off")
    f.suptitle("Minh hoạ (seed 0): hàng trên B0 (đỏ) · hàng dưới Hạng 1 (xanh) · trắng = người vẽ. 'trúng' = ghép 1–1 IoU ≥ 0,3", fontsize=12)
    f.tight_layout()
    f.savefig(HERE / "figs" / "minh_hoa_b0_hang1.png", dpi=65)
    plt.close(f)
    print([(t, a["ma"], t0, t1, len(b0), len(h1)) for t, a, b0, h1, _, t0, t1 in o])


if __name__ == "__main__":
    B = bang()
    for k, v in B.items():
        if "h_c" in k or "a_B0" in k:
            print(k, v)
    bieu_do(B)
    minh_hoa()
