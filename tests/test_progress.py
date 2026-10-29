"""Test scripts/progress.py (chép từ LVL tests/test_progress.py — SO_KE_THUA.md): bản đồ pipeline sinh tự động phải khớp nguồn — đỏ khi lệch."""
import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
_spec = importlib.util.spec_from_file_location("progress", ROOT / "scripts" / "progress.py")
P = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(P)


def test_repo_progress_clean():
    """EXP DONE không còn 'chưa chạy' · mọi EXP / FID có trong pipeline_map · RPT-001 + pipeline.html không cũ."""
    assert P.run(check=True) == []


def test_summary_prefers_s0_and_flags_stale(tmp_path):
    d = tmp_path / "ALN-EXP-099_20261018_X"
    d.mkdir()
    (d / "README.md").write_text("# ALN-EXP-099 — Thử\nID: ALN-EXP-099 | Version: v1.0 | Status: DONE | Date: 2026-10-18\n"
                                 "## 0. Tóm tắt\n| Độ chính xác | — (chưa chạy) |\n## 1. A\n## 5. Kết luận\n**ĐẠT** — số 0,5\n## 6. B\n",
                                 encoding="utf-8")
    r = P.read_doc(d / "README.md", "EXP")
    assert r["code"] == "EXP-099" and r["status"] == "DONE" and r["stale_s0"] is True
    assert r["summary"].startswith("ĐẠT")                                   # §0 cũ -> lấy §5
    (d / "README.md").write_text("# ALN-EXP-099 — Thử\nID: ALN-EXP-099 | Version: v1.0 | Status: DONE | Date: 2026-10-18\n"
                                 "## 0. Tóm tắt\n| Độ chính xác | **AUROC 0,8** [x](y) |\n## 1. A\n", encoding="utf-8")
    r = P.read_doc(d / "README.md", "EXP")
    assert r["summary"] == "AUROC 0,8 x" and r["stale_s0"] is False


def test_problems_missing_and_unknown():
    docs = {"EXP-001": {"code": "EXP-001", "kind": "EXP", "stale_s0": False}, "FID-001": {"code": "FID-001", "kind": "FID", "stale_s0": False}}
    pmap = {"tang": [{"buoc": [{"id": "a", "fid": ["FID-001"], "exp": ["EXP-777"], "trang_thai": "ok"}]}]}
    errs = P.problems(docs, pmap)
    assert any("EXP-001: chưa có" in e for e in errs) and any("EXP-777 không có tệp" in e for e in errs)


def test_problems_plan():
    docs = {"FID-001": {"code": "FID-001", "kind": "FID", "stale_s0": False}}
    pmap = {"tang": [{"buoc": [{"id": "a", "fid": ["FID-001"], "exp": [], "trang_thai": "ok"}]}],
            "ke_hoach": [{"id": "K1", "viec": "x", "trang_thai": "tiep", "buoc": ["zz"], "lien_quan": ["EXP-777"]},
                         {"id": "K2", "viec": "y", "trang_thai": "lam_roi"},
                         {"id": "K3", "viec": "z", "trang_thai": "xong"}]}
    errs = P.problems(docs, pmap)
    assert any("K1: bước zz" in e for e in errs) and any("K1: EXP-777" in e for e in errs)
    assert any("K1: việc chưa xong" in e for e in errs) and any("K2: trang_thai" in e for e in errs)
    assert not any("K3" in e for e in errs) and [k["id"] for k in P.open_plan(pmap)] == ["K1", "K2"]


def test_page_khong_de_trong_ngay_khi_chua_co_ho_so():          # lỗi C1 (phản biện linevue.md): "dữ liệu đến ." trống
    pmap = {"tang": [], "ke_hoach": []}
    assert P.NO_DOCS in P.build_md({}, pmap) and P.NO_DOCS in P.build_html({}, pmap)
    assert "đến ." not in P.build_html({}, pmap)


