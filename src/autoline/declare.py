"""Khai bao lop (ALN-FID-014 v1.3 §3.1, §3.1b, §3.2, §3.12): doc tu dien + card thuoc tinh + card lop + luat tu MOT tep YAML co phien ban.
Lop / muc chi doc qua classes.load (FID-007) — khong dinh nghia lop lan thu hai. Moi luat mang `nguon` (5 nhan). Sua noi dung ma khong
tang tu_dien_version (sha khoa canh YAML) -> loi. Dot 1 ALN-056: tu dien + kiem; prompt / schema / anchor o dot 2.
@req SRS-CS-001 SRS-CS-004 SRS-S1-005"""
import hashlib
import json
from pathlib import Path

import yaml

from . import classes

ROOT = Path(__file__).resolve().parents[2]
TU_DIEN = ROOT / "configs" / "class_cards" / "hydro7_tu_dien.yaml"
NGUON = ("HYDRO_SOURCE", "HYDRO_DATA", "AUTOLINE_OPERATIONAL", "HYPOTHESIS", "UNRESOLVED")
NGUON_CHAY_CHINH = ("HYDRO_SOURCE", "HYDRO_DATA", "AUTOLINE_OPERATIONAL")
THUOC_TINH = ("T1_gap", "T2_lower_layer", "T3_cut_end", "T4_off_path", "T5_material_on_top", "T6_fused", "T7_flattened",
              "T8_groove_along", "T9_extent", "T10_span", "T11a_other_mark", "T11b_not_cable_damage")
GIA_TRI = {**{t: ("yes", "no", "unclear") for t in THUOC_TINH}, "T9_extent": ("short", "long", "unclear"), "T10_span": ("one", "several", "unclear")}
LOAI_LUAT = ("bat_buoc", "mot_trong", "loai_tru")


class DeclareError(ValueError):
    """Tu dien / card sai hop dong FID-014 -> dung, khong chay."""


def _lock_path(p):
    return Path(p).with_suffix(".lock.json")


def noi_dung_sha(d):
    return hashlib.sha256(json.dumps(d, sort_keys=True, ensure_ascii=False, separators=(",", ":")).encode("utf-8")).hexdigest()


def khoa(path=TU_DIEN):
    """Ghi tep khoa canh YAML: {tu_dien_version, noi_dung_sha256}. Chay sau khi tang tu_dien_version."""
    d = yaml.safe_load(Path(path).read_text(encoding="utf-8"))
    lk = {"tu_dien_version": str(d["tu_dien_version"]), "noi_dung_sha256": noi_dung_sha(d)}
    _lock_path(path).write_text(json.dumps(lk, indent=1) + "\n", encoding="utf-8", newline="\n")
    return lk


def _nguon(x, cho):
    if x.get("nguon") not in NGUON:
        raise DeclareError(f"{cho}: nguon {x.get('nguon')!r} khong thuoc {NGUON} (FID-014 §3.1b)")


def _dieu_kien(dk, cho):
    for k, v in dk.items():
        if k not in GIA_TRI or v not in GIA_TRI[k]:
            raise DeclareError(f"{cho}: dieu kien {k}={v!r} khong hop le")


def load_tu_dien(path=TU_DIEN, tax=None):
    tax = tax or classes.load()
    path = Path(path)
    d = yaml.safe_load(path.read_text(encoding="utf-8"))
    lp = _lock_path(path)
    lk = json.loads(lp.read_text(encoding="utf-8")) if lp.exists() else {}
    if str(lk.get("tu_dien_version")) != str(d.get("tu_dien_version")):
        raise DeclareError(f"tu_dien_version {d.get('tu_dien_version')} chua khoa (tep khoa: {lk.get('tu_dien_version')}) — chay declare.khoa()")
    if lk.get("noi_dung_sha256") != noi_dung_sha(d):
        raise DeclareError("noi dung tu dien doi ma khong tang tu_dien_version (sha lech tep khoa) — T2")
    for k in ("taxonomy_id", "annotation_policy_version", "categories_sha256", "levels_sha256"):
        if str(d.get(k)) != str(tax[k]):
            raise DeclareError(f"{k} lech manifest FID-007 ({d.get(k)} != {tax[k]}) — sha / phien ban")
    if str(d.get("taxonomy_version")) != str(tax["taxonomy_version"]):
        raise DeclareError("taxonomy_version lech manifest")
    if [t.get("ma") for t in d.get("thuoc_tinh", [])] != list(THUOC_TINH):
        raise DeclareError(f"thuoc_tinh phai dung 12 truong theo thu tu {THUOC_TINH}")
    for t in d["thuoc_tinh"]:
        _nguon(t, f"thuoc_tinh {t['ma']}")
        if tuple(t.get("gia_tri", ())) != GIA_TRI[t["ma"]]:
            raise DeclareError(f"thuoc_tinh {t['ma']}: gia_tri phai {GIA_TRI[t['ma']]}")
    man = sorted(tax["classes"], key=lambda c: c["class_id"])
    lop = d.get("lop", [])
    if [(c.get("class_id"), c.get("ten")) for c in lop] != [(c["class_id"], c["name"]) for c in man]:
        raise DeclareError("lop phai dung 7 lop, class_id + ten trung manifest FID-007 (T13)")
    for c in lop:
        if c.get("muc_s1") != tax["_by_name"][c["ten"]]["dinh_nghia_s1"]:
            raise DeclareError(f"{c['ten']}: muc_s1 phai trung nguyen van dinh_nghia_s1 manifest")
        _nguon(c["dinh_nghia_lop"], f"{c['ten']} dinh_nghia_lop")
        for dong in c.get("dau_hieu", []) + c.get("khong_phai_trong_lop", []) + c.get("lien_quan", []):
            _nguon(dong, f"{c['ten']} card")
        for l in c.get("luat", []):
            _nguon(l, f"{c['ten']} luat")
            if l.get("loai") not in LOAI_LUAT:
                raise DeclareError(f"{c['ten']}: loai luat {l.get('loai')!r}")
            for dk in (l["nhom"] if l["loai"] == "mot_trong" else [l["dieu_kien"]]):
                _dieu_kien(dk, c["ten"])
    ten = {c["ten"] for c in lop}
    for x in d.get("luat_cap", []):
        _nguon(x, f"luat_cap {x.get('cap')}")
        if len(x.get("cap", [])) != 2 or not set(x["cap"]) <= ten:
            raise DeclareError(f"luat_cap {x.get('cap')}: lop la (T13)")
        if x["nguon"] != "UNRESOLVED":
            if x.get("theo") not in GIA_TRI or not set(x.get("ket_qua", {})) <= set(GIA_TRI[x["theo"]]) or not set(x["ket_qua"].values()) <= set(x["cap"]):
                raise DeclareError(f"luat_cap {x['cap']}: theo / ket_qua sai")
    d["versions"] = {"tu_dien_id": d["tu_dien_id"], "tu_dien_version": str(d["tu_dien_version"]), "tu_dien_sha256": lk["noi_dung_sha256"],
                     **classes.version_info(tax)}
    return d
