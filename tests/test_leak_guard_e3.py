"""ALN-FID-013 v1.2 §3.3b (QĐ 114 / 115, ALN-163) — khoa gold E3 theo TOAN cum khung o moi pipeline.
Canary T5b–T5h, T5k, T5l: moi tinh huong do DUNG ma R. Phan "that" (T5g / T5h / T5k / hoi to) chay tren 20 anh E3 that + kho LineVue;
may khong co du lieu (laptop) -> skip, khong tinh la qua."""
import hashlib
import json
from pathlib import Path

import pytest
import yaml

import autoline.leak_guard as G
from autoline.leak_guard import LeakGuardError, LeakGuardInconclusive

ROOT = Path(__file__).resolve().parents[1]
KHO_THAT = ROOT / "data" / "raw" / "linevue" / "manifest_sha256.json"
co_du_lieu = pytest.mark.skipif(not KHO_THAT.exists(), reason="khong co kho LineVue tren may")


def ten(f, run=5, lab="anomaly"):
    return f"val_{'normal' if lab == 'good' else lab}_new_inspection_{run:02d}_unspecified_f{f:08d}_{f:06d}"


def expect(code, fn, *a, exc=LeakGuardError, **k):
    with pytest.raises(exc) as e:
        fn(*a, **k)
    assert e.value.code == code, e.value
    return e.value


@pytest.fixture
def kho(tmp_path):
    """Kho gia: luot 05 khung 100 (gold G1) -> 120 -> 145 (cum noi qua 120, 145 - 100 = 45 > 30) · 500 · 900; luot 07 khung 100."""
    tep = []
    for run, f, lab in ((5, 100, "anomaly"), (5, 120, "good"), (5, 145, "anomaly"), (5, 500, "anomaly"), (5, 900, "anomaly"), (7, 100, "anomaly")):
        tep.append({"path": f"{lab}/{ten(f, run, lab)}.jpg", "sha256": f"s{run}_{f}", "bytes": 1})
    m = tmp_path / "kho.json"
    m.write_text(json.dumps({"tep": tep}), encoding="utf-8")
    return m


@pytest.fixture
def reg(tmp_path, kho):
    ds = {"e3": [{"ma": "G1", "path": f"anomaly/{ten(100)}.jpg", "sha256": "s5_100", "video": "new_inspection_05", "frame": 100}]}
    dsp = tmp_path / "ds.json"
    dsp.write_text(json.dumps(ds), encoding="utf-8")
    p = tmp_path / "reg.yaml"
    p.write_text(yaml.safe_dump({"schema_version": 1, "gold_videos": [{"video": "new_inspection_09"}], "quarantined_videos": [],
                                 "releases": [], "banned_label_sources": ["linevue_v15"], "contaminated_models": [],
                                 "gold_images": {"danh_sach": str(dsp), "danh_sach_sha256": hashlib.sha256(dsp.read_bytes()).hexdigest(),
                                                 "khoa_ds": "e3", "kho": str(kho), "gap_khung": 30,
                                                 "anh": [{"ma": "G1", "path": ds["e3"][0]["path"], "sha256": "s5_100",
                                                          "run": "inspection_05", "frame": 100}]}}), encoding="utf-8")
    return p


def rec(stem, sha=None, parent=None, video="new_inspection_05"):
    return {"image_id": stem, "source_video": video, "label_source": "andy", "parent_image_id": parent,
            "source_file_sha256": sha or f"x{stem}", "canonical_pixel_sha256": sha or f"y{stem}"}


def man(tmp_path, records, name="m.json"):
    return G.write_manifest(tmp_path / name, "training_eligible", records)


# ---------------------------------------------------------------- T5b–T5f, T5k (fixture)
def test_T5b_anh_gold_trong_train(tmp_path, reg):
    e = expect("R20", G.preflight, "train", manifest=man(tmp_path, [rec(ten(100))]), registry=reg)
    assert ten(100) in e.violations


def test_T5b_trung_sha_gold_ten_khac(tmp_path, reg):              # cung pixel, doi ten tep -> van chan
    expect("R20", G.preflight, "train", manifest=man(tmp_path, [rec("anh_doi_ten", sha="s5_100", video="khac")]), registry=reg)


def test_T5c_T5k_cung_cum_noi_qua_anh_kho(tmp_path, reg):         # 145 cach gold 45 khung nhung cung cum (qua 120, gop anomaly / good)
    expect("R20", G.preflight, "train", manifest=man(tmp_path, [rec(ten(145))]), registry=reg)


