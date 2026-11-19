#!/usr/bin/env python3
"""Kiem quy dinh tai lieu ALN (docs/iso/AIMS_MANUAL.md §9).
  python scripts/check_docs.py           -> 0 = sach, 1 = co vi pham
  python scripts/check_docs.py --index   -> sinh lai docs/records/INDEX.md roi kiem
Kiem: ten + header tung loai ho so (§4, §5); truy vet SRS <-> FID; docs/iso chi chua tai lieu nen (§1); thu muc con docs/records dung loai;
lien ket tuong doi khong hong; moi tep dang ky o §6 (khong mo coi); COPY_MANIFEST phu moi tep nguon; moi hinh fig/ duoc lien ket;
INDEX khop dia; khong ten cam."""
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ISO_ALLOWED = {"SRS.md", "SOFTWARE_ARCHITECTURE.md", "AIMS_MANUAL.md", "fig"}
LIVING = ["CLAUDE.md", "README.md", "PROJECT_STATUS.md", "docs/iso/SRS.md", "docs/iso/SOFTWARE_ARCHITECTURE.md", "docs/iso/AIMS_MANUAL.md"]
SOURCE_DIRS = ("source",)
VER = r"(_v\d+\.\d+)?"
CODED = {  # thu muc -> (mau ten, loai, can Truy vet)
    "docs/features": (re.compile(r"^ALN-FID-\d{3}_\d{8}_[A-Z0-9_]+\.md$"), "FID", True),
    "docs/records/decisions": (re.compile(rf"^ALN-DEC-\d{{3}}_\d{{8}}_[A-Z0-9_]+{VER}\.(md|docx|pdf)$"), "DEC", True),
    "docs/records/sessions": (re.compile(r"^ALN-SES-\d{8}-\d{2}\.md$"), "SES", False),
    "docs/records/daily": (re.compile(r"^ALN-DAY-\d{8}\.md$"), "DAY", False),
    "docs/records/meetings": (re.compile(r"^ALN-MOM-\d{8}-\d{2}\.md$"), "MOM", False),
    "docs/records/consultations": (re.compile(r"^ALN-CONS-\d{3}_\d{8}_[A-Z0-9_]+\.md$"), "CONS", False),
    "docs/records/datasets": (re.compile(r"^ALN-DS-\d{3}_\d{8}_[A-Z0-9_]+\.md$"), "DS", False),
    "docs/records/references": (re.compile(r"^ALN-REF-\d{3}_\d{8}_[A-Z0-9_]+\.md$"), "REF", False),
}
FOLDER_CODED = {  # ho so dang THU MUC (AIMS_MANUAL §13.1): thu muc -> (mau ten thu muc, loai)
    "experiments": (re.compile(r"^ALN-EXP-\d{3}_\d{8}_[A-Z0-9_]+$"), "EXP"),
    "docs/records/reports": (re.compile(r"^ALN-RPT-\d{3}_\d{8}_[A-Z0-9_]+$"), "RPT"),
}
RECORD_SUBDIRS = {"sessions", "daily", "reports", "decisions", "meetings", "consultations", "datasets", "references", "sent", "Andy_Note", "BO_CHOT", *SOURCE_DIRS}  # BO_CHOT: bo tai lieu chot QĐ 93 (Andy #727)
RECORD_ROOT_FILES = {"COPY_MANIFEST.md", "NAME_MAP.md", "INDEX.md", "SO_KE_THUA.md", "SO_NHIN_FOLD.jsonl"}  # SO_KE_THUA: code / ket qua chep tu LVL (QD 170) · SO_NHIN_FOLD: so dem luot nhin fold (QD 67, scripts/so_nhin.py)
EXP_THIEU_HINH_DA_BIET = {}                                       # CA-021: EXP-011 da ve bu (v1.1) — giu cho trong cho ngoai le co duyet
SKIP_NAMES = {".gitkeep", "FID_TEMPLATE.md", "CONS_TEMPLATE.md", "CONS_TONG_HOP_TEMPLATE.md", "DS_TEMPLATE.md", "REF_TEMPLATE.md", "EXP_TEMPLATE.md"}
GEN_HEAD_RE = re.compile(r"^ID: ALN-(DS|REF)-\d{3} \| Version: v\d+\.\d+ \| Status: (DRAFT|APPROVED|DONE|SUPERSEDED)\b.*\| Date: \d{4}-\d{2}-\d{2}")
HEAD_RE = re.compile(r"^ID: ALN-(FID|EXP|RPT|DEC)-\d{3} \| Version: v\d+\.\d+ \| Status: (DRAFT|APPROVED|DONE|SUPERSEDED)\b.*\| Date: \d{4}-\d{2}-\d{2}")
CONS_HEAD_RE = re.compile(r"^ID: ALN-CONS-\d{3} \| Version: v\d+\.\d+ \| Status: (DRAFT|APPROVED|DONE|SUPERSEDED)\b.*\| Date: \d{4}-\d{2}-\d{2}")
CONS_SECTIONS = ("## 2. Bảng đối chiếu", "## 3. Kết luận", "## 4. Không nhận")
# QĐ 20: tu CONS-005, muc 1 = phieu yeu cau du 6 muc con (AIMS_MANUAL §12 C2); CONS-001..004 lap truoc QĐ 20 giu "## 1. Câu hỏi"
CONS_REQ_FROM = 5
CONS_KIND_RE = re.compile(r"^Loại: (PHIẾU YÊU CẦU|TỔNG HỢP TƯ VẤN)\s*$", re.M)
# Andy Tin #199–#201: ten tep noi ro loai ngay sau ngay — REQUEST = phieu gui di, REPORT = tong hop sau tu van
CONS_NAME_TYPE_RE = re.compile(r"^ALN-CONS-\d{3}_\d{8}_CONSULTATION_(REQUEST|REPORT)_[A-Z0-9_]+\.md$")
CONS_KIND_NAME = {"PHIẾU YÊU CẦU": "REQUEST", "TỔNG HỢP TƯ VẤN": "REPORT"}
CONS_SUM_PARTS = ("## 1. Nguồn tư vấn", "## 2. Phân tích từng báo cáo", "## 3. So sánh", "## 4. Phương án tốt nhất",
                  "## 5. Không nhận", "## 6. Việc tiếp theo")
