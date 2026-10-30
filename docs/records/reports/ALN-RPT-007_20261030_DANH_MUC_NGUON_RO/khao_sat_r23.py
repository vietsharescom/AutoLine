"""Khao sat R23 cua ALN-RPT-007 (QD 28): checkpoint LVL-EXP-056 (Baseline A) da train tren video gold du kien chua?
Chi DOC D:\\LineVue_Label (khong ghi). Nguon: results/data_<nhanh>.json (danh sach video train tung nhanh) +
projects/linevue/data/splits/valid_selection_v1.json (ten anh train / valid, sha khoa 52f1a1e1…).
Chay (tu goc repo): python docs/records/reports/ALN-RPT-007_20261030_DANH_MUC_NGUON_RO/khao_sat_r23.py
"""
import collections
import json
import pathlib
import re

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = pathlib.Path(__file__).resolve().parent
LVL = pathlib.Path(r"D:\LineVue_Label")
EXP = LVL / "experiments/LVL-EXP-056_20261025_RFDETR_O_DAI_CAP_2X2/results"
SPLIT = LVL / "projects/linevue/data/splits/valid_selection_v1.json"
GOLD = ("09", "14")

arms = {}
for p in sorted(EXP.glob("data_*.json")):
    d = json.load(open(p, encoding="utf-8"))
    arms[p.stem.replace("data_", "")] = d["train_videos"]
sp = json.load(open(SPLIT, encoding="utf-8"))
cnt = {k: collections.Counter(re.findall(r"new_inspection_(\d+)_", json.dumps(sp[k]))) for k in ("train", "valid")}
ket_qua = {g: ("CONTAMINATED" if any(f"inspection_{g}" in v for v in arms.values()) else "CLEAN_PROVEN") for g in GOLD}
out = {"nguon": [str(EXP), str(SPLIT)], "split_sha_khoa": "52f1a1e1531197ee (LVL README)", "video_train_theo_nhanh": arms,
       "anh_train_theo_video": dict(cnt["train"]), "anh_valid_theo_video": dict(cnt["valid"]),
       "ket_qua_theo_video_gold": ket_qua,
       "video_linevue_chua_vao_train_hay_valid_LVL": None}
all_v = ["04", "05", "09", "14", "15", "19", "20", "22", "29", "40", "46", "47", "49"]
train_v = {re.search(r"inspection_(\d+)", v).group(1) for a in arms.values() for v in a if re.search(r"inspection_(\d+)", v)}
valid_v = set(cnt["valid"])
out["video_linevue_chua_vao_train_hay_valid_LVL"] = [v for v in all_v if v not in train_v | valid_v]
(HERE / "khao_sat_r23.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps(out["ket_qua_theo_video_gold"]), out["video_linevue_chua_vao_train_hay_valid_LVL"])

fig, ax = plt.subplots(figsize=(13, 3.8))
for i, v in enumerate(all_v):
    role = "train LVL" if v in train_v else ("valid LVL (chọn mô hình)" if v in valid_v else "chưa dùng ở EXP-056")
    col = {"train LVL": "#d62728", "valid LVL (chọn mô hình)": "#ff7f0e", "chưa dùng ở EXP-056": "#2ca02c"}[role]
    ax.bar(i, 1, color=col, edgecolor="black", lw=2.5 if v in GOLD else 0.5)
    ax.text(i, 0.5, {"train LVL": "train", "valid LVL (chọn mô hình)": "valid", "chưa dùng ở EXP-056": "chưa\ndùng"}[role],
            ha="center", va="center", fontsize=9, color="white", fontweight="bold")
    if v in GOLD:
        ax.text(i, 1.05, "GOLD\ndự kiến", ha="center", fontsize=8, fontweight="bold")
import matplotlib.patches as mp
ax.legend(handles=[mp.Patch(color="#d62728", label="train LVL-EXP-056 → checkpoint đã học"),
                   mp.Patch(color="#ff7f0e", label="valid LVL (dùng chọn mô hình, không train)"),
                   mp.Patch(color="#2ca02c", label="chưa dùng ở EXP-056")], loc="upper right", fontsize=8, ncol=3)
ax.set_xticks(range(len(all_v))); ax.set_xticklabels([f"ni_{v}" for v in all_v]); ax.set_yticks([]); ax.set_ylim(0, 1.35)
ax.set_title(f"R23 — checkpoint LVL-EXP-056 (Baseline A, cả 5 nhánh) đã train trên video nào. ni_09: {ket_qua['09']} "
             f"({cnt['train'].get('09', 0)} ảnh train) · ni_14: {ket_qua['14']}", fontsize=10)
fig.text(0.01, -0.04, "Nguồn: LVL-EXP-056 results/data_*.json + valid_selection_v1.json (chỉ đọc) · khao_sat_r23.py", fontsize=7, color="#555")
fig.savefig(HERE / "figs/r23_checkpoint_lvl.png", dpi=110, bbox_inches="tight")
print("ok figs/r23_checkpoint_lvl.png")
