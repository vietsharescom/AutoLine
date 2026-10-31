"""Hinh so cai phien 6 (SC-20261030-07, -08). Doc bai_kiem + dap_an that; so test dem bang pytest --co.
Chay trong thu muc Main reports: python scripts/so_cai_s6_figs.py"""
import json
import subprocess
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

HERE = Path(__file__).resolve().parents[1]
ROOT = HERE.parents[3]
REF = ROOT / "docs/records/references/ALN-REF-011"
XANH, CAM, CHU, PHU = "#2a78d6", "#d9730d", "#1f1f1f", "#6b6b6b"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 11, "axes.edgecolor": "#bbbbbb", "text.color": CHU, "axes.labelcolor": PHU, "xtick.color": PHU, "ytick.color": CHU})


def dem(*tep):
    o = subprocess.run([sys.executable, "-m", "pytest", *[f"tests/{t}" for t in tep], "--co", "-q"], capture_output=True, text=True, cwd=ROOT).stdout
    return int([x for x in o.splitlines() if "collected" in x][-1].split()[0])


def hinh_code():
    ten = ["geometry + masks", "score", "stats", "data", "T5 dữ liệu thật"]
    test = [dem("test_geometry.py", "test_masks.py"), dem("test_score.py"), dem("test_stats.py"), dem("test_data.py"), dem("test_data_hydro.py")]
    dot = [5, 58, 18, 23, 0]                 # dem tu tests/mutation_3a1/ (bo 1 dot bien tuong duong)
    fig, ax = plt.subplots(1, 2, figsize=(10, 3.4), sharey=True)
    for a, v, t in zip(ax, (test, dot), ("Số test tự động", "Số đột biến đã phá thử (đều làm test đỏ)")):
        b = a.barh(ten, v, color=XANH, height=0.55)
        a.invert_yaxis() if a is ax[0] else None
        a.bar_label(b, padding=4, fmt=lambda x: f"{int(x)}" if x else "không áp dụng")
        a.set_title(t, loc="left", fontsize=11)
        a.spines[["top", "right", "bottom"]].set_visible(False)
        a.set_xticks([])
        a.set_xlim(0, max(v) * 1.25)
    fig.tight_layout()
    d = HERE / "figs/SC-20261030-07_CODE_DO_DOT_3A1"
    d.mkdir(parents=True, exist_ok=True)
    fig.savefig(d / "test_va_pha_thu.png", dpi=160)
    return test


def diem(hau, andy):
    dap = json.loads((REF / f"dap_an{hau}.json").read_text(encoding="utf-8"))["bai"]
    bai = {x["q"]: x for x in json.loads((REF / andy).read_text(encoding="utf-8"))}
    t = {}
    for i, d in enumerate(dap):
        c = t.setdefault(d["lop"], [0, 0])
        c[1] += 1
        c[0] += bai[i]["lop"] == d["lop"]
    return t


def hinh_lop():
    a, b = diem("", "bai_kiem_andy.json"), diem("_2", "bai_kiem_andy_2.json")
    lop = sorted(a, key=lambda k: a[k][0] / a[k][1] + b[k][0] / b[k][1])
    fig, ax = plt.subplots(figsize=(9, 4))
    y = range(len(lop))
    h = 0.34
    r1 = ax.barh([i - h / 2 - 0.02 for i in y], [a[k][0] for k in lop], h, color=XANH, label="Bài 1 (chưa có hướng dẫn)")
    r2 = ax.barh([i + h / 2 + 0.02 for i in y], [b[k][0] for k in lop], h, color=CAM, label="Bài 2 (có hướng dẫn)")
    ax.bar_label(r1, labels=[f"{a[k][0]} / {a[k][1]}" for k in lop], padding=4, fontsize=10)
    ax.bar_label(r2, labels=[f"{b[k][0]} / {b[k][1]}" for k in lop], padding=4, fontsize=10)
    ax.set_yticks(list(y), lop)
    ax.invert_yaxis()
    ax.set_xticks([])
    ax.set_xlim(0, 3.7)
    ax.spines[["top", "right", "bottom"]].set_visible(False)
    ax.legend(frameon=False, loc="upper right")
    ax.set_title("Số câu đúng lớp so với nhãn chuyên gia (mỗi lớp 2–3 câu)", loc="left", fontsize=11)
    fig.tight_layout()
    d = HERE / "figs/SC-20261030-08_BAI_KIEM_BO_LOP"
    d.mkdir(parents=True, exist_ok=True)
    fig.savefig(d / "dung_lop_hai_bai.png", dpi=160)


if __name__ == "__main__":
    print(hinh_code())
    hinh_lop()
