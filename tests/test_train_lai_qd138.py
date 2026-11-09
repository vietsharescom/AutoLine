"""ALN-EXP-063 (QĐ 210) — phần thuần của t63.py: đổi lớp QĐ 138 · nhãn train · fold · điểm RF trên vết."""
import importlib.util
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]


def _t63():
    p = next((ROOT / "experiments").glob("ALN-EXP-063_*/t63.py"))
    sp = importlib.util.spec_from_file_location("t63", p)
    m = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)
    return m


def _b(lop, x, y=0.0, w=10.0, h=50.0):
    return {"lop": lop, "muc": "light", "bbox": [x, y, w, h]}


def test_doi_lop_dem_dung_va_chan_lech_toa_do():
    T = _t63()
    cu = {"P01": {"box": [_b("crushed", 0), _b("deposit", 20)]}, "P02": {"box": [_b("long scratch", 0)]}}
    moi = {"P01": {"box": [_b("long scratch", 0), _b("deposit", 20)]}, "P02": {"box": [_b("long scratch", 0)]}}
    d = T.doi_lop(cu, moi)
    assert d == {"P01": [("crushed", "long scratch")]}
    moi_lech = {"P01": {"box": [_b("long scratch", 5), _b("deposit", 20)]}, "P02": {"box": [_b("long scratch", 0)]}}
    with pytest.raises(SystemExit):
        T.doi_lop(cu, moi_lech)


def test_nhan_train_bo_anh_cam_va_them_vet_audit():
    T = _t63()
    moi = {"P01": {"box": [_b("crushed", 0)]}, "P17": {"box": [_b("deposit", 0)]}, "P19": {"box": [_b("deposit", 0)]}}
    them = {"P01": [[100.0, 0.0, 8.0, 40.0]], "P17": [[1.0, 1.0, 1.0, 1.0]]}
    n = T.nhan_train(moi, them, loai=("P17", "P19"))
    assert set(n) == {"P01"}
    assert [b["lop"] for b in n["P01"]["box"]] == ["crushed", T.LOP_TAM_AUDIT]
    assert n["P01"]["box"][1]["nguon"] == "may_andy_xac_nhan"
    assert n["P01"]["box"][0]["nguon"] == "andy_ve"


def test_chia_fold_loai_anh_cam_khoi_train_va_khong_chong():
    T = _t63()
    ds = [f"P{i:02d}" for i in range(1, 26)]
    kiem = {"1": ["P05", "P18"], "2": ["P17", "P19", "P02"]}
    f = T.chia_fold(ds, kiem, loai=("P17", "P19"))
    assert "P17" not in f["1"]["train"] and "P19" not in f["1"]["train"]
    assert f["2"]["kiem"] == ["P17", "P19", "P02"]
    for v in f.values():
        assert not set(v["train"]) & set(v["kiem"])
    assert len(f["1"]["train"]) == 25 - 2 - 2


def test_diem_vet_lay_diem_cao_nhat_co_tam_trong_vet():
    T = _t63()
    gt = [0.0, 0.0, 10.0, 100.0]
    preds = [{"box": [0.0, 0.0, 10.0, 20.0], "score": 0.05},        # tâm (5,10) trong vết
             {"box": [0.0, 40.0, 10.0, 20.0], "score": 0.30},       # tâm (5,50) trong vết
             {"box": [50.0, 0.0, 10.0, 20.0], "score": 0.90}]       # ngoài vết
    assert T.diem_vet(gt, preds) == pytest.approx(0.30)
    assert T.diem_vet(gt, []) == 0.0
