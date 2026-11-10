"""ALN-EXP-065 / QĐ 213 — gouge vs long scratch theo định nghĩa Andy (sâu hơn · mất vật liệu · to hơn); tiêu chí §5."""
import json
import sys
from collections import defaultdict

import numpy as np

from pathlib import Path
EXP = Path(__file__).resolve().parent
sys.path.insert(0, str(EXP))
sys.path.insert(0, str(EXP.parents[1] / "src"))
import nhom_andy as N  # noqa: E402
from autoline import be_rong_soi as BR  # noqa: E402

dong, _ = N.khoa()
ds = N.do(dong)
G = [x for x in ds if x["nhom_andy"] == "gouge_nick"]
S = [x for x in ds if x["nhom_andy"] == "long_scratch"]


def vid(x):
    return BR.khoa_video(x["anh_goc"])


print("gouge", len(G), "video", len({vid(x) for x in G}), "| scratch", len(S), "video", len({vid(x) for x in S}))
NHOM = {"SAU (toi / lom)": ["do_toi_lom", "chenh_sang", "tuong_phan"],
        "MAT VAT LIEU (mep / khoi / nham)": ["canh", "khoi_toi", "do_nham", "mat_do_cham", "coh"],
        "TO (box GPT)": ["rong_soi", "dai_soi", "dai_tren_rong"]}
rng = np.random.default_rng(20261109)
vg, vs = defaultdict(list), defaultdict(list)
for x in G:
    vg[vid(x)].append(x)
for x in S:
    vs[vid(x)].append(x)
kg, ks = list(vg), list(vs)
ket = {}
for nh, fs in NHOM.items():
    print("==", nh)
    for d in fs:
        a = N.TC.auc([x["f"][d] for x in G], [x["f"][d] for x in S])
        m, sg = max(a, 1 - a), (1 if a >= .5 else -1)
        bs = []
        for _ in range(2000):
            g = [x["f"][d] for v in rng.choice(kg, len(kg)) for x in vg[v]]
            s = [x["f"][d] for v in rng.choice(ks, len(ks)) for x in vs[v]]
            b = N.TC.auc(g, s)
            bs.append(b if sg > 0 else 1 - b)
        lo, hi = np.percentile(bs, [2.5, 97.5])
        kl = "TACH" if m >= .85 and lo >= .75 else ("MOT PHAN" if m >= .70 else "KHONG TACH")
        mg, ms = float(np.median([x["f"][d] for x in G])), float(np.median([x["f"][d] for x in S]))
        ket[d] = {"nhom": nh, "tv_gouge": round(mg, 3), "tv_scratch": round(ms, 3), "auc": round(m, 3),
                  "ktc": [round(float(lo), 3), round(float(hi), 3)], "ket_luan": kl}
        print(f"  {d:13s} gouge {mg:8.3f} scratch {ms:8.3f} | AUC {m:.3f} KTC [{lo:.3f}-{hi:.3f}] {kl}")
(EXP.parents[1] / "runs/ALN-EXP-065/gouge_vs_scratch.json").write_text(json.dumps(ket, ensure_ascii=False, indent=1), encoding="utf-8")

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
ds_ = [d for fs in NHOM.values() for d in fs]
fig, axs = plt.subplots(1, len(ds_), figsize=(22, 4.2))
for ax, d in zip(axs, ds_):
    ax.boxplot([[x["f"][d] for x in G], [x["f"][d] for x in S]], showfliers=False)
    ax.set_xticks([1, 2], ["gouge", "scratch"], fontsize=8)
    k = ket[d]
    ax.set_title(d + "\nAUC " + str(k["auc"]) + " " + k["ket_luan"], fontsize=8, color="green" if k["ket_luan"] == "TACH" else ("orange" if k["ket_luan"] == "MOT PHAN" else "black"))
fig.suptitle(f"Gouge ({len(G)} box, {len(kg)} video) vs long scratch ({len(S)} box, {len(ks)} video) — nhóm Andy 09/11 · KTC bootstrap cụm video · 3 nhóm: SÂU · MẤT VẬT LIỆU · TO (box GPT)", fontsize=10)
fig.tight_layout()
fig.savefig(EXP / "figs" / "gouge_vs_scratch.png", dpi=105)
