"""ALN-FID-005 v1.3 §3.1, §5 canary 005.D1–D16 — `data`. Bo Hydro thu nho dung tay; nhan + tep chia sinh trong test.
Cum A = C1:000_01 + C1:000_02 (chung khung f3, 000_01 co 2 mat A / B) fold 0 · C2:000_01 fold 1 (cung anomaly_id, khac cap) · C3:001_00 fold 2."""
import csv
import hashlib
import json

import numpy as np
import pytest
from PIL import Image

from autoline import data as D, score as S
from autoline.split import hydro as H

W, H_ = 100, 80
CAT = [{"id": 1, "name": "broken strand"}, {"id": 2, "name": "deposit"}]


def sha(b):
    return hashlib.sha256(b).hexdigest()


class Bo:
    """Dung bo du lieu tren dia; test sua self.* truoc khi goi ghi()."""

    def __init__(self, tmp):
        self.raw, self.sp = tmp / "raw", tmp / "split"
        self.img = {1: [("Cable_1/images/01/C01_A01_frame_000000.png", 1), ("Cable_1/images/01/C01_A01_frame_000003.png", 2),
                        ("Cable_1/images/01/C01_A01_frame_000006.png", 3), ("Cable_1/images/02/C01_B01_frame_000000.png", 4)],
                    2: [("Cable_2/images/01/C02_A01_frame_000000.png", 5)], 3: [("Cable_3/images/01/C03_A01_frame_000000.png", 6)]}
        at = lambda a, r=0.0, g="light": {"gradation": g, "rotation": r, "anomaly_id": a}  # noqa: E731
        self.ann = {1: [(1, 1, 1, [10, 10, 20, 4], at("000_01")), (2, 2, 1, [10, 10, 20, 4], at("000_01")), (3, 2, 2, [40, 10, 20, 4], at("000_02", g="important")),
                        (4, 4, 1, [10, 10, 20, 4], at("000_01"))],
                    2: [(1, 5, 2, [10, 10, 20, 4], at("000_01", 90.0))], 3: [(1, 6, 1, [5, 5, 10, 10], at("001_00"))]}
        self.cum = [{"nhom": ["C1:000_01", "C1:000_02"], "fold": 0}, {"nhom": ["C2:000_01"], "fold": 1}, {"nhom": ["C3:001_00"], "fold": 2}]
        self.rows = [["Cable_1/images/01/C01_A01_frame_000000.png", "C01_A01", 0, "C1:000_01", 0, "DEFECT_PRESENT", "", "co_box"],
                     ["Cable_1/images/01/C01_A01_frame_000003.png", "C01_A01", 3, "C1:000_01|C1:000_02", 0, "DEFECT_PRESENT", "", "co_box"],
                     ["Cable_1/images/01/C01_A01_frame_000006.png", "C01_A01", 6, "", 0, "CONFIRMED_CLEAN", "dataset_nominal", "gan_nhat"],
                     ["Cable_1/images/02/C01_B01_frame_000000.png", "C01_B01", 0, "C1:000_01", 0, "DEFECT_PRESENT", "", "co_box"],
                     ["Cable_2/images/01/C02_A01_frame_000000.png", "C02_A01", 0, "C2:000_01", 1, "DEFECT_PRESENT", "", "co_box"],
                     ["Cable_3/images/01/C03_A01_frame_000000.png", "C03_A01", 0, "C3:001_00", 2, "DEFECT_PRESENT", "", "co_box"]]
        self.sua_sha_cum = None
        self.nen = {}

    def ghi(self):
        self.sp.mkdir(parents=True, exist_ok=True)
        tep, nhan = [], {}
        for c in (1, 2, 3):
            ims = []
            for fn, i in self.img[c]:
                p = self.raw / fn
                p.parent.mkdir(parents=True, exist_ok=True)
                Image.fromarray(np.full((H_, W, 3), i * 20, np.uint8)).save(p, compress_level=self.nen.get(fn, 6))
                tep.append({"path": fn, "sha256": sha(p.read_bytes()), "bytes": p.stat().st_size})
                ims.append({"id": i, "width": W, "height": H_, "file_name": fn})
            b = json.dumps({"categories": CAT, "images": ims, "annotations": [{"id": a, "image_id": im, "category_id": k, "bbox": bb, "attributes": t} for a, im, k, bb, t in self.ann[c]]}).encode()
            (self.raw / f"cable_{c}.json").write_bytes(b)
            nhan[f"cable_{c}.json"] = sha(b)
        (self.raw / "manifest_sha256.json").write_text(json.dumps({"tep": tep}), encoding="utf-8")
        self.manifest = tep
        lock = {"fold_cum": self.cum, "sha256": self.sua_sha_cum or H.sha_lock(self.cum), "sha_nhan_nguon": nhan}
        (self.sp / "split_hydro_lock.json").write_text(json.dumps(lock), encoding="utf-8")
        with open(self.sp / "hydro_split_v1.csv", "w", encoding="utf-8", newline="") as fp:
            w = csv.writer(fp)
            w.writerow(["tep", "video", "khung", "nhom", "fold", "clean_status", "clean_basis", "assignment_reason"])
            w.writerows(self.rows)
        return self

    def nap(self, **kw):
        return D.load_hydro(self.raw, self.sp, **kw)


