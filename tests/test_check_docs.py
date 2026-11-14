"""Quy dinh tai lieu ALN (docs/iso/AIMS_MANUAL.md §9): repo that phai sach; ban gia vi pham phai bi bat (canary — O09)."""
import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
_spec = importlib.util.spec_from_file_location("check_docs", ROOT / "scripts" / "check_docs.py")
cd = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(cd)

MANUAL = ("# m\n## 6. LƯU TRỮ\n| Đường dẫn | Ý nghĩa |\n|---|---|\n"
          "| `CLAUDE.md` | x |\n| `README.md` | x |\n| `PROJECT_STATUS.md` | x |\n"
          "| `docs/iso/SRS.md` · `SOFTWARE_ARCHITECTURE.md` · `AIMS_MANUAL.md` | x |\n"
          "| `docs/features/` | x |\n| `docs/records/sessions/` | x |\n| `docs/records/INDEX.md` · `COPY_MANIFEST.md` · `NAME_MAP.md` | x |\n"
          "## 7. TRUY VẾT\n")
GOOD_HEAD = "ID: ALN-FID-001 | Version: v0.1 | Status: DRAFT | Date: 2026-10-10"


def _mini(tmp_path):
    files = {"CLAUDE.md": "x", "README.md": "x", "PROJECT_STATUS.md": "x", "docs/iso/SOFTWARE_ARCHITECTURE.md": "x",
             "docs/iso/AIMS_MANUAL.md": MANUAL, "docs/records/COPY_MANIFEST.md": "x", "docs/records/NAME_MAP.md": "x",
             "docs/iso/SRS.md": "| SRS-CS-001 | yêu cầu | BO-01 | Must | — | — | chưa làm |\n"}
    for rel, text in files.items():
        (tmp_path / rel).parent.mkdir(parents=True, exist_ok=True)
        (tmp_path / rel).write_text(text, encoding="utf-8")
    (tmp_path / "docs/features").mkdir(parents=True, exist_ok=True)
    return tmp_path


def _finish(r):
    (r / "docs/records/INDEX.md").write_text(cd.build_index(r), encoding="utf-8")
    return cd.check(r)


def test_so_cai_canary(tmp_path):                               # AIMS §11d L6: thu muc hinh mo coi · link hong · thieu dong Hinh
    p = tmp_path / cd.SO_CAI_REL
    (p.parent / "figs" / "SC-20261030-01_A").mkdir(parents=True)
    (p.parent / "figs" / "SC-20261030-01_A" / "h.png").write_bytes(b"x")
    p.write_text("### SC-20261030-01 — a\nHình: [figs/SC-20261030-01_A/](figs/SC-20261030-01_A/)\n![h](figs/SC-20261030-01_A/h.png)\n", encoding="utf-8")
    assert cd.so_cai_issues(tmp_path) == []
    (p.parent / "figs" / "SC-20261030-02_B").mkdir()
    p.write_text(p.read_text(encoding="utf-8") + "### SC-20261030-03 — c\n![x](figs/SC-20261030-01_A/khong_co.png)\n", encoding="utf-8")
    e = " | ".join(cd.so_cai_issues(tmp_path))
    assert "SC-20261030-02_B" in e and "khong_co.png" in e and "SC-20261030-03 thieu" in e
    p.write_text("### SC-20261030-01 — a\nHình: không có\n", encoding="utf-8")       # muc khong co hinh nhung -> vi pham
    assert any("khong co hinh nhung" in x for x in cd.so_cai_issues(tmp_path))


def test_repo_clean():
    """QĐ 275: quy định hồ sơ chỉ cảnh báo, không làm test đỏ (Andy Tin #1362)."""
    loi = cd.check(ROOT)
    if loi:
        import warnings
        warnings.warn(f"check_docs CẢNH BÁO (QĐ 275, không chặn): {len(loi)} mục — {loi[:3]}")


