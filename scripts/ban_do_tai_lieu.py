"""Sinh docs/records/Andy_Note/BAN_DO_TAI_LIEU_HE_THONG.md — bản đồ file nguồn + hệ thống phải luôn cập nhật (Andy Tin #1694 / #1695).

Mỗi dòng: lớp · tên · đường dẫn (link bấm được + đường dẫn đầy đủ) · vai trò · phiên bản / trạng thái (đọc dòng 1–2 của tệp) · có tồn tại không.
Tự sinh lại trong `scripts/progress.py` (hook SessionStart + sau mỗi thay đổi) → link luôn mới (Andy Tin #1696).
Tệp có số phiên bản trong tên: viết `*` ở chỗ phiên bản (vd `KE_HOACH_CHUAN_v*.md`) → tự chọn bản số lớn nhất.
Kiểm: `python scripts/ban_do_tai_lieu.py --check` (test `tests/test_ban_do_tai_lieu.py`).
"""
import os
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "docs/records/Andy_Note/BAN_DO_TAI_LIEU_HE_THONG.md"
RPT046 = "docs/records/reports/ALN-RPT-046_20261113_KE_HOACH_TRIEN_KHAI_SAU_TU_VAN_CONS066"

LOP = [
    ("1 · Nguồn yêu cầu", "gốc mọi yêu cầu — chỉ lời Andy + 3 slide James", [
        ("Thư mục nguồn (QĐ + lời Andy)", "docs/records/source", "mọi QĐ nguyên văn; thiết kế chỉ dựa vào đây"),
        ("3 slide James", "docs/records/source/20261009_james_slides", "đề bài gốc (cold start · Stage 1 · Stage 2)"),
        ("QĐ 319 kiến trúc đích", "docs/records/source/20261114_andy_aln_qd319_duyet_kien_truc_dich.md", "duyệt kiến trúc"),
        ("QĐ 322 Gold là cổng chấm", "docs/records/source/20261115_andy_aln_qd322_gold_la_cong_khong_la_dieu_kien_bat_dau.md", "Gold giữ chỗ video, vẽ ô 28a"),
        ("QĐ 324 chuẩn = đặc tả", "docs/records/source/20261115_andy_aln_qd324_chuan_la_dac_ta_khong_la_hydro.md", "chuẩn = cây lớp + đặc tả; Hydro không là chuẩn"),
        ("QĐ 325 G1–G3 · ô 54 · ô 15a", "docs/records/source/20261115_andy_aln_qd325_gold_tro_giup_ban_giao_o_rag.md", "Gold có trợ giúp · bàn giao · RAG chưa bật"),
    ]),
    ("2 · Kiến trúc (tệp 0 bộ FINAL — thắng mọi tài liệu cũ)", "hệ thống làm gì, làm thế nào", [
        ("Lưu đồ kiến trúc đích (ảnh)", "docs/records/Andy_Note/KIEN_TRUC_DICH_QD319.png", "54 ô + 02a / 02b / 15a / 28a / 35a / K0"),
        ("Lưu đồ kiến trúc đích (nguồn mermaid)", "docs/records/Andy_Note/KIEN_TRUC_DICH_QD319.mmd", "sửa ở đây rồi vẽ lại ảnh; dòng đầu ghi phiên bản"),
        ("SOFTWARE_ARCHITECTURE (kiến trúc phần mềm)", "docs/iso/SOFTWARE_ARCHITECTURE.md", "THẾ NÀO — ISO/IEC/IEEE 42010 + 1016"),
        ("SRS (yêu cầu hệ thống)", "docs/iso/SRS.md", "CÁI GÌ — ISO/IEC/IEEE 29148; nhóm KT = kiến trúc đích"),
    ]),
    ("3 · Đặc tả (chuẩn chung người + máy)", "lớp gì, đo thế nào, dùng đặc tính vào việc gì", [
        ("Cây lớp AutoLine", "configs/taxonomy/canonical_classes_v0.1.yaml", "8 lớp + OTHER; taxonomy 1.1.0"),
        ("Ánh xạ tên nguồn → lớp", "configs/taxonomy/source_class_mapping_v0.1.yaml", "7 lớp Hydro / tên GPT → cây lớp"),
        ("REF-018 V3 đặc tả (máy đọc)", "configs/ref018_v3", "Phần A định nghĩa · B vẽ · C máy đo · D quyết định"),
        ("REF-018 V3 (báo cáo người đọc)", f"{RPT046}/V2_REF018_V3/README.md", "giải thích V3"),
        ("Annotation Spec V4 — README EXP-113", "experiments/ALN-EXP-113_20261113_EXP_A_QUY_CHUAN_VE_BOX/README.md", "quy chuẩn vẽ box (G1–G3 sẽ ghi vào đây)"),
        ("Class Card LineVue REF-017", "docs/records/references/ALN-REF-017_20261108_CLASS_CARD_LINEVUE_V0.md", "định nghĩa + ảnh mẫu cho người"),
        ("Bảng mức tự động theo lớp (cong_lop.yaml)", "configs/cong_lop.yaml", "L1 / L2 / L3 từng lớp — CHƯA TẠO (FID-026)"),
    ]),
    ("4 · Kế hoạch triển khai", "làm gì, thứ tự nào", [
        ("Kế hoạch chuẩn RPT-046", f"{RPT046}/ALN-RPT-046_KE_HOACH_CHUAN_v*.md", "V1–V19 · giai đoạn 1–5 · §4a kiến trúc (tự chọn bản mới nhất) — v1.5 chưa theo QĐ 320–325, cần v1.6"),
        ("Kế hoạch chi tiết theo task", f"{RPT046}/KE_HOACH_CHI_TIET_TASK_v*.md", "T01–T27 (tự chọn bản mới nhất) — v0.1 DRAFT, cần v0.2 (ALN-324)"),
        ("Bản đồ bước pipeline", "configs/pipeline_map.yaml", "bước · FID / EXP · dang_lam (sửa tay)"),
        ("Backlog việc ALN", "configs/backlog.yaml", "mã ALN-nnn · trạng thái · DoD"),
        ("Trang kế hoạch (máy sinh)", "docs/records/Andy_Note/Main reports/pipeline.html", "xem trạng thái; sinh bằng scripts/progress.py"),
    ]),
    ("5 · Điều hành (giữ Claude đi đúng đường)", "nhắc, ghi, kiểm", [
        ("CLAUDE.md", "CLAUDE.md", "hợp đồng vận hành Claude đọc mỗi phiên — 10 phần, thứ bậc thẩm quyền, bảng nguồn sự thật (Andy Tin #2420)"),
        ("MASTER EXECUTION DIRECTIVE", "docs/operations/MASTER_EXECUTION_DIRECTIVE.md", "chỉ thị điều hành cấp cao, nguyên văn Andy (Tin #2407)"),
        ("Bảng tiến độ V1–V19 + release checklist", "docs/operations/TIEN_DO_V1_V19.md", "nguồn DUY NHẤT Bảng A (Andy D4, Tin #2420)"),
        ("PROJECT_STATUS", "PROJECT_STATUS.md", "WORKING_ON · hàng đợi phiên · quyết định · sai sót"),
        ("AIMS (sổ tay quản lý)", "docs/iso/AIMS_MANUAL.md", "quy trình · hồ sơ · 5 lớp kiểm soát AI K1–K5"),
        ("Bộ FINAL — mục lục RPT-012", "docs/records/BO_CHOT/README.md", "thứ bậc văn bản; tệp 0 = kiến trúc đích"),
        ("Bộ FINAL — danh sách máy kiểm", "configs/bo_chot.yaml", "test_bo_chot đỏ khi lệch"),
        ("CONS-040 (thiết kế cũ, còn hiệu lực một phần)", "docs/records/BO_CHOT/ALN-CONS-040_20261102_CONSULTATION_REPORT_TONG_HOP_PIPELINE_MODEL_DATA_GOLD.md", "A1 / A3–A6 hết hiệu lực (QĐ 324)"),
        ("Sổ cái dự án", "docs/records/Andy_Note/Main reports/SO_CAI_AUTOLINE.md", "mỗi sự kiện chính 1 mục + hình"),
        ("Bối cảnh gửi AI tư vấn REF-013", "docs/records/references/ALN-REF-013_20261101_BOI_CANH_DU_AN_CHO_AI_TU_VAN.md", "dán cho AI mới trước khi hỏi"),
        ("Rà chéo kiến trúc ↔ ISO RPT-047", "docs/records/reports/ALN-RPT-047_20261115_RA_CHEO_KIEN_TRUC_ISO_QD319/README.md", "báo cáo một lần: lệch gì, đã sửa gì (§00)"),
        ("Tranh luận Andy ↔ Claude RPT-038 §9b", "docs/records/reports/ALN-RPT-038_20261111_TONG_KET_PHIEN36_VA_KE_HOACH/README.md", "dòng T1…T39"),
    ]),
    ("6 · Thực thi", "từng việc cụ thể", [
        ("FID cổng VLM (FID-026)", "docs/features/ALN-FID-026_20261115_CONG_VLM_GOI_TEN.md", "DRAFT chờ duyệt (ALN-325)"),
        ("Thư mục FID", "docs/features", "thiết kế từng phần; FID-022…025 chưa viết"),
        ("README EXP-123 RAG vết dài mảnh", "experiments/ALN-EXP-123_20261115_RAG_VET_DAI_MANH/README.md", "DRAFT chờ duyệt"),
        ("README EXP-121 Qwen + class card", "experiments/ALN-EXP-121_20261114_GOI_LOP_ZERO_SHOT_CLASS_CARD/README.md", "DRAFT chờ duyệt"),
        ("Cấu hình nháp đang vận hành (nháp B)", "configs/stage1_nhap.yaml", "RF 1 lớp + top-7, GPT tắt — hệ chạy thật hôm nay"),
        ("Code", "src/autoline", "module theo tầng (SOFTWARE_ARCHITECTURE §2)"),
        ("Test", "tests", "pytest — gồm test_bo_chot, test_leak_guard"),
    ]),
]


