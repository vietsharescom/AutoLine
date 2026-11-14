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
    """Luật vẫn PHÁT HIỆN đúng mã R. QĐ 275: qua preflight, mã không thuộc chỗ dừng Andy (gold / QĐ 92) → báo WARN, không dừng."""
    if fn is preflight or getattr(fn, "__name__", "") == "vlm":
        import warnings
        with warnings.catch_warnings(record=True) as w:
            warnings.simplefilter("always")
            try:
                rep = fn(*a, **k)
            except LeakGuardError as e:
                assert isinstance(e, exc) and e.code == code, e
                assert G.andy_chan(e, a[0] if a else None), f"QĐ 275: {e.code} không thuộc chỗ dừng Andy mà vẫn dừng"
                return e
        assert rep["status"] == "WARN" and rep["code"] == code, rep
        assert any("QĐ 275" in str(x.message) for x in w)
        return rep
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
                                        ("diagnostic_analysis", "EVID"), ("vlm_call", "R16"), ("score_gold", "R23"), ("score_eval", "R26")])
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


def result(tmp_path, name="res.json", **kw):
    p = tmp_path / name
    p.write_text(json.dumps(kw), encoding="utf-8")
    return p


def test_t16_bang_chung_luc_chay(tmp_path, reg):
    m = man(tmp_path, [rec("a")])
    preflight("train", manifest=m, out_dir=tmp_path / "r", registry=reg)
    ok = result(tmp_path, diagnostic_only=False, guard_report="r/guard_report.json", input_manifest=m.name)
    assert preflight("official_compare", results=[ok], registry=reg)["status"] == "PASS"
    expect("EVID", preflight, "official_compare", results=[result(tmp_path, "a.json", diagnostic_only=False)], registry=reg)
    khac = man(tmp_path, [rec("b")], "khac.json")
    expect("EVID", preflight, "official_compare", registry=reg,
           results=[result(tmp_path, "b.json", diagnostic_only=False, guard_report="r/guard_report.json", input_manifest=khac.name)])


# ---- R26 / R35 (LG-4)
def sel(tmp_path, **kw):
    return result(tmp_path, "selection.json", **{"fold_chon": [1], "fold_cham": [2], "config_sha256": "c1", **kw})


def test_t10a_cham_fold_da_dung_de_chon(tmp_path, reg):
    s = sel(tmp_path)
    expect("R26", preflight, "score_eval", selection=s, eval_fold=1, config_sha="c1", registry=reg)
    assert preflight("score_eval", selection=s, eval_fold=2, config_sha="c1", registry=reg)["status"] == "PASS"


def test_t10a2_doi_cau_hinh_sau_khi_khoa(tmp_path, reg):
    expect("R26", preflight, "score_eval", selection=sel(tmp_path), eval_fold=2, config_sha="c2", registry=reg)


def test_t10a3_chua_co_selection(tmp_path, reg):
    expect("R26", preflight, "score_eval", selection=tmp_path / "khong.json", eval_fold=2, config_sha="c1", registry=reg, exc=LeakGuardInconclusive)


def test_t10b_chan_doan_khong_vao_so_chinh_thuc(tmp_path, reg):
    expect("R35", preflight, "official_compare", results=[result(tmp_path, diagnostic_only=True)], registry=reg)
    expect("R35", preflight, "official_compare", results=[result(tmp_path, "t.json", a=1)], registry=reg, exc=LeakGuardInconclusive)


def test_phan_tich_chan_doan_duoc_rieng(tmp_path, reg):
    d = result(tmp_path, diagnostic_only=True)
    out = tmp_path / "runs" / "diagnostic" / "x"
    assert preflight("diagnostic_analysis", results=[d], out_dir=out, registry=reg)["status"] == "PASS"
    expect("R35", preflight, "diagnostic_analysis", results=[d], out_dir=tmp_path / "runs" / "exp", registry=reg)
    expect("R35", preflight, "diagnostic_analysis", results=[result(tmp_path, "o.json", diagnostic_only=False)], out_dir=out, registry=reg)


# ---- R30 / R40 (LG-6)
def anc(i="a1", src="hy1", audience="model", **kw):
    return {"anchor_id": i, "source_image_id": src, "transformation": "crop", "sha256": "s", "audience": audience, **kw}


@pytest.fixture
def inv(tmp_path):
    return man(tmp_path, [rec("hy1", "C01_A01"), rec("hy2", "C01_A02"), rec("g", "new_inspection_09"), rec("lv", "new_inspection_04"),
                          rec("o", "old_old_defect_folder")], "inv.json", "raw_inventory")


@pytest.fixture
def split(tmp_path):
    return result(tmp_path, "split.json", videos=["C01_A01", "C01_A02"], image_fold={"hy1": 1, "hy2": 2})


def vlm(tmp_path, reg, anchors, inv, **kw):
    return preflight("vlm_call", request=req(), anchors=G.write_anchors(tmp_path / "an.json", anchors), inventory=inv, registry=reg, **kw)


def test_t12a_anchor_tu_gold_va_khong_ro_nguon(tmp_path, reg, inv):
    expect("R30", vlm, tmp_path, reg, [anc(src="g")], inv)
    expect("R30", vlm, tmp_path, reg, [anc(src="khong_co")], inv, exc=LeakGuardInconclusive)
    a = anc()
    del a["transformation"]
    expect("R30", vlm, tmp_path, reg, [a], inv, exc=LeakGuardInconclusive)


def test_t12a2_khai_video_trong_anchor_khong_co_tac_dung(tmp_path, reg, inv):
    expect("R30", vlm, tmp_path, reg, [anc(src="g", source_video="new_inspection_04")], inv)


def test_t12a3_so_anchor_bi_sua(tmp_path, reg, inv):
    p = G.write_anchors(tmp_path / "an.json", [anc()])
    d = json.loads(p.read_text(encoding="utf-8"))
    d["anchors"][0]["source_image_id"] = "g"
    p.write_text(json.dumps(d), encoding="utf-8")
    expect("R30", preflight, "vlm_call", request=req(), anchors=p, inventory=inv, registry=reg, exc=LeakGuardInconclusive)


def test_t12b_anchor_fold_dang_cham_va_cho_nguoi(tmp_path, reg, inv, split):
    expect("R40", vlm, tmp_path, reg, [anc(src="hy1")], inv, split=split, eval_fold=1)
    assert vlm(tmp_path, reg, [anc(src="hy1")], inv, split=split, eval_fold=2)["status"] == "PASS"
    expect("R40", vlm, tmp_path, reg, [anc(audience="human")], inv)


def test_t12b2_cham_fold_thieu_split(tmp_path, reg, inv):
    expect("R40", vlm, tmp_path, reg, [anc()], inv, eval_fold=1, exc=LeakGuardInconclusive)
    s = result(tmp_path, "s2.json", videos=["C01_A01"], image_fold={})
    expect("R40", vlm, tmp_path, reg, [anc()], inv, split=s, eval_fold=1, exc=LeakGuardInconclusive)


def test_anchor_linevue_khi_cham_hydro_hop_le(tmp_path, reg, inv, split):
    assert vlm(tmp_path, reg, [anc(src="lv")], inv, split=split, eval_fold=1)["status"] == "PASS"


def test_anchor_tu_anh_cach_ly(tmp_path, reg, inv):
    expect("R18", vlm, tmp_path, reg, [anc(src="o")], inv)


def test_so_gold_that_khop_v0():
    r = G.load_registry()
    assert r["gold"] == {"new_inspection_09", "new_inspection_14"} and "old_old_defect_folder" in r["quarantined"]
    assert "baseline_a_exp056" in r["contaminated"]