def test_good_mini_repo_passes(tmp_path):
    r = _mini(tmp_path)
    (r / "docs/features/ALN-FID-001_20261010_X.md").write_text(f"# t\n{GOOD_HEAD}\nTruy vết: SRS-CS-001\n", encoding="utf-8")
    (r / "docs/records/sessions/2026-10").mkdir(parents=True)
    (r / "docs/records/sessions/2026-10/ALN-SES-20261010-01.md").write_text("# s\nID: ALN-SES-20261010-01 | Date: 2026-10-10\n", encoding="utf-8")
    assert _finish(r) == []


def test_bad_name_header_trace_caught(tmp_path):
    r = _mini(tmp_path)
    (r / "docs/features/fid1.md").write_text("x", encoding="utf-8")
    (r / "docs/features/ALN-FID-002_20261010_Y.md").write_text("# t\nID: sai\nTruy vết: SRS-CS-001\n", encoding="utf-8")
    (r / "docs/features/ALN-FID-003_20261010_Z.md").write_text(f"# t\n{GOOD_HEAD.replace('001', '003')}\nTruy vết: SRS-CS-999\n", encoding="utf-8")
    errs = " | ".join(_finish(r))
    assert "ten sai mau FID" in errs and "dong 2" in errs and "SRS-CS-999" in errs


def test_consultation_rules(tmp_path):
    r = _mini(tmp_path)
    (r / "docs/iso/AIMS_MANUAL.md").write_text(MANUAL.replace("| `docs/features/` | x |", "| `docs/features/` | x |\n| `docs/records/consultations/` | x |"), encoding="utf-8")
    c = r / "docs/records/consultations"
    c.mkdir(parents=True)
    head = "ID: ALN-CONS-001 | Version: v1.0 | Status: DONE | Date: 2026-10-12"
    (c / "ALN-CONS-001_20261012_GATE.md").write_text(f"# t\n{head}\n## 1. Câu hỏi\n## 2. Bảng đối chiếu\n", encoding="utf-8")
    errs = " | ".join(_finish(r))
    assert "_CONSULTATION_REQUEST_" in errs                                              # ten thieu loai
    (c / "ALN-CONS-001_20261012_GATE.md").rename(c / "ALN-CONS-001_20261012_CONSULTATION_REPORT_GATE.md")
    errs = " | ".join(_finish(r))
    assert "## 3. Kết luận" in errs and "thieu thu muc nguyen van" in errs              # thieu muc + DONE khong nguyen van
    (c / "ALN-CONS-001_20261012_CONSULTATION_REPORT_GATE.md").write_text(
        f"# t\n{head}\n## 1. Câu hỏi\n## 2. Bảng đối chiếu\n## 3. Kết luận\n## 4. Không nhận\n", encoding="utf-8")
    (c / "ALN-CONS-001").mkdir()
    (c / "ALN-CONS-001" / "gpt.md").write_text("nguyên văn", encoding="utf-8")
    assert _finish(r) == []
    # QĐ 20: tu CONS-005 phai ghi Loai; phieu yeu cau du 6 muc con; bao cao tong hop du 6 muc
    head5 = "ID: ALN-CONS-005 | Version: v0.1 | Status: DRAFT | Date: 2026-10-29"
    f5 = c / "ALN-CONS-005_20261029_CONSULTATION_REQUEST_SPLIT.md"
    f5.write_text(f"# t\n{head5}\n## 1. Câu hỏi\n- Q1 x\n", encoding="utf-8")
    assert "thieu dong 'Loại" in " | ".join(_finish(r))
    f5.write_text(f"# t\n{head5}\nLoại: PHIẾU YÊU CẦU\n## 1. Phiếu yêu cầu tư vấn\n- Q1 x\n", encoding="utf-8")
    errs = " | ".join(_finish(r))
    assert "### 1.5 Kế hoạch thử nghiệm" in errs and "Ai soạn:" in errs
    req = ("## 1. Phiếu yêu cầu tư vấn\nAi soạn: Claude\n### 1.1 Mục đích\n### 1.2 Hiện trạng\n### 1.3 Vấn đề\n"
           "### 1.4 Hướng chúng tôi đề xuất\n### 1.5 Kế hoạch thử nghiệm\n### 1.6 Câu hỏi\n- Q1 x\n")
    f5.write_text(f"# t\n{head5}\nLoại: PHIẾU YÊU CẦU\n{req}", encoding="utf-8")
    assert _finish(r) == []
    f6 = c / "ALN-CONS-006_20261029_CONSULTATION_REQUEST_SPLIT.md"
    head6 = "ID: ALN-CONS-006 | Version: v0.1 | Status: DRAFT | Date: 2026-10-29"
    f6.write_text(f"# t\n{head6}\nLoại: TỔNG HỢP TƯ VẤN\n## 1. Nguồn tư vấn\n", encoding="utf-8")
    errs = " | ".join(_finish(r))
    assert "## 4. Phương án tốt nhất" in errs and "ten ghi REQUEST" in errs              # ten lech Loai
    f6 = f6.rename(c / "ALN-CONS-006_20261029_CONSULTATION_REPORT_SPLIT.md")
    f6.write_text(f"# t\n{head6}\nLoại: TỔNG HỢP TƯ VẤN\n## 1. Nguồn tư vấn\n## 2. Phân tích từng báo cáo\n## 3. So sánh\n"
                  "## 4. Phương án tốt nhất\n## 5. Không nhận\n## 6. Việc tiếp theo\n", encoding="utf-8")
    assert _finish(r) == []
    # tong hop DONE: nguyen van o thu muc cua phieu, khai o dong "Nguồn tư vấn:"
    secs = "## 1. Nguồn tư vấn\n## 2. Phân tích từng báo cáo\n## 3. So sánh\n## 4. Phương án tốt nhất\n## 5. Không nhận\n## 6. Việc tiếp theo\n"
    f7 = c / "ALN-CONS-007_20261029_CONSULTATION_REPORT_SPLIT.md"
    head7 = "ID: ALN-CONS-007 | Version: v1.0 | Status: DONE | Date: 2026-10-29"
    f7.write_text(f"# t\n{head7}\nLoại: TỔNG HỢP TƯ VẤN\n{secs}", encoding="utf-8")
    assert "thieu thu muc nguyen van ALN-CONS-007/" in " | ".join(_finish(r))
    f7.write_text(f"# t\n{head7}\nLoại: TỔNG HỢP TƯ VẤN\nNguồn tư vấn: GPT — nguyên văn ở `ALN-CONS-001/`\n{secs}", encoding="utf-8")
    assert _finish(r) == []


