"""ALN-EXP-137 — hình báo cáo (đọc runs/ALN-EXP-137/ket_qua.json · du_doan.json; 0 USD). → figs/*.png"""
import json
from pathlib import Path

import cv2
import matplotlib
import numpy as np

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
FIG = HERE / "figs"; FIG.mkdir(exist_ok=True)
k = json.loads((ROOT / "runs/ALN-EXP-137/ket_qua.json").read_text(encoding="utf-8"))
dd = json.loads((ROOT / "runs/ALN-EXP-137/du_doan.json").read_text(encoding="utf-8"))
LOP = ["spaced strand", "deposit", "broken strand", "crushed", "long scratch", "welded strand", "bent strand"]
NG = {"spaced strand": "SPACED", "deposit": "DEPOSIT", "broken strand": "BROKEN", "crushed": "CRUSHED", "long scratch": "SCRATCH",
      "welded strand": "WELDED", "bent strand": "BENT"}
C = {"blue": "#2a78d6", "orange": "#eb6834", "aqua": "#1baf7a", "yellow": "#eda100", "gray": "#9a9994", "red": "#e34948"}
INK, INK2 = "#0b0b0b", "#52514e"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9, "axes.edgecolor": "#c9c8c3", "axes.labelcolor": INK2, "xtick.color": INK2,
                     "ytick.color": INK2, "axes.spines.top": False, "axes.spines.right": False, "axes.grid": True, "grid.color": "#ecebe7",
                     "axes.axisbelow": True})


def luu(fig, ten):
    fig.tight_layout(); fig.savefig(FIG / ten, dpi=160, facecolor="white"); plt.close(fig)


# H1 recall theo lớp: GPT M1 · C1 · C2 · C3
s = [("GPT M1 (EXP-017)", "GPT_M1", C["gray"]), ("C1 DINOv2", "C1_dinov2", C["blue"]), ("C2 17 chỉ tiêu", "C2_chi_tieu", C["yellow"]),
     ("C3 DINOv2 + chỉ tiêu", "C3_ca_hai", C["orange"])]
fig, ax = plt.subplots(figsize=(10, 3.9)); w = 0.2
for i, (t, key, c) in enumerate(s):
    v = [k["bo"][key][L]["recall"] for L in LOP]
    b = ax.bar([j + (i - 1.5) * w for j in range(7)], v, w - 0.02, color=c, label=f"{t} · macro-F1 {k['bo'][key]['macro_f1']:.2f}")
    if key in ("GPT_M1", "C3_ca_hai"):
        for bb in b:
            ax.text(bb.get_x() + bb.get_width() / 2, bb.get_height() + 0.015, f"{bb.get_height():.0%}", ha="center", fontsize=6.5, color=INK2)
ax.axhline(0.8, color=C["red"], lw=0.8, ls="--"); ax.text(6.55, 0.81, "0,80", color=C["red"], fontsize=7)
ax.set_xticks(range(7)); ax.set_xticklabels([f"{NG[L]}\n(n = {k['lop'][L]})" for L in LOP]); ax.set_ylim(0, 1.1)
ax.set_ylabel("Recall — đúng / nhãn chuyên gia Hydro"); ax.legend(fontsize=7.5, ncol=2, frameon=False, loc="upper center")
luu(fig, "H1_recall_theo_lop.png")

# H2 macro-F1 + KTC theo cụm
kt = k["ktc_cum"]
hang = [("GPT M1", "GPT_M1", C["gray"]), ("C2 17 chỉ tiêu", "C2_chi_tieu", C["yellow"]), ("C1 DINOv2", "C1_dinov2", C["blue"]),
        ("C3 DINOv2 + chỉ tiêu", "C3_ca_hai", C["orange"])]
fig, ax = plt.subplots(figsize=(7.2, 2.8))
for i, (t, key, c) in enumerate(hang):
    lo, hi = kt[key]; v = k["bo"][key]["macro_f1"]
    ax.plot([lo, hi], [i, i], color=c, lw=2, solid_capstyle="round"); ax.plot(v, i, "o", ms=8, color=c, mec="white", mew=1.5)
    ax.text(hi + 0.01, i, f"{v:.3f}  [{lo:.3f} – {hi:.3f}]", va="center", fontsize=8, color=INK)
