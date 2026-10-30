"""Bieu do cho cac muc SO_CAI_AUTOLINE chua co hinh goc (Andy Tin #164: moi muc phai co hinh minh hoa).
Chi DOC so lieu that: configs/data_sources.yaml + manifest (scripts/data_table.py) · EXP-010 results/split_sensitivity.json.
  python so_cai_aln_figs.py <thu_muc_figs>      # vd "docs/records/Andy_Note/Main reports/figs"
"""
import importlib.util
import json
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

ROOT = Path(__file__).resolve().parents[5]
FIGS = Path(sys.argv[1])
_s = importlib.util.spec_from_file_location("data_table", ROOT / "scripts" / "data_table.py")
dt = importlib.util.module_from_spec(_s); _s.loader.exec_module(dt)


def out(folder, name):
    d = FIGS / folder; d.mkdir(parents=True, exist_ok=True)
    return d / name


# SC-20261029-02 — kho du lieu: so tep + GB moi bo (V0 tu manifest)
kho = dt.scan(ROOT)["datasets"]
kho = sorted(kho, key=lambda r: r["so_tep"] or 0)
fig, ax = plt.subplots(figsize=(11, 4.6))
y = range(len(kho))
ax.barh(y, [r["so_tep"] or 0 for r in kho], color=["#1f77b4" if "eval_only" not in (r["usage"] or []) else "#7f7f7f" for r in kho])
for i, r in enumerate(kho):
    ax.text((r["so_tep"] or 0) + 150, i, f"{r['so_tep']:,} tệp · {r['bytes'] / 1e9:.2f} GB".replace(",", "."), va="center", fontsize=9)
ax.set_yticks(list(y)); ax.set_yticklabels([f"{r['id']} {r['ten']}" for r in kho], fontsize=9)
tot_t = sum(r["so_tep"] or 0 for r in kho); tot_b = sum(r["bytes"] or 0 for r in kho)
ax.set_title(f"Kho dữ liệu AutoLine: 9 bộ · {tot_t:,} tệp · {tot_b / 1e9:.2f} GB · sha256 khớp (V0, manifest)".replace(",", "."), fontsize=11)
ax.set_xlabel("số tệp"); ax.set_xlim(0, max(r["so_tep"] or 0 for r in kho) * 1.3)
for s in ("top", "right"):
    ax.spines[s].set_visible(False)
plt.tight_layout(); p = out("SC-20261029-02_NHAP_DU_LIEU_P0", "kho_du_lieu.png"); plt.savefig(p, dpi=150); plt.close(); print(p)

# SC-20261030-01 — vi sao 3 / 3 tu van phan doi holdout 20 %: nhom con lai theo lop
s = json.load(open(ROOT / "experiments/ALN-EXP-010_20261029_GROUP_EDA/results/split_sensitivity.json", encoding="utf-8"))
tot = s["kfold"]["nhom_cham_gop_theo_lop"]; hold = s["holdout"]["nhom_cham_theo_lop"]
lop = sorted(tot, key=lambda c: -tot[c])
fig, ax = plt.subplots(figsize=(11, 4.6))
x = range(len(lop)); w = 0.38
b1 = ax.bar([i - w / 2 for i in x], [tot[c] for c in lop], w, color="#1f77b4", label="B: 5-fold trên cả 193 nhóm (mỗi nhóm chấm 1 lần)")
b2 = ax.bar([i + w / 2 for i in x], [hold[c] for c in lop], w, color="#d62728", label="A: phần holdout 20 % (số nhóm chấm)")
for bars in (b1, b2):
    for b in bars:
        ax.text(b.get_x() + b.get_width() / 2, b.get_height() + 1, int(b.get_height()), ha="center", fontsize=9)
ax.axhline(10, color="#d62728", ls="--", lw=1, label="10 nhóm: dưới mức này phía chấm không kết luận được (R2)")
ax.axhline(30, color="#555", ls=":", lw=1, label="30 nhóm: đủ làm cổng theo lớp (QĐ 11)")
ax.set_xticks(list(x)); ax.set_xticklabels(lop, fontsize=9)
ax.set_ylabel("số nhóm vết"); ax.legend(loc="upper right", fontsize=9)
ax.set_title("Hydro: holdout 20 % chỉ còn 3–7 nhóm / lớp ở 6 / 7 lớp → 3 / 3 tư vấn phản đối (EXP-010, V0)", fontsize=11)
for sp in ("top", "right"):
    ax.spines[sp].set_visible(False)
plt.tight_layout(); p = out("SC-20261030-01_CHIA_GOLD_TU_VAN", "holdout_vs_kfold_theo_lop.png"); plt.savefig(p, dpi=150); plt.close(); print(p)

# SC-20261030-03 — luong cap nhat tu dong: du lieu doi -> bang .md + Excel -> start / end kiem
fig, ax = plt.subplots(figsize=(12, 3.2)); ax.axis("off"); ax.set_xlim(0, 12); ax.set_ylim(0, 3.2)
box = [(0.2, "Dữ liệu đổi\n(thêm / xoá / sửa tệp,\ndata_sources.yaml)", "#f2f2f2"),
       (3.1, "python scripts/\ndata_table.py\n(so manifest ↔ đĩa)", "#fde9d9"),
       (6.0, "data/DATASET_TABLE.md\n+ DATASET_TABLE.xlsx\n(9 sheet, tự sinh)", "#ddebf7"),
       (8.9, "start 5c / end 4c:\n--check → báo\nbiến động / Excel cũ", "#e2efda")]
for x0, t, c in box:
    ax.add_patch(FancyBboxPatch((x0, 0.7), 2.6, 1.8, boxstyle="round,pad=0.05", fc=c, ec="#555"))
    ax.text(x0 + 1.3, 1.6, t, ha="center", va="center", fontsize=10)
for x0 in (2.8, 5.7, 8.6):
    ax.annotate("", xy=(x0 + 0.3, 1.6), xytext=(x0, 1.6), arrowprops=dict(arrowstyle="->", lw=1.6))
ax.text(6, 2.95, "Bảng dataset tự cập nhật (AIMS §13.2 D5) — Andy Tin #159", ha="center", fontsize=11)
ax.text(6, 0.3, "check_docs + test canary chặn: Excel thiếu / lệch sha kho / đầu vào mới hơn tệp", ha="center", fontsize=9, color="#555")
plt.tight_layout(); p = out("SC-20261030-03_KHO_EXCEL_SO_CAI", "luong_cap_nhat_dataset.png"); plt.savefig(p, dpi=150); plt.close(); print(p)
