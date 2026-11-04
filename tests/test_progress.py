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


# --- Bảng quy trình từng bước (Andy 2026-10-31: bước → FID viết / duyệt / code / nghiệm thu → EXP chạy / đạt → bước kế) ---
def _qt_docs(tmp_path):
    (tmp_path / "src").mkdir()
    (tmp_path / "src" / "a.py").write_text("x", encoding="utf-8")
    return {"FID-001": {"code": "FID-001", "kind": "FID", "version": "v1.0", "status": "DONE", "code_files": ["src/a.py"], "stale_s0": False},
            "FID-002": {"code": "FID-002", "kind": "FID", "version": "v0.1", "status": "DRAFT", "code_files": ["src/a.py", "src/b.py"], "stale_s0": False},
            "EXP-001": {"code": "EXP-001", "kind": "EXP", "version": "v1.0", "status": "DONE", "ket_qua": "KHÔNG ĐẠT", "stale_s0": False},
            "EXP-002": {"code": "EXP-002", "kind": "EXP", "version": "v1.0", "status": "DONE", "ket_qua": "ĐẠT", "stale_s0": False}}


def _qt_map():
    return {"tang": [], "dang_lam": {"buoc": 2, "ma": "FID-002", "thieu": "t", "se_lam": "s"},
            "quy_trinh": [{"so": 1, "ten": "A", "james": "Slide 1 bước 1", "epic": "E1", "fid": ["FID-001"], "exp": ["EXP-002"]},
                          {"so": 2, "ten": "B", "james": "thêm", "epic": "E2", "fid": ["FID-002", "FID-099"], "exp": ["EXP-001"]},
                          {"so": 3, "ten": "C", "james": "thêm", "epic": "E3", "fid": [], "exp": [], "xong_tay": "9 bộ"},
                          {"so": 4, "ten": "D", "james": "thêm", "epic": "E4", "fid": ["FID-098"], "exp": []}]}


def test_qt_trang_thai_buoc(tmp_path):
    docs, pm = _qt_docs(tmp_path), _qt_map()
    st = {s["so"]: s["trang_thai"] for s in P.quy_trinh(docs, pm, tmp_path)}
    assert st == {1: "xong", 2: "dang", 3: "xong", 4: "chua"}          # 2: có FID DRAFT + FID chưa viết → chưa xong


def test_qt_o_fid_exp(tmp_path):
    docs, pm = _qt_docs(tmp_path), _qt_map()
    b2 = next(s for s in P.quy_trinh(docs, pm, tmp_path) if s["so"] == 2)
    f = {x["ma"]: x for x in b2["fid"]}
    assert f["FID-002"]["duyet"] == "chờ duyệt" and f["FID-002"]["code"] == (1, 2) and f["FID-002"]["nghiem_thu"] is False
    assert f["FID-099"]["viet"] is False and f["FID-099"]["duyet"] == "chưa viết"
    assert b2["exp"][0]["ket_qua"] == "KHÔNG ĐẠT"
    page = P.build_quy_trinh_html(docs, pm, tmp_path)
    assert "FID-099" in page and "chưa viết" in page and "KHÔNG ĐẠT" in page and "ĐANG LÀM" in page


def test_qt_thieu_ho_so():
    docs = {"FID-001": {"code": "FID-001", "kind": "FID", "stale_s0": False}, "EXP-005": {"code": "EXP-005", "kind": "EXP", "stale_s0": False}}
    pm = {"tang": [{"buoc": [{"id": "a", "fid": ["FID-001"], "exp": ["EXP-005"], "trang_thai": "ok"}]}],
          "dang_lam": {"buoc": 9}, "quy_trinh": [{"so": 1, "ten": "A", "fid": ["FID-001"], "exp": []}]}
    errs = P.problems(docs, pm)
    assert any("EXP-005: chưa có trong quy_trinh" in e for e in errs) and any("dang_lam: bước 9" in e for e in errs)


def test_qt_doc_lam_o_va_ket_luan(tmp_path):
    f = tmp_path / "ALN-FID-042_20261031_X.md"
    f.write_text("# ALN-FID-042 — X\nID: ALN-FID-042 | Version: v1.0 | Status: APPROVED | Date: 2026-10-31\n"
                 "Owner: A | Làm ở: `src/autoline/{a,b}.py` (mới) · `tests/test_a.py` (mục `taxonomy`) · đầu ra `projects/x/`\n", encoding="utf-8")
    assert P.read_doc(f, "FID")["code_files"] == ["src/autoline/a.py", "src/autoline/b.py", "tests/test_a.py"]
    d = tmp_path / "ALN-EXP-042_20261031_X"
    d.mkdir()
    (d / "README.md").write_text("# ALN-EXP-042 — X\nID: ALN-EXP-042 | Version: v1.0 | Status: DONE | Date: 2026-10-31\n"
                                 "## 5. Kết luận: ĐẠT / KHÔNG ĐẠT\n**INCONCLUSIVE** (T2)\n## 6. B\n", encoding="utf-8")
    assert P.read_doc(d / "README.md", "EXP")["ket_qua"] == "INCONCLUSIVE"


