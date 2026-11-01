"""Bộ lớp AutoLine — ALN-FID-007 v1.1 (§3.1 taxonomy, §3.3 CVAT + validator, §3.4 hợp đồng cấu hình).

Nguồn chuẩn DUY NHẤT của lớp + mức: `configs/taxonomy/hydro7_manifest.yaml` (manifest khoá).
`configs/projects/autoline.project.yaml` mục `taxonomy:` chỉ trỏ (id · version · đường dẫn · sha), không chép lớp.
Mọi đường CVAT / train / chấm / báo cáo đi qua module này (K-2, QĐ 7). Không chép code bộ lớp LVL (QĐ 10 / 12).
"""
import hashlib
import json
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]
MANIFEST = ROOT / "configs" / "taxonomy" / "hydro7_manifest.yaml"
PROJECT = ROOT / "configs" / "projects" / "autoline.project.yaml"
CHUA_CHON = "__chua_chon__"                     # CVAT bắt buộc có mặc định → giá trị trống, validator chặn (§3.3)
N_LOP = 7
CAM = {"other", "overheating", "mold", "shadow", "discolouration", "corrosion"}   # QĐ 18: không lớp ngoài 7
VERSION_KEYS = ("taxonomy_id", "taxonomy_version", "annotation_policy_version", "manifest_sha256")


class TaxonomyError(ValueError):
    """Bộ lớp / annotation sai hợp đồng: dừng."""


class ChuaHoanTat(TaxonomyError):
    """Box chắc chưa chọn mức: không được chuyển trạng thái 'vẽ xong' (§3.3)."""


def _sha(b):
    return hashlib.sha256(b).hexdigest()


def categories_of(classes):
    """Khối `categories` dạng COCO Hydro dựng lại từ manifest (để so sha với tệp gốc)."""
    return [{"id": c["hydro_class_id"], "name": c["name"], "supercategory": ""} for c in sorted(classes, key=lambda c: c["hydro_class_id"])]


def canonical_sha(obj):
    return _sha(json.dumps(obj, sort_keys=True, ensure_ascii=False, separators=(",", ":")).encode("utf-8"))


def levels_sha(classes):
    return canonical_sha({c["name"]: list(c["muc"]) for c in classes})


def load(manifest=MANIFEST, project=PROJECT):
    """Đọc manifest + kiểm schema, 7 lớp, trùng, mức, sha khoá; project.yaml chỉ trỏ + sha khớp."""
    manifest, project = Path(manifest), Path(project)
    raw = manifest.read_bytes()
    m = yaml.safe_load(raw.decode("utf-8"))
    for k in ("taxonomy_id", "taxonomy_version", "schema_version", "annotation_policy_version", "classes",
              "categories_sha256", "levels_sha256"):
        if k not in m:
            raise TaxonomyError(f"manifest thiếu `{k}`")
    cl = m["classes"]
    if len(cl) != N_LOP:
        raise TaxonomyError(f"phải đúng {N_LOP} lớp, có {len(cl)}")
    names = [c.get("name") for c in cl]
    ids = [c.get("class_id") for c in cl]
    if len(set(names)) != len(cl) or len(set(ids)) != len(cl):
        raise TaxonomyError("trùng tên hoặc trùng class_id")
    for c in cl:
        if c.get("name") in CAM or str(c.get("name", "")).lower() in CAM:
            raise TaxonomyError(f"lớp ngoài taxonomy: {c.get('name')} (QĐ 18)")
        if c.get("class_id") != c.get("hydro_class_id"):
            raise TaxonomyError(f"{c.get('name')}: class_id phải = hydro_class_id (FID-007 §3.1)")
        muc = c.get("muc") or []
        if not muc or len(set(muc)) != len(muc) or CHUA_CHON in muc:
            raise TaxonomyError(f"{c.get('name')}: tập mức rỗng / trùng / chứa giá trị trống")
    if canonical_sha(categories_of(cl)) != m["categories_sha256"]:
        raise TaxonomyError("tên / ID lớp lệch khối categories gốc Hydro (sha) — đổi lớp phải đổi taxonomy_version + sha")
    if levels_sha(cl) != m["levels_sha256"]:
        raise TaxonomyError("tập mức lệch bảng S1 đã khoá (sha) — đổi mức phải đổi taxonomy_version + sha")
    pj = (yaml.safe_load(project.read_text(encoding="utf-8")) or {}).get("taxonomy") or {}
    if set(pj) - {"taxonomy_id", "taxonomy_version", "manifest_path", "manifest_sha256"}:
        raise TaxonomyError(f"project.yaml mục taxonomy chỉ trỏ manifest, không chép lớp / mức: {sorted(set(pj) - {'taxonomy_id', 'taxonomy_version', 'manifest_path', 'manifest_sha256'})}")
    sha = _sha(raw)
    if pj.get("manifest_sha256") != sha:
        raise TaxonomyError(f"sha manifest lệch project.yaml: {pj.get('manifest_sha256')} ≠ {sha}")
    if pj.get("taxonomy_id") != m["taxonomy_id"] or str(pj.get("taxonomy_version")) != str(m["taxonomy_version"]):
        raise TaxonomyError("project.yaml trỏ sai taxonomy_id / taxonomy_version")
    return {**m, "manifest_sha256": sha, "_by_name": {c["name"]: c for c in cl}}


