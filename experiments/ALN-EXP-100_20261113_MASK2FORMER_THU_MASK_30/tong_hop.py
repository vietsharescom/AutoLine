"""ALN-EXP-100 — tổng hợp runs/ALN-EXP-100/m2f_thu30.json → ket_qua.json + figs/ket_qua.png (tiêu chí README §4)."""
import json
from collections import Counter
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
R = json.loads((ROOT / "runs/ALN-EXP-100/m2f_thu30.json").read_text(encoding="utf-8"))
N = len(R)


def tk(lech, dr):
    ok = [(l, d) for l, d in zip(lech, dr) if l is not None and (d or 0) >= 2]
    x = np.array([l for l, _ in ok])
    return {"n_thuon": len(ok), "n_co_mask": sum(l is not None for l in lech),
            "pct_gt10": round(100 * float((x > 10).mean()), 1) if len(x) else None,
            "goc_tv": round(float(np.median(x)), 1) if len(x) else None}


kq = {"n_box": N, "SAM 3": tk([r["sam_lech"] for r in R], [r["sam_dr"] for r in R]),
      "Pixel": tk([r["px_lech"] for r in R], [r["px_dr"] for r in R])}
for ten in ("crop", "khung"):
    for s in (0, 1, 2):
        k = f"{ten}_s{s}"
        kq[f"M2F {ten} s{s}"] = tk([r[k]["lech"] for r in R], [r[k]["dr"] for r in R])
        kq[f"M2F {ten} s{s}"]["lop"] = dict(Counter(r[k]["lop"] or "không mask" for r in R))
crop = [kq[f"M2F crop s{s}"] for s in (0, 1, 2)]
p = [c["pct_gt10"] or 0 for c in crop]
dat = all(c["n_thuon"] >= 25 for c in crop) and min(p) >= 80 and max(p) - min(p) <= 10
kq["ket_luan"] = "ĐẠT" if dat else ("MỘT PHẦN" if np.mean(p) > 50 else "KHÔNG ĐẠT")
kq["pct_gt10_tb_crop"] = round(float(np.mean(p)), 1)
(HERE / "ket_qua.json").write_text(json.dumps(kq, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps(kq, ensure_ascii=False, indent=1))

(HERE / "figs").mkdir(exist_ok=True)
ten = ["SAM 3", "Pixel", "M2F crop s0", "M2F crop s1", "M2F crop s2", "M2F khung s0", "M2F khung s1", "M2F khung s2"]
fig, ax = plt.subplots(1, 2, figsize=(12, 4.2))
v = [kq[t]["pct_gt10"] or 0 for t in ten]
mau = ["#888", "#888"] + ["#2a7ab9"] * 3 + ["#9cc3e4"] * 3
ax[0].bar(range(len(ten)), v, color=mau)
ax[0].axhline(80, color="red", ls="--", lw=1); ax[0].axhline(50, color="orange", ls="--", lw=1); ax[0].axhline(93, color="green", ls=":", lw=1)
ax[0].set_xticks(range(len(ten))); ax[0].set_xticklabels(ten, rotation=30, ha="right", fontsize=8)
ax[0].set_ylabel("% mask lệch sợi > 10°"); ax[0].set_ylim(0, 100); ax[0].set_title("Góc trục: đỏ 80 % ĐẠT · cam 50 % = SAM 3 · lục 93 % Hydro chuyên gia", fontsize=9)
for i, t in enumerate(ten):
    ax[0].text(i, v[i] + 1, f"{v[i]:.0f}\n(n {kq[t]['n_thuon']})", ha="center", fontsize=7)
ax[1].bar(range(len(ten)), [kq[t]["n_thuon"] for t in ten], color=mau)
ax[1].axhline(25, color="red", ls="--", lw=1)
ax[1].set_xticks(range(len(ten))); ax[1].set_xticklabels(ten, rotation=30, ha="right", fontsize=8)
ax[1].set_ylabel("số box có mask thuôn ≥ 2 (/ 30)"); ax[1].set_ylim(0, 30); ax[1].set_title("Có mask dùng được: đỏ 25 / 30 = ĐẠT", fontsize=9)
plt.tight_layout(); plt.savefig(HERE / "figs/ket_qua.png", dpi=130)
