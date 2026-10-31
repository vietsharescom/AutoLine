import subprocess
import sys
from pathlib import Path

ROOT = Path(sys.argv[1])
SC = ROOT / "src/autoline/score.py"
goc = SC.read_bytes().decode("utf-8").replace("\r\n", "\n")
a = 'if isinstance(policy["value"], bool) or not isinstance(policy["value"], (int, float)):'
assert a in goc
try:
    SC.write_text(goc.replace(a, "if False:"), encoding="utf-8", newline="\n")
    out = subprocess.run([sys.executable, "-m", "pytest", str(ROOT / "tests/test_score.py"), "-q", "-p", "no:cacheprovider", "--tb=line"], capture_output=True, text=True, cwd=ROOT).stdout
    print([l[:100] for l in out.splitlines() if l.startswith("FAILED")])
finally:
    SC.write_text(goc, encoding="utf-8", newline="\n")
