"""Manifest anh khach (ALN-FID-005 v1.3 §3.3, dot 3a-2): quet thu muc -> dong co hash + nhom ung vien, kiem usage, ghi nguyen tu.
`parse_name`, `dhash`, `summary`, `near_duplicates`, `build` chep tu LVL `lvl/manifest.py` (nguon + sha: docs/records/SO_KE_THUA.md); doc byte mot lan viet moi.
Khong chep splitter_images, train_roles, ad_fit_images (FID-002), physical_units (khong gop don vi vat ly vi trung noi dung).
linevue_cluster_id = GIAO THUC gom cum LineVue (30 khung), khong phai luat vat ly; physical_unit_id khong dat o day.
Vai tro (role) tach voi quyen dung (usage, AIMS §13.2 D2). Lich su doc gold thuoc leak_guard.
Doc dinh dang leak_guard.load_manifest doc duoc (kind raw_inventory).
@req SRS-P1-003 SRS-CS-006 SRS-CS-003 SRS-DATA-015"""
import hashlib
import io
import json
import os
import re
import time
import uuid
from collections import Counter, defaultdict
from pathlib import Path

from PIL import Image

from . import leak_guard

MANIFEST_VERSION = "autoline.manifest 1.0"
GAP_FRAMES = 30            # giao thuc LineVue: khoang cach khung > 30 -> cum moi
NEAR_DUP_BITS = 4          # dHash 64 bit, Hamming <= 4 -> cap gan trung (chi ghi, khong chan)
USAGE = ("define_class", "gold", "train_candidate", "eval_only", "reference")     # AIMS §13.2 D2, ten chuan duy nhat
ROLES = ("development", "evaluation", "gold", "reference")                        # vai tro theo du an, khong phai quyen dung
SUFFIXES = {".jpg", ".jpeg", ".png"}

_NEW = re.compile(r"^val_(anomaly|normal)_new_inspection_(\d+)_(.+?)_f(\d+)_(\d+)$")
_OLD_VIDEO = re.compile(r"^val_(anomaly|normal)_old_old_video_(\d+)_.*_win_(\d{8})_.*_(unspecified|[a-z_]+?)_f(\d+)_(\d+)$")
_OLD_FOLDER = re.compile(r"^val_(anomaly|normal)_old_old_defect_folder_(.+?)_idx(\d+)_(\d+)$")
_VIDEO = re.compile(r"^(?:val|train|test)?_?(?:anomaly|normal|good)_(.+?)_(?:unspecified|f\d)")     # cung luat scripts/leak_guard_inventory.py


class ManifestError(ValueError):
    """Manifest sai hop dong: dung, khong ghi."""


def parse_name(stem: str) -> dict:
    """Ten tep LineVue -> nhan anh, nguon, luot, loai loi ghi san, so khung. Khong khop mau -> source = 'unparsed'."""
    m = _NEW.match(stem)
    if m:
        lab, run, dtype, frame, idx = m.groups()
        return {"label": "anomaly" if lab == "anomaly" else "good", "source": "new_inspection", "run": f"inspection_{run}",
                "defect_type": dtype, "frame": int(frame), "idx": int(idx)}
    m = _OLD_VIDEO.match(stem)
    if m:
        lab, vid, date, dtype, frame, idx = m.groups()
        return {"label": "anomaly" if lab == "anomaly" else "good", "source": "old_video", "run": f"old_video_{vid}_{date}",
                "defect_type": dtype, "frame": int(frame), "idx": int(idx)}
    m = _OLD_FOLDER.match(stem)
    if m:
        lab, dtype, idx, _ = m.groups()
        return {"label": "anomaly" if lab == "anomaly" else "good", "source": "old_defect_folder", "run": "",
                "defect_type": dtype, "frame": None, "idx": int(idx)}
    return {"label": "", "source": "unparsed", "run": "", "defect_type": "", "frame": None, "idx": None}