CONS_REQ_PARTS = ("## 1. Phiếu yêu cầu tư vấn", "Ai soạn:", "### 1.1 Mục đích", "### 1.2 Hiện trạng", "### 1.3 Vấn đề",
                  "### 1.4 Hướng chúng tôi đề xuất", "### 1.5 Kế hoạch thử nghiệm", "### 1.6 Câu hỏi", "Q1")
SIMPLE_HEAD_RE = re.compile(r"^ID: ALN-(SES-\d{8}-\d{2}|DAY-\d{8}|MOM-\d{8}-\d{2}) \| Date: \d{4}-\d{2}-\d{2}")
SRS_ID_RE = re.compile(r"\bSRS-[A-Z0-9]+-\d{3}\b")
FID_ID_RE = re.compile(r"\bALN-FID-\d{3}\b")
LINK_RE = re.compile(r"\]\(([^)#\s]+)(?:#[^)]*)?\)")
BANNED = re.compile(r"(?i)(master|final|synthesis|_new\b|copy)")


def _txt(p: Path) -> str:
    return p.read_text(encoding="utf-8-sig") if p.exists() else ""


def tracked_files(root: Path) -> list:
    """Tep git theo doi + tep moi chua ignore; khong co git -> quet thu muc (tru .git, data, models, experiments, cache)."""
    try:
        r = subprocess.run(["git", "-C", str(root), "ls-files", "--cached", "--others", "--exclude-standard"],
                           capture_output=True, text=True, encoding="utf-8", check=True)
        files = [l.strip() for l in r.stdout.splitlines() if l.strip()]
        if files:
            return sorted(f for f in files if (root / f).exists())
    except (OSError, subprocess.CalledProcessError):
        pass
    skip = {".git", "data", "models", "experiments", "__pycache__", ".pytest_cache"}
    return sorted(p.relative_to(root).as_posix() for p in root.rglob("*") if p.is_file() and not skip & set(p.relative_to(root).parts))


def registry(root: Path) -> list:
    """Duong dan dang ky o AIMS_MANUAL §6 (cot 1 cua bang). Muc khong co '/' trong cung o ke thua thu muc cua muc dau."""
    text = _txt(root / "docs/iso/AIMS_MANUAL.md")
    m = re.search(r"^## 6\..*?(?=^## 7\.)", text, flags=re.S | re.M)
    out = []
    for line in (m.group(0) if m else "").splitlines():
        if not line.startswith("| `"):
            continue
        cell = line.split("|")[1]
        items = re.findall(r"`([^`]+)`", cell)
        base = ""
        for it in items:
            it = it.strip()
            if "/" in it.rstrip("/"):
                base = it.rsplit("/", 1)[0] + "/" if not it.endswith("/") else it.rstrip("/").rsplit("/", 1)[0] + "/"
                out.append(it)
            elif base and not it.startswith("."):
                out.append(base + it)
            else:
                out.append(it)
    return out


def registered(rel: str, reg: list) -> bool:
    for r in reg:
        if r.endswith("/") and (rel.startswith(r) or rel.startswith(r.rstrip("/"))):
            return True
        if rel == r or rel.startswith(r.rstrip("/") + "/"):
            return True
    return False


MONTHLY = {"docs/records/sessions", "docs/records/daily"}   # ho so bat bien chia thu muc thang YYYY-MM (AIMS_MANUAL §4)
MONTH_RE = re.compile(r"^\d{4}-\d{2}$")


def _entries(root: Path, d: str) -> list:
    """Tep ho so trong thu muc loai d; loai MONTHLY thi lay trong cac thu muc thang."""
    base = root / d
    if not base.exists():
        return []
    if d in MONTHLY:
        return sorted(p for m in base.iterdir() if m.is_dir() for p in m.iterdir())
    return sorted(base.glob("*"))


def collect_coded(root: Path) -> list:
    """[(dir, path, kind, needs_trace)] cho moi ho so co ma (dung ten)."""
    out = []
    for d, (rx, kind, trace) in CODED.items():
        for p in _entries(root, d):
            if p.is_file() and p.name not in SKIP_NAMES and rx.match(p.name):
                out.append((d, p, kind, trace))
    return out


def collect_folders(root: Path) -> list:
    """[(dir, thu_muc, kind)] cho ho so dang thu muc (EXP, RPT) dung ten."""
    out = []
    for d, (rx, kind) in FOLDER_CODED.items():
        for p in sorted((root / d).glob("*")) if (root / d).exists() else []:
            if p.is_dir() and rx.match(p.name):
                out.append((d, p, kind))
    return out


def verdict(readme: str) -> str:
    """Ket luan muc 5 cua README thi nghiem: DAT / KHONG DAT / '' (chua co)."""
    m = re.search(r"^## 5\.[^\n]*\n(.*?)(?=^## |\Z)", readme, flags=re.S | re.M)   # chi lay THAN muc 5, bo dong tieu de mau
    body = m.group(1).upper() if m else ""
    if "KHÔNG ĐẠT" in body:
        return "KHÔNG ĐẠT"
    return "ĐẠT" if "ĐẠT" in body else ""


