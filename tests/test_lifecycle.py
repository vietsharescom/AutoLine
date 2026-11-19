"""QĐ 381 (Andy Tin #2388): vòng đời PILOT → BUILD → OPERATE → IMPROVE → RELEASE là QUY TẮC LÂU DÀI — máy kiểm 5 tài liệu nền + YAML khớp nhau.
Một nguồn trạng thái = configs/lifecycle.yaml; AIMS §15 = quy tắc; PROJECT_STATUS / CLAUDE.md / SRS / SAD chỉ trỏ."""
import re
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
LC = yaml.safe_load((ROOT / "configs/lifecycle.yaml").read_text(encoding="utf-8"))
GD = ["PILOT", "BUILD", "OPERATE", "IMPROVE", "RELEASE"]


def _doc(p):
    return (ROOT / p).read_text(encoding="utf-8")


def test_giai_doan_va_cong_hop_le():
    assert LC["giai_doan"] == GD
    for k, v in LC["cong"].items():
        if "->" in k:
            a, b = k.split("->")
            assert a in GD and b in GD, k
        assert v["quyet"] in ("Andy", "Claude") and v["dieu_kien"], k
    # quyền Andy giữ các cổng có rủi ro (QĐ 275 / 381); QĐ 382: chỉnh ngưỡng IMPROVE → OPERATE = Claude (áp + báo Andy)
    for k in ("PILOT->BUILD", "OPERATE->RELEASE", "quay_lai_PILOT"):
        assert LC["cong"][k]["quyet"] == "Andy", k
    assert LC["cong"]["IMPROVE->OPERATE"]["quyet"] == "Claude" and "382" in LC["cong"]["IMPROVE->OPERATE"]["hinh_thuc"]
    assert any("ground truth" in q for q in LC["quyen"]["Andy"])   # nhãn chưa xác nhận không vào GT khi Andy chưa quyết


def test_thanh_phan_moi_cai_mot_giai_doan_va_stage1_operate():
    ids = [t["id"] for t in LC["thanh_phan"]]
    assert len(ids) == len(set(ids))
    for t in LC["thanh_phan"]:
        assert t["giai_doan"] in GD, t["id"]
        assert re.fullmatch(r"T\d+", t["viec"]), t["id"]          # QĐ 373: mã việc = T
        if t.get("cau_hinh"):
            assert (ROOT / t["cau_hinh"].split("#")[0]).exists(), t["cau_hinh"]
    gd = {t["id"]: t["giai_doan"] for t in LC["thanh_phan"]}
    assert gd["stage1_xac_nhan"] == "OPERATE"                        # QĐ 381: Stage 1 vào OPERATE
    if "RELEASE" in gd.values():                                     # RELEASE phải có QĐ nghiệm thu ghi trong bằng chứng
        assert all("QĐ" in t["bang_chung"] for t in LC["thanh_phan"] if t["giai_doan"] == "RELEASE")


def test_do_luong_van_hanh_du():
    ids = {c["id"] for c in LC["do_luong_van_hanh"]["chi_so"]}
    assert {"cong_s_anh", "box_nguoi_xem_anh", "may_tu_quyet_dung", "lop_chap_nhan", "ve_them_anh", "nhan_tich_luy"} <= ids


def test_nam_tai_lieu_nen_tro_dung():
    aims = _doc("docs/iso/AIMS_MANUAL.md")
    assert "## 15. VÒNG ĐỜI PHÁT TRIỂN" in aims and "configs/lifecycle.yaml" in aims
    for m in ("### 15.2", "### 15.4", "### 15.4b", "### 15.5", "### 15.6", "### 15.7", "### 15.8"):
        assert m in aims, m
    assert "SRS-NFR-008" in _doc("docs/iso/SRS.md")
    sad = _doc("docs/iso/SOFTWARE_ARCHITECTURE.md")
    assert "## 4c. VÒNG ĐỜI THEO THÀNH PHẦN" in sad
    for t in LC["thanh_phan"]:                                     # SAD §4c nối đủ thành phần ↔ code
        assert f"`{t['id']}`" in sad, t["id"]
    ps = _doc("PROJECT_STATUS.md")
    assert "## VÒNG ĐỜI (QĐ 381" in ps and "**Stage 1 = OPERATE**" in ps
    assert "QĐ 381" in _doc("CHANGELOG.md")
    cl = _doc("CLAUDE.md")
    assert "configs/lifecycle.yaml" in cl and "AIMS §15" in cl


def test_project_status_khop_yaml():
    """Dòng tóm tắt PROJECT_STATUS phải nói đúng giai đoạn Stage 1 trong YAML (đổi một nơi → đỏ)."""
    gd = {t["id"]: t["giai_doan"] for t in LC["thanh_phan"]}
    ps = _doc("PROJECT_STATUS.md")
    khoi = ps[ps.index("## VÒNG ĐỜI (QĐ 381"):]
    khoi = khoi[:khoi.index("\n## ", 5)]
    assert f"Stage 1 = {gd['stage1_xac_nhan']}" in khoi
    assert f"3 vùng = {gd['luat_la_loi']}" in khoi
