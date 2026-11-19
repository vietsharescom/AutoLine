"""QĐ 382 (d) / Andy Tin #2403 / #2405: dòng "Đang chờ Andy: … / Claude tiếp tục: …" — chỉ đọc runs/STAGE1 + backlog, không chặn toàn cục."""
import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sp = importlib.util.spec_from_file_location("sd", ROOT / "scripts/session_digest.py")
SD = importlib.util.module_from_spec(sp)
sp.loader.exec_module(SD)


def _lo(s1, ten, cham=False, xu_ly=False):
    rv = s1 / f"lo_{ten}" / "review"
    rv.mkdir(parents=True)
    (rv / "duyet.html").write_text("x", encoding="utf-8")
    if cham:
        (rv / "verify_ket_qua.json").write_text("{}", encoding="utf-8")
    if xu_ly:
        (rv.parent / "chi_so.json").write_text("{}", encoding="utf-8")


def _bl(p, items):
    import yaml
    p.write_text(yaml.safe_dump(items, allow_unicode=True), encoding="utf-8")
    return p


def test_khong_cho_gi_thi_ghi_khong_co_va_dung_lo_ngay(tmp_path):
    s = SD.cho_line(tmp_path / "s1", _bl(tmp_path / "b.yaml", []))
    assert "Đang chờ Andy: không có" in s and "LÔ KẾ CHƯA DỰNG" in s


def test_lo_cho_cham_lo_claude_no_va_backlog_that(tmp_path):
    s1 = tmp_path / "s1"
    _lo(s1, "A1")
    _lo(s1, "B2", cham=True)
    _lo(s1, "C3", cham=True, xu_ly=True)
    bl = _bl(tmp_path / "b.yaml", [{"key": "ALN-1", "ten": "duyệt T51", "trang_thai": "Waiting Andy", "uu_tien": 1},
                                   {"key": "ALN-2", "ten": "cũ", "trang_thai": "Waiting Andy", "uu_tien": 3}])
    s = SD.cho_line(s1, bl)
    assert "chấm lô A1" in s and "ALN-1 duyệt T51" in s and "ALN-2" not in s
    assert "CLAUDE NỢ — xử lý lô B2" in s and "C3" not in s


def test_hook_chi_doc_khong_tao_tep(tmp_path):
    s1 = tmp_path / "s1"
    _lo(s1, "A1")
    truoc = sorted(p.as_posix() for p in tmp_path.rglob("*"))
    SD.cho_line(s1, tmp_path / "khong_co.yaml")
    assert sorted(p.as_posix() for p in tmp_path.rglob("*")) == truoc