def build_index(root: Path) -> str:
    rel_base = root / "docs/records"
    items = [(kind, p, p.name) for _, p, kind, _ in collect_coded(root) if p.suffix == ".md"] + \
            [(kind, p / "README.md", p.name + "/") for _, p, kind in collect_folders(root)]
    rows = []
    for kind, p, label in items:
        text = _txt(p)
        lines = text.splitlines()
        title = lines[0].lstrip("# ").strip() if lines else ""
        head = lines[1] if len(lines) > 1 else ""
        ver = (re.search(r"Version: (v\d+\.\d+)", head) or [None, ""])[1]
        stat = (re.search(r"Status: (\w+)", head) or [None, ""])[1]
        date = (re.search(r"Date: (\d{4}-\d{2}-\d{2})", head) or [None, ""])[1]
        concl = (verdict(text) or "—") if kind == "EXP" else ""
        target = p.parent if p.name == "README.md" else p
        relp = target.relative_to(root).as_posix()
        rel = relp[len("docs/records/"):] if relp.startswith("docs/records/") else "../../" + relp
        rows.append(f"| {kind} | {title.replace('|', '/')} | {ver} | {stat} | {concl} | {date} | [{label}]({rel}) |")
    return ("# INDEX — chỉ mục hồ sơ ALN (TỰ SINH — không sửa tay)\n"
            "Sinh bằng `python scripts/check_docs.py --index` (docs/iso/AIMS_MANUAL.md §4, §9, §13). Số kế tiếp mỗi loại = số lớn nhất + 1. "
            "Cột Kết luận = sổ kết quả thí nghiệm (§13.1 E6).\n\n"
            "| Loại | Tiêu đề | Version | Status | Kết luận | Date | Tệp |\n|---|---|---|---|---|---|---|\n" + "\n".join(rows) + ("\n" if rows else ""))