def class_id(name, tax):
    """Ánh xạ chuẩn theo TÊN (ID CVAT không phải ID chuẩn — §3.1)."""
    c = tax["_by_name"].get(name)
    if c is None:
        raise TaxonomyError(f"lớp lạ: {name!r}")
    return c["class_id"]


def version_info(tax):
    """Ghi vào metadata CVAT / tệp export / manifest dữ liệu / RUN_INFO (T12a, T12b)."""
    return {k: str(tax[k]) for k in VERSION_KEYS}


def validate_annotation(a, tax):
    """3 loại (§3.3, CONS-022 P0.7): 'box_chac' · 'bat_dinh' · chưa hoàn tất → ChuaHoanTat. Sai → TaxonomyError."""
    if a.get("bat_dinh"):
        if not a.get("uncertainty_reason"):
            raise TaxonomyError("vùng bất định thiếu uncertainty_reason (FID-007 D1)")
        if a.get("lop") or a.get("muc"):
            raise TaxonomyError("vùng bất định không mang lớp / mức (không dùng lớp giả, mức giả)")
        return "bat_dinh"
    lop = a.get("lop")
    class_id(lop, tax)
    muc = a.get("muc")
    if muc in (None, "", CHUA_CHON):
        raise ChuaHoanTat(f"{lop}: chưa chọn mức — không được 'vẽ xong'")
    if muc not in tax["_by_name"][lop]["muc"]:
        raise TaxonomyError(f"{lop}: mức {muc!r} không thuộc lớp (hợp lệ: {tax['_by_name'][lop]['muc']})")
    return "box_chac"


def cvat_labels(tax):
    """7 label rectangle, thuộc tính `muc` select riêng theo lớp, mặc định = giá trị trống (T4)."""
    return [{"name": c["name"], "type": "rectangle",
             "attributes": [{"name": "muc", "mutable": True, "input_type": "select", "default_value": CHUA_CHON,
                             "values": [CHUA_CHON] + list(c["muc"])}]}
            for c in sorted(tax["classes"], key=lambda c: c["class_id"])]


def check_export(meta, tax):
    """Tệp export / manifest dữ liệu phải mang đủ phiên bản + hash và khớp manifest hiện tại (T12a, canary 13)."""
    want = version_info(tax)
    miss = [k for k in VERSION_KEYS if not meta.get(k)]
    if miss:
        raise TaxonomyError(f"export thiếu {miss}")
    bad = [k for k in VERSION_KEYS if str(meta[k]) != want[k]]
    if bad:
        raise TaxonomyError(f"export lệch bộ lớp hiện tại ở {bad}")


def canonical_record(a, tax):
    """Bản ghi chuẩn: giữ `muc` + class_id (tầng 2 §3.4). Không tự gán mức (canary 14)."""
    kind = validate_annotation(a, tax)
    out = {k: v for k, v in a.items()}
    if kind == "box_chac":
        out["class_id"] = class_id(a["lop"], tax)
    return out


def to_target(rec, tax):
    """Target model: chỉ class_id + bbox, BỎ `muc` có chủ đích (SRS-DATA-003). Vùng bất định không vào train (canary 15)."""
    if validate_annotation(rec, tax) != "box_chac":
        raise TaxonomyError("vùng bất định không vào target train")
    return {"class_id": class_id(rec["lop"], tax), "bbox": list(rec["bbox"])}


def check_source(tax, json_paths):
    """T1 kiểm nguồn: khối categories cả 3 tệp gốc = manifest; mọi cặp (lớp, gradation) thuộc tập mức; box thiếu mức."""
    cap, thieu = set(), 0
    by_id = {c["hydro_class_id"]: c for c in tax["classes"]}
    for p in json_paths:
        d = json.loads(Path(p).read_text(encoding="utf-8"))
        if canonical_sha(d["categories"]) != tax["categories_sha256"]:
            raise TaxonomyError(f"{Path(p).name}: categories lệch manifest")
        for a in d["annotations"]:
            c = by_id.get(a["category_id"])
            if c is None:
                raise TaxonomyError(f"{Path(p).name}: category_id lạ {a['category_id']}")
            g = (a.get("attributes") or {}).get("gradation")
            if not g:
                thieu += 1
                continue
            if g not in c["muc"]:
                raise TaxonomyError(f"{Path(p).name}: {c['name']} có mức nguồn {g!r} ngoài S1")
            cap.add((c["name"], g))
    return {"so_tep": len(json_paths), "cap_lop_muc": len(cap), "box_thieu_muc": thieu}
