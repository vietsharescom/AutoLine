"""T3 buoc 4 bo sung: ST4 rut gop moi tang."""
import subprocess
import sys
from pathlib import Path

ROOT = Path(sys.argv[1])
TT = ROOT / "src/autoline/stats.py"
goc = TT.read_bytes().decode("utf-8").replace("\r\n", "\n")
a = """    for st in sorted({u.stratum or "" for u in units}):
        pos = np.array([i for i, u in enumerate(units) if (u.stratum or "") == st])
"""
b = """    for _ in [0]:
        pos = np.arange(len(units))
"""
assert a in goc
try:
    TT.write_text(goc.replace(a, b), encoding="utf-8", newline="\n")
    out = subprocess.run([sys.executable, "-m", "pytest", str(ROOT / "tests/test_stats.py"), "-q", "-p", "no:cacheprovider", "--tb=line"], capture_output=True, text=True, cwd=ROOT).stdout
    print([l[:100] for l in out.splitlines() if l.startswith("FAILED")])
finally:
    TT.write_text(goc, encoding="utf-8", newline="\n")
