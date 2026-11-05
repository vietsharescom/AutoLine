"""ALN-EXP-035 — hình từ chon.json + xac_nhan.json (không chấm lại, không đọc nhãn).
    python experiments/ALN-EXP-035_20261105_LUAT_GOP_THEO_KIEU_LOI/make_fig.py"""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

HERE = Path(__file__).resolve().parent
C = json.loads((HERE / "chon.json").read_text(encoding="utf-8"))
X = json.loads((HERE / "xac_nhan.json").read_text(encoding="utf-8"))
EN = {"U2 gốc": "U2", "Khoá QĐ 125": "Locked (QĐ 125)", "Khoá + (a)": "Locked + (a)", "Khoá + (b)": "Locked + (b)",
      "Khoá + (d)": "Locked + (d)", "(a)+(b)+(c)": "(a)+(b)+(c)", "(a)+(b)+(c)+(d)": "(a)+(b)+(c)+(d)"}
fig, axs = plt.subplots(1, 2, figsize=(14, 4.6), gridspec_kw={"width_ratios": [1.6, 1]})
for ax, d, ten in ((axs[0], C["theo_cau_hinh"], "(a) Pilot 23 images (choose) — 2 seeds"), (axs[1], X["theo_cau_hinh"], "(b) Q4 30 images (confirm once) — 3 seeds")):
    ks = list(d)
    xo = [d[k]["tb"]["can_xoa_anh"] for k in ks]
    ke = [d[k]["tb"]["keo_anh"] for k in ks]
    ax.bar(range(len(ks)), xo, color="#dc1e1e", label="to delete / image")
    ax.bar(range(len(ks)), ke, bottom=xo, color="#9640c8", label="fix shape / image")
    a2 = ax.twinx()
    a2.plot(range(len(ks)), [d[k]["tb"]["R05"] for k in ks], "o-", color="#2a6fdb", label="R @ 0.5")
    a2.plot(range(len(ks)), [d[k]["tb"]["R_tam"] for k in ks], "s--", color="#888", label="R centre-hit")
    a2.set_ylim(0, 1)
    ax.set_xticks(range(len(ks)), [EN[k] + (" ★" if k == C["chon"] else "") for k in ks], rotation=25, ha="right", fontsize=8)
    ax.set_ylabel("machine boxes per image")
    ax.set_title(ten, fontsize=10)
    if ax is axs[0]:
        ax.legend(fontsize=8, frameon=False, loc="upper right")
        a2.legend(fontsize=8, frameon=False, loc="center right")
fig.suptitle(f"ALN-EXP-035: chosen on pilot = {EN[C['chon']]} ★ · Q4: delete −{X['giam_can_xoa']:.0%} (need ≥ 20 %), "
             f"ΔR@0.5 {X['dR05']:+.3f} → {'PASS' if X['ket_luan'] == 'DAT' else 'FAIL'}", fontsize=10)
fig.tight_layout()
(HERE / "figs").mkdir(exist_ok=True)
fig.savefig(HERE / "figs" / "f1_ket_qua.png", dpi=130)
print("ok")
