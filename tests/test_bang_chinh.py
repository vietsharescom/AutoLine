"""QĐ 262 — bảng chính đặc tính kỹ thuật: tồn tại, sheet đầu = BANG_CHINH, đúng cấu trúc máy đọc được."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from autoline import tieu_chuan as T  # noqa: E402


def test_bang_chinh_la_sheet_dau():
    from openpyxl import load_workbook
    assert T.FILE_CHINH.exists()
    assert load_workbook(T.FILE_CHINH, read_only=True).sheetnames[0] == "BANG_CHINH"


def test_bang_chinh_dung_cau_truc():
    assert T.kiem(T.doc_bang_chinh()) == []


def test_scratch_co_tang_1_va_nguong_so():
    ng = T.nguong_chung("scratch")
    assert ng["goc_truc"][0] == "1" and ng["goc_truc"][2] == 10
    assert ng["nham"][0] == "1" and ng["nham"][1] == ">"


def test_kiem_bat_loi():
    rows = [{c: "" for c in T.COT_BAT_BUOC} | {"Lớp": "x", "Mã": "a", "Tầng": "9", "CHUNG ngưỡng z (máy đọc)": "abc"}]
    loi = T.kiem(rows + rows)
    assert any("tầng" in l for l in loi) and any("phải là số" in l for l in loi) and any("trùng" in l for l in loi)
