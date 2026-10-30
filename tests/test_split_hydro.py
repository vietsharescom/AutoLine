"""ALN-FID-001 §5. Du lieu dung tay + phep chia ung vien tren nhan that (bo qua neu khong co data/raw)."""
import collections
import json
import random
from pathlib import Path

import pytest

import autoline.split.hydro as H
from autoline.split.hydro import SplitError

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data/raw/cableinspect_ad"
UV = ROOT / "experiments/ALN-EXP-012_20261030_CHIA_HYDRO_PHUONG_AN_B/results/phep_chia_ung_vien.json"
CFG = {"k": 2, "seed": 1, "s1_so_lan": 5, "trong_so_cap": 0.5, "lop_toi_thieu_moi_fold": 0, "vung_dem_tam_s": 0.5, "fps_goc": 30}


def khung(v, f):
    return f"Cable_1/images/01/{v}_frame_{f:06d}.png"


def mau():
    frames = {khung("C01_A01", f): ("C01_A01", f, 1, "A", "01") for f in range(0, 300, 3)}
    frames.update({khung("C01_B01", f): ("C01_B01", f, 1, "B", "01") for f in range(0, 300, 3)})
    boxes = [{"fn": khung("C01_A01", 30), "g": (1, "a"), "lop": "x"}, {"fn": khung("C01_A01", 30), "g": (1, "b"), "lop": "x"},
             {"fn": khung("C01_A01", 240), "g": (1, "c"), "lop": "y"}, {"fn": khung("C01_B01", 60), "g": (1, "a"), "lop": "x"}]
    return frames, boxes


def test_cum():
    cl, _ = H.clusters_of(mau()[1])
    assert cl == [[(1, "a"), (1, "b")], [(1, "c")]]


def test_khong_cat_nhom_qua_mat():
    r = H.build(*mau(), CFG)
    assert r["role"][khung("C01_A01", 30)] == r["role"][khung("C01_B01", 60)]


def _phan(frames, boxes, a):
    cl, _ = H.clusters_of(boxes)
    fold_g = {g: f for gs, f in zip(cl, a) for g in gs}
    vid, box_fn, state = H.video_index(frames, boxes)
    clean = H.assign_clean(vid, box_fn, state, fold_g)
    role = H.roles(box_fn, clean, fold_g)
    return cl, fold_g, vid, box_fn, state, role


def test_pha_thu_nhom_cum_khung():
    frames, boxes = mau()
    cl, fold_g, vid, box_fn, state, role = _phan(frames, boxes, [0, 1])
    drop = H.buffer_drop(vid, role, 2, 0.5, 30)
    fold_g[(1, "b")] = 1                                  # tach cum, khung chung o 2 fold
    with pytest.raises(SplitError, match="khung"):
        H.audit(frames, cl, box_fn, fold_g, role, state, vid, drop, 2, 0.5, 30)
    fold_g[(1, "b")] = 9
    with pytest.raises(SplitError, match="nhom"):
        H.audit(frames, cl, box_fn, fold_g, role, state, vid, drop, 2, 0.5, 30)


def test_pha_thu_du_sha_vung_dem():
    frames, boxes = mau()
    cl, fold_g, vid, box_fn, state, role = _phan(frames, boxes, [0, 1])
    drop = H.buffer_drop(vid, role, 2, 0.5, 30)
    assert H.audit(frames, cl, box_fn, fold_g, role, state, vid, drop, 2, 0.5, 30)["vung_dem"] == 0
    a, b = [fn for fn in role if role[fn] == 0][0], [fn for fn in role if role[fn] == 1][0]
    with pytest.raises(SplitError, match="sha"):
        H.audit(frames, cl, box_fn, fold_g, role, state, vid, drop, 2, 0.5, 30, {a: "s", b: "s"})
    with pytest.raises(SplitError, match="vung_dem"):
        H.audit(frames, cl, box_fn, fold_g, role, state, vid, [set(), set()], 2, 0.5, 30)
    r2 = dict(role)
    r2.pop(a)
    with pytest.raises(SplitError, match="du"):
        H.audit(frames, cl, box_fn, fold_g, r2, state, vid, drop, 2, 0.5, 30)