def check(root: Path = ROOT) -> list:
    errs = []
    srs_text = _txt(root / "docs/iso/SRS.md")
    srs_ids = set(re.findall(r"^\| (SRS-[A-Z0-9]+-\d{3}) \|", srs_text, flags=re.M))
    if not srs_ids:
        errs.append("SRS: khong tim thay dong yeu cau nao (| SRS-… |)")

    iso = root / "docs/iso"
    for p in sorted(iso.iterdir()) if iso.exists() else []:
        if p.name not in ISO_ALLOWED:
            errs.append(f"docs/iso: tep khong thuoc bo tai lieu nen (AIMS_MANUAL §1): {p.name}")

    for d, (rx, kind, _) in CODED.items():
        for p in _entries(root, d):
            if p.is_file() and p.name not in SKIP_NAMES and not rx.match(p.name):
                errs.append(f"{d}: ten sai mau {kind} (AIMS_MANUAL §4–5): {p.name}")
        if d in MONTHLY and (root / d).exists():
            for p in sorted((root / d).iterdir()):
                if p.is_file() and p.name != ".gitkeep":
                    errs.append(f"{d}: tep phai nam trong thu muc thang YYYY-MM/: {p.name}")
                elif p.is_dir() and not MONTH_RE.match(p.name):
                    errs.append(f"{d}: thu muc thang sai mau YYYY-MM: {p.name}")
                elif p.is_dir():
                    for f in p.iterdir():
                        m8 = re.search(r"(\d{8})", f.name)
                        if m8 and f"{m8.group(1)[:4]}-{m8.group(1)[4:6]}" != p.name:
                            errs.append(f"{d}/{p.name}: {f.name} khong cung thang voi thu muc")
    rdir = root / "docs/records"
    for p in sorted(rdir.iterdir()) if rdir.exists() else []:
        if p.is_dir() and p.name not in RECORD_SUBDIRS:
            errs.append(f"docs/records: thu muc con khong thuoc loai §6: {p.name}")
        if p.is_file() and p.name not in RECORD_ROOT_FILES | {".gitkeep"}:
            errs.append(f"docs/records: tep khong duoc dat o goc records (dat vao thu muc loai): {p.name}")

    coded = collect_coded(root)
    fids = {p.name[:11] for d, p, kind, _ in coded if kind == "FID"}
    for d, p, kind, trace in coded:
        if p.suffix != ".md":
            continue
        lines = _txt(p).splitlines()
        if trace:
            if len(lines) < 2 or not HEAD_RE.match(lines[1]):
                errs.append(f"{p.name}: dong 2 phai la 'ID: ALN-{kind}-NNN | Version: vX.Y | Status: … | Date: YYYY-MM-DD'")
            if len(lines) < 3 or not lines[2].startswith("Truy vết:"):
                errs.append(f"{p.name}: dong 3 phai la 'Truy vết: SRS-…'")
                continue
            refs = SRS_ID_RE.findall(lines[2])
            if not refs:
                errs.append(f"{p.name}: 'Truy vết' khong co ma SRS nao")
            errs += [f"{p.name}: ma {r} khong co trong docs/iso/SRS.md" for r in refs if r not in srs_ids]
            if kind == "EXP" and not re.search(r"\bV[0-3]\b", _txt(p)):
                errs.append(f"{p.name}: bao cao thi nghiem phai ghi muc bang chung V0–V3 cho so lieu (AIMS_MANUAL §8 O01)")
        elif kind == "CONS":
            body = _txt(p)
            if len(lines) < 2 or not CONS_HEAD_RE.match(lines[1]):
                errs.append(f"{p.name}: dong 2 phai la 'ID: ALN-CONS-NNN | Version: vX.Y | Status: … | Date: YYYY-MM-DD'")
            kind_m = CONS_KIND_RE.search(body)
            name_m = CONS_NAME_TYPE_RE.match(p.name)
            if not name_m:
                errs.append(f"{p.name}: ten phai co '_CONSULTATION_REQUEST_' (phieu gui di) hoac '_CONSULTATION_REPORT_' (tong hop) ngay sau ngay (AIMS_MANUAL §5)")
            elif kind_m and name_m.group(1) != CONS_KIND_NAME[kind_m.group(1)]:
                errs.append(f"{p.name}: ten ghi {name_m.group(1)} nhung 'Loại: {kind_m.group(1)}' (phai la {CONS_KIND_NAME[kind_m.group(1)]})")
            if kind_m and kind_m.group(1) == "PHIẾU YÊU CẦU":
                errs += [f"{p.name}: phieu yeu cau thieu '{h}' (AIMS_MANUAL §12 C2, QĐ 20)" for h in CONS_REQ_PARTS if h not in body]
            elif kind_m:
                errs += [f"{p.name}: bao cao tong hop thieu '{h}' (AIMS_MANUAL §12 C3–C5, QĐ 20)" for h in CONS_SUM_PARTS if h not in body]
            elif int(p.name[9:12]) >= CONS_REQ_FROM:
                errs.append(f"{p.name}: thieu dong 'Loại: PHIẾU YÊU CẦU' hoac 'Loại: TỔNG HỢP TƯ VẤN' (QĐ 20)")
            else:  # CONS-001..004 lap truoc QĐ 20
                errs += [f"{p.name}: thieu muc '{h}' (AIMS_MANUAL §12)" for h in ("## 1. Câu hỏi",) + CONS_SECTIONS if h not in body]
            raw = p.parent / p.name[:12]
            # bao cao tong hop co the tro nguyen van nam o thu muc cua phieu (vd CONS-010 → `ALN-CONS-009/`)
            src_m = re.search(r"^Nguồn tư vấn:.*`(ALN-CONS-\d{3})/`", body, re.M)
            if src_m:
                raw = p.parent / src_m.group(1)
            need_raw = not (kind_m and kind_m.group(1) == "PHIẾU YÊU CẦU")
            if need_raw and "Status: DONE" in (lines[1] if len(lines) > 1 else "") and not (raw.is_dir() and any(raw.iterdir())):
                errs.append(f"{p.name}: DONE nhung thieu thu muc nguyen van {raw.name}/ (AIMS_MANUAL §12 C3)")
        elif kind in ("DS", "REF"):
            if len(lines) < 2 or not GEN_HEAD_RE.match(lines[1]):
                errs.append(f"{p.name}: dong 2 phai la 'ID: ALN-{kind}-NNN | Version: vX.Y | Status: … | Date: YYYY-MM-DD'")
        elif len(lines) < 2 or not SIMPLE_HEAD_RE.match(lines[1]):
            errs.append(f"{p.name}: dong 2 phai la 'ID: ALN-{kind}-… | Date: YYYY-MM-DD'")

    # ho so dang thu muc (§13.1): ten thu muc, README header + Truy vet, DONE -> RUN_INFO + ket luan, hinh duoc lien ket
    folders = collect_folders(root)
    for d, (rx, kind) in FOLDER_CODED.items():
        for p in sorted((root / d).glob("*")) if (root / d).exists() else []:
            if p.is_dir() and not rx.match(p.name):
                errs.append(f"{d}: thu muc sai mau ALN-{kind}-NNN_YYYYMMDD_TEN: {p.name}")
            if p.is_file() and p.name not in SKIP_NAMES:
                errs.append(f"{d}: chi chua thu muc theo ma (va mau): {p.name}")
    for d, p, kind in folders:
        readme = p / "README.md"
        text = _txt(readme)
        lines = text.splitlines()
        if not readme.exists():
            errs.append(f"{p.name}: thieu README.md")
            continue
        if len(lines) < 2 or not HEAD_RE.match(lines[1]) or not lines[1].startswith(f"ID: {p.name[:11]} "):
            errs.append(f"{p.name}/README.md: dong 2 phai la 'ID: {p.name[:11]} | Version: vX.Y | Status: … | Date: YYYY-MM-DD'")
        refs = SRS_ID_RE.findall(lines[2]) if len(lines) > 2 and lines[2].startswith("Truy vết:") else []
        if not refs:
            errs.append(f"{p.name}/README.md: dong 3 phai la 'Truy vết: SRS-…'")
        errs += [f"{p.name}/README.md: ma {r} khong co trong docs/iso/SRS.md" for r in refs if r not in srs_ids]
        if kind == "EXP" and len(lines) > 1 and "Status: DONE" in lines[1]:
            if not (p / "RUN_INFO.json").exists():
                errs.append(f"{p.name}: DONE nhung thieu RUN_INFO.json (chay bang scripts/run_exp.py — §13.1 E3)")
            if not verdict(text):
                errs.append(f"{p.name}: DONE nhung muc 5 chua ghi ket luan ĐẠT / KHÔNG ĐẠT (§13.1)")
            if not re.search(r"\bV[0-3]\b", text):
                errs.append(f"{p.name}: so lieu phai ghi muc V0–V3 (§13.1 E5, §8 O01)")
            # CA-021: hinh + danh gia nam TRONG thu muc EXP (E1, mau EXP_TEMPLATE §4 / §6) — mien tru hinh phai ghi ly do
            if not re.search(r"\]\(figs/[^)]+\)", text) and "Không có hình:" not in text and p.name[:11] not in EXP_THIEU_HINH_DA_BIET:
                errs.append(f"{p.name}: DONE nhung thieu hinh trong figs/ (link tu README) — hoac ghi 'Không có hình: <ly do>' (§13.1 E1, CA-021)")
            if not re.search(r"(?m)^## 6\. Đánh giá", text):
                errs.append(f"{p.name}: DONE nhung thieu muc 6 Đánh giá, bài học (EXP_TEMPLATE, E13, CA-021)")
        for f in sorted((p / "figs").glob("*")) if (p / "figs").exists() else []:
            if f"figs/{f.name}" not in text:
                errs.append(f"{p.name}: hinh figs/{f.name} khong duoc README lien ket (§13.1 E5)")

    for line in srs_text.splitlines():
        if line.startswith("| SRS-"):
            errs += [f"SRS: {line.split('|')[1].strip()} tro toi {f} nhung khong co tep FID" for f in FID_ID_RE.findall(line) if f not in fids]

    link_docs = LIVING + [p.relative_to(root).as_posix() for _, p, _, _ in coded if p.suffix == ".md"] + \
        [(p / "README.md").relative_to(root).as_posix() for _, p, _ in folders if (p / "README.md").exists()] + \
        [f"docs/records/{n}" for n in ("COPY_MANIFEST.md", "NAME_MAP.md", "INDEX.md")]
    for rel in link_docs:
        p = root / rel
        if not p.exists():
            errs.append(f"thieu tai lieu: {rel}")
            continue
        for m in LINK_RE.finditer(_txt(p)):
            target = m.group(1)
            if re.match(r"^[a-z]+:", target):
                continue
            if not (p.parent / target).exists():
                errs.append(f"{rel}: lien ket hong -> {target}")

    files = tracked_files(root)
    reg = registry(root)
    if not reg:
        errs.append("AIMS_MANUAL §6: khong doc duoc bang dang ky duong dan")
    else:
        errs += [f"tep mo coi (khong dang ky o AIMS_MANUAL §6): {f}" for f in files if not registered(f, reg)]

    manifest = _txt(root / "docs/records/COPY_MANIFEST.md")
    for f in files:
        parts = f.split("/")
        if len(parts) > 3 and parts[:2] == ["docs", "records"] and parts[2] in SOURCE_DIRS and f not in manifest:
            errs.append(f"tep nguon chua co dong trong COPY_MANIFEST: {f}")
    sad = _txt(root / "docs/iso/SOFTWARE_ARCHITECTURE.md")
    figdir = root / "docs/iso/fig"
    for p in sorted(figdir.glob("*")) if figdir.exists() else []:
        if f"fig/{p.name}" not in sad:
            errs.append(f"hinh khong duoc SOFTWARE_ARCHITECTURE lien ket: docs/iso/fig/{p.name}")

    idx = root / "docs/records/INDEX.md"
    if _txt(idx) != build_index(root):
        errs.append("docs/records/INDEX.md lech dia — chay: python scripts/check_docs.py --index")

    for f in files:
        parts = f.split("/")
        if len(parts) > 2 and parts[:2] == ["docs", "records"] and parts[2] in SOURCE_DIRS:
            continue
        name = parts[-1]
        if name in RECORD_ROOT_FILES:
            continue
        if BANNED.search(Path(name).stem):
            errs.append(f"ten cam (master/final/synthesis/new/copy): {f}")
    errs += so_cai_issues(root)
    errs += [f"so cai thieu su kien chinh: {x} — ghi muc SC-… NGAY (AIMS §11d L1, CA-018)" for x in so_cai_thieu(root)]
    errs += cam_dung_vi_pham(root)
    errs += stage0_gioi_han(root)
    if root == ROOT:                                # Sổ quy tắc gắn với repo thật + memory máy này
        errs += quy_tac_vi_pham()
    return errs