def source_video(stem: str):
    """Video goc tinh tu ten tep, cung luat voi so gold; khong nhan dang -> None."""
    m = _VIDEO.match(stem)
    return m.group(1).replace("_cable_deform", "") if m else None


def dhash(im, size: int = 8) -> str:
    """dHash 64 bit tren anh PIL da mo: anh xam (size+1) x size, so sanh diem ke ben."""
    px = im.convert("L").resize((size + 1, size), Image.Resampling.LANCZOS).tobytes()
    bits = 0
    for r in range(size):
        for c in range(size):
            bits = (bits << 1) | (px[r * (size + 1) + c] > px[r * (size + 1) + c + 1])
    return f"{bits:0{size * size // 4}x}"


def assign_linevue_clusters(rows: list, gap: int = GAP_FRAMES) -> None:
    """Giao thuc gom cum LineVue, gan tai cho linevue_cluster_id + independence_status. Cum ung vien = (luot, nhan anh, khung cach nhau <= gap).
    Anh khong luot / khung: moi anh mot cum, status 'unknown'. Ten khong nhan dang: cum None, status 'unparsed'. Khong dung physical_unit_id."""
    by_key = defaultdict(list)
    for r in rows:
        if r["source"] == "unparsed":
            r["no_run_frame"], r["linevue_cluster_id"], r["independence_status"] = True, None, "unparsed"
        elif r["run"] and r["frame"] is not None:
            r["no_run_frame"] = False
            by_key[(r["run"], r["label"])].append(r)
        else:
            r["run"] = r["run"] or r["source"]
            r["no_run_frame"] = True
            r["linevue_cluster_id"] = f"{r['run']}:{r['image_id']}"
            r["independence_status"] = "unknown"
    for (run, label), rs in sorted(by_key.items()):
        rs.sort(key=lambda r: (r["frame"], r["image_id"]))
        k, prev = 0, None
        for r in rs:
            if prev is not None and r["frame"] - prev > gap:
                k += 1
            prev = r["frame"]
            r["linevue_cluster_id"] = f"{run}:{'a' if label == 'anomaly' else 'g'}{k:03d}"
            r["independence_status"] = "estimated"


def exact_duplicates(rows: list) -> list:
    """Nhom image_id cung image_content_id (>= 2 anh). Chi ghi quan he, khong gop physical_unit_id."""
    by = defaultdict(list)
    for r in rows:
        by[r["image_content_id"]].append(r["image_id"])
    return sorted(sorted(v) for v in by.values() if len(v) > 1)


def near_duplicates(rows: list, bits: int = NEAR_DUP_BITS) -> list:
    """Cap anh gan trung (Hamming dHash <= bits) thuoc HAI cum khac nhau. Chi ghi, khong chan."""
    vals = [(int(r["dhash"], 16), r) for r in rows if r.get("dhash")]
    out = []
    for i in range(len(vals)):
        a, ra = vals[i]
        for j in range(i + 1, len(vals)):
            b, rb = vals[j]
            if ra["linevue_cluster_id"] != rb["linevue_cluster_id"] and (a ^ b).bit_count() <= bits:
                out.append([ra["image_id"], rb["image_id"], (a ^ b).bit_count()])
    return out


def summary(rows: list) -> dict:
    groups = defaultdict(set)
    for r in rows:
        if r["linevue_cluster_id"] is not None:
            groups[(r["label"], r["independence_status"])].add(r["linevue_cluster_id"])
    sha = Counter(r["image_content_id"] for r in rows)
    unparsed = sorted(r["image_id"] for r in rows if r["source"] == "unparsed")
    return {"images": len(rows),
            "by_label": dict(sorted(Counter(r["label"] for r in rows).items())),
            "by_source": dict(sorted(Counter(f"{r['source']}:{r['label']}" for r in rows).items())),
            "runs": sorted({r["run"] for r in rows if r["source"] == "new_inspection"}),
            "groups": {f"{lab}:{st}": len(g) for (lab, st), g in sorted(groups.items())},
            "exact_duplicate_images": sum(c - 1 for c in sha.values() if c > 1),
            "folder_label_mismatch": sum(1 for r in rows if r["source"] != "unparsed" and r["folder"] != ("anomaly" if r["label"] == "anomaly" else "good")),
            "unparsed": len(unparsed), "unparsed_images": unparsed}