@pytest.fixture
def bo(tmp_path):
    return Bo(tmp_path)


FID = "hydro:Cable_1/images/01/C01_A01_frame_000000"


# ---------------------------------------------------------------- schema
def test_t005_schema_khung(bo):
    f = bo.ghi().nap().frames[FID]
    assert (f.filename, f.domain, f.width, f.height, f.cable, f.video, f.side, f.pass_id, f.frame_no) == ("C01_A01_frame_000000.png", "hydro", W, H_, 1, "C01_A01", "A", "01", 0)
    assert f.clean_status == "DEFECT_PRESENT" and f.fold == 0 and f.independence_cluster_id == "hydro:C1:000_01"
    assert len(f.file_sha256) == 64 and len(f.image_content_id) == 64 and f.file_sha256 != f.image_content_id


def test_t005_schema_gold(bo):
    g = next(x for x in bo.ghi().nap().gts if x.gt_id == "hydro:cable_1:3")
    assert (g.label, g.muc, g.rotation, g.source_group_id, g.physical_unit_id) == ("deposit", "important", 0.0, "C1:000_02", "C1:000_02")
    assert g.box == (40.0, 10.0, 20.0, 4.0) and g.box_method == "rotation_correct"
    assert g.frame_id == "hydro:Cable_1/images/01/C01_A01_frame_000003"


def test_t005_dataset_truong(bo):
    d = bo.ghi().nap()
    assert len(d.frames) == 6 and len(d.gts) == 6
    assert d.groups == {"C1:000_01": "hydro:C1:000_01", "C1:000_02": "hydro:C1:000_01", "C2:000_01": "hydro:C2:000_01", "C3:001_00": "hydro:C3:001_00"}
    assert d.clusters == {"hydro:C1:000_01": 0, "hydro:C2:000_01": 1, "hydro:C3:001_00": 2}
    assert d.gold_version["box_method"] == "rotation_correct" and d.gold_version["split_sha256"] == H.sha_lock(bo.cum)
    assert d.taxonomy_version and d.annotation_policy_version


# ---------------------------------------------------------------- D1, D12 khoa nhom
def test_t005_D1_nhom_khong_tach_mat(bo):
    d = bo.ghi().nap()
    g = [x for x in d.gts if x.source_group_id == "C1:000_01"]
    assert {d.frames[x.frame_id].side for x in g} == {"A", "B"} and len(g) == 3


@pytest.mark.parametrize("cap", [1, "1", "01"])
def test_t005_D12_cung_khoa(cap):
    assert D.group_key(cap, "000_01") == "C1:000_01"


@pytest.mark.parametrize("cap,an", [(9, "a"), ("x", "a"), (None, "a"), (True, "a"), (1, ""), (1, None)])
def test_t005_D12_gia_tri_loi(cap, an):
    with pytest.raises(D.DataError):
        D.group_key(cap, an)


def test_t005_group_key_mot_ham_voi_split():
    assert D.group_key is H.group_key


def test_t005_cung_anomaly_id_khac_cap_hai_nhom(bo):
    assert {g.source_group_id for g in bo.ghi().nap().gts if g.source_group_id.endswith("000_01")} == {"C1:000_01", "C2:000_01"}


# ---------------------------------------------------------------- D2
def test_t005_D2_subset_khung_la(bo):
    d = bo.ghi().nap()
    assert len(d.subset([FID]).frames) == 1 and len(d.subset([FID]).gts) == 1
    with pytest.raises(KeyError):
        d.subset(["hydro:lac"])