def quy_tac_vi_pham() -> list:
    """Tầng G (QĐ 393, RPT-056 §J dòng 6 — thiết kế N8 'mở rộng check_docs, không tạo công cụ thứ ba'): lỗi Sổ quy tắc ·
    vượt trần ngân sách · memory hỏng báo CHUNG một nơi với check_docs. Logic ở scripts/quy_tac.py (thư viện + bias audit)."""
    try:
        sys.path.insert(0, str(ROOT / "scripts"))
        import quy_tac as Q
        so = Q.doc_so()
        loi_ns, _ = Q.kiem_ngan_sach(so, Q.do_ngu_canh())
        mem = [x for x in Q.kiem_memory(so) if "chưa có trong Sổ" in x or "không tồn tại" in x or "không còn" in x]
        return [f"quy tac (tang G): {x}" for x in Q.kiem_truong(so) + loi_ns + mem]
    except Exception as e:  # noqa: BLE001
        return [f"quy tac (tang G): khong kiem duoc ({type(e).__name__}: {e})"]


# FID-013 v1.2 §3.3b-5 (QĐ 114 / 115, T5j): moi README EXP / bao cao RPT thuoc Stage 0 (dong `Stage: 0`) hoac EXP cham tren gold E3
# (config.yaml `cham_tren: gold_e3`) phai co muc "Gioi han gold E3" chua `CUNG_VIDEO_KHAC_KHUNG` — E3 cung luot quay voi pilot, khac cum khung.
STAGE0_RE = re.compile(r"^\**Stage:\**\s*0\b", re.M | re.I)
CHAM_E3_RE = re.compile(r"^\s*cham_tren:\s*gold_e3\b", re.M)


def stage0_gioi_han(root: Path = ROOT) -> list:
    errs = []
    for rd in sorted(list(root.glob("experiments/*/README.md")) + list(root.glob("docs/records/reports/*/README.md"))):
        body = _txt(rd)
        cfg = rd.parent / "config.yaml"
        if not (STAGE0_RE.search(body) or (cfg.exists() and CHAM_E3_RE.search(_txt(cfg)))):
            continue
        if "Giới hạn gold E3" not in body or "CUNG_VIDEO_KHAC_KHUNG" not in body:
            errs.append(f"{rd.relative_to(root).as_posix()}: bao cao Stage 0 / cham gold E3 thieu muc 'Giới hạn gold E3' + CUNG_VIDEO_KHAC_KHUNG "
                        "(FID-013 v1.2 §3.3b-5, QĐ 115)")
    return errs


# QĐ 92 (Andy #720): nhan + so LineVue v1.5 cua LVL bi KHOA — tai lieu lap luan / quyet dinh (configs/cam_dung.yaml `tep_kiem`)
# khong duoc trich; dong co `danh_dau` (vd "KHOÁ QĐ 92") la dong giai thich khoa, khong tinh.
def cam_dung_vi_pham(root: Path = ROOT) -> list:
    import yaml
    cfg_p = root / "configs" / "cam_dung.yaml"
    if not cfg_p.exists():
        return []
    cfg = yaml.safe_load(cfg_p.read_text(encoding="utf-8"))
    mau = re.compile("|".join(f"(?:{m})" for m in cfg["mau_cam"]))
    errs = []
    for item in cfg["tep_kiem"]:
        p = root / item["tep"]
        if not p.exists():
            errs.append(f"cam_dung: tep kiem khong ton tai: {item['tep']}")
            continue
        for i, line in enumerate(p.read_text(encoding="utf-8").splitlines(), 1):
            if item.get("den") and line.startswith(item["den"]):
                break
            m = mau.search(line)
            if m and cfg["danh_dau"] not in line:
                errs.append(f"cam_dung QĐ {cfg['qd']}: {item['tep']}:{i} trich '{m.group(0)}' (nhan LineVue v1.5 bi khoa)")
    return errs


