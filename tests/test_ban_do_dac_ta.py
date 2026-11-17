"""Andy Tin #2283: bảng tổng Technical Specification (Sổ V3 sheet DT00b) phải đủ và máy tìm được mọi chỗ viết cứng."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import ban_do_dac_ta as bd  # noqa: E402


def test_moi_nguon_co_tep():
    thieu = [r[0] for r in bd.phan_a() if "THIẾU TỆP" in r[0]]
    assert not thieu, f"nguồn đặc tả khai trong ban_do_dac_ta.NGUON nhưng không có tệp: {thieu}"


def test_moi_cho_viet_cung_tim_thay_dong():
    mat = [r[4] for r in bd.phan_b() if "KHÔNG TÌM THẤY" in r[5] or r[3] == "?"]
    assert not mat, f"không tìm thấy dòng viết cứng (code đã đổi → sửa VIET_CUNG): {mat}"


def test_khong_co_lech_so():
    """KHỚP / ẨN / CŨ được phép (đã ghi rõ); LỆCH số giữa YAML và code thì không."""
    lech = [r for r in bd.phan_b() if r[5].startswith("LỆCH")]
    assert not lech, f"ngưỡng trong code khác YAML chuan_v02_khoa: {lech}"


def test_du_70_dac_tinh():
    rows, _ = bd.phan_c()
    assert len(rows) >= 70


def test_rpt053_khoi_link_moi_va_khong_hong():
    """Andy Tin #2284: RPT-053 §0b = mọi link (gồm Sổ Excel) — máy sinh, phải mới và không link hỏng."""
    import os
    import re
    assert not bd.rpt_cu(), "khối link RPT-053 cũ — chạy python scripts/ban_do_dac_ta.py (hoặc ref018_v3.py --excel)"
    t = bd.RPT.read_text(encoding="utf-8")
    assert "ALN-REF-018_V3_SO_DAC_TINH.xlsx" in t
    hong = [l for l in re.findall(r"\]\(([^)#]+)(?:#[^)]*)?\)", t)
            if not l.startswith("http") and not os.path.exists(os.path.normpath(bd.RPT.parent / l))]
    assert not hong, f"link hỏng trong RPT-053: {hong}"


def test_so_co_sheet_ban_do():
    import openpyxl
    p = ROOT / "docs/records/references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx"
    wb = openpyxl.load_workbook(p, read_only=True)
    assert "DT00b_BAN_DO" in wb.sheetnames
