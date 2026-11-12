"""AIMS §11b Q4b — số tin Andy do hook UserPromptSubmit cấp (scripts/session_digest.py cap_so_tin)."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import session_digest as sd  # noqa: E402


def test_cap_so_tin_bat_dau_va_tang(tmp_path):
    assert sd.cap_so_tin("start", tmp_path) == sd.TIN_BAT_DAU
    assert sd.cap_so_tin("1. a\n2. b", tmp_path) == sd.TIN_BAT_DAU + 1
    dong = [json.loads(x) for x in (tmp_path / "nhat_ky_tin.jsonl").read_text(encoding="utf-8").splitlines()]
    assert [d["tin"] for d in dong] == [sd.TIN_BAT_DAU, sd.TIN_BAT_DAU + 1]
    assert dong[1]["dau"] == "1. a 2. b"


def test_bo_dem_ngoai_git():
    gi = (Path(sd.ROOT) / ".gitignore").read_text(encoding="utf-8")
    assert "runs/" in gi and sd.TIN_DIR.relative_to(sd.ROOT).parts[0] == "runs"