# So cai du an (AIMS_MANUAL §11d L6, Andy Tin #161): thu muc hinh figs/SC-* phai duoc so cai nhac toi; link hinh / thu muc khong hong;
# moi muc SC-... co dong "Hinh:"
SO_CAI_DIR = "docs/records/Andy_Note/Main reports"   # AIMS §14.2: so cai = SO_CAI_<TEN>.md trong thu muc nay (khong gan ten du an)
SO_CAI_REL = SO_CAI_DIR + "/SO_CAI_AUTOLINE.md"        # giu ten cu cho test / tham chieu
SC_HEAD_RE = re.compile(r"^### (SC-\d{8}-\d{2})\b", re.M)
SC_LINK_RE = re.compile(r"\]\((figs/[^)\s]+)\)")


def so_cai_path(root: Path):
    """So cai duy nhat: SO_CAI_*.md trong Main reports, bo tep mau *TEMPLATE*. Khong co -> None; > 1 -> lay ten dau (check bao loi rieng)."""
    d = root / SO_CAI_DIR
    found = sorted(p for p in d.glob("SO_CAI_*.md") if "TEMPLATE" not in p.name) if d.exists() else []
    return found


def so_cai_issues(root: Path) -> list:
    found = so_cai_path(root)
    if not found:
        return []
    if len(found) > 1:
        return [f"so cai: co {len(found)} so ({', '.join(p.name for p in found)}) — chi duoc 1 so duy nhat (AIMS §14.2)"]
    p = found[0]
    text = p.read_text(encoding="utf-8")
    base = p.parent
    errs = []
    figs = base / "figs"
    for d in sorted(figs.glob("SC-*")) if figs.exists() else []:
        if d.is_dir() and f"figs/{d.name}/" not in text:
            errs.append(f"so cai: thu muc hinh {d.name} khong duoc nhac trong SO_CAI_AUTOLINE.md (AIMS §11d L4)")
    for link in sorted(set(SC_LINK_RE.findall(text))):
        if not (base / link.replace("%20", " ")).exists():
            errs.append(f"so cai: link hong {link} (AIMS §11d L6)")
    parts = SC_HEAD_RE.split(text)
    for i in range(1, len(parts), 2):
        body = re.split(r"\n#{2,3} ", parts[i + 1])[0]
        if "Hình:" not in body:
            errs.append(f"so cai: muc {parts[i]} thieu dong 'Hình:' (AIMS §11d L4)")
        if not re.search(r"!\[[^\]]*\]\(figs/", body):
            errs.append(f"so cai: muc {parts[i]} khong co hinh nhung nao — moi muc >= 1 hinh / bieu do (AIMS §11d L4, Andy Tin #163)")
    return errs


# So cai DU su kien chinh ngay khi phat sinh (AIMS §11d L1, Andy #414, CA-018). Moc: truoc moc la giai doan chua co luat / da ghi bu bang DAY.
QD_TU, CA_TU = 53, 16
QD_FILE_RE = re.compile(r"_aln_((?:qd\d+_?)+)")
QD_TEXT_RE = re.compile(r"QĐ\s*(\d+(?:\s*(?:,|–|-|/|và)\s*\d+)*)")
FID_HEAD_RE = re.compile(r"^ID: ALN-(FID-(\d{3})) \| Version: (v[\d.]+) \| Status: (\w+)", re.M)


def _qd_in(text: str) -> set:
    """So QĐ nhac trong so cai: 'QĐ 60' · 'QĐ 54, 55' · 'QĐ 56–59' (khoang)."""
    out = set()
    for grp in QD_TEXT_RE.findall(text):
        for part in re.split(r"\s*(?:,|/|và)\s*", grp):
            ab = [x for x in re.split(r"\s*[–-]\s*", part.strip()) if x]
            if len(ab) == 2:
                out.update(range(int(ab[0]), int(ab[1]) + 1))
            elif len(ab) == 1 and ab[0].isdigit():
                out.add(int(ab[0]))
    return out


# ---------------------------------------------------------------- QĐ 336 / 337: HAI BẢNG BẮT BUỘC (DATASET_TABLE + Sổ đặc tính)
HB_DATA, HB_SPEC = "DATASET_TABLE", "SO_DAC_TINH"
HB_TAI_LIEU = ("CLAUDE.md", "docs/iso/SRS.md", "docs/iso/SOFTWARE_ARCHITECTURE.md", "docs/iso/AIMS_MANUAL.md",
               "docs/records/reports/ALN-RPT-046_20261113_KE_HOACH_TRIEN_KHAI_SAU_TU_VAN_CONS066/ALN-RPT-046_KE_HOACH_CHUAN_v1.6.md",
               "docs/records/reports/ALN-RPT-046_20261113_KE_HOACH_TRIEN_KHAI_SAU_TU_VAN_CONS066/KE_HOACH_CHI_TIET_TASK_v0.2.md")
HB_FID_TU, HB_EXP_TU = 23, 134                   # FID / EXP từ số này trở đi phải link hai bảng (QĐ 337)
HB_TEN_CU = re.compile(r"(?<![A-Z_])(DESCRIPTIVE_ONLY|UNVALIDATED|OUT_OF_DOMAIN)(?![A-Z_])")   # bộ trạng thái cũ — dùng 7 bậc sổ
HB_LOADER_CU = re.compile(r"\b(nap_q4|nap_pilot|tv104)\b")


