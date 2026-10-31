"""T3 buoc 3 bo sung: r_at_k sua truc tiep list du doan cua nguoi goi."""
import subprocess
import sys
from pathlib import Path

ROOT = Path(sys.argv[1])
SRC = ROOT / "src/autoline/score.py"
goc = SRC.read_bytes().decode("utf-8")
a1 = "    preds = list(preds)\n    pairs = {(g.source_group_id, g.label) for g in e.golds}\n"
a2 = "    top = [p for ds in by.values() for p in _nms_top_k(ds, k)]\n"
assert a1 in goc and a2 in goc
try:
    SRC.write_text(goc.replace(a1, "    pairs = {(g.source_group_id, g.label) for g in e.golds}\n").replace(a2, a2 + "    preds[:] = top\n"), encoding="utf-8", newline="\n")
    out = subprocess.run([sys.executable, "-m", "pytest", str(ROOT / "tests/test_score.py"), "-q", "-p", "no:cacheprovider", "--tb=line"], capture_output=True, text=True, cwd=ROOT).stdout
    print([l for l in out.splitlines() if l.startswith("FAILED")])
finally:
    SRC.write_text(goc, encoding="utf-8", newline="\n")
