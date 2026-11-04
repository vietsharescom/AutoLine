"""ALN-RPT-019 — GPT class naming repeated 3 times per defect (same prompt, same crop): does it give the same name?
Numbers recomputed from the raw answers (V0): Hydro = ALN-EXP-017 M1 (236 expert defects) · LineVue = ALN-044 m1 (pilot T11, 82 boxes
with Andy's Hydro-standard class; 8 'uncertain' boxes left out).
    python docs/records/reports/ALN-RPT-019_20261104_MEETING_JAMES/make_naming.py
"""
import collections
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import Rectangle  # noqa: E402
from PIL import Image  # noqa: E402

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
F = HERE / "figs"
B1, B2, B3, GREY, INK, INK2, RED = "#2a78d6", "#eb6834", "#1baf7a", "#c9c8c2", "#0b0b0b", "#52514e", "#d0312d"


def doc(p):
    return [json.loads(l) for l in (ROOT / p).read_text(encoding="utf-8").splitlines() if l.strip()]


def ba_luot(rows, nhanh=None):
    g = collections.defaultdict(dict)
    for d in rows:
        if nhanh and d["nhanh"] != nhanh:
            continue
        g[d["don_vi"]][d["luot"]] = (d.get("parsed") or {}).get("label")
    return {u: [v[k] for k in sorted(v)] for u, v in g.items()}


# Hydro: unit id "<group>|<expert class>"
hy_dv = {d["id"]: d for d in doc("runs/ALN-EXP-017/chinh/don_vi.jsonl")}
hy = {u: (u.split("|")[1], labs) for u, labs in ba_luot(doc("runs/ALN-EXP-017/chinh/goi_ten.jsonl"), "M1").items()}
# LineVue pilot: class = Andy (Hydro standard); 'bat_dinh:*' = labeller unsure → left out
lv_dx = json.loads((ROOT / "runs/ALN-044/m1/de_xuat.json").read_text(encoding="utf-8"))
lv = {u: (lv_dx[u]["andy"], labs) for u, labs in ba_luot(doc("runs/ALN-044/m1/goi_ten.jsonl")).items()
      if not lv_dx[u]["andy"].startswith("bat_dinh")}


def dem(d, lop=None):
    c = collections.Counter()
    for gt, labs in d.values():
        if lop and gt != lop:
            continue
        if len(set(labs)) > 1:
            c["changes"] += 1
        elif labs[0] == gt:
            c["same_right"] += 1
        else:
            c["same_wrong"] += 1
    return c


rows = [("Hydro, expert boxes\n(236 defects)", dem(hy)), ("LineVue pilot, all\n(82 boxes)", dem(lv)),
        ("LineVue pilot, crushed\n(33 boxes)", dem(lv, "crushed"))]
thong_ke = {n.replace("\n", " "): dict(c, n=sum(c.values())) for n, c in rows}
(HERE / "naming_repeat_stats.json").write_text(json.dumps(thong_ke, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps(thong_ke, ensure_ascii=False))

# --- f6b: 3 runs per defect
fig, ax = plt.subplots(figsize=(10, 3.4))
for i, (n, c) in enumerate(rows[::-1]):
    tot, left = sum(c.values()), 0
    for k, col, lab in (("same_right", B3, "same name 3 / 3 runs — right"), ("same_wrong", RED, "same name 3 / 3 runs — wrong"),
                        ("changes", B2, "name changes between runs")):
        w = c[k] / tot
        ax.barh(i, w, left=left, color=col, label=lab if i == 0 else None)
        if w > 0.04:
            ax.text(left + w / 2, i, f"{c[k]}  ({w:.0%})", ha="center", va="center", fontsize=9, color="white", fontweight="bold")
        left += w
ax.set_yticks(range(3), [n for n, _ in rows[::-1]], fontsize=9)
ax.set_xlim(0, 1)
ax.set_xlabel("share of defects")
ax.legend(frameon=False, fontsize=8.5, ncol=3, loc="upper center", bbox_to_anchor=(0.5, 1.2))
ax.set_title("GPT names each defect 3 times (same prompt, same crop): stable, but often stably wrong", loc="left", fontsize=11.5,
             fontweight="bold", pad=30)
fig.tight_layout()
fig.savefig(F / "f6b_gpt_repeat.png", dpi=150, facecolor="white")
plt.close(fig)


# --- f6c: examples (crop around the labeller's box, the 3 answers underneath)
def crop(path, bbox, le=120):
    im = Image.open(ROOT / path).convert("RGB")
    x, y, w, h = bbox
    x0, y0 = max(0, int(x - le)), max(0, int(y - le))
    x1, y1 = min(im.width, int(x + w + le)), min(im.height, int(y + h + le))
    return im.crop((x0, y0, x1, y1)), (x - x0, y - y0, w, h)


def hy_anh(u):
    k = hy_dv[u]["khung"]
    cap, luot = k[1:3], k.split("_")[1][-2:]
    return f"data/raw/cableinspect_ad/Cable_{int(cap)}/images/{luot}/{k}.png", hy_dv[u]["bbox"]


lv_sai = next(u for u, (gt, labs) in sorted(lv.items()) if gt == "crushed" and set(labs) == {"long scratch"})
vd = [("Hydro", "C2:059_00|broken strand", *hy_anh("C2:059_00|broken strand")),
      ("Hydro", "C2:063_01|spaced strand", *hy_anh("C2:063_01|spaced strand")),
      ("LineVue", "P08#b2", "data/raw/linevue/" + lv_dx["P08#b2"]["tep"], lv_dx["P08#b2"]["bbox"]),
      ("LineVue", lv_sai, "data/raw/linevue/" + lv_dx[lv_sai]["tep"], lv_dx[lv_sai]["bbox"])]
fig, axs = plt.subplots(1, 4, figsize=(13, 5.4))
for ax, (ds, u, p, bb) in zip(axs, vd):
    gt, labs = (hy if ds == "Hydro" else lv)[u]
    im, (bx, by, bw, bh) = crop(p, bb)
    ax.imshow(im)
    ax.add_patch(Rectangle((bx, by), bw, bh, fill=False, ec="#ffd400", lw=1.6))
    ax.set_axis_off()
    ax.set_title(f"{ds} · correct: {gt}", fontsize=9.5, loc="left")
    txt = "\n".join(f"run {i + 1}: {l}" + ("  ✓" if l == gt else "  ✗") for i, l in enumerate(labs))
    ax.text(0, -0.04, txt, transform=ax.transAxes, va="top", fontsize=9, family="monospace",
            color=INK if len(set(labs)) > 1 else RED)
fig.suptitle("Three runs, three answers (left) — or the same wrong answer every time (right: LineVue crushed → long scratch)",
             x=0.01, ha="left", fontsize=11.5, fontweight="bold")
fig.subplots_adjust(left=0.01, right=0.99, top=0.86, bottom=0.2, wspace=0.08)  # room for the 3 answers under each crop
fig.savefig(F / "f6c_gpt_repeat_examples.png", dpi=150, facecolor="white")
plt.close(fig)
print("ok", lv_sai)