def _scan(src: Path) -> list:
    """-> [(duong dan, co, mtime_ns)] anh trong src, sap theo duong dan tuong doi."""
    out = []
    for f in sorted(src.rglob("*"), key=lambda p: p.relative_to(src).as_posix()):
        if f.is_file() and f.suffix.lower() in SUFFIXES:
            st = f.stat()
            out.append((f, st.st_size, st.st_mtime_ns))
    return out


def _read_once(f: Path, size: int, mtime_ns: int) -> bytes:
    """Doc mot lan; moi hash + giai ma dung chinh byte nay. Tep doi / bien mat tu luc quet -> loi."""
    try:
        with open(f, "rb") as h:
            st = os.fstat(h.fileno())
            b = h.read()
    except FileNotFoundError as e:
        raise ManifestError(f"tep bien mat giua luc quet va luc bam: {f.name}") from e
    if st.st_size != size or st.st_mtime_ns != mtime_ns or len(b) != size:
        raise ManifestError(f"tep doi giua luc quet va luc bam: {f.name}")
    return b


def _row(f: Path, src: Path, size: int, mtime_ns: int) -> dict:
    b = _read_once(f, size, mtime_ns)
    file_sha = leak_guard.sha256_bytes(b)
    try:
        with Image.open(io.BytesIO(b)) as im:
            w, h = im.size
            content = leak_guard.canonical_pixels(im)[1]
            dh = dhash(im)
    except OSError as e:
        raise ManifestError(f"anh hong: {f.name}") from e
    return {"image_id": f.stem, "path": f.relative_to(src).as_posix(), "bytes": size, "folder": f.parent.name, **parse_name(f.stem), "width": w, "height": h,
            "file_sha256": file_sha, "image_content_id": content, "dhash": dh, "source_video": source_video(f.stem), "physical_unit_id": None,
            "parent_image_id": None, "label_source": "none", "source_file_sha256": file_sha, "canonical_pixel_sha256": content}


def _check_usage(usage, role) -> None:
    if not isinstance(usage, (list, tuple)) or not usage or any(u not in USAGE for u in usage):
        raise ManifestError(f"usage {usage!r} ngoai danh sach {USAGE}")
    if "gold" in usage and "train_candidate" in usage:
        raise ManifestError("usage: gold khong duoc kem train_candidate")
    if role not in ROLES:
        raise ManifestError(f"role {role!r} ngoai danh sach {ROLES}")


def _check_gold(rows, usage, role, registry) -> None:
    """Vai tro phat trien / quyen train tren anh video gold -> tu choi. Video tinh tu ten tep, doi chieu so gold."""
    if role != "development" and "train_candidate" not in usage:
        return
    reg = registry if isinstance(registry, dict) else leak_guard.load_registry(registry)
    gold = sorted({r["source_video"] for r in rows if r["source_video"] in reg["gold"]})
    if gold:
        raise ManifestError(f"anh video gold {gold} khong duoc role {role!r} / usage {list(usage)}")
    unknown = [r["image_id"] for r in rows if r["source_video"] is None]
    if unknown:
        raise ManifestError(f"{len(unknown)} anh khong xac dinh video, khong chung minh duoc ngoai gold, vd {unknown[:3]}")