def _phien_ban(p: Path) -> str:
    if p.is_dir():
        return f"thư mục · {sum(1 for _ in p.iterdir())} mục"
    if p.suffix.lower() not in (".md", ".yaml", ".mmd"):
        return "tệp"
    try:
        lines = p.read_text(encoding="utf-8").splitlines()[:4]
    except Exception:
        return "—"
    txt = " ".join(lines)
    m = re.search(r"\bv(\d+\.\d+[a-z]?)\b", txt)
    s = re.search(r"Status:\s*([A-ZĐ][^|*]{0,40})", txt)
    out = []
    if m:
        out.append("v" + m.group(1))
    if s:
        out.append(s.group(1).strip())
    return " · ".join(out) or "—"


def _ver_key(path: Path):
    m = re.search(r"_v(\d+(?:\.\d+)*)", path.name)
    return tuple(int(x) for x in m.group(1).split(".")) if m else (0,)


def resolve(rel: str) -> Path:
    """`*` trong tên = phiên bản → chọn tệp số phiên bản lớn nhất (chỉ .md, bỏ .docx)."""
    if "*" not in rel:
        return ROOT / rel
    cands = sorted((ROOT / Path(rel).parent).glob(Path(rel).name), key=_ver_key)
    return cands[-1] if cands else ROOT / rel.replace("*", "?")


