"""QĐ 373 (Andy Tin #2192): Gantt đường găng sinh máy từ TASK v0.2.

Thứ tự + ngày ước: configs/gantt_task.yaml · trạng thái: cột TT bảng §3 trong KE_HOACH_CHI_TIET_TASK_v0.2.md (không ghi tay 2 nơi).
Ra: <RPT-046>/figs/gantt_task.png (link ở TASK §6b0). Mã việc = T duy nhất; T không có trong bảng §3 → báo lỗi, thoát 1.
    python scripts/gantt_task.py
"""
import datetime as dt
import re
import sys
from pathlib import Path

import matplotlib
import yaml

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
RPT = ROOT / "docs/records/reports/ALN-RPT-046_20261113_KE_HOACH_TRIEN_KHAI_SAU_TU_VAN_CONS066"
TASK = RPT / "KE_HOACH_CHI_TIET_TASK_v0.2.md"
CFG = ROOT / "configs/gantt_task.yaml"
OUT = RPT / "figs/gantt_task.png"

MAU = {"xong": "#2e7d32", "lam": "#1565c0", "cho_andy": "#ef6c00", "cho": "#9e9e9e", "hoan": "#e0e0e0"}
NHAN = {"xong": "xong", "lam": "đang làm", "cho_andy": "chờ Andy", "cho": "chờ task trước", "hoan": "hoãn — chưa cần (Andy)"}


def trang_thai_task(text: str) -> dict:
    """{T..: 'xong' | 'lam' | 'cho_andy' | 'cho'} từ cột cuối bảng §3 (ký hiệu đầu ô)."""
    tt = {}
    for line in text.splitlines():
        m = re.match(r"\| \*\*(T\d+[a-z]?)\*\* \|", line)
        if not m or m.group(1) in tt:
            continue
        o = line.strip().strip("|").split("|")[-1].strip()
        if o.startswith("✅"):
            tt[m.group(1)] = "xong"
        elif o.startswith("▶"):
            tt[m.group(1)] = "lam"
        elif o.startswith("⏸"):
            tt[m.group(1)] = "cho_andy"
        elif o.startswith("⏹"):
            tt[m.group(1)] = "hoan"
        else:
            tt[m.group(1)] = "cho"
    return tt


def main() -> int:
    cfg = yaml.safe_load(CFG.read_text(encoding="utf-8"))
    tt = trang_thai_task(TASK.read_text(encoding="utf-8"))
    hang = [("Đường găng", x) for x in cfg["duong_gang"]] + [("Song song", x) for x in cfg["song_song"]]
    thieu = [x["task"] for _, x in hang if x["task"] not in tt]
    if thieu:
        print("LỖI: task không có trong bảng §3 TASK v0.2:", ", ".join(thieu))
        return 1
    fig, ax = plt.subplots(figsize=(12, 0.55 * len(hang) + 1.6))
    for i, (nhom, x) in enumerate(hang):
        bd, kt = x["bat_dau"], x["ket_thuc"]
        s = tt[x["task"]]
        ax.barh(i, (kt - bd).days + 1, left=matplotlib.dates.date2num(bd) - 0.45, height=0.6, color=MAU[s],
                edgecolor="black", hatch="//" if x.get("ghi_chu") else None, alpha=0.9)
        ax.text(matplotlib.dates.date2num(kt) + 0.65, i, x.get("ghi_chu", ""), va="center", fontsize=8, color="#555")
    ax.set_yticks(range(len(hang)))
    ax.set_yticklabels([f"{x['task']} · {x['viec']}" + ("" if nhom == "Đường găng" else "  (song song)") for nhom, x in hang], fontsize=9)
    ax.invert_yaxis()
    n_gang = len(cfg["duong_gang"])
    ax.axhline(n_gang - 0.5, color="black", lw=0.8)
    hom_nay = dt.date.fromisoformat(str(cfg["cap_nhat"]))
    ax.axvline(matplotlib.dates.date2num(hom_nay), color="red", ls="--", lw=1)
    ax.xaxis_date()
    so_ngay = (max(x["ket_thuc"] for _, x in hang) - min(x["bat_dau"] for _, x in hang)).days
    ax.xaxis.set_major_locator(matplotlib.dates.DayLocator(interval=max(1, round(so_ngay / 10))))
    ax.xaxis.set_major_formatter(matplotlib.dates.DateFormatter("%d/%m"))
    plt.setp(ax.get_xticklabels(), rotation=45, ha="right")
    lo, hi = ax.get_xlim()
    ax.set_xlim(lo, hi + max(3, so_ngay * 0.25))   # chừa chỗ cho ghi chú bên phải
    ax.grid(axis="x", alpha=0.3)
    from matplotlib.patches import Patch
    h = [Patch(facecolor=v, edgecolor="black", label=NHAN[k]) for k, v in MAU.items()]
    h.append(Patch(facecolor="white", edgecolor="black", hatch="//", label="ngày chưa chắc"))
    ax.legend(handles=h, loc="lower right", fontsize=8)
    ax.set_title(f"{cfg.get('tieu_de', 'Gantt AutoLine')}\nmã T (QĐ 373) · ngày = ước Claude · cập nhật {hom_nay:%d/%m/%Y} (đỏ = hôm nay)", fontsize=10)
    fig.tight_layout()
    OUT.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUT, dpi=130)
    print(f"gantt: {len(hang)} task → {OUT.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
