"""ALN-FID-002 v0.6 §5 (QĐ 154 / 155): chia LineVue theo video · chọn ~10 khung `_09` · chấm điểm · sổ đọc `_14` · chặn train E3 / Q4.
Dữ liệu dựng tay + kiểm trên kho thật (bỏ qua nếu không có data/raw/linevue)."""
import json
from pathlib import Path

import numpy as np
import pytest

import autoline.leak_guard as LG
import autoline.split.linevue as L

ROOT = Path(__file__).resolve().parents[1]
KHO = ROOT / "data/raw/linevue/manifest_sha256.json"


def ten(lab, run, frame, idx=1):
    d = "anomaly" if lab == "anomaly" else "good"
    pre = "val_anomaly" if lab == "anomaly" else "val_normal"
    return {"path": f"{d}/{pre}_new_inspection_{run}_unspecified_f{frame:08d}_{idx:06d}.jpg", "sha256": f"{run}{lab}{frame:08d}"}


def kho_mau():
    tep = [ten("anomaly", "04", f) for f in (100, 110, 500)] + [ten("good", "04", 900)]
    tep += [ten("anomaly", "09", f, i) for i, f in enumerate((10, 20, 30, 200, 210, 1000, 3000, 5000, 7000, 9000, 11000, 13000, 15000))]
    tep += [ten("good", "09", f, 50 + i) for i, f in enumerate((400, 2000, 4000, 6000))]
    tep += [ten("anomaly", "14", 50), ten("good", "14", 60)]
    tep += [{"path": "anomaly/val_anomaly_old_old_defect_folder_unspecified_idx000112_000112.jpg", "sha256": "x1"}]
    return {"tep": tep}


# ---------------------------------------------------------------- §3.1 vai theo video
def test_vai_theo_video():
    v = L.vai_theo_video(kho_mau())
    by = {r["path"]: r["vai"] for r in v}
    assert all(by[t["path"]] == "nghiem_thu_09" for t in kho_mau()["tep"] if "inspection_09" in t["path"])
    assert all(by[t["path"]] == "test_14" for t in kho_mau()["tep"] if "inspection_14" in t["path"])
    assert all(by[t["path"]] == "train" for t in kho_mau()["tep"] if "inspection_04" in t["path"] or "old_defect" in t["path"])
    assert len(v) == len(kho_mau()["tep"])


def test_vai_ten_la_bao_loi():
    with pytest.raises(L.ChiaLoi):
        L.vai_theo_video({"tep": [{"path": "anomaly/la_qua.jpg", "sha256": "z"}]})


@pytest.mark.skipif(not KHO.is_file(), reason="không có kho LineVue")
def test_vai_kho_that_15_1_1():
    v = L.vai_theo_video(json.loads(KHO.read_text(encoding="utf-8")))
    runs = {}
    for r in v:
        if r["run"]:
            runs.setdefault(r["vai"], set()).add(r["run"])
    assert len(runs["train"]) == 15 and runs["nghiem_thu_09"] == {"inspection_09"} and runs["test_14"] == {"inspection_14"}
    dem = {k: sum(1 for r in v if r["vai"] == k) for k in ("train", "nghiem_thu_09", "test_14")}
    assert dem["nghiem_thu_09"] == 194 and dem["test_14"] == 226


# ---------------------------------------------------------------- §3.3 chọn ~10 khung `_09`
def test_chon_09_lap_lai_va_dung_luat():
    a = L.chon_khung_09(kho_mau(), n_anomaly=8, n_good=2, seed=7)
    b = L.chon_khung_09(kho_mau(), n_anomaly=8, n_good=2, seed=7)
    assert a == b
    assert len(a) == 10 and sum(x["label"] == "anomaly" for x in a) == 8 and sum(x["label"] == "good" for x in a) == 2
    assert len({x["cum"] for x in a}) == 10                                   # mỗi cụm một khung
    assert all("inspection_09" in x["path"] for x in a)


def test_chon_09_khung_giua_cum():
    a = L.chon_khung_09(kho_mau(), n_anomaly=20, n_good=0, seed=7)          # lấy hết cụm anomaly
    cum0 = [x for x in a if x["frame"] in (10, 20, 30)]
    assert len(cum0) == 1 and cum0[0]["frame"] == 20


def test_chon_09_it_cum_lay_het():
    a = L.chon_khung_09(kho_mau(), n_anomaly=100, n_good=100, seed=1)
    assert sum(x["label"] == "anomaly" for x in a) == 10 and sum(x["label"] == "good" for x in a) == 4


# ---------------------------------------------------------------- §3.3 chấm điểm
def test_cham_diem_trung_sot_thua():
    diem = [{"x": 15, "y": 15, "loai": "loi"}, {"x": 100, "y": 100, "loai": "loi"}, {"x": 55, "y": 55, "loai": "bat_dinh"}]
    box = [[10, 10, 20, 20], [50, 50, 60, 60], [200, 200, 210, 210]]
    r = L.cham_diem(diem, box)
    assert (r["trung"], r["sot"], r["thua"], r["diem_loi"], r["box"]) == (1, 1, 1, 2, 3)


