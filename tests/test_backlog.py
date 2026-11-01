"""Test scripts/backlog.py — backlog chuẩn ALN-nnn (ALN-RPT-006, Andy Tin #170 / #172). Repo thật phải sạch; lỗi giả phải bị bắt (canary)."""
import importlib.util
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
_s = importlib.util.spec_from_file_location("backlog", ROOT / "scripts" / "backlog.py")
BL = importlib.util.module_from_spec(_s)
_s.loader.exec_module(BL)
import progress  # noqa: E402

DOCS = {"EXP-001": {"version": "v1.0", "status": "DONE"}, "FID-001": {"version": "v0.1", "status": "DRAFT"}}


def _bl(*items):
    return {"items": [{"key": "ALN-001", "loai": "Epic", "cha": "P1", "ten": "e", "trang_thai": "To Do"}] + list(items)}


def test_repo_backlog_sach():
    assert BL.problems(BL.load(), progress.collect()) == []


def test_tu_tinh_trang_thai():
    bl = _bl({"key": "ALN-011", "loai": "Task", "cha": "ALN-001", "ten": "a", "trang_thai": "To Do", "kiem": ["exp:EXP-001"], "dod": "EXP-001 DONE"},
             {"key": "ALN-012", "loai": "Story", "cha": "ALN-001", "ten": "b", "trang_thai": "To Do", "blocked_by": ["ALN-013"], "dod": "FID-001 DONE",
              "kiem": ["fid:FID-001"]},
             {"key": "ALN-013", "loai": "Task", "cha": "ALN-012", "ten": "c", "trang_thai": "Waiting Andy"})
    it = BL.compute(bl, DOCS)
    assert it["ALN-011"]["st"] == "Done"                       # kiem dat -> Done
    assert it["ALN-012"]["st"] == "Blocked"                    # blocked_by chua Done -> Blocked
    assert it["ALN-001"]["st"] == "In Progress"                # epic: co viec Done / Waiting
    assert BL.problems(bl, DOCS) == []


def test_bat_loi():                                            # canary: ma trung, cha sai, blocked_by khong co, vong, Done khong bang chung, FID chua gan
    bl = _bl({"key": "ALN-011", "loai": "Task", "cha": "ALN-999", "ten": "a", "trang_thai": "Done"},
             {"key": "ALN-011", "loai": "Task", "cha": "ALN-001", "ten": "b", "trang_thai": "To Do"},
             {"key": "ALN-012", "loai": "Task", "cha": "ALN-001", "ten": "c", "trang_thai": "To Do", "blocked_by": ["ALN-013", "ALN-404"]},
             {"key": "ALN-013", "loai": "Task", "cha": "ALN-001", "ten": "d", "trang_thai": "To Do", "blocked_by": ["ALN-012"]},
             {"key": "ALN-014", "loai": "Task", "cha": "ALN-001", "ten": "e", "trang_thai": "Done", "kiem": ["fid:FID-001"]})
    e = " | ".join(BL.problems(bl, DOCS))
    for s in ("mã trùng ALN-011", "cha 'ALN-999'", "ALN-404 không có", "vòng phụ thuộc", "Done nhưng không có kiem", "ghi Done nhưng kiểm chưa đạt",
              "EXP-001 có tệp nhưng chưa gắn"):
        assert s in e, s


def test_epic_thieu_ke_hoach_bi_bat():                         # canary: epic_ke_hoach bat -> epic phai ghi dot, phu_trach, khi_nao
    bl = _bl()
    bl["epic_ke_hoach"] = True
    bl["items"][0].update({"dot": 1, "phu_trach": "Claude"})
    assert any("thiếu khi_nao" in x for x in BL.problems(bl, DOCS))


def test_html_bang_epic_dau_trang():
    h = BL.build_html(BL.load(), progress.collect())
    assert 'id="bl-epic"' in h and h.index('id="bl-epic"') < h.index('id="bl-wa"')
    assert "Phụ trách" in h and "Khi nào làm" in h and "Việc kế tiếp" in h


def test_nen_mong_tinh_tu_backlog():                           # trang thai may tinh tu viec con, khong go tay
    it = {"A": {"st": "Done"}, "B": {"st": "Waiting Andy"}, "C": {"st": "Blocked"}}
    assert BL.nhom_st(["A"], it) == "XONG" and BL.nhom_st(["A", "C"], it) == "MỘT PHẦN"
    assert BL.nhom_st(["B"], it) == "CHỜ ANDY" and BL.nhom_st(["C"], it) == "CHƯA"


NHOM = {"nen_mong": [{"ten": "n", "da_co": "-", "con_thieu": "-", "viec": ["ALN-011"]}],
        "thu_tu_chuan": [{"buoc": 1, "ten": "t", "slide": "-", "dieu_kien": "-", "viec": ["ALN-011"]}],
        "viec_tiep": {"ngay": "2026-01-01", "claude": [{"ten": "c", "vi_sao": "-", "viec": ["ALN-011"]}], "andy": []}}


def _bl_nhom():
    return _bl({"key": "ALN-011", "loai": "Task", "cha": "ALN-001", "ten": "a", "trang_thai": "Waiting Andy"}) | NHOM


def test_ma_la_trong_nen_mong_bi_bat():
    bl = _bl_nhom()
    bl["nen_mong"] = [{"ten": "n", "da_co": "-", "con_thieu": "-", "viec": ["ALN-999"]}]
    assert any("ALN-999" in x for x in BL.problems(bl, {}))


def test_ma_la_trong_thu_tu_bi_bat():
    bl = _bl_nhom()
    bl["thu_tu_chuan"] = [{"buoc": 1, "ten": "t", "slide": "-", "dieu_kien": "-", "viec": ["ALN-998"]}]
    assert any("ALN-998" in x for x in BL.problems(bl, {}))


def test_html_nen_mong_va_thu_tu_dau_trang():
    h = BL.build_html(_bl_nhom(), {})
    assert 'id="bl-nen"' in h and 'id="bl-tt"' in h
    assert h.index('id="bl-nen"') < h.index('id="bl-tt"') < h.index('id="bl-epic"')


def test_viec_tiep_dau_trang_va_ma_la_bi_bat():
    bl = _bl_nhom()
    h = BL.build_html(bl, {})
    assert 'id="bl-tiep"' in h and h.index('id="bl-tiep"') < h.index('id="bl-nen"')
    bl["viec_tiep"] = {"ngay": "x", "claude": [{"ten": "c", "vi_sao": "-", "viec": ["ALN-997"]}], "andy": []}
    assert any("ALN-997" in x for x in BL.problems(bl, {}))


def test_thu_gon_khung_khong_chan_nghiem_thu():                # rieng du an: QD 57 (SRS v3.4 DATA-005, CS-002) — thu gon khung KHONG chan ve / nghiem thu
    it = {i["key"]: i for i in BL.load()["items"]}              # thay test cu "ve gold sau thu gon khung" (luat cu bi QD 57 bo — CONS-028 F19)
    if "ALN-031" not in it:
        pytest.skip("backlog du an khac")
    for k in ("ALN-030", "ALN-031", "ALN-051"):
        assert "ALN-037" not in (it[k].get("blocked_by") or [])


def test_html_co_bang_va_loc():
    h = BL.build_html(BL.load(), progress.collect())
    assert 'id="bl"' in h and "Waiting Andy" in h and 'id="bl-q"' in h
