"""ALN-EXP-096 — hình kết quả: P / R theo luật × cáp giữ lại, và tỉ lệ lớp khác bị gọi scratch. → figs/ket_qua.png"""
import json
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

HERE = Path(__file__).resolve().parent
fig, ax = plt.subplots(1, 3, figsize=(18, 5.5))
LUAT = ["a_hien_tai", "b_goc_thang_diem", "c_ca_3"]
for j, (f, nhan) in enumerate((("ket_qua.json", "cổng góc ≥ 10°, dài/rộng ≥ 2"), ("ket_qua_dr6.json", "cổng góc ≥ 10°, dài/rộng ≥ 6"))):
    d = json.loads((HERE / f).read_text(encoding="utf-8"))["trung_binh_3_cap"]
    x = np.arange(len(LUAT)) + j * 0.4
    ax[0].bar(x - 0.1, [d[l]["P_tu_nhan"] for l in LUAT], 0.18, label=f"P tự nhận ({nhan})", alpha=0.8)
    ax[0].bar(x + 0.1, [d[l]["R_tu_nhan_bao"] for l in LUAT], 0.18, label=f"R tự nhận + báo ({nhan})", alpha=0.5)
ax[0].axhline(0.9, color="red", ls="--", lw=1); ax[0].axhline(0.85, color="orange", ls="--", lw=1)
ax[0].set_xticks(np.arange(3) + 0.2); ax[0].set_xticklabels(["a: hiện tại", "b: góc + thang điểm", "c: cả 3"]); ax[0].legend(fontsize=7); ax[0].set_ylim(0, 1.05)
ax[0].set_title("Trung bình 3 lần bỏ-1-cáp (đỏ = P mục tiêu 0,90 · cam = R mục tiêu 0,85)")
for k, f in enumerate(("ket_qua.json", "ket_qua_dr6.json"), 1):
    d = json.loads((HERE / f).read_text(encoding="utf-8"))["hydro_bo_1_cap"]
    lops = list(d["C1"]["a_hien_tai"]["lop_khac_tu_nhan_bao"])
    v = np.array([[np.mean([d[c]["a_hien_tai"]["lop_khac_tu_nhan_bao"][l][0] for c in ("C1", "C2", "C3") if l in d[c]["a_hien_tai"]["lop_khac_tu_nhan_bao"]]) for l in lops]])
    ax[k].bar(lops, v[0], color="tab:red"); ax[k].set_ylim(0, 0.5)
    ax[k].set_title(("dài/rộng ≥ 2" if k == 1 else "dài/rộng ≥ 6") + " — luật a: % box LỚP KHÁC bị TỰ NHẬN là scratch"); ax[k].tick_params(axis="x", rotation=30)
fig.tight_layout(); (HERE / "figs").mkdir(exist_ok=True); fig.savefig(HERE / "figs/ket_qua.png", dpi=105)
print("ok")
