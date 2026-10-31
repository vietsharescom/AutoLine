"""`provenance.json` cho moi artefact khoa (ALN-FID-005 v1.3 §3.3, dot 3a-2) — 2 tang:
  SCHEMA_VALID     — du truong, licence dung dang (`validate` chep tu LVL `lvl/provenance.py`; nguon + sha: docs/records/SO_KE_THUA.md).
  LINEAGE_VERIFIED — hash khai khop tep that (weights, manifest, cau hinh, tep chia) + cha TRUC TIEP ton tai, hash khop + licence tra duoc.
Dong doi sau toi goc (nhieu tang, vong, cha thuoc gold) dung hop dong FID-006, khong lam lai o day: ket qua luon ghi deep_lineage = NOT_CHECKED.
LINEAGE_VERIFIED khong co nghia "khong the ro gold". Cham chinh thuc can LINEAGE_VERIFIED (`require_lineage`). Artefact khong co provenance -> tu choi.
Loai:
  model             — model train trong pipeline
  draft_source      — cau hinh nguon nhap da khoa
  handover_config   — cau hinh ban giao, khoa truoc khi mo tap ban giao
  split             — tep chia
@req SRS-P1-003 SRS-CS-010 SRS-DATA-015"""
import hashlib
import json
import os
import re
import subprocess
from datetime import datetime, timezone
from pathlib import Path, PureWindowsPath

import yaml

ROOT = Path(__file__).resolve().parents[2]
SCHEMA_VALID, LINEAGE_VERIFIED = "SCHEMA_VALID", "LINEAGE_VERIFIED"
COMMON = ("kind", "created_at", "git_sha", "video_scope", "taxonomy_version", "annotation_policy_version", "licence")
REQUIRED = {
    "model": COMMON + ("model_id", "weights_sha256", "detector_version", "train_images", "train_videos", "train_blocks",
                       "experiment_config_hash", "anchor_set_version", "checkpoint", "checkpoint_history", "n_negative",
                       "selection_source_counts", "eval_reads"),
    "draft_source": COMMON + ("source_id", "detector_version", "weights_sha256", "classifier_version", "anchor_set_version",
                              "prompt_version", "experiment_config_hash", "checkpoint", "checkpoint_history", "full_strip_rule",
                              "tile", "top_k", "score_threshold", "sam3_mode", "cable_segmentation"),
    "handover_config": COMMON + ("source", "detector_version", "weights_sha256", "classifier_version", "anchor_set_version",
                                 "cable_segmentation", "sam3_mode", "crop_policy", "preprocessing", "score_threshold", "top_k",
                                 "full_strip_rule", "split_sha256", "read_budget_used",
                                 "pipeline_validated", "model_validated", "reason_for_source", "locked_at"),
    "split": COMMON + ("manifest_sha256", "seed", "file_sha256", "n_items", "n_blocks"),
}
HASH_FIELDS = {"model": ("weights_sha256", "experiment_config_hash"), "draft_source": ("weights_sha256", "experiment_config_hash"),
               "handover_config": ("weights_sha256", "split_sha256"), "split": ("manifest_sha256", "file_sha256")}
SOURCES = ("stage2_kept", "o5A")
DS_ID = re.compile(r"^ALN-DS-\d{3}$")


class ProvenanceError(ValueError):
    pass


def git_sha(root=None):
    try:
        return subprocess.run(["git", "rev-parse", "HEAD"], cwd=root, capture_output=True, text=True, timeout=10).stdout.strip() or None
    except (OSError, subprocess.SubprocessError):
        return None


def sha256_file(p) -> str:
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def _dong(lic) -> list:
    d = lic.get("dong_srs015")
    return [d] if isinstance(d, str) else (d or [])


def _check_licence_form(lic) -> None:
    ok = isinstance(lic, dict) and isinstance(lic.get("ds"), list) and lic["ds"] and all(isinstance(x, str) and DS_ID.match(x) for x in lic["ds"]) \
        and _dong(lic) and all(isinstance(x, str) and x.strip() for x in _dong(lic))
    if not ok:
        raise ProvenanceError(f"licence phai la {{ds: [ALN-DS-nnn], dong_srs015: dong bang SRS-DATA-015}}, khong phai chuoi tu khai: {lic!r}")


def validate(prov: dict) -> dict:
    """Tang SCHEMA_VALID: du truong + licence dung dang. Khong doi chieu tep that."""
    kind = prov.get("kind")
    if not isinstance(kind, str) or kind not in REQUIRED:
        raise ProvenanceError(f"kind {kind!r} khong biet ({sorted(REQUIRED)})")
    miss = [k for k in REQUIRED[kind] if prov.get(k) in (None, "", [])]
    if kind == "model" and prov.get("n_negative") == 0:
        miss = [k for k in miss if k != "n_negative"]          # 0 mau am la gia tri hop le
    if kind == "handover_config":
        miss = [k for k in miss if k not in ("pipeline_validated", "model_validated", "read_budget_used")
                or prov.get(k) is None]
        if prov.get("source") not in SOURCES:
            raise ProvenanceError(f"handover_config.source phai thuoc {SOURCES}")
    if miss:
        raise ProvenanceError(f"provenance {kind} thieu {miss} — tu choi dung artefact")
    _check_licence_form(prov["licence"])
    return prov