# ---------------------------------------------------------------- D3 thieu truong
@pytest.mark.parametrize("k", ["gradation", "rotation", "anomaly_id"])
def test_t005_D3_mat_truong(bo, k):
    a, im, c, b, t = bo.ann[3][0]
    bo.ann[3][0] = (a, im, c, b, {x: v for x, v in t.items() if x != k})
    with pytest.raises(D.DataError):
        bo.ghi().nap()


# ---------------------------------------------------------------- D4, D7, D10, D11 noi tep chia
def test_t005_D4_khoa_lech_dinh_dang(bo):
    bo.rows[0][3] = "C01:000_01"                 # dang LVL
    with pytest.raises(D.DataError):
        bo.ghi().nap()


def test_t005_D4_khoa_lech_trong_tep_khoa(bo):
    bo.cum[1]["nhom"] = ["C02:000_01"]
    with pytest.raises(D.DataError):
        bo.ghi().nap()


def test_t005_D7_khung_thieu_trong_tep_chia(bo):
    del bo.rows[2]
    with pytest.raises(D.DataError):
        bo.ghi().nap()


def test_t005_D7_dong_thua_trong_tep_chia(bo):
    bo.rows.append(["Cable_1/images/01/C01_A01_frame_000099.png", "C01_A01", 99, "", 0, "CONFIRMED_CLEAN", "", ""])
    with pytest.raises(D.DataError):
        bo.ghi().nap()


def test_t005_D7_nhom_thieu_trong_tep_khoa(bo):
    bo.cum = bo.cum[:2]
    with pytest.raises(D.DataError):
        bo.ghi().nap()


def test_t005_D7_sha_tep_khoa_lech(bo):
    bo.sua_sha_cum = "0" * 64
    with pytest.raises(H.SplitError):
        bo.ghi().nap()


def test_t005_D7_sha_nhan_nguon_lech(bo):
    bo.ghi()
    p = bo.raw / "cable_2.json"
    p.write_bytes(p.read_bytes() + b" ")
    with pytest.raises(D.DataError):
        bo.nap()


def test_t005_D10_khung_hai_dong(bo):
    bo.rows.append(list(bo.rows[0]))
    with pytest.raises(D.DataError):
        bo.ghi().nap()


def test_t005_D10_nhom_o_hai_cum(bo):
    bo.cum.append({"nhom": ["C2:000_01"], "fold": 3})
    with pytest.raises(D.DataError, match="o 2 cum"):
        bo.ghi().nap()


def test_t005_D11_hai_khung_cung_cum_khac_fold(bo):
    bo.rows[1][4] = 3
    with pytest.raises(D.DataError):
        bo.ghi().nap()


def test_t005_D11_khung_mang_nhom_2_cum(bo):
    bo.cum = [{"nhom": ["C1:000_01"], "fold": 0}, {"nhom": ["C1:000_02"], "fold": 0}, {"nhom": ["C2:000_01"], "fold": 1}, {"nhom": ["C3:001_00"], "fold": 2}]
    with pytest.raises(D.DataError):
        bo.ghi().nap()


# ---------------------------------------------------------------- D5, D6, Q1
def test_t005_D5_C28_doi_cach_lay_box_khac_gold_version(bo):
    bo.ghi()
    a, b = bo.nap(), bo.nap(box_method="raw_bbox")
    assert a.gold_version_id != b.gold_version_id and b.gold_version["box_method"] == "raw_bbox"
    p = next(g for g in a.gts if g.gt_id == "hydro:cable_2:1")
    q = next(g for g in b.gts if g.gt_id == "hydro:cable_2:1")
    assert q.box == (10, 10, 20, 4) and p.box == pytest.approx((18, 2, 4, 20))   # xoay 90 quanh tam (20, 12)


def test_t005_D5_cach_lay_box_la(bo):
    with pytest.raises(D.DataError):
        bo.ghi().nap(box_method="old")


def test_t005_rotated_aabb_cat_da_giac_truoc():
    # hinh thoi tam (-5, 0), nua cheo 14,142: cat da giac theo x >= 0, y >= 0 -> canh 9,142 x 9,142; bao roi cat se ra cao 14,142
    x, y, w, h = D.rotated_aabb(-15, -10, 20, 20, 45, 100, 100)
    assert (x, y) == pytest.approx((0, 0)) and (w, h) == pytest.approx((9.1421, 9.1421), abs=1e-3)