def test_T5c_anh_moi_sat_mep_cum(tmp_path, reg):                  # anh khong co trong kho, cach mep cum (145) <= 30 khung
    expect("R20", G.preflight, "train", manifest=man(tmp_path, [rec(ten(170))]), registry=reg)


def test_T5d_khong_chan_nham(tmp_path, reg):                      # cung luot, ngoai cum + gap · luot khac cung so khung
    rep = G.preflight("train", manifest=man(tmp_path, [rec(ten(500)), rec(ten(176)), rec(ten(100, run=7), video="new_inspection_07")]), registry=reg)
    assert rep["status"] == "PASS" and rep["checked_count"] == 3


def test_T5e_o_dan_xuat_tu_anh_gold(tmp_path, reg):
    r = [rec(ten(100)), rec("o_cat_1", parent=ten(100))]
    G.write_manifest(tmp_path / "goc.json", "raw_inventory", [r[0]])
    m = G.write_manifest(tmp_path / "o.json", "derived", [r[1]], parent=tmp_path / "goc.json")
    expect("R20", G.preflight, "train", manifest=m, registry=reg)


def test_T5f_cung_luot_khong_co_khung(tmp_path, reg):
    expect("R20", G.preflight, "train", manifest=man(tmp_path, [rec("val_anomaly_new_inspection_05_khong_khung")]), registry=reg,
           exc=LeakGuardInconclusive)


def test_danh_sach_gold_bi_sua(tmp_path, reg):                    # bang chung: sha danh sach lech -> dung
    d = yaml.safe_load(reg.read_text(encoding="utf-8"))
    Path(d["gold_images"]["danh_sach"]).write_text("{}", encoding="utf-8")
    expect("EVID", G.preflight, "train", manifest=man(tmp_path, [rec(ten(500))]), registry=reg, exc=LeakGuardInconclusive)


# ---------------------------------------------------------------- T5l: moi diem vao doc cung khoa
def test_T5l_pseudo_label(tmp_path, reg):
    expect("R31", G.preflight, "pseudo_label", manifest=man(tmp_path, [rec(ten(145))]), registry=reg)


def test_T5l_vlm_anchor(tmp_path, reg):
    inv = G.write_manifest(tmp_path / "inv.json", "raw_inventory", [rec(ten(145))])
    a = G.write_anchors(tmp_path / "a.json", [{"anchor_id": "a1", "source_image_id": ten(145), "source_video": "x", "source_group": "g",
                                              "transformation": "crop", "sha256": "h", "audience": "model"}])
    req = G.build_request({"system": "s", "user": "u {image_id}", "sha256": G.sha256_bytes(b"s\nu {image_id}")}, "opq", b"px")
    expect("R30", G.preflight, "vlm_call", request=req, anchors=a, inventory=inv, registry=reg)


def test_T5l_thu_muc_train_coco(tmp_path, reg):                   # duong train that: thu muc COCO o anh "MA__tK.jpg"
    d = tmp_path / "dataset_f1"
    for sp, names in (("train", ["P1__t0.jpg", "P1__t1.jpg"]), ("valid", ["G1__t0.jpg"])):
        (d / sp).mkdir(parents=True)
        (d / sp / "_annotations.coco.json").write_text(json.dumps({"images": [{"file_name": n} for n in names]}), encoding="utf-8")
    nguon = {"P1": {"path": f"anomaly/{ten(500)}.jpg", "sha256": "s5_500"}, "G1": {"path": f"anomaly/{ten(100)}.jpg", "sha256": "s5_100"}}
    e = expect("R20", G.preflight, "train", dataset_dir=d, lineage=nguon, registry=reg)
    assert e.violations == ["valid/G1__t0.jpg"]
    expect("R20", G.preflight, "train", dataset_dir=d, lineage={"P1": nguon["P1"]}, registry=reg, exc=LeakGuardInconclusive)  # o khong ro nguon


def test_canary_khong_co_gold_images_van_nhu_cu(tmp_path):      # so gold cu (khong co gold_images) -> khong doi hanh vi
    p = tmp_path / "r.yaml"
    p.write_text(yaml.safe_dump({"schema_version": 1, "gold_videos": [], "quarantined_videos": [], "releases": [],
                                 "banned_label_sources": [], "contaminated_models": []}), encoding="utf-8")
    assert G.preflight("train", manifest=man(tmp_path, [rec(ten(100))]), registry=p)["status"] == "PASS"


# ---------------------------------------------------------------- T5j: gioi han bat buoc moi bao cao Stage 0
def _cd():
    import importlib.util
    s = importlib.util.spec_from_file_location("cd", ROOT / "scripts" / "check_docs.py")
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


def test_T5j_bao_cao_stage0_thieu_gioi_han(tmp_path):
    cd = _cd()
    a = tmp_path / "experiments" / "ALN-EXP-099_X"
    a.mkdir(parents=True)
    (a / "README.md").write_text("# X\nStage: 0\n## 4. Kết quả\nR 0,5\n", encoding="utf-8")
    b = tmp_path / "experiments" / "ALN-EXP-098_Y"
    b.mkdir(parents=True)
    (b / "README.md").write_text("# Y\n", encoding="utf-8")
    (b / "config.yaml").write_text("cham_tren: gold_e3\n", encoding="utf-8")
    c = tmp_path / "docs" / "records" / "reports" / "ALN-RPT-099_Z"
    c.mkdir(parents=True)
    (c / "README.md").write_text("# Z\n**Stage:** 0\n### Giới hạn gold E3\nCUNG_VIDEO_KHAC_KHUNG — cùng lượt quay, khác cụm\n", encoding="utf-8")
    d = tmp_path / "experiments" / "ALN-EXP-097_H"
    d.mkdir(parents=True)
    (d / "README.md").write_text("# Hydro\nStage: 2\n", encoding="utf-8")
    out = cd.stage0_gioi_han(tmp_path)
    assert len(out) == 2 and "ALN-EXP-099_X" in out[1] and "ALN-EXP-098_Y" in out[0]


def test_T5j_repo_that_sach():
    assert _cd().stage0_gioi_han(ROOT) == []


# ---------------------------------------------------------------- that: 20 anh E3 (T5g / T5h / T5k / tieu chi 9–10, 16)
@co_du_lieu
def test_T5g_20_anh_e3_that_bi_chan():
    reg = G.load_registry()
    lock = G.gold_lock(reg)
    assert lock["danh_sach_sha256"].startswith("8489faa9") and len(lock["anh"]) == 20
    e3 = json.loads((ROOT / "runs/ALN-135/e2_e3_danh_sach.json").read_text(encoding="utf-8"))["e3"]
    bad = [x["ma"] for x in e3 if G.gold_hit(lock, Path(x["path"]).stem, x["sha256"])]
    assert bad == [x["ma"] for x in e3]


@co_du_lieu
def test_T5h_o_cat_tu_e3_that(tmp_path):
    e3 = json.loads((ROOT / "runs/ALN-135/e2_e3_danh_sach.json").read_text(encoding="utf-8"))["e3"]
    d = tmp_path / "ds"
    (d / "train").mkdir(parents=True)
    (d / "train" / "_annotations.coco.json").write_text(json.dumps({"images": [{"file_name": "E3-05__t2.jpg"}]}), encoding="utf-8")
    expect("R20", G.preflight, "train", dataset_dir=d, lineage={x["ma"]: x for x in e3})


@co_du_lieu
def test_T5k_pilot_that_chi_P17_P19_bi_chan():                   # QĐ 114: cum cua E3-02 / E3-07 chua P19 / P17; 23 anh pilot con lai qua
    lock = G.gold_lock(G.load_registry())
    pl = json.loads((ROOT / "runs/ALN-044/pilot/danh_sach.json").read_text(encoding="utf-8"))["anh"]
    bad = sorted(p["ma"] for p in pl if G.gold_hit(lock, Path(p["path"]).stem, p["sha256"]))
    assert bad == ["P17", "P19"]
    assert sum(len(v) for v in lock["cum"].values()) == 20 and sum(c["so_anh_kho"] for c in lock["cum_info"]) == 97


@co_du_lieu
def test_cum_guard_trung_bang_dataset():                          # mot luat: guard va data_table dung chung ham gom cum
    import importlib.util
    s = importlib.util.spec_from_file_location("dt", ROOT / "scripts" / "data_table.py")
    dt = importlib.util.module_from_spec(s)
    s.loader.exec_module(dt)
    a = {k: v["linevue_cluster_id"] for k, v in dt._lv_rows(ROOT).items()}
    b = {k: v["linevue_cluster_id"] for k, v in G.lv_clusters(KHO_THAT).items()}
    assert a == b
