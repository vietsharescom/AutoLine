"""ALN-FID-014 v1.3 §3.1, §3.1b, §3.2, §3.12 + T1, T2, T13, T14 (khai bao): tu dien 7 lop doc qua classes.load, khoa phien ban, nguon tung luat.
Viet TRUOC declare.py + configs/class_cards/hydro7_tu_dien.yaml (test do truoc)."""
import json
import shutil
from pathlib import Path

import pytest
import yaml

from autoline import classes, declare

ROOT = Path(__file__).resolve().parents[1]
TD = ROOT / "configs/class_cards/hydro7_tu_dien.yaml"


def _copy(tmp_path, sua=None, khoa=True):
    d = yaml.safe_load(TD.read_text(encoding="utf-8"))
    if sua:
        sua(d)
    p = tmp_path / "td.yaml"
    p.write_text(yaml.safe_dump(d, allow_unicode=True, sort_keys=False), encoding="utf-8")
    if khoa:
        declare.khoa(p)
    return p


def test_T1_tu_dien_that_doc_duoc_qua_classes():
    tax = classes.load()
    td = declare.load_tu_dien(TD, tax)
    assert [c["ten"] for c in td["lop"]] == [c["name"] for c in sorted(tax["classes"], key=lambda c: c["class_id"])]
    assert td["categories_sha256"] == tax["categories_sha256"] and td["levels_sha256"] == tax["levels_sha256"]
    for c in td["lop"]:
        assert c["muc_s1"] == tax["_by_name"][c["ten"]]["dinh_nghia_s1"]
    assert [t["ma"] for t in td["thuoc_tinh"]] == list(declare.THUOC_TINH)


@pytest.mark.parametrize("sua, loi", [
    (lambda d: d["lop"].append(dict(d["lop"][0], class_id=8, ten="other")), "lop"),
    (lambda d: d["lop"].pop(), "lop"),
    (lambda d: d["lop"][0]["muc_s1"].update(partial="sua chu"), "muc_s1"),
    (lambda d: d.update(levels_sha256="0" * 64), "sha"),
    (lambda d: d["thuoc_tinh"].pop(), "thuoc_tinh"),
])
def test_T2_lop_muc_thuoc_tinh_sai_thi_loi(tmp_path, sua, loi):
    with pytest.raises(declare.DeclareError, match=loi):
        declare.load_tu_dien(_copy(tmp_path, sua), classes.load())


def test_T2_sua_dong_khong_tang_version_thi_loi(tmp_path):
    p = _copy(tmp_path)
    d = yaml.safe_load(p.read_text(encoding="utf-8"))
    d["lop"][2]["nhan_vi"] = "sua mot dong"
    p.write_text(yaml.safe_dump(d, allow_unicode=True, sort_keys=False), encoding="utf-8")
    with pytest.raises(declare.DeclareError, match="version"):
        declare.load_tu_dien(p, classes.load())


def test_T2_tang_version_ma_chua_khoa_thi_loi(tmp_path):
    p = _copy(tmp_path, lambda d: d.update(tu_dien_version="9.9.9"), khoa=False)
    with pytest.raises(declare.DeclareError, match="khoa"):
        declare.load_tu_dien(p, classes.load())


@pytest.mark.parametrize("sua", [
    lambda d: d["lop"][2]["luat"][0].pop("nguon"),
    lambda d: d["lop"][2]["luat"][0].update(nguon="SUY"),
    lambda d: d["luat_cap"][0].pop("nguon"),
])
def test_T14_luat_thieu_hoac_sai_nguon_thi_loi(tmp_path, sua):
    with pytest.raises(declare.DeclareError, match="nguon"):
        declare.load_tu_dien(_copy(tmp_path, sua), classes.load())


@pytest.mark.parametrize("sua", [
    lambda d: d["lop"][0].update(class_id=9),
    lambda d: d["lop"][0].update(ten="Broken strand"),
    lambda d: d["luat_cap"][0]["cap"].__setitem__(0, "bent"),
])
def test_T13_class_id_ten_lop_nhat_quan_manifest(tmp_path, sua):
    with pytest.raises(declare.DeclareError):
        declare.load_tu_dien(_copy(tmp_path, sua), classes.load())


def test_v13_luat_cap_co_bang_chung_dung_qd76():
    td = declare.load_tu_dien(TD, classes.load())
    cap = {tuple(sorted(x["cap"])): x for x in td["luat_cap"]}
    assert cap[("bent strand", "spaced strand")]["nguon"] == "AUTOLINE_OPERATIONAL"
    assert cap[("broken strand", "spaced strand")]["nguon"] == "AUTOLINE_OPERATIONAL"
    assert cap[("spaced strand", "welded strand")]["nguon"] == "AUTOLINE_OPERATIONAL"
    assert cap[("deposit", "welded strand")]["nguon"] == "UNRESOLVED"
    assert json.loads(json.dumps(td["versions"]))["tu_dien_version"] == td["tu_dien_version"]