def test_experiment_folder_rules(tmp_path):
    r = _mini(tmp_path)
    (r / "docs/iso/AIMS_MANUAL.md").write_text(MANUAL.replace("| `docs/features/` | x |", "| `docs/features/` | x |\n| `experiments/` | x |"), encoding="utf-8")
    e = r / "experiments" / "ALN-EXP-001_20261015_BENCH"
    (e / "figs").mkdir(parents=True)
    (e / "figs" / "a.png").write_bytes(b"x")
    head = "ID: ALN-EXP-001 | Version: v1.0 | Status: DONE | Date: 2026-10-15"
    (e / "README.md").write_text(f"# t\n{head}\nTruy vết: SRS-CS-001\n## 5. Kết luận: ĐẠT / KHÔNG ĐẠT\n\n## 6. x\n", encoding="utf-8")
    (r / "experiments" / "bad_name").mkdir()
    errs = " | ".join(_finish(r))
    assert "RUN_INFO" in errs and "chua ghi ket luan" in errs and "figs/a.png" in errs and "bad_name" in errs and "V0" in errs
    (r / "experiments" / "bad_name").rmdir()
    (e / "RUN_INFO.json").write_text("{}", encoding="utf-8")
    (e / "README.md").write_text(f"# t\n{head}\nTruy vết: SRS-CS-001\n![a](figs/a.png)\nF1 0,81 (V0)\n## 5. Kết luận: ĐẠT / KHÔNG ĐẠT\nKHÔNG ĐẠT — dưới ngưỡng.\n## 6. Đánh giá, bài học\n", encoding="utf-8")
    assert _finish(r) == []
    assert "| KHÔNG ĐẠT |" in (r / "docs/records/INDEX.md").read_text(encoding="utf-8")