def test_qt_ban_cu_done_van_hieu_luc(tmp_path):                       # FID-001 v1.3 DRAFT, v1.2 DONE vẫn hiệu lực → không báo "chưa nghiệm thu"
    f = tmp_path / "ALN-FID-043_20261031_X.md"
    f.write_text("# ALN-FID-043 — X\nID: ALN-FID-043 | Version: v1.3 | Status: DRAFT (v1.2 DONE vẫn hiệu lực tới khi duyệt) | Date: 2026-10-31\n",
                 encoding="utf-8")
    d = P.read_doc(f, "FID")
    c = P._fid_cell("FID-043", {"FID-043": d}, tmp_path, {})
    assert c["nghiem_thu"] is True and "v1.2 DONE" in c["duyet"]


# --- Lưu đồ pipeline (ALN-REF-012, QĐ 54): làn theo slide James, ô theo bước, màu theo trạng thái ---
def test_qt_luu_do(tmp_path):
    docs, pm = _qt_docs(tmp_path), _qt_map()
    for s, lan in zip(pm["quy_trinh"], ["Cold start", "Cold start", "Chuẩn bị", "Stage 1"]):
        s["lan"], s["ngan"] = lan, "ô " + s["ten"]
    page = P.build_flow_html(docs, pm, tmp_path)
    assert page.index("Cold start") < page.index("Chuẩn bị") < page.index("Stage 1")      # làn theo thứ tự xuất hiện
    assert "ô A" in page and "flow-ok" in page and "flow-chua" in page and "flow-cur" in page


def test_qt_khop_backlog():
    """Bảng thứ tự trong backlog (thu_tu_chuan) phải trùng bước + việc của quy_trinh — một nguồn thứ tự (L7)."""
    import yaml
    pm = yaml.safe_load((ROOT / "configs" / "pipeline_map.yaml").read_text(encoding="utf-8"))
    bl = yaml.safe_load((ROOT / "configs" / "backlog.yaml").read_text(encoding="utf-8"))
    a = {s["so"]: sorted(s.get("viec", [])) for s in pm["quy_trinh"]}
    b = {s["buoc"]: sorted(s.get("viec", [])) for s in bl["thu_tu_chuan"]}
    assert a == b


# --- Lưu đồ gốc James đánh số J01… (Andy 2026-10-31: "đánh số ô thứ tự từng mục vào lưu đồ") ---
def _jmap():
    pm = _qt_map()
    pm["james_luu_do"] = [{"slide": "Slide 1", "o": [{"id": "J01", "ten": "1 · Define class"}, {"id": "J02", "ten": "2 · Build gold set"}]},
                          {"slide": "Slide 2", "o": [{"id": "J03", "ten": "Next batch"}]}]
    pm["quy_trinh"][0]["j"] = ["J01"]
    pm["quy_trinh"][1]["j"] = ["J02", "J03"]
    return pm


def test_james_danh_so(tmp_path):
    docs, pm = _qt_docs(tmp_path), _jmap()
    page = P.build_james_html(docs, pm, tmp_path)
    assert "J01" in page and "1 · Define class" in page and "→ bước 1" in page and "→ bước 2" in page
    assert page.index("Slide 1") < page.index("Slide 2")


def test_james_moi_o_phai_co_buoc():
    docs = {}
    pm = _jmap()
    pm["james_luu_do"][1]["o"].append({"id": "J04", "ten": "Train model v1"})
    pm["quy_trinh"][2]["j"] = ["J99"]
    errs = P.qt_problems(docs, pm)
    assert any("J04" in e and "chưa gắn bước" in e for e in errs) and any("J99" in e for e in errs)


def test_thu_nghiem_trang_thai_tinh_tu_readme():                # Andy phiên 19 #955: html kế hoạch thử nghiệm đã tới đâu — trạng thái từ README EXP, không gõ tay
    docs = {"EXP-901": {"status": "DONE", "title": "x"}, "EXP-902": {"status": "APPROVED", "title": "y"}}
    pm = {"thu_nghiem": {"tieu_de": "KH", "dang_lam": "B", "lan": [
        {"ten": "L1", "buoc": [{"ma": "A", "ten": "a", "exp": "EXP-901", "ket_qua": "GIÚP"},
                               {"ma": "B", "ten": "b", "exp": "EXP-902"},
                               {"ma": "C", "ten": "c", "exp": "EXP-903"},
                               {"ma": "D", "ten": "d", "trang_thai": "xong"}]}]}}
    page = P.build_thu_nghiem_html(docs, pm)
    assert page.count('"fbox flow-xong') == 2 and page.count('"fbox flow-dang') == 1 and page.count('"fbox flow-chua') == 1
    assert "flow-dang flow-cur" in page and "GIÚP" in page and "KH" in page
    assert P.build_thu_nghiem_html(docs, {}) == ""