def _hb_doc_moi(root):
    fid = [p for p in (root / "docs/features").glob("ALN-FID-*.md") if int(p.name[8:11]) >= HB_FID_TU]
    exp = [p for p in (root / "experiments").glob("ALN-EXP-*") if p.is_dir() and int(p.name[8:11]) >= HB_EXP_TU]
    return fid, exp


def hai_bang_thieu(root: Path = ROOT) -> list:
    """QĐ 336 / 337: tài liệu kiến trúc + FID ≥ 023 + EXP ≥ 134 phải link DATASET_TABLE + Sổ đặc tính; không dùng tên trạng thái
    đặc tính cũ; script EXP mới không đọc nhãn thay thế / loader cũ; sổ đặc tính không cũ. Trả danh sách lỗi (rỗng = sạch)."""
    loi = []
    fid, exp = _hb_doc_moi(root)
    docs = [root / r for r in HB_TAI_LIEU] + fid + [d / "README.md" for d in exp]
    for p in docs:
        if not p.exists():
            continue
        t = _txt(p)
        thieu = [k for k in (HB_DATA, HB_SPEC) if k not in t]
        if thieu:
            loi.append(f"{p.relative_to(root).as_posix()}: thiếu link {' + '.join(thieu)}")
    code = list((root / "src/autoline").glob("*.py")) + [f for d in exp for f in d.glob("*.py")] + fid + [d / "README.md" for d in exp]
    for p in code:
        if not p.exists():
            continue
        for i, ln in enumerate(_txt(p).splitlines(), 1):
            if ln.lstrip().startswith("| v") or "bộ tên cũ" in ln or "Bộ tên cũ" in ln or "bỏ bộ" in ln.lower():
                continue                          # dòng lịch sử / dòng nói về việc bỏ tên cũ
            m = HB_TEN_CU.search(ln)
            if m:
                loi.append(f"{p.relative_to(root).as_posix()}:{i}: tên trạng thái cũ `{m.group(1)}` — dùng 7 bậc Sổ đặc tính (QĐ 337)")
    try:
        import yaml
        cu = [x["path"] for x in (yaml.safe_load(_txt(root / "configs/data_sources.yaml")) or {}).get("nhan_thay_the") or []]
    except Exception:                            # noqa: BLE001
        cu = []
    for f in (f for d in exp for f in d.glob("*.py")):
        t = _txt(f)
        for c in cu:
            if c in t:
                loi.append(f"{f.relative_to(root).as_posix()}: đọc tệp nhãn đã THAY THẾ {c} — đọc qua registry (AIMS D6)")
        if HB_LOADER_CU.search(t) and "data_sources.yaml" not in t:
            loi.append(f"{f.relative_to(root).as_posix()}: dùng loader EXP cũ, không đọc registry (AIMS D6, CA-052)")
    for d in exp:                                # QĐ 339 (AIMS E0): README EXP mới phải ghi đã tra kết quả cũ trước khi đề xuất chạy / tiêu tiền
        m = re.search(r"ALN-EXP-(\d+)", d.name)
        rd = d / "README.md"
        if m and int(m.group(1)) >= 136 and rd.exists() and "Kết quả cũ đã tra" not in _txt(rd):
            loi.append(f"{rd.relative_to(root).as_posix()}: thiếu mục \"Kết quả cũ đã tra\" (DATASET_TABLE sheet 9 + 11 · RPT / EXP cùng câu hỏi) — AIMS E0, QĐ 339")
    rpt_goc = root / "docs/records/reports"                # CA-054 (Andy Tin #2224 / #2227): RPT phân tích mới (≥ 051) cũng phải ghi đã tra
    if rpt_goc.exists():
        for d in rpt_goc.glob("ALN-RPT-*"):
            m = re.match(r"ALN-RPT-(\d+)", d.name)
            rd = d / "README.md"
            if m and int(m.group(1)) >= 51 and rd.exists() and "Kết quả cũ đã tra" not in _txt(rd):
                loi.append(f"{rd.relative_to(root).as_posix()}: thiếu mục \"Kết quả cũ đã tra\" (tra_cuu.py · RPT / EXP / QĐ cùng câu hỏi) — CA-054")
    so = root / "docs/records/references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx"
    if so.exists():
        t0 = so.stat().st_mtime + 1
        moi = [p for p in list((root / "configs/ref018_v3").glob("*.yaml")) + [root / "configs/chuan_v02_khoa.yaml"] if p.exists() and p.stat().st_mtime > t0]
        if moi:
            loi.append(f"Sổ đặc tính cũ hơn {', '.join(p.name for p in moi)} → python scripts/ref018_v3.py --excel")
    else:
        loi.append("thiếu Sổ đặc tính ALN-REF-018_V3_SO_DAC_TINH.xlsx")
    return loi


# Andy Tin #2214 "cập nhật khi thay đổi hệ thống SAD. làm ngay!" — QĐ mới nhất ở Version History SAD phải có mặt ở mọi tài liệu
# phải đồng bộ (AIMS §8.1b, danh sách 25 mục); Word kế hoạch không cũ hơn .md. Danh sách mục kiểm được bằng chữ:
SAD_DONG_BO = {
    "docs/iso/SRS.md": "SRS (yêu cầu + truy vết)",
    "docs/records/BO_CHOT/README.md": "BO_CHOT README (RPT-012)",
    "docs/records/BO_CHOT/ALN-CONS-040_20261102_CONSULTATION_REPORT_TONG_HOP_PIPELINE_MODEL_DATA_GOLD.md": "CONS-040 banner",
    "configs/bo_chot.yaml": "bo_chot.yaml",
    "CLAUDE.md": "CLAUDE.md",
    "CHANGELOG.md": "CHANGELOG",
    "PROJECT_STATUS.md": "PROJECT_STATUS",
    "docs/records/Andy_Note/Main reports/SO_CAI_AUTOLINE.md": "sổ cái",
    "docs/records/reports/ALN-RPT-008_20261031_QUY_TRINH_THEO_LUU_DO_VA_HIEN_TRANG/README.md": "ALN-RPT-008",
    "docs/records/reports/ALN-RPT-046_20261113_KE_HOACH_TRIEN_KHAI_SAU_TU_VAN_CONS066/KE_HOACH_CHI_TIET_TASK_v0.2.md": "TASK v0.2",
}
SAD_WORD = ("docs/records/reports/ALN-RPT-046_20261113_KE_HOACH_TRIEN_KHAI_SAU_TU_VAN_CONS066/ALN-RPT-046_KE_HOACH_CHUAN_v1.6",
            "docs/records/reports/ALN-RPT-046_20261113_KE_HOACH_TRIEN_KHAI_SAU_TU_VAN_CONS066/KE_HOACH_CHI_TIET_TASK_v0.2")