def test_exp_done_can_hinh_va_danh_gia(tmp_path):                      # CA-021: EXP DONE thieu hinh trong figs/ hoac thieu §6 danh gia
    r = _mini(tmp_path)
    (r / "docs/iso/AIMS_MANUAL.md").write_text(MANUAL.replace("| `docs/features/` | x |", "| `docs/features/` | x |\n| `experiments/` | x |"), encoding="utf-8")
    e = r / "experiments" / "ALN-EXP-002_20261015_N"
    e.mkdir(parents=True)
    (e / "RUN_INFO.json").write_text("{}", encoding="utf-8")
    head = "ID: ALN-EXP-002 | Version: v1.0 | Status: DONE | Date: 2026-10-15"
    base = f"# t\n{head}\nTruy vết: SRS-CS-001\nF1 0,81 (V0)\n## 5. Kết luận: ĐẠT / KHÔNG ĐẠT\nĐẠT.\n"
    (e / "README.md").write_text(base + "## 6. Câu hỏi cho Andy\n", encoding="utf-8")
    errs = " | ".join(_finish(r))
    assert "thieu hinh trong figs/" in errs and "thieu muc 6 Đánh giá" in errs
    (e / "README.md").write_text(base + "Không có hình: phép đo một con số.\n## 6. Đánh giá, bài học\n", encoding="utf-8")
    assert _finish(r) == []                                             # mien tru phai ghi ly do trong README
    (e / "figs").mkdir()
    (e / "figs" / "b.png").write_bytes(b"x")
    (e / "README.md").write_text(base + "[b](figs/b.png)\n## 6. Đánh giá, bài học\n", encoding="utf-8")
    assert _finish(r) == []


def test_orphan_broken_link_missing_fid_stale_index(tmp_path):
    r = _mini(tmp_path)
    (r / "docs/iso/SRS.md").write_text("| SRS-CS-001 | y | BO-01 | Must | — | ALN-FID-007 | xong |\n[x](khong_co.md)\n", encoding="utf-8")
    (r / "scratch.txt").write_text("mo coi", encoding="utf-8")                     # tep khong dang ky
    (r / "docs/records/sessions/2026-10").mkdir(parents=True)
    errs = " | ".join(_finish(r))
    assert "ALN-FID-007" in errs and "lien ket hong" in errs and "mo coi" in errs and "scratch.txt" in errs
    (r / "docs/records/sessions/2026-10/ALN-SES-20261010-01.md").write_text("# s\nID: ALN-SES-20261010-01 | Date: 2026-10-10\n", encoding="utf-8")
    assert any("INDEX.md lech" in e for e in cd.check(r))                        # them ho so ma chua sinh lai INDEX


def test_session_must_be_in_matching_month_folder(tmp_path):            # canary: sai thu muc thang / dat o goc
    r = _mini(tmp_path)
    (r / "docs/records/sessions/2026-11").mkdir(parents=True)
    (r / "docs/records/sessions/2026-11/ALN-SES-20261010-01.md").write_text("# s\nID: ALN-SES-20261010-01 | Date: 2026-10-10\n", encoding="utf-8")
    (r / "docs/records/sessions/ALN-SES-20261011-01.md").write_text("# s\nID: ALN-SES-20261011-01 | Date: 2026-10-11\n", encoding="utf-8")
    errs = " | ".join(_finish(r))
    assert "khong cung thang" in errs and "thu muc thang YYYY-MM" in errs
