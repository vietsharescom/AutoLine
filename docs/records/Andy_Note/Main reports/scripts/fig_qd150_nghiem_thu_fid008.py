"""Hình SC-20261105-17 (QĐ 150): nghiệm thu FID-008 — số test đạt theo tiêu chí + phá thử.
    python "docs/records/Andy_Note/Main reports/scripts/fig_qd150_nghiem_thu_fid008.py" """
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

ROOT = Path(__file__).resolve().parents[5]
r = subprocess.run([sys.executable, "-m", "pytest", "-q", "-rA", "-p", "no:cacheprovider", "tests/test_mask_obb.py"],
                   cwd=ROOT, capture_output=True, text=True, encoding="utf-8")
dat = Counter()
for ten in re.findall(r"^PASSED tests/test_mask_obb.py::(\S+)", r.stdout, flags=re.M):
    m = re.match(r"test_(T\d+)", ten)
    k = m.group(1) if m else ("T9" if "uncertain" in ten else "T10" if "loang" in ten else "T6" if "kep" in ten else "T1" if ("v03" in ten or "diem_truc" in ten) else "khác")
    dat[k] += 1
thu_tu = sorted(dat, key=lambda s: (s == "khác", int(s[1:]) if s[1:].isdigit() else 99))
fig, ax = plt.subplots(figsize=(8, 3.6))
ax.bar(thu_tu, [dat[k] for k in thu_tu], color="#256abf")
for i, k in enumerate(thu_tu):
    ax.text(i, dat[k] + 0.2, str(dat[k]), ha="center", fontsize=9)
ax.bar(["T7*", "T8*"], [1, 1], color="#9c9c9c", hatch="//")
ax.bar(["phá thử"], [2], color="#b42318")
ax.text(len(thu_tu) + 2, 2.2, "2 đỏ ✓", ha="center", fontsize=9)
ax.set_ylabel("số test đạt")
ax.set_title(f"FID-008 nghiệm thu (QĐ 150): {sum(dat.values())} test xanh · T7 / T8 = số đo EXP-030 (*) · phá thử percentile 0/100 → 2 test đỏ", fontsize=9)
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
out = ROOT / "docs/records/Andy_Note/Main reports/figs/SC-20261105-17_QD150"
out.mkdir(parents=True, exist_ok=True)
fig.savefig(out / "nghiem_thu_fid008.png", dpi=130)
print("ok", dict(dat))