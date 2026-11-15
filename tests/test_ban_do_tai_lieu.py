"""Andy Tin #1694–#1696: bản đồ tài liệu Andy_Note phải luôn mới + trỏ bản mới nhất."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import ban_do_tai_lieu as B  # noqa: E402


def test_ban_do_moi_nhat():
    assert B.main(check=True), "BAN_DO_TAI_LIEU_HE_THONG.md cu — chay python scripts/progress.py"


def test_tu_chon_ban_moi_nhat():
    p = B.resolve(B.RPT046 + "/ALN-RPT-046_KE_HOACH_CHUAN_v*.md")
    allv = sorted((ROOT / B.RPT046).glob("ALN-RPT-046_KE_HOACH_CHUAN_v*.md"), key=B._ver_key)
    assert p == allv[-1]
