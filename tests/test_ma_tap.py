"""ALN-FID-002 v0.7 §5 (QĐ 352 / 353 / 358 / 359) — bộ mã tập + chặn rò theo mã. Viết đỏ trước, code `src/autoline/ma_tap.py`."""
import json
import sys
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from autoline import leak_guard as G  # noqa: E402
from autoline import ma_tap as MT  # noqa: E402

S09 = "val_anomaly_new_inspection_09_unspecified_f00004393_000744"
S14 = "val_anomaly_new_inspection_14_unspecified_f00000100_000001"
S04 = "val_anomaly_new_inspection_04_unspecified_f00004393_000744"
SOLD = "val_normal_old_old_video_1_k_655xxx_win_20240617_10_06_12_pro_unspecified_f00040320_000088"


def test_regex_ma_hop_le_va_khong_fold():
    for m in ("TR-LV", "TR-LV-pilot", "TR-LV-L01", "VA-LV-e3", "EF-LV-p09", "TG-LV-v1", "RP-HY-v1", "LG-LV-v15", "TR-HY", "CA-LV-x113"):
        assert MT.hop_le(m), m
    for m in ("TR-HY-f1", "VA-HY-f5", "HY-236", "XX-LV", "tr-lv", ""):
        assert not MT.hop_le(m), m


def test_registry_that_sach():
    assert MT.kiem() == []


def test_moi_video_linevue_dung_mot_ma():
    sp = json.loads((ROOT / "projects/autoline/split/linevue/split_linevue_v1.json").read_text(encoding="utf-8"))
    runs = {r for vs in sp["video"].values() for r in vs} | {"old_defect_folder"}
    vm = MT.video_ma_tap()
    assert runs == set(vm), (runs ^ set(vm))
    assert all(MT.hop_le(m) for m in vm.values())


def test_hydro_mot_ma_khong_fold():
    src = yaml.safe_load((ROOT / "configs/data_sources.yaml").read_text(encoding="utf-8"))
    hy = [d for d in src["datasets"] if d["id"] == "ALN-DS-002"][0]
    assert hy["ma_tap"] == "TR-HY" and not MT.FOLD_RE.search(hy["ma_tap"])


def test_09_ra_khoi_gold_videos_van_chan_train():
    raw = MT.doc_registry()
    assert "new_inspection_09" not in {g["video"] for g in raw["gold_videos"]}
    assert raw["video_ma_tap"]["inspection_09"] == "EF-LV-p09"
    reg = G.load_registry()
    assert {"new_inspection_09", "new_inspection_14"} <= reg["gold"]


def test_tg_lv_v1_khong_dat_to_hop():
    assert "TG-LV-v1" in MT.doc_registry()["tg_khong_dat_to_hop"]


def test_anh_nhieu_tap_con_van_mot_ma_chinh():
    raw = MT.doc_registry()
    assert MT.ma_tap_anh(S04, raw) == "TR-LV"          # ma chinh theo video, khong phu thuoc so bo nhan
    assert MT.ma_tap_anh(SOLD, raw) == "CA-LV-old"


def test_luat_chan_theo_ma():
    raw = MT.doc_registry()
    assert MT.anh_bi_chan(S09, [], raw)                                    # video EF
    assert MT.anh_bi_chan(S14, [], raw)                                    # video TG
    assert MT.anh_bi_chan(SOLD, ["bo_moi"], raw, {"bo_moi": "TR-LV-moi"})  # anh CA moi -> chan (QD 359 cau 3)
    assert MT.anh_bi_chan(SOLD, ["pilot_t11"], raw, {"pilot_t11": "TR-LV-pilot"}) is None   # lich su giu
    assert MT.anh_bi_chan(S04, ["gold_e3"], raw, {"gold_e3": "VA-LV-e3"})                  # tap con VA
    assert MT.anh_bi_chan(S04, ["e2"], raw, {"e2": "EF-LV-e2"}) is None                     # EF-LV-e2 khong chan (FID-002 §3.2)
    assert MT.anh_bi_chan(S04, ["rp"], raw, {"rp": "RP-LV-v1"})                             # RP chan
    assert MT.anh_bi_chan(S04, ["x"], raw, {"x": "CA-LV-y143"})                             # tap con CA chan (CA-LV-x113 mo theo QD 386)
    assert MT.anh_bi_chan(S04, ["x"], raw, {"x": "CA-LV-x113"}) is None                     # QD 386 (Andy Tin #2463): X113 ra khoi chan train
    assert MT.anh_bi_chan(S04, ["p"], raw, {"p": "TR-LV-pilot"}) is None


def _ds(tmp_path, ten):
    d = tmp_path / "ds"
    (d / "train").mkdir(parents=True)
    (d / "train" / "_annotations.coco.json").write_text(json.dumps({"images": [{"file_name": ten}]}), encoding="utf-8")
    return d


def test_anh_dan_xuat_tu_ef_khong_lot_train(tmp_path):
    """O cat tu anh `_09` (EF) qua lineage -> R20 (anh dan xuat ke thua ma anh goc)."""
    lin = {"Z01": {"path": f"anomaly/{S09}.jpg", "sha256": "x" * 64, "bo": "pilot_t11", "vai_tro": "train", "ma_tap": "TR-LV-pilot"}}
    with pytest.raises(G.LeakGuardError):
        G.check_train_dir(_ds(tmp_path, "Z01__o3.jpg"), G.load_registry(), lineage=lin)


def test_anh_dan_xuat_ca_moi_bi_chan_lich_su_qua(tmp_path):
    reg = G.load_registry()
    xa = SOLD.replace("f00040320", "f00001000")          # khung xa cum gold E3-15 (SOLD = chinh anh E3-15)
    assert G.gold_hit(G.gold_lock(reg), xa) is None
    moi = {"Z02": {"path": f"good/{xa}.jpg", "sha256": "y" * 64, "bo": "bo_moi", "vai_tro": "train", "ma_tap": "TR-LV-moi"}}
    with pytest.raises(G.LeakGuardError):
        G.check_train_dir(_ds(tmp_path, "Z02__o1.jpg"), reg, lineage=moi)
    cu = {"Z02": {**moi["Z02"], "bo": "pilot_t11", "ma_tap": "TR-LV-pilot"}}
    assert G.check_train_dir(_ds(tmp_path / "b", "Z02__o1.jpg"), reg, lineage=cu) == 1


def test_registry_cu_khong_raw_khong_doi_hanh_vi():
    """reg dung tay (test cu, khong `_raw`) -> luat ma tap bo qua, giu hanh vi cu."""
    assert G._chan_ma_tap({"gold": set()}, SOLD, {"bo": "bo_moi", "ma_tap": "TR-LV-moi"}) is None
