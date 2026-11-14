"""Sổ cái phải có đủ sự kiện chính NGAY khi phát sinh (AIMS §11d L1, Andy #414 "phải setup code … cập nhật khi có thay đổi ngay", CA-018).
Máy kiểm: QĐ mới (tệp docs/records/source/*_aln_qdNN_*) · CA mới (PROJECT_STATUS §SAI SÓT) · FID APPROVED / DONE (bản hiện hành) phải có trong SO_CAI."""
import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
_spec = importlib.util.spec_from_file_location("check_docs", ROOT / "scripts" / "check_docs.py")
cd = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(cd)


def _repo(tmp_path, so_cai, qd=("20261101_andy_aln_qd60_x.md",), ca=("CA-017",), fid=("ALN-FID-014_x.md", "v1.2", "APPROVED")):
    d = tmp_path / cd.SO_CAI_DIR
    d.mkdir(parents=True)
    (d / "SO_CAI_AUTOLINE.md").write_text(so_cai, encoding="utf-8")
    s = tmp_path / "docs/records/source"
    s.mkdir(parents=True)
    for q in qd:
        (s / q).write_text("x", encoding="utf-8")
    (tmp_path / "PROJECT_STATUS.md").write_text("## SAI SÓT (CA)\n| ID | Ngày |\n|---|---|\n" + "".join(f"| {c} | 2026-11-01 | x |\n" for c in ca) + "## LỊCH SỬ\n", encoding="utf-8")
    f = tmp_path / "docs/features"
    f.mkdir(parents=True)
    (f / fid[0]).write_text(f"# t\nID: ALN-FID-014 | Version: {fid[1]} | Status: {fid[2]} | Date: 2026-11-01\n", encoding="utf-8")
    return tmp_path


def test_so_cai_du_khi_co_het(tmp_path):
    r = _repo(tmp_path, "QĐ 60 · CA-017 · FID-014 v1.2")
    assert cd.so_cai_thieu(r) == []


def test_so_cai_thieu_qd_ca_fid(tmp_path):
    r = _repo(tmp_path, "không có gì")
    out = " ".join(cd.so_cai_thieu(r))
    assert "QĐ 60" in out and "CA-017" in out and "FID-014 v1.2" in out


def test_so_cai_doc_khoang_va_danh_sach_qd(tmp_path):
    r = _repo(tmp_path, "QĐ 56–59 · QĐ 54, 55 · CA-017 · 014 v1.2",
              qd=("20261101_andy_aln_qd57_x.md", "20261031_andy_aln_qd55_x.md", "20261030_andy_aln_qd48_qd49_x.md"))
    assert cd.so_cai_thieu(r) == []          # 57 trong khoảng 56–59 · 55 trong danh sách · 48, 49 dưới mốc QD_TU


def test_so_cai_bo_qua_qd_lvl_va_fid_draft(tmp_path):
    r = _repo(tmp_path, "CA-017", qd=("20261028_andy_qd170_x.md",), fid=("ALN-FID-014_x.md", "v1.3", "DRAFT"))
    assert cd.so_cai_thieu(r) == []          # QĐ LVL (không _aln_) và FID DRAFT không bắt buộc


def test_so_cai_ca_cu_duoi_moc_khong_bat(tmp_path):
    r = _repo(tmp_path, "QĐ 60 · FID-014 v1.2", ca=("CA-003",))
    assert cd.so_cai_thieu(r) == []


def test_so_cai_khoi_viec_buoc_dang_lam():
    """Khối tự sinh Phần A: mọi việc ALN của bước đang làm + việc tiếp, có nội dung + trạng thái + truy ở đâu (Andy #415)."""
    import sys
    sys.path.insert(0, str(ROOT / "scripts"))
    import progress as P
    import yaml
    pm = yaml.safe_load(P.MAP.read_text(encoding="utf-8"))
    blk = P.build_so_cai_md(P.collect(), pm)
    buoc = pm["dang_lam"]["buoc"]
    keys = next(s["viec"] for s in pm["quy_trinh"] if s["so"] == buoc)
    assert blk.startswith(P.BEGIN) and blk.rstrip().endswith(P.END)
    assert all(k in blk for k in keys) and "Truy ở đâu" in blk


def test_repo_so_cai_du():
    """QĐ 275: sổ cái thiếu → cảnh báo, không làm test đỏ."""
    thieu = cd.so_cai_thieu(ROOT)
    if thieu:
        import warnings
        warnings.warn(f"Sổ cái THIẾU (QĐ 275, chỉ cảnh báo): {thieu[:5]}")
