"""Hình ALN-RPT-013 (báo cáo giữa kỳ E1): R theo lớp / cỡ vết (×1 vs ×2) · tiến độ lượt GPT · chép hình từ EXP-019 / sổ cái."""
import json
import shutil
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
E = ROOT / "experiments/ALN-EXP-019_20261102_E1_GPT_TIM_VUNG"
F = HERE / "figs"
F.mkdir(exist_ok=True)
kq = json.loads((E / "ket_qua_lv.json").read_text(encoding="utf-8"))

# 1. R theo lớp + theo cạnh ngắn vết
fig, axs = plt.subplots(1, 2, figsize=(10, 3.6), dpi=130)
for ax, khoa, ten in ((axs[0], "r_theo_lop", "theo lớp tham chiếu (n = số vết Andy)"),
                      (axs[1], "r_theo_canh_ngan", "theo bề rộng vết (cạnh ngắn, px)")):
    nhom = list(kq["cau_hinh"]["x1"][khoa])
    for i, z in enumerate((1, 2)):
        d = kq["cau_hinh"][f"x{z}"][khoa]
        v = [d[k]["tp"] / d[k]["n"] for k in nhom]
        ax.bar([j + i * 0.38 for j in range(len(nhom))], v, width=0.36, label=f"×{z}", color=("#4c78a8", "#f58518")[i])
    ax.set_xticks([j + 0.19 for j in range(len(nhom))], [f"{k}\n(n {kq['cau_hinh']['x1'][khoa][k]['n']})" for k in nhom], fontsize=8)
    ax.set_ylim(0, 1)
    ax.set_title("R @ IoU 0,5 " + ten, fontsize=9)
    ax.legend(fontsize=8)
fig.tight_layout()
fig.savefig(F / "r_theo_lop_va_co.png")

# 2. tiến độ lượt GPT (đếm lượt hợp lệ trong jsonl)
def dem(tep):
    p = ROOT / "runs/ALN-EXP-019" / tep
    if not p.exists():
        return 0
    rs = {}
    for x in p.read_text(encoding="utf-8").splitlines():
        if x.strip():
            r = json.loads(x)
            if r["key"] not in rs or not r.get("error"):
                rs[r["key"]] = r
    return sum(not r.get("error") for r in rs.values())

hang = [("thử khô", dem("goi_thu_kho.jsonl"), 6), ("E1-LV chính (v2.2)", dem("goi_lv.jsonl"), 60),
        ("E1-HY chính (v2.2)", dem("goi_hy.jsonl"), 516), ("khám phá LV (v2.3)", dem("goi_lv_v23.jsonl"), 60)]
fig, ax = plt.subplots(figsize=(7, 2.6), dpi=130)
for i, (t, x, n) in enumerate(hang):
    ax.barh(i, n, color="#e0e0e0")
    ax.barh(i, x, color="#54a24b" if x == n else "#e45756")
    ax.text(n + 5, i, f"{x} / {n}", va="center", fontsize=8)
ax.set_yticks(range(len(hang)), [h[0] for h in hang], fontsize=8)
ax.invert_yaxis()
ax.set_xlim(0, 600)
ax.set_title("Lượt GPT hợp lệ — dừng do hết tiền API (429)", fontsize=9)
fig.tight_layout()
fig.savefig(F / "tien_do_luot_gpt.png")
json.dump(hang, open(F / "tien_do_luot_gpt.json", "w", encoding="utf-8"), ensure_ascii=False)

# 3. chép hình có sẵn
for src, dst in ((E / "figs/lv_p_r_d6.png", "lv_p_r_d6.png"), (E / "figs/lv_25_anh_x1.png", "lv_25_anh_x1.png"),
                 (ROOT / "runs/ALN-EXP-019/dai_cap/box_ngang_6.png", "ca024_box_mat_goc_xoay.png"),
                 (ROOT / "runs/ALN-EXP-019/dai_cap/kiem_25_dai_cap.png", "dai_cap_25_anh_b3.png")):
    shutil.copy(src, F / dst)
print("ok", hang)