def _srs_rows(root: Path) -> set:
    """Cot dau bang quyen theo tai san (SRS-DATA-015)."""
    rows, trong = set(), False
    for line in (root / "docs" / "iso" / "SRS.md").read_text(encoding="utf-8").splitlines():
        if line.startswith("#### "):
            trong = "(SRS-DATA-015" in line
        elif trong and line.startswith("|"):
            rows.add(line.split("|")[1].strip())
    return rows


def check_licence(lic: dict, root=ROOT) -> dict:
    """Ma the DS phai co trong configs/data_sources.yaml, dong phai co trong bang SRS-DATA-015."""
    _check_licence_form(lic)
    root = Path(root)
    ds = {d["id"] for d in yaml.safe_load((root / "configs" / "data_sources.yaml").read_text(encoding="utf-8"))["datasets"]}
    thieu = [x for x in lic["ds"] if x not in ds]
    if thieu:
        raise ProvenanceError(f"licence: {thieu} khong co trong configs/data_sources.yaml")
    bang = _srs_rows(root)
    la = [x for x in _dong(lic) if x not in bang]
    if la:
        raise ProvenanceError(f"licence: {la} khong co trong bang SRS-DATA-015")
    return lic


def build(kind, root=None, **fields) -> dict:
    p = {"kind": kind, "created_at": datetime.now(timezone.utc).isoformat(timespec="seconds"), "git_sha": git_sha(root), **fields}
    return validate(p)


def write(path, prov: dict) -> Path:
    validate(prov)
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(f"{path.name}.tmp{os.getpid()}")
    tmp.write_text(json.dumps(prov, ensure_ascii=False, indent=1, sort_keys=True), encoding="utf-8")
    tmp.replace(path)
    return path


def load(path, kind=None) -> dict:
    try:
        prov = json.loads(Path(path).read_text(encoding="utf-8"))
    except (OSError, ValueError) as e:
        raise ProvenanceError(f"khong doc duoc provenance: {path}") from e
    if not isinstance(prov, dict):
        raise ProvenanceError(f"provenance sai dang: {path}")
    validate(prov)
    if kind and prov["kind"] != kind:
        raise ProvenanceError(f"{path}: kind {prov['kind']!r} != {kind!r}")
    return prov


def artifact_provenance(artifact) -> Path:
    """provenance.json canh artefact. Khong co -> tu choi, khong dung cache khong truy vet duoc."""
    p = Path(artifact).with_name("provenance.json")
    if not p.is_file():
        raise ProvenanceError(f"artefact khong co provenance.json: {Path(artifact).name}")
    return p


def read_verified(path, sha256: str) -> bytes:
    """Doc mot lan, so sha tren chinh byte da doc, tra byte do. Nguoi dung nap tu byte nay, khong mo lai duong dan."""
    try:
        b = Path(path).read_bytes()
    except OSError as e:
        raise ProvenanceError(f"khong doc duoc: {path}") from e
    if hashlib.sha256(b).hexdigest() != sha256:
        raise ProvenanceError(f"sha lech khi nap: {Path(path).name}")
    return b


def _inside(base: Path, rel):
    """Duong dan tuong doi trong base; thoat vung / tuyet doi -> None."""
    w = PureWindowsPath(str(rel))
    if not rel or w.drive or w.root or ".." in w.parts:
        return None
    p = (base / rel).resolve()
    return p if p.is_relative_to(base.resolve()) else None


def _check_file(base, rel, sha, ten) -> list:
    p = _inside(base, rel)
    if p is None:
        return [f"{ten}: duong dan ngoai vung: {rel!r}"]
    if not p.is_file():
        return [f"{ten}: khong co tep {rel}"]
    return [] if sha256_file(p) == sha else [f"{ten}: hash khai lech tep that {rel}"]


def verify_lineage(path, base=ROOT) -> dict:
    """Tang LINEAGE_VERIFIED, kiem lai moi lan goi. Khong co / hong provenance -> ProvenanceError. Lech -> status SCHEMA_VALID + problems.
    paths: {truong hash: duong dan tuong doi base}; parents: [{path, sha256}], [] = artefact goc, thieu khoa = chua khai."""
    p = Path(path)
    if not p.is_file():
        raise ProvenanceError(f"khong co provenance: {p}")
    prov, base, problems = load(p), Path(base), []
    paths = prov.get("paths") or {}
    for f in HASH_FIELDS[prov["kind"]]:
        problems += _check_file(base, paths[f], prov[f], f) if f in paths else [f"{f}: khai hash ma khong tro tep"]
    if "parents" not in prov:
        problems.append("parents: chua khai cha truc tiep")
    for c in prov.get("parents") or []:
        problems += _check_file(base, c.get("path"), c.get("sha256"), "cha")
    try:
        check_licence(prov["licence"])
    except ProvenanceError as e:
        problems.append(str(e))
    return {"status": SCHEMA_VALID if problems else LINEAGE_VERIFIED, "problems": problems, "deep_lineage": "NOT_CHECKED"}


def require_lineage(path, base=ROOT) -> dict:
    """Cham chinh thuc: khong dat LINEAGE_VERIFIED -> tu choi."""
    kq = verify_lineage(path, base)
    if kq["status"] != LINEAGE_VERIFIED:
        raise ProvenanceError(f"chua LINEAGE_VERIFIED: {kq['problems']}")
    return kq


__all__ = ["COMMON", "HASH_FIELDS", "LINEAGE_VERIFIED", "REQUIRED", "SCHEMA_VALID", "SOURCES", "ProvenanceError", "artifact_provenance", "build", "check_licence", "git_sha",
           "load", "read_verified", "require_lineage", "sha256_file", "validate", "verify_lineage", "write"]