def build():
    rows = []
    thieu = []
    for lop, y, items in LOP:
        rows.append(f"\n## {lop}\n*{y}*\n\n| Tên | Mở | Đường dẫn đầy đủ | Vai trò | Phiên bản / trạng thái |\n|---|---|---|---|---|")
        for ten, rel, vai in items:
            p = resolve(rel)
            link = os.path.relpath(p, OUT.parent).replace(os.sep, "/").replace(" ", "%20")
            if p.exists():
                pb = _phien_ban(p)
                mo = f"[mở]({link})"
            else:
                pb = "❌ CHƯA CÓ"
                mo = "—"
                thieu.append(rel)
            rows.append(f"| {ten} | {mo} | `{p}` | {vai} | {pb} |")
    head = ("# Bản đồ tài liệu hệ thống AutoLine — file nguồn + file phải luôn cập nhật\n"
            "**Máy tự sinh — không sửa tay.** Sinh lại mỗi lần mở phiên và sau mỗi thay đổi (`scripts/progress.py` gọi `scripts/ban_do_tai_lieu.py`); tệp có phiên bản trong tên tự trỏ bản mới nhất · Andy Tin #1694–#1696\n\n"
            "**Luật:** đổi lớp trên → sửa các lớp dưới **cùng lượt** (bộ FINAL luật 8). Thứ tự đọc: **2 Kiến trúc → 4 Kế hoạch → trạng thái (pipeline.html + PROJECT_STATUS)**. "
            "Chỗ mâu thuẫn: lớp số nhỏ thắng (1 > 2 > 3 …); trong lớp 2, tệp 0 kiến trúc đích thắng CONS-040 (QĐ 324).\n")
    tail = "\n\n## Kiểm tra\n" + ("Mọi đường dẫn đều có thật." if not thieu else "Chưa có: " + " · ".join(f"`{t}`" for t in thieu) + " (đã biết, xem cột trạng thái).") + "\n"
    return head + "\n".join(rows) + tail, thieu


def main(check=False, quiet=False):
    text, thieu = build()
    old = OUT.read_text(encoding="utf-8") if OUT.exists() else ""
    if check:
        return old == text
    if old != text:
        OUT.write_text(text, encoding="utf-8", newline="\n")
    if not quiet:
        print("ban_do_tai_lieu:", OUT.name, "· chua co:", thieu)
    return True


if __name__ == "__main__":
    import sys
    if "--check" in sys.argv:
        ok = main(check=True)
        print("ban_do_tai_lieu:", "moi" if ok else "CU — chay lai python scripts/ban_do_tai_lieu.py")
        sys.exit(0 if ok else 1)
    main()