def test_vung_dem_bien():
    frames = {khung("C01_A01", f): ("C01_A01", f, 1, "A", "01") for f in (100, 115, 116)}
    drop = H.buffer_drop(H.video_index(frames, [])[0], {khung("C01_A01", 100): 0, khung("C01_A01", 115): 1, khung("C01_A01", 116): 1}, 2, 0.5, 30)
    assert khung("C01_A01", 115) in drop[0] and khung("C01_A01", 116) not in drop[0]


def test_khung_sach_gan_nhat_va_tie():
    frames = {khung("C01_A01", f): ("C01_A01", f, 1, "A", "01") for f in (10, 15, 30, 50)}
    boxes = [{"fn": khung("C01_A01", 10), "g": (1, "x"), "lop": "x"}, {"fn": khung("C01_A01", 50), "g": (1, "y"), "lop": "x"}]
    vid, box_fn, state = H.video_index(frames, boxes)
    c = H.assign_clean(vid, box_fn, state, {(1, "x"): 1, (1, "y"): 0})
    assert c[khung("C01_A01", 15)][0] == 1
    assert c[khung("C01_A01", 30)] == (0, "gan_nhat_tie_fold_nho")


def test_unknown_khong_vao_tap_am():
    frames = {khung("C01_A01", f): ("C01_A01", f, 1, "A", "01") for f in (10, 20, 30, 40)}
    boxes = [{"fn": khung("C01_A01", 10), "g": (1, "x"), "lop": "x"}, {"fn": khung("C01_A01", 30), "g": (1, "x"), "lop": "x"}]
    vid, box_fn, state = H.video_index(frames, boxes)
    assert state[khung("C01_A01", 20)] == "UNKNOWN_OR_UNOBSERVABLE"
    assert khung("C01_A01", 20) not in H.assign_clean(vid, box_fn, state, {(1, "x"): 0})


def test_tai_lap_seed():
    frames, boxes = mau()
    assert H.build(frames, boxes, CFG)["fold_cum"] == H.build(frames, boxes, CFG)["fold_cum"]


def test_repair_khong_doi_tong_va_giu_nhat_quan():
    """repair phai giu dung so dem fold × cap: chon S1 tu dem lai sau moi buoc di chuyen."""
    prof = [{"lop": collections.Counter(x=1), "cap": collections.Counter({1: 1}), "n": 1} for _ in range(6)]
    a = H.repair(prof, [0] * 6, 2, ["x"], 1, 0.5, random.Random(0), 500)
    assert sorted(a.count(i) for i in (0, 1)) == [3, 3]


def test_khoa_sua_mot_dong_bao_lech():
    fc = [{"nhom": ["C1:a"], "fold": 0}, {"nhom": ["C1:b"], "fold": 1}]
    lock = {"fold_cum": fc, "sha256": H.sha_lock(fc)}
    H.kiem_sha(lock)
    lock["fold_cum"][0]["fold"] = 1
    with pytest.raises(SplitError):
        H.kiem_sha(lock)


@pytest.mark.skipif(not (RAW / "cable_1.json").exists() or not UV.exists(), reason="khong co du lieu Hydro")
def test_nhan_that_phep_chia_ung_vien():
    frames, boxes = H.load(RAW)
    cl = H.clusters_of(boxes)[0]
    assert (len(frames), len({b["fn"] for b in boxes}), len(boxes), len({b["g"] for b in boxes}), len(cl)) == (4798, 2639, 3864, 193, 114)
    uv = json.load(open(UV, encoding="utf-8"))
    fold_of = {x["nhom"][0]: x["fold"] for x in uv["fold_cum"]}
    a = [fold_of[f"C{gs[0][0]}:{gs[0][1]}"] for gs in cl]
    cfg = dict(CFG, k=5, lop_toi_thieu_moi_fold=3)
    r = H.build(frames, boxes, cfg, assignment=a)
    assert set(r["kiem"].values()) == {0}
    assert min(min(v) for v in r["bang_lop"].values()) >= 3