def test_epic_gates(tmp_path):                                       # Andy tin #48: phase -> epic -> cổng, canary đạt / trượt
    (tmp_path / "a.md").write_text("# X | v2.0 APPROVED\n", encoding="utf-8")
    docs = {"FID-001": {"code": "FID-001", "kind": "FID", "version": "v1.0", "status": "DONE", "stale_s0": False},
            "EXP-001": {"code": "EXP-001", "kind": "EXP", "version": "v0.1", "status": "APPROVED", "stale_s0": False}}
    pmap = {"ke_hoach": [{"id": "A1", "trang_thai": "xong"}, {"id": "A2", "trang_thai": "dang"}],
            "phases": [{"id": "P0", "ten": "a"}, {"id": "P1", "ten": "b"}],
            "epics": [{"id": "E0", "ten": "x", "phase": "P0", "ke_hoach": ["A1"], "cong": [
                          {"tieu_chi": "t1", "kiem": "has:a.md|APPROVED"}, {"tieu_chi": "t2", "kiem": "plan:A1"},
                          {"tieu_chi": "t3", "kiem": "fid:FID-001"}, {"tieu_chi": "t4", "kiem": "tay", "dat": True}]},
                      {"id": "E1", "ten": "y", "phase": "P1", "ke_hoach": ["A2"], "cong": [
                          {"tieu_chi": "u1", "kiem": "exp:EXP-001"}, {"tieu_chi": "u2", "kiem": "plan:A2"},
                          {"tieu_chi": "u3", "kiem": "fid:FID-009"}, {"tieu_chi": "u4", "kiem": "tay"},
                          {"tieu_chi": "u5", "kiem": "has:a.md|DRAFT"}]}]}
    st = P.epic_status(pmap, docs, tmp_path)
    assert st[0]["qua"] is True and st[0]["epics"][0]["xong"] is True and st[0]["epics"][0]["n_dat"] == 4
    e1 = st[1]["epics"][0]
    assert st[1]["qua"] is False and e1["n_dat"] == 0 and e1["n"] == 5      # EXP chưa DONE · plan chưa xong · FID thiếu · tay chưa · chữ không có
    assert P.epic_problems(pmap) == []
    (tmp_path / "khoa.json").write_text("{}", encoding="utf-8")
    assert P.gate({"kiem": "file:khoa.json"}, docs, pmap, tmp_path)[0] is True
    assert P.gate({"kiem": "file:chua_co.json"}, docs, pmap, tmp_path)[0] is False
    bad = {"ke_hoach": [], "phases": [{"id": "P0"}], "epics": [{"id": "E9", "phase": "PX", "ke_hoach": ["Z"], "cong": [{"kiem": "foo:1"}]}]}
    errs = P.epic_problems(bad)
    assert any("phase 'PX'" in e for e in errs) and any("ke_hoach Z" in e for e in errs) and any("'foo:1' lạ" in e for e in errs)


def test_rpt004_tu_cap_nhat(tmp_path):                             # CT-015 (Andy tin #80): RPT-004 cũ -> đỏ; sinh lại -> sạch
    docs = {"FID-000": {"code": "FID-000", "kind": "FID", "version": "v0.1", "status": "DRAFT", "stale_s0": False}}
    pmap = {"ke_hoach": [{"id": "F0", "viec": "v", "trang_thai": "tiep", "ai": "C", "tiep_theo": "t"}],
            "phases": [{"id": "P1", "ten": "p"}],
            "epics": [{"id": "E2", "ten": "e", "phase": "P1", "ke_hoach": ["F0"], "cong": [{"tieu_chi": "c", "kiem": "fid:FID-000"}]}],
            "thu_tu": [{"n": 0, "ma": "EXP-000", "epic": "E2", "viec": "eda"}, {"n": 1, "ma": "FID-000", "epic": "E2", "viec": "thuoc"}]}
    block = P.build_plan_md(docs, pmap)
    assert "FID-000 v0.1 DRAFT" in block and "ALN-EXP-000" in block and "chưa có tệp" in block and "| F0 |" in block
    assert block.index("ALN-EXP-000") < block.index("ALN-FID-000")
    rd = tmp_path / "README.md"
    rd.write_text(f"# R\n{P.BEGIN}\ncũ\n{P.END}\n## tay\n", encoding="utf-8")
    assert P.sync_block(rd, block, "RPT-004", check=True) == ["RPT-004 khối tự động cũ — chạy python scripts/progress.py"]
    assert P.sync_block(rd, block, "RPT-004", check=False) == []
    assert P.sync_block(rd, block, "RPT-004", check=True) == [] and rd.read_text(encoding="utf-8").endswith("## tay\n")
    assert P.order_problems(pmap) == []
    pmap["epics"][0]["cong"].append({"tieu_chi": "d", "kiem": "exp:EXP-077"})
    pmap["thu_tu"] += [{"n": 2, "ma": "FID-000", "epic": "E9"}, {"n": 3, "ma": "FID-1"}]
    errs = P.order_problems(pmap)
    assert any("EXP-077 chưa có trong thu_tu" in e for e in errs) and any("FID-000 trùng" in e for e in errs)
    assert any("epic 'E9'" in e for e in errs) and any("'FID-1' sai dạng" in e for e in errs)
