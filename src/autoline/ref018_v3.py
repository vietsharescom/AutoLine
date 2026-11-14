"""REF-018 V3 — sổ đặc tính kỹ thuật 3 phần (ALN-301 · ALN-RPT-046 v1.4 V2 · QĐ 277 D10).

Phần A Defect Specification (lỗi gì / không lỗi gì) · B Annotation Specification (vẽ thế nào) · C Machine Specification
(đặc tính máy đo — feature registry). Nguồn máy: configs/ref018_v3/*.yaml (sinh lần đầu bằng scripts/ref018_v3.py từ
BANG_CHINH V2 — KHÔNG xoá số V2, chỉ thêm trường + trạng thái thật).

Thang trạng thái 7 bậc (CONS-066 P68) + bậc 0 CANDIDATE (chưa đủ để gọi MEASURED):
CANDIDATE < MEASURED < MEASUREMENT_REVIEWED < SEMANTIC_VALIDATED < THRESHOLD_VALIDATED < TRANSFER_VALIDATED
< OPERATIONAL_VALIDATED < FINAL.
Không nâng MEASURED khi thiếu vùng đo / n / nguồn phép đo (RPT-046 V2). QĐ 275: mọi kiểm = CẢNH BÁO, không chặn.
"""
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]
DIR = ROOT / "configs" / "ref018_v3"
MACHINE = DIR / "machine_spec.yaml"
DEFECT = DIR / "defect_spec.yaml"
ANNOT = DIR / "annotation_spec.yaml"

THANG = ("CANDIDATE", "MEASURED", "MEASUREMENT_REVIEWED", "SEMANTIC_VALIDATED", "THRESHOLD_VALIDATED",
         "TRANSFER_VALIDATED", "OPERATIONAL_VALIDATED", "FINAL")
VUNG_DO = ("mask_nguoi", "mask_SAM_nguoi_chinh", "pixel_lech_nen", "box")          # RPT-046 §3.4 — 1 trong 4
NGUON = ("hydro", "linevue")
QUYEN = ("chi_tham_khao", "chi_gan_co", "xep_hang", "quyet_dinh")
# quyền tối đa theo trạng thái: chưa THRESHOLD_VALIDATED → chỉ gắn cờ (QĐ 173 / 209)
QUYEN_TOI_DA = {"CANDIDATE": "chi_tham_khao", "MEASURED": "chi_gan_co", "MEASUREMENT_REVIEWED": "chi_gan_co",
                "SEMANTIC_VALIDATED": "chi_gan_co", "THRESHOLD_VALIDATED": "xep_hang", "TRANSFER_VALIDATED": "xep_hang",
                "OPERATIONAL_VALIDATED": "quyet_dinh", "FINAL": "quyet_dinh"}
TRUONG_BAT_BUOC = ("feature_id", "node", "ten", "don_vi", "nguon_phep_do", "trang_thai", "quyen_dung", "theo_nguon")


def _doc(p):
    with open(p, encoding="utf-8") as f:
        return yaml.safe_load(f)


def _du_so_do(s):
    """Một nguồn đủ để gọi MEASURED: có n > 0 + vùng đo hợp lệ."""
    try:
        n = int(float(str(s.get("n")).replace(",", ".")))
    except (TypeError, ValueError):
        return False
    return n > 0 and s.get("vung_do") in VUNG_DO


def trang_thai_toi_da(f):
    """Trạng thái tối đa dữ liệu hiện có cho phép (máy suy, không tự nâng quá MEASURED)."""
    if f.get("nguon_phep_do") and any(_du_so_do(f["theo_nguon"].get(k, {})) for k in NGUON):
        return "MEASURED"
    return "CANDIDATE"


def canh_bao_dong(f, nodes=None):
    """Cảnh báo một dòng (rỗng = đủ). Không chặn (QĐ 275)."""
    cb = [f"thiếu {k}" for k in TRUONG_BAT_BUOC if f.get(k) in (None, "", {})]
    tt = f.get("trang_thai")
    if tt not in THANG:
        cb.append(f"trạng thái lạ {tt}")
    elif THANG.index(tt) > THANG.index("MEASURED") and not f.get("duyet"):
        cb.append(f"{tt} cần ghi `duyet` (ai / QĐ)")
    elif tt == "MEASURED" and trang_thai_toi_da(f) == "CANDIDATE":
        cb.append("MEASURED nhưng thiếu n / vùng đo / nguồn phép đo → hạ CANDIDATE")
    q = f.get("quyen_dung")
    if q not in QUYEN:
        cb.append(f"quyền lạ {q}")
    elif tt in THANG and QUYEN.index(q) > QUYEN.index(QUYEN_TOI_DA[tt]):
        cb.append(f"quyền {q} vượt mức cho phép của {tt} ({QUYEN_TOI_DA[tt]})")
    for k, s in (f.get("theo_nguon") or {}).items():
        if k not in NGUON:
            cb.append(f"nguồn lạ {k}")
        if s.get("vung_do") not in (None,) + VUNG_DO:
            cb.append(f"{k}: vùng đo '{s.get('vung_do')}' không thuộc 4 loại")
        if s.get("n") not in (None, "") and s.get("vung_do") is None:
            cb.append(f"{k}: có n nhưng chưa ghi vùng đo")
    if nodes is not None and f.get("node") not in nodes:
        cb.append(f"node '{f.get('node')}' không có trong cây lớp")
    if not f.get("cong_thuc_version"):
        cb.append("chưa có cong_thuc_version")
    return cb


def load_machine(path=MACHINE):
    d = _doc(path)
    ids = [f["feature_id"] for f in d["features"]]
    if len(ids) != len(set(ids)):
        raise ValueError("feature_id trùng")
    return d


def kiem(path=MACHINE, nodes=None):
    """→ {feature_id: [cảnh báo]} chỉ các dòng có cảnh báo."""
    if nodes is None:
        from autoline import canonical_taxonomy as ct
        nodes = ct.load_cay()["nodes"]
    d = load_machine(path)
    return {f["feature_id"]: c for f in d["features"] if (c := canh_bao_dong(f, nodes))}


def tom_tat(path=MACHINE):
    import collections
    d = load_machine(path)
    return {"so_dong": len(d["features"]),
            "trang_thai": dict(collections.Counter(f["trang_thai"] for f in d["features"])),
            "theo_lop": dict(collections.Counter(f["node"] for f in d["features"]))}


__all__ = ["THANG", "VUNG_DO", "QUYEN", "trang_thai_toi_da", "canh_bao_dong", "load_machine", "kiem", "tom_tat"]