def test_t005_rotated_aabb_ngoai_anh():
    assert D.rotated_aabb(200, 200, 10, 10, 30, 100, 100) == (0.0, 0.0, 0.0, 0.0)


def test_t005_D6_gt_id_doc_lap_thu_tu(bo):
    a = {g.gt_id: g.box for g in bo.ghi().nap().gts}
    bo.ann[1] = bo.ann[1][::-1]
    assert {g.gt_id: g.box for g in bo.ghi().nap().gts} == a


# ---------------------------------------------------------------- D8 clean_status chi doc tu tep chia
def test_t005_D8_clean_status_tu_tep_chia(bo):
    bo.rows[2][5], bo.rows[2][4] = "UNKNOWN_OR_UNOBSERVABLE", ""
    d = bo.ghi().nap()
    f = d.frames["hydro:Cable_1/images/01/C01_A01_frame_000006"]
    assert f.clean_status == "UNKNOWN_OR_UNOBSERVABLE" and f.fold is None and f.independence_cluster_id is None


# ---------------------------------------------------------------- D9, D13, D14 dinh danh
def test_t005_D13_cung_ten_khac_duong_dan(bo):
    bo.img[1].append(("Cable_1/images/09/C01_A01_frame_000006.png", 7))
    bo.rows.append(["Cable_1/images/09/C01_A01_frame_000006.png", "C01_A01", 6, "", 0, "CONFIRMED_CLEAN", "dataset_nominal", "gan_nhat"])
    d = bo.ghi().nap()
    assert len(d.frames) == 7
    assert {"hydro:Cable_1/images/09/C01_A01_frame_000006", "hydro:Cable_1/images/01/C01_A01_frame_000006"} <= set(d.frames)


def test_t005_D9_frame_id_trung_loi(bo):
    bo.img[2].append(("Cable_1/images/01/C01_A01_frame_000000.png", 8))
    with pytest.raises(D.DataError, match="frame_id trung"):
        bo.ghi().nap()


def test_t005_D14_gt_id_trung(bo):
    a = bo.ann[3][0]
    bo.ann[3].append(a)
    with pytest.raises(D.DataError):
        bo.ghi().nap()


# ---------------------------------------------------------------- D15, hash
def test_t005_D15_anh_bi_sua_sau_manifest(bo):
    bo.ghi()
    Image.fromarray(np.full((H_, W, 3), 255, np.uint8)).save(bo.raw / bo.img[3][0][0])
    with pytest.raises(D.DataError):
        bo.nap()


def test_t005_D15_anh_thieu_trong_manifest(bo):
    bo.ghi()
    (bo.raw / "manifest_sha256.json").write_text(json.dumps({"tep": bo.manifest[:-1]}), encoding="utf-8")
    with pytest.raises(D.DataError):
        bo.nap()


def test_t005_image_content_id_theo_pixel(bo):
    bo.img[3] = [("Cable_3/images/01/C03_A01_frame_000000.png", 5)]               # cung pixel voi anh cap 2
    a, _, c, b, t = bo.ann[3][0]
    bo.ann[3][0] = (a, 5, c, b, t)
    bo.nen["Cable_3/images/01/C03_A01_frame_000000.png"] = 0                       # khac byte, cung pixel (FID-005 §3.1)
    d = bo.ghi().nap()
    a, b = d.frames["hydro:Cable_3/images/01/C03_A01_frame_000000"], d.frames["hydro:Cable_2/images/01/C02_A01_frame_000000"]
    assert a.image_content_id == b.image_content_id and len(d.duplicates) == 1
    assert a.file_sha256 != b.file_sha256


def test_t005_manifest_mode_khong_chinh_thuc(bo):
    d = bo.ghi().nap(verify="manifest")
    assert d.verify == "manifest" and d.frames[FID].image_content_id is None and len(d.frames[FID].file_sha256) == 64


# ---------------------------------------------------------------- noi voi score
def test_t005_data_vao_duoc_score(bo):
    d = bo.ghi().nap()
    e = D.eval_set(d)
    pred = [S.Pred(f"p{i}", g.frame_id, g.label, g.box) for i, g in enumerate(d.gts)]
    s = S.score_set(pred, e)
    assert S.recall_detect_pair(s).value == 1.0 and S.coverage(s, "raw").value == 1.0
    assert S.metric_units(s, "recall_detect_pair")[1]["n_clusters_sau"] == 3
