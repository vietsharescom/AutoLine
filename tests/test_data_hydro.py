"""ALN-FID-005 v1.3 T5: `data` tren Hydro that, so TUNG PHAN TU voi nhan goc + tep chia khoa (doc doc lap trong test, khong qua load_hydro).
Thieu data/raw -> SKIPPED_NO_DATA, FID-005 khong duoc ghi DONE. Mac dinh verify="manifest" (nhanh); ALN_T5_FULL=1 bam lai + giai ma 4.798 anh."""
import collections
import csv
import json
import os
from pathlib import Path

import pytest

from autoline import data as D, score as S
from autoline.split import hydro as H

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data/raw/cableinspect_ad"
SP = ROOT / "projects/autoline/split"
pytestmark = pytest.mark.skipif(not (RAW / "cable_1.json").exists(), reason="SKIPPED_NO_DATA")
FULL = os.environ.get("ALN_T5_FULL") == "1"


@pytest.fixture(scope="module")
def ds():
    return D.load_hydro(RAW, SP, verify="full" if FULL else "manifest")


@pytest.fixture(scope="module")
def goc():
    im, an = {}, {}
    for c in (1, 2, 3):
        d = json.loads((RAW / f"cable_{c}.json").read_text(encoding="utf-8"))
        cat = {x["id"]: x["name"] for x in d["categories"]}
        ids = {i["id"]: i["file_name"] for i in d["images"]}
        for i in d["images"]:
            im[i["file_name"]] = (c, i["width"], i["height"])
        for a in d["annotations"]:
            an[f"hydro:cable_{c}:{a['id']}"] = (ids[a["image_id"]], cat[a["category_id"]], a["bbox"], a["attributes"], c)
    rows = {r["tep"]: r for r in csv.DictReader(open(SP / "hydro_split_v1.csv", encoding="utf-8", newline=""))}
    lock = json.loads((SP / "split_hydro_lock.json").read_text(encoding="utf-8"))
    return im, an, rows, lock


def fid(fn):
    return "hydro:" + fn.rsplit(".", 1)[0]


def test_t005_T5a_khung(ds, goc):
    im, _, rows, _ = goc
    assert len(ds.frames) == 4798 == len(im)
    assert set(ds.frames) == {fid(f) for f in im}
    for fn, (c, w, h) in im.items():
        f = ds.frames[fid(fn)]
        assert (f.cable, f.width, f.height, f.video, f.frame_no) == (c, w, h, rows[fn]["video"], int(rows[fn]["khung"]))
        assert f.side == f.video[4] and f.pass_id == f.video[5:]


def test_t005_T5b_gold(ds, goc):
    _, an, _, _ = goc
    assert len(ds.gts) == 3864 == len(an)
    assert {g.gt_id for g in ds.gts} == set(an)
    for g in ds.gts:
        fn, lab, bb, at, c = an[g.gt_id]
        assert (g.frame_id, g.label, g.muc, g.rotation) == (fid(fn), lab, at["gradation"], float(at["rotation"]))
        assert g.source_group_id == g.physical_unit_id == f"C{c}:{at['anomaly_id']}"
        assert g.box_method == "rotation_correct" and g.box[2] > 0 and g.box[3] > 0
        if not at["rotation"]:
            f = ds.frames[g.frame_id]
            x, y, w, h = bb
            assert g.box == pytest.approx((x, y, w, h)) or x + w > f.width or y + h > f.height


def test_t005_T5b_box_xoay_khop_so_da_do(ds, goc):
    _, an, _, _ = goc
    xoay = [g for g in ds.gts if g.rotation]
    assert len(xoay) == 260                                             # CONS-018 §2.4
    assert sum(S.iou(g.box, tuple(an[g.gt_id][2])) < 0.5 for g in xoay) == 108


def test_t005_T5c_don_vi(ds):
    g = {x.source_group_id for x in ds.gts}
    assert len(g) == 193 and len({(x.source_group_id, x.label) for x in ds.gts}) == 236
    assert len(ds.clusters) == 114 and len(ds.groups) == 193
    mat = collections.defaultdict(set)
    for x in ds.gts:
        mat[x.source_group_id].add(ds.frames[x.frame_id].side)
    assert sum(len(v) == 2 for v in mat.values()) == 5


def test_t005_T5d_fold_khop_tep_khoa(ds, goc):
    *_, lock = goc
    H.kiem_sha(lock)
    assert lock["sha256"].startswith("774c59f3")
    for c in lock["fold_cum"]:
        for n in c["nhom"]:
            assert ds.clusters[ds.groups[n]] == c["fold"]
    for x in ds.gts:
        f = ds.frames[x.frame_id]
        assert f.independence_cluster_id == ds.groups[x.source_group_id] and f.fold == ds.clusters[f.independence_cluster_id]


def test_t005_T5e_clean_status_nguyen_gia_tri(ds, goc):
    _, _, rows, _ = goc
    assert all(ds.frames[fid(fn)].clean_status == r["clean_status"] for fn, r in rows.items())
    assert collections.Counter(f.clean_status for f in ds.frames.values()) == {"DEFECT_PRESENT": 2639, "CONFIRMED_CLEAN": 2127, "UNKNOWN_OR_UNOBSERVABLE": 32}
    assert all((f.fold is None) == (f.clean_status == "UNKNOWN_OR_UNOBSERVABLE") for f in ds.frames.values())


def test_t005_T5f_khong_nhan_doi(ds):
    assert len({g.gt_id for g in ds.gts}) == len(ds.gts) and all(g.frame_id in ds.frames for g in ds.gts)


def test_t005_T5g_truy_nguon(ds, goc):
    *_, lock = goc
    assert ds.gold_version["split_sha256"] == lock["sha256"] and ds.gold_version["sha_nhan_nguon"] == lock["sha_nhan_nguon"]
    assert all(len(f.file_sha256) == 64 for f in ds.frames.values())
    if FULL:
        assert ds.verify == "full" and all(len(f.image_content_id) == 64 for f in ds.frames.values())


def test_t005_T5_score_chay_duoc_tren_du_lieu_that(ds):
    e = D.eval_set(ds)
    s = S.score_set([], e)
    r = S.recall_detect_pair(s)
    assert (r.numerator, r.denominator) == (0, 236)
    us, info = S.metric_units(s, "recall_detect_pair")
    assert sum(u.den for u in us) == 236 and info["n_clusters_truoc"] == 114
    p = S.metric_units(s, "precision")[0]
    assert sum(u.den for u in p) == 0