def build(src, *, dataset_id: str, usage: list, role: str, registry=leak_guard.REGISTRY) -> dict:
    """Doc thu muc anh -> tai lieu manifest (chua ghi). Don vi dong: tep anh. Ket qua tat dinh: khong co moc gio. Tep doi giua chung, usage sai -> ManifestError."""
    _check_usage(usage, role)
    src = Path(src)
    rows = [_row(f, src, size, mtime) for f, size, mtime in _scan(src)]
    ids = Counter(r["image_id"] for r in rows)
    trung = sorted(k for k, c in ids.items() if c > 1)
    if trung:
        raise ManifestError(f"{len(trung)} image_id trung, vd {trung[:3]}")
    assign_linevue_clusters(rows)
    _check_gold(rows, usage, role, registry)
    rows.sort(key=lambda r: r["path"])
    return {"schema_version": leak_guard.SCHEMA, "kind": "raw_inventory", "manifest_version": MANIFEST_VERSION, "dataset_id": dataset_id, "usage": list(usage), "role": role,
            "records": rows, "records_sha256": leak_guard.records_sha(rows), "summary": summary(rows), "duplicates": exact_duplicates(rows), "near_duplicates": near_duplicates(rows)}


def write(path, doc: dict) -> Path:
    """Ghi tam roi doi ten; 2 tien trinh cung ghi khong de lai tep ghi do. Windows: dich dang bi mo -> thu lai ngan."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(f"{path.name}.tmp{os.getpid()}_{uuid.uuid4().hex[:8]}")
    try:
        tmp.write_text(json.dumps(doc, ensure_ascii=False, sort_keys=True), encoding="utf-8")
        for lan in range(100):
            try:
                os.replace(tmp, path)
                break
            except PermissionError:
                if lan == 99:
                    raise
                time.sleep(0.02)
    finally:
        tmp.unlink(missing_ok=True)
    return path


def load(path, expected_sha: str = None) -> dict:
    """Doc manifest mot lan, kiem dung tren byte da doc. expected_sha = sha da ghi nhan luc build; lech -> tu choi (manifest bi thay)."""
    p = Path(path)
    try:
        b = p.read_bytes()
    except OSError as e:
        raise ManifestError(f"khong doc duoc manifest: {p.name}") from e
    if expected_sha is not None and hashlib.sha256(b).hexdigest() != expected_sha:
        raise ManifestError(f"sha manifest lech: {p.name}")
    doc = json.loads(b)
    if doc.get("schema_version") != leak_guard.SCHEMA or "records" not in doc or doc.get("records_sha256") != leak_guard.records_sha(doc["records"]):
        raise ManifestError(f"records_sha256 / schema sai: {p.name}")
    return doc


def compare_disk(doc: dict, src) -> dict:
    """So manifest voi dia theo tung tep. Don vi: tep anh. -> missing, extra, changed + so dem."""
    src = Path(src)
    rows = {r["path"]: r for r in doc["records"]}
    disk = {f.relative_to(src).as_posix(): (f, size, mtime) for f, size, mtime in _scan(src)}
    changed = [p for p in sorted(rows.keys() & disk.keys()) if leak_guard.sha256_bytes(_read_once(*disk[p])) != rows[p]["file_sha256"]]
    missing, extra = sorted(rows.keys() - disk.keys()), sorted(disk.keys() - rows.keys())
    return {"missing": missing, "extra": extra, "changed": changed, "n_missing": len(missing), "n_extra": len(extra), "n_changed": len(changed)}


def require_disk(doc: dict, src) -> dict:
    d = compare_disk(doc, src)
    if d["missing"] or d["extra"] or d["changed"]:
        raise ManifestError(f"lech dia: missing={d['n_missing']} extra={d['n_extra']} changed={d['n_changed']}, vd {(d['changed'] + d['missing'] + d['extra'])[:3]}")
    return d


__all__ = ["GAP_FRAMES", "MANIFEST_VERSION", "NEAR_DUP_BITS", "ROLES", "USAGE", "ManifestError", "assign_linevue_clusters", "build", "compare_disk", "dhash",
           "exact_duplicates", "load", "near_duplicates", "parse_name", "require_disk", "source_video", "summary", "write"]