ax.axvline(0.70, color=C["red"], lw=0.8, ls="--"); ax.text(0.702, 3.45, "ngưỡng ĐẠT 0,70", color=C["red"], fontsize=7)
ax.set_yticks(range(4)); ax.set_yticklabels([h[0] for h in hang]); ax.set_xlim(0.4, 1.0); ax.set_ylim(-0.5, 3.7)
ax.set_xlabel(f"macro-F1 7 lớp · KTC 95 % bootstrap theo {k['so_cum']} cụm"); ax.grid(axis="y", visible=False)
luu(fig, "H2_macro_f1_ktc.png")

# H3 ma trận nhầm C3 vs GPT M1
fig, axs = plt.subplots(1, 2, figsize=(11, 4.4))
for ax, (key, t) in zip(axs, (("GPT_M1", "GPT M1 (EXP-017)"), ("C3_ca_hai", "Máy C3 — DINOv2 + 17 chỉ tiêu"))):
    cot = LOP + ["khác"]
    m = np.zeros((7, 8), int)
    for a, b in zip(dd["y"], dd[key]):
        m[LOP.index(a), cot.index(b) if b in LOP else 7] += 1
    r = m / m.sum(1, keepdims=True)
    ax.imshow(r, cmap="Blues", vmin=0, vmax=1, aspect="auto")
    for i in range(7):
        for j in range(8):
            if m[i, j]:
                ax.text(j, i, m[i, j], ha="center", va="center", fontsize=7.5, color="white" if r[i, j] > 0.55 else INK)
    ax.set_xticks(range(8)); ax.set_xticklabels([NG.get(x, x) for x in cot], rotation=40, fontsize=7)
    ax.set_yticks(range(7)); ax.set_yticklabels([NG[x] for x in LOP], fontsize=7.5); ax.set_title(t, fontsize=9); ax.grid(False)
    ax.set_xlabel("gọi")
axs[0].set_ylabel("chuyên gia Hydro")
luu(fig, "H3_ma_tran_nham.png")

# H4 ví dụ BENT bị gọi SPACED (máy C3)
dv = {}
for l in (ROOT / "runs/ALN-EXP-017/chinh/don_vi.jsonl").read_text(encoding="utf-8").splitlines():
    x = json.loads(l); dv[x["id"]] = x
HY = ROOT / "data/raw/cableinspect_ad"
idx = {}
for cap in (1, 2, 3):
    for im in json.loads((HY / f"cable_{cap}.json").read_text(encoding="utf-8"))["images"]:
        idx[Path(im["file_name"]).stem] = HY / im["file_name"]
vd = [i for i, a, b in zip(dd["ids"], dd["y"], dd["C3_ca_hai"]) if a == "bent strand" and b == "spaced strand"][:3]
vd += [i for i, a, b in zip(dd["ids"], dd["y"], dd["C3_ca_hai"]) if a == "spaced strand" and b == "spaced strand"][:3]
fig, axs = plt.subplots(2, 3, figsize=(9, 5.4))
for ax, i in zip(axs.ravel(), vd):
    u = dv[i]; p = idx.get(u["khung"]); ax.axis("off")
    if p is None:
        continue
    im = cv2.imdecode(np.fromfile(str(p), np.uint8), cv2.IMREAD_COLOR)
    x, y, w_, h_ = map(int, u["bbox"]); v = int(max(w_, h_) * 0.3) + 10
    o = im[max(0, y - v):y + h_ + v, max(0, x - v):x + w_ + v].copy()
    cv2.rectangle(o, (x - max(0, x - v), y - max(0, y - v)), (x - max(0, x - v) + w_, y - max(0, y - v) + h_), (52, 104, 235), 2)
    ax.imshow(cv2.cvtColor(o, cv2.COLOR_BGR2RGB))
    ax.set_title(f"{i.split('|')[0]} · chuyên gia {NG[u['lop']]}\nmáy {NG.get(dd['C3_ca_hai'][dd['ids'].index(i)])} · GPT {NG.get(u['m1'], u['m1'])}", fontsize=7)
luu(fig, "H4_bent_vs_spaced.png")
print("ok")