def test_cham_diem_anh_khong_loi():
    r = L.cham_diem([], [[0, 0, 5, 5]])
    assert (r["trung"], r["sot"], r["thua"]) == (0, 0, 1)


# ---------------------------------------------------------------- §3.1 / §4.5 sổ đọc
def test_mo_14_lan_hai_bi_tu_choi(tmp_path):
    so = tmp_path / "so_doc_14.jsonl"
    L.mo_test_14(so, muc_dich="ban giao")
    with pytest.raises(L.ChiaLoi):
        L.mo_test_14(so, muc_dich="lan hai")
    assert len(so.read_text(encoding="utf-8").splitlines()) == 1


def test_so_doc_09_ghi_moi_lan(tmp_path):
    so = tmp_path / "so_doc_09.jsonl"
    L.ghi_so_doc(so, tap="nghiem_thu_09", muc_dich="a")
    L.ghi_so_doc(so, tap="nghiem_thu_09", muc_dich="b")
    rows = [json.loads(x) for x in so.read_text(encoding="utf-8").splitlines()]
    assert [r["muc_dich"] for r in rows] == ["a", "b"] and all("luc" in r for r in rows)


# ---------------------------------------------------------------- §6 R2 gần trùng giữa video
def test_gan_trung_giua_video():
    h = np.array([0b0000, 0b0001, 0b1111, 0b1110], dtype=np.uint64)
    vid = ["a", "b", "a", "c"]
    d = L.min_hamming_khac_video(h, vid)
    assert d.tolist() == [1, 1, 1, 1]
    vid2 = ["a", "a", "b", "b"]
    assert L.min_hamming_khac_video(h, vid2).tolist() == [3, 3, 3, 3]


# ---------------------------------------------------------------- §3.5 chặn train E3 / Q4 (QĐ 154 / 155)
def test_leak_guard_chan_q4():
    reg = {"gold": set(), "gold_images": None, "chan_vai_tro": {"gold", "thuoc_quyet_dinh"}}
    lin = {"Q01": {"path": "anomaly/val_anomaly_new_inspection_04_unspecified_f00000100_000001.jpg", "sha256": "s", "vai_tro": "thuoc_quyet_dinh"},
           "P01": {"path": "anomaly/val_anomaly_new_inspection_04_unspecified_f00009000_000002.jpg", "sha256": "t", "vai_tro": "train"}}
    assert LG.check_train_images(["P01"], reg, lineage=lin) == 1
    with pytest.raises(LG.LeakGuardError):
        LG.check_train_images(["Q01"], reg, lineage=lin)


def test_so_gold_that_co_chan_vai_tro():
    reg = LG.load_registry()
    assert {"gold", "thuoc_quyet_dinh"} <= reg["chan_vai_tro"]
    lin = LG.lineage_bo_nhan()
    assert all("vai_tro" in r for r in lin.values())


# ---------------------------------------------------------------- §3.3 đọc điểm CVAT (scripts/cvat_09.py)
def test_cvat_09_doc_diem():
    import sys
    sys.path.insert(0, str(ROOT / "scripts"))
    import cvat_09 as N
    anh = [{"ma": "N09-01", "path": "a/x1.jpg", "ten": "x1.jpg", "sha256": "1"}, {"ma": "N09-02", "path": "a/x2.jpg", "ten": "x2.jpg", "sha256": "2"},
           {"ma": "N09-03", "path": "a/x3.jpg", "ten": "x3.jpg", "sha256": "3"}]
    labels = [{"id": 1, "name": "loi"}, {"id": 2, "name": "bat_dinh"}, {"id": 3, "name": "khong_loi"}, {"id": 4, "name": "loi_box"}]
    shapes = [{"type": "points", "label_id": 1, "frame": 0, "points": [10, 20, 30, 40]}, {"type": "points", "label_id": 2, "frame": 0, "points": [5, 5]}]
    r = N.doc_diem(shapes, [{"label_id": 3, "frame": 1}], labels, ["x1.jpg", "x2.jpg", "x3.jpg"], anh)
    assert r["so_diem_loi"] == 2 and r["so_bat_dinh"] == 1 and r["con_thieu"] == ["N09-03"] and r["mau_thuan"] == []
    assert r["anh"]["N09-02"]["khong_loi"] is True
    rb = N.doc_diem([{"type": "rectangle", "label_id": 4, "frame": 2, "points": [10, 10, 30, 50]}], [], labels, ["x1.jpg", "x2.jpg", "x3.jpg"], anh)
    assert rb["anh"]["N09-03"]["diem"] == [{"x": 20.0, "y": 30.0, "loai": "loi"}]
    with pytest.raises(ValueError):
        N.doc_diem([{"type": "rectangle", "label_id": 1, "frame": 0, "points": [0, 0, 1, 1]}], [], labels, ["x1.jpg", "x2.jpg", "x3.jpg"], anh)