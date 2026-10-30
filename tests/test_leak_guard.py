"""ALN-FID-013 §5 — ma tran canary: moi luat mot tinh huong co y vi pham, phai do DUNG ma R cua dong do (T1–T13, T15, T16)."""
import json

import pytest
import yaml
from PIL import Image

import autoline.leak_guard as G
from autoline.leak_guard import LeakGuardError, LeakGuardInconclusive, preflight

SYS, USR = "You inspect power-line cables.", "List spaced strand, deposit defects in image {image_id}."
TPL = {"system": SYS, "user": USR, "sha256": G.sha256_bytes((SYS + "\n" + USR).encode("utf-8"))}


def rec(i, video="new_inspection_04", label="none", parent=None, sha=None, **kw):
    r = {"image_id": i, "source_video": video, "label_source": label, "parent_image_id": parent,
         "source_file_sha256": sha or f"f{i}", "canonical_pixel_sha256": sha or f"p{i}"}
    r.update(kw)
    return r


@pytest.fixture
def reg(tmp_path):
    p = tmp_path / "reg.yaml"
    p.write_text(yaml.safe_dump({"schema_version": 1,
                                 "gold_videos": [{"video": "new_inspection_09"}, {"video": "new_inspection_14"}],
                                 "quarantined_videos": [{"video": "old_old_defect_folder"}], "releases": [],
                                 "banned_label_sources": ["linevue_v15"],
                                 "contaminated_models": [{"model_id": "baseline_a_exp056"}]}), encoding="utf-8")
    return p


def man(tmp_path, records, name="m.json", kind="training_eligible", parent=None):
    return G.write_manifest(tmp_path / name, kind, records, parent)


def expect(code, fn, *a, exc=LeakGuardError, **k):
    with pytest.raises(exc) as e:
        fn(*a, **k)
    assert e.value.code == code, e.value
    return e.value


def req(oid="img_a", **over):
    r = G.build_request(TPL, oid, b"px")
    r.update(over)
    return r


# ---- R16 / R17 (LG-1)
def test_t1_ten_tep_trong_request(reg):
    expect("R16", preflight, "vlm_call", request=req(user="look at val_anomaly_x.jpg"), registry=reg)


def test_t2_bat_bien_request():
    G.check_invariant(req("img_a"), req("img_b", pixels=b"khac"))                    # chi khac pixel + ma: hop le
    expect("R16", G.check_invariant, req("img_a"), req("img_b", params={"hint": "x"}))


def test_t3_mime_theo_tep_goc(reg):
    expect("R16", preflight, "vlm_call", request=req(mime="image/png"), registry=reg)


def test_t3b_truong_la_trong_request(reg):
    expect("R16", preflight, "vlm_call", request=req(file_name="a"), registry=reg)


def test_t4_ten_hydro_trong_request_log_cache(reg):
    expect("R17", preflight, "vlm_call", request=req(user="C02_B01_frame_000376"), registry=reg)
    expect("R17", G.check_text, "log: C02_B01_frame_000376")
    expect("R16", G.check_text, {"cache_key": "anomaly/x.jpg"})


def test_ten_lop_trong_mau_co_dinh_duoc_phep(reg):
    assert preflight("vlm_call", request=req(), registry=reg)["status"] == "PASS"     # class card phai neu lop


def test_mau_sai_sha_bi_tu_choi():
    expect("R16", G.build_request, dict(TPL, user="khac {image_id}"), "img_a", b"px")


def test_ma_mo_va_cham_va_trung_hop_le():
    G.check_collisions([rec("img_a", sha="x"), rec("img_a", sha="x")])               # 2 tep cung pixel
    expect("R16", G.check_collisions, [rec("img_a", sha="x"), rec("img_a", sha="y")])


def test_ma_mo_tu_pixel_khong_tu_tep():
    a, b = Image.new("RGB", (4, 4), (9, 9, 9)), Image.new("RGB", (2, 8), (9, 9, 9))
    assert G.canonical_pixels(a)[1] == G.canonical_pixels(a.convert("RGBA"))[1]
    assert G.canonical_pixels(a)[1] != G.canonical_pixels(b)[1]                       # cung byte, khac co


# ---- R20 / R31 (LG-2)
def test_t5_anh_video_gold_trong_train(tmp_path, reg):
    expect("R20", preflight, "train", manifest=man(tmp_path, [rec("a"), rec("g", "new_inspection_09")]), registry=reg)


def test_t6a_crop_goc_gold_khong_tin_source_video_tu_khai(tmp_path, reg):
    raw = man(tmp_path, [rec("g", "new_inspection_14")], "raw.json", "raw_inventory")
    m = man(tmp_path, [rec("c", "new_inspection_04", parent="g")], "d.json", "derived", raw)
    expect("R20", preflight, "train", manifest=m, registry=reg)


def test_t6b_thieu_dong_doi(tmp_path, reg):
    m = man(tmp_path, [rec("c", parent="khong_co")])
    expect("R20", preflight, "train", manifest=m, registry=reg, exc=LeakGuardInconclusive)


def test_t7_nhan_gia_tren_gold(tmp_path, reg):
    m = man(tmp_path, [rec("g", "new_inspection_09", label="pseudo")])
    expect("R31", preflight, "train", manifest=m, registry=reg)
    expect("R31", preflight, "pseudo_label", manifest=man(tmp_path, [rec("g", "new_inspection_14")], "p.json"), registry=reg)


# ---- R23 (LG-2)
def art(tmp_path, name, **kw):
    a = {"model_id": name, "parent_model_ids": [], "pretrained_source": None, "training_manifest": None}
    a.update(kw)
    p = tmp_path / f"{name}.json"
    p.write_text(json.dumps(a), encoding="utf-8")
    return p


def trained(tmp_path, name, records, **kw):
    m = man(tmp_path, records, f"tr_{name}.json")
    return art(tmp_path, name, training_manifest=m.name, training_manifest_sha256=G.sha256_file(m), training_image_count=len(records), **kw)


def test_t8a_model_nhiem(tmp_path, reg):
    expect("R23", preflight, "score_gold", model=trained(tmp_path, "m", [rec("g", "new_inspection_09")]), action="score_decision", registry=reg)
    expect("R23", preflight, "score_gold", model=art(tmp_path, "baseline_a_exp056", pretrained_source="x"), action="score_decision", registry=reg)


def test_t8a2_khai_sach_khong_co_tac_dung(tmp_path, reg):
    p = trained(tmp_path, "m", [rec("g", "new_inspection_09")], provenance_status="CLEAN_PROVEN", source_video_set=[])
    expect("R23", preflight, "score_gold", model=p, action="score_decision", registry=reg)


def test_t8b_khong_ro_nguon(tmp_path, reg):
    expect("R23", preflight, "score_gold", model=art(tmp_path, "m"), action="score_decision", registry=reg, exc=LeakGuardInconclusive)
    expect("R23", preflight, "score_gold", model=tmp_path / "khong.json", action="score_decision", registry=reg, exc=LeakGuardInconclusive)
    p = trained(tmp_path, "s", [rec("a")])
    a = json.loads(p.read_text()) | {"training_image_count": 99}
    p.write_text(json.dumps(a))
    expect("R23", preflight, "score_gold", model=p, action="score_decision", registry=reg, exc=LeakGuardInconclusive)


def test_t8c_model_cha_nhiem_de_quy(tmp_path, reg):
    trained(tmp_path, "ong", [rec("g", "new_inspection_14")])
    art(tmp_path, "cha", parent_model_ids=["ong"], pretrained_source="x")
    con = trained(tmp_path, "con", [rec("a")], parent_model_ids=["cha"])
    expect("R23", preflight, "score_gold", model=con, action="score_decision", registry=reg)


def test_zero_shot_chay_duoc_nhung_khong_thanh_clean(tmp_path, reg):
    r = preflight("score_gold", model=art(tmp_path, "qwen", pretrained_source="hf"), action="score_decision", registry=reg)
    assert r["provenance_status"] == "EXTERNAL_PRETRAIN_UNVERIFIED" and "R24" in r["limitations_them"]
    assert preflight("score_gold", model=trained(tmp_path, "s", [rec("a")]), action="score_decision", registry=reg)["provenance_status"] == "CLEAN_PROVEN"


# ---- R25 / R18 / R21 (LG-3)
def test_t9a_nhan_v15(tmp_path, reg):
    expect("R25", preflight, "train", manifest=man(tmp_path, [rec("a", label="linevue_v15")]), registry=reg)
    expect("R25", preflight, "import_data", manifest=man(tmp_path, [rec("a", label="linevue_v15")], "i.json"), registry=reg)


def test_t9b_cach_ly_normalized_khong_phai_giay_phep(tmp_path, reg):
    q = rec("o", "old_old_defect_folder", normalized=True)
    expect("R18", preflight, "train", manifest=man(tmp_path, [q]), registry=reg)
    snap = {"annotation_count": 0, "task_id": 1, "image_manifest_sha256": "x", "timestamp": "t"}
    expect("R18", preflight, "gold_task", manifest=man(tmp_path, [q], "g.json"), snapshot=snap, registry=reg)


def test_t9b2_tha_cach_ly_dung_muc_dich(tmp_path, reg):
    d = yaml.safe_load(reg.read_text(encoding="utf-8"))
    d["releases"] = [{"video": "old_old_defect_folder", "muc_dich": "train"}]
    reg.write_text(yaml.safe_dump(d), encoding="utf-8")
    m = man(tmp_path, [rec("o", "old_old_defect_folder")])
    assert preflight("train", manifest=m, registry=reg)["status"] == "PASS"
    expect("R18", preflight, "pseudo_label", manifest=m, registry=reg)


def test_t9c_trung_cat_ngang_video(tmp_path, reg):
    inv = man(tmp_path, [rec("g", "new_inspection_09", sha="s1")], "inv.json", "raw_inventory")
    expect("R21", preflight, "import_data", manifest=man(tmp_path, [rec("n", "new_inspection_50", sha="s1")], "n.json"), inventory=inv, registry=reg)
    ok = man(tmp_path, [rec("n2", "new_inspection_09", sha="s1")], "ok.json")
    assert preflight("import_data", manifest=ok, inventory=inv, registry=reg)["status"] == "PASS"   # trung trong cung video: khong cat ngang


# ---- R27 (LG-5, ham thuan)
def test_t11a_holdout_lan_hai():
    assert G.check_gold_action([], "score_holdout")["changed_after_read"] is False
    expect("R27", G.check_gold_action, [{"action": "score_holdout"}], "score_holdout")


def test_t11b_rescore_tu_choi_va_xem_lai_duoc():
    expect("R27", G.check_gold_action, [{"action": "score_holdout"}], "rescore_holdout")
    assert G.check_gold_action([{"action": "score_holdout"}], "view_existing_report")["changed_after_read"] is False
    expect("R27", G.check_gold_action, [], "view_existing_report", exc=LeakGuardInconclusive)


def test_score_gold_doc_so_tu_tep(tmp_path, reg):
    log = tmp_path / "usage.jsonl"
    log.write_text(json.dumps({"action": "score_holdout"}) + "\n", encoding="utf-8")
    expect("R27", preflight, "score_gold", model=art(tmp_path, "q", pretrained_source="hf"), action="score_holdout", usage_log=log, registry=reg)


def test_decision_doi_cau_hinh_gan_co():
    assert G.check_gold_action([{"action": "score_decision", "config_sha256": "a"}], "score_decision", "b")["changed_after_read"] is True


# ---- R29 (LG-7)
def test_t13c_task_gold_co_nhan_san(tmp_path, reg):
    snap = {"annotation_count": 3, "task_id": 1, "image_manifest_sha256": "x", "timestamp": "t"}
    expect("R29", preflight, "gold_task", manifest=man(tmp_path, [rec("a")]), snapshot=snap, registry=reg)
    assert preflight("gold_task", manifest=man(tmp_path, [rec("a")], "b.json"), snapshot=dict(snap, annotation_count=0), registry=reg)["status"] == "PASS"


# ---- T15 thieu bang chung, T16 bang chung luc chay
@pytest.mark.parametrize("entry,code", [("train", "EVID"), ("pseudo_label", "EVID"), ("import_data", "EVID"), ("gold_task", "EVID"), ("official_compare", "EVID"),
                                        ("vlm_call", "R16"), ("score_gold", "R23"), ("score_eval", "EVID")])
def test_t15_thieu_bang_chung_la_dung(entry, code, reg):
    expect(code, preflight, entry, registry=reg, exc=LeakGuardInconclusive)


def test_t15b_snapshot_thieu(tmp_path, reg):
    expect("R29", preflight, "gold_task", manifest=man(tmp_path, [rec("a")]), registry=reg, exc=LeakGuardInconclusive)


def test_manifest_bi_sua_tay(tmp_path, reg):
    m = man(tmp_path, [rec("a")])
    d = json.loads(m.read_text(encoding="utf-8"))
    d["records"][0]["source_video"] = "new_inspection_05"
    m.write_text(json.dumps(d), encoding="utf-8")
    expect("EVID", preflight, "train", manifest=m, registry=reg, exc=LeakGuardInconclusive)


def test_report_ghi_ca_khi_that_bai(tmp_path, reg):
    m = man(tmp_path, [rec("g", "new_inspection_09")])
    expect("R20", preflight, "train", manifest=m, out_dir=tmp_path / "r", registry=reg)
    r = json.loads((tmp_path / "r" / "guard_report.json").read_text(encoding="utf-8"))
    assert r["status"] == "FAIL" and r["code"] == "R20" and r["violation_count"] == 1 and "R24" in r["limitations"]
    assert r["input_manifest_sha256"] == G.sha256_file(m)


def test_t16_bang_chung_luc_chay(tmp_path, reg):
    m = man(tmp_path, [rec("a")])
    expect("EVID", preflight, "official_compare", manifest=m, report=tmp_path / "khong.json", registry=reg)
    preflight("train", manifest=m, out_dir=tmp_path / "r", registry=reg)
    rp = tmp_path / "r" / "guard_report.json"
    assert preflight("official_compare", manifest=m, report=rp, registry=reg)["status"] == "PASS"
    expect("EVID", preflight, "official_compare", manifest=man(tmp_path, [rec("b")], "khac.json"), report=rp, registry=reg)


def test_so_gold_that_khop_v0():
    r = G.load_registry()
    assert r["gold"] == {"new_inspection_09", "new_inspection_14"} and "old_old_defect_folder" in r["quarantined"]
    assert "baseline_a_exp056" in r["contaminated"]