def sad_dong_bo_thieu(root: Path = ROOT) -> list:
    """QĐ mới nhất trong Version History của SOFTWARE_ARCHITECTURE.md (dòng `# vX …` đầu tiên) phải xuất hiện ở mọi tệp SAD_DONG_BO
    + dòng nhắc REMIND-LINE (AIMS); Word kế hoạch RPT-046 không cũ hơn bản .md. Trả danh sách lỗi (rỗng = sạch)."""
    sad = root / "docs/iso/SOFTWARE_ARCHITECTURE.md"
    if not sad.exists():
        return []
    qd = None
    for line in sad.read_text(encoding="utf-8").splitlines()[:40]:
        if re.match(r"#\s*v\d", line):
            m = re.search(r"QĐ (\d+)", line)
            qd = m.group(1) if m else None
            break
    loi = []
    if qd:
        for rel, ten in SAD_DONG_BO.items():
            p = root / rel
            if p.exists() and f"QĐ {qd}" not in p.read_text(encoding="utf-8"):
                loi.append(f"{ten} chưa có QĐ {qd} (SAD vừa đổi)")
        man = root / "docs/iso/AIMS_MANUAL.md"
        if man.exists():
            t = man.read_text(encoding="utf-8")
            m = re.search(r"<!-- REMIND-LINE-START -->(.*?)<!-- REMIND-LINE-END -->", t, re.S)
            if m and f"QĐ {qd}" not in m.group(1):
                loi.append(f"dòng nhắc REMIND-LINE chưa có QĐ {qd}")
    for goc in SAD_WORD:
        md, dx = root / (goc + ".md"), root / (goc + ".docx")
        if md.exists() and dx.exists() and dx.stat().st_mtime < md.stat().st_mtime:
            loi.append(f"Word {dx.name} cũ hơn .md → python scripts/md2docx.py")
    return loi


def so_cai_thieu(root: Path = ROOT) -> list:
    """Su kien chinh chua co trong so cai: QĐ AutoLine >= QD_TU · CA >= CA_TU · FID APPROVED / DONE ban hien hanh."""
    found = so_cai_path(root)
    if len(found) != 1:
        return []
    text = found[0].read_text(encoding="utf-8")
    out = []
    src = root / "docs/records/source"
    qd = sorted({int(n) for f in (src.glob("*.md") if src.exists() else []) for m in QD_FILE_RE.findall(f.name) for n in re.findall(r"\d+", m)})
    co = _qd_in(text)
    out += [f"QĐ {n}" for n in qd if n >= QD_TU and n not in co]
    st = _txt(root / "PROJECT_STATUS.md") if (root / "PROJECT_STATUS.md").exists() else ""
    sec = st.split("## SAI SÓT", 1)[1].split("\n## ", 1)[0] if "## SAI SÓT" in st else ""
    for ca, so in sorted(set(re.findall(r"^\| (CA-(\d{3})) \|", sec, re.M))):
        if int(so) >= CA_TU and ca not in text:
            out.append(ca)
    for f in sorted((root / "docs/features").glob("ALN-FID-*.md")) if (root / "docs/features").exists() else []:
        m = FID_HEAD_RE.search(f.read_text(encoding="utf-8"))
        if m and m.group(4) in ("APPROVED", "DONE") and f"{m.group(1)} {m.group(3)}" not in text and f"{m.group(2)} {m.group(3)}" not in text:
            out.append(f"{m.group(1)} {m.group(3)} {m.group(4)}")
    return out


import json  # noqa: E402

NEN = ROOT / "configs/check_docs_nen.json"


def muc_nen() -> set:
    """ALN-361 (Andy Tin #2546): vi phạm cũ đóng băng làm mức nền — không trả lỗi, chỉ đếm."""
    if not NEN.exists():
        return set()
    return set(json.loads(NEN.read_text(encoding="utf-8")).get("muc", []))


def tach_nen(errs: list) -> tuple[list, list]:
    nen = muc_nen()
    return [e for e in errs if e not in nen], [e for e in errs if e in nen]


def main(argv) -> int:
    if "--index" in argv:
        (ROOT / "docs/records/INDEX.md").write_text(build_index(ROOT), encoding="utf-8")
        print("da sinh docs/records/INDEX.md")
    errs = check()
    moi, cu = tach_nen(errs)
    if "--nen-gon" in argv and NEN.exists():                     # bỏ khỏi mức nền những vi phạm cũ đã được sửa
        d = json.loads(NEN.read_text(encoding="utf-8"))
        con = sorted(set(d.get("muc", [])) & set(errs))
        print(f"muc nen: {len(d.get('muc', []))} -> {len(con)} (da sua {len(d.get('muc', [])) - len(con)})")
        d["muc"], d["so"] = con, len(con)
        NEN.write_text(json.dumps(d, ensure_ascii=False, indent=0), encoding="utf-8")
    for e in (errs if "--tat-ca" in argv else moi):
        print("VI PHAM:", e)
    print(f"check_docs: {len(moi)} vi pham MOI · {len(cu)} cu dong bang (muc nen ALN-361, configs/check_docs_nen.json; --tat-ca de in het)")
    return 1 if moi else 0


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main(sys.argv[1:]))
