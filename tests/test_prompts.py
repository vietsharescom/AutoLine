"""ALN-FID-014 v1.3 §3.3–§3.5, §3.8–§3.10 + T3, T4, T5, T9, T10, T11, T13 (ALN-056 dot 2): prompt, schema, load_project, leak_guard.
Viet TRUOC code dot 2 (test do truoc)."""
import json
from pathlib import Path

import pytest

from autoline import classes, declare, g5, leak_guard

ROOT = Path(__file__).resolve().parents[1]
SPLIT = ROOT / "projects/autoline/split"


@pytest.fixture(scope="module")
def pj():
    return declare.load_project()


# ---- T3 prompt tim vung ----
def test_T3_tim_vung_snapshot_va_y_bat_buoc(pj):
    t = pj["prompts"]["tim_vung"]
    assert leak_guard.sha256_bytes((t["system"] + "\n" + t["user"]).encode("utf-8")) == t["sha256"]
    chu = (t["system"] + " " + t["user"]).lower()
    for y in declare.Y_TIM_VUNG:
        assert y.lower() in chu
    for c in declare.CAU_CAM:
        assert c.lower() not in chu
    for ten in [c["name"] for c in classes.load()["classes"]]:
        assert ten not in chu
    assert "#" not in chu and t["user"].count("{image_id}") == 1


@pytest.mark.parametrize("hong", [
    lambda t: t.update(system=t["system"] + " Some regions may need repair."),
    lambda t: t.update(system=t["system"].replace("Only consider the cable itself; ", "")),
    lambda t: t.update(system=t["system"] + " Look for bent strand."),
])
def test_T3_canary_tim_vung(pj, hong):
    t = dict(pj["prompts"]["tim_vung"])
    hong(t)
    t["sha256"] = leak_guard.sha256_bytes((t["system"] + "\n" + t["user"]).encode("utf-8"))
    with pytest.raises(declare.DeclareError):
        declare.kiem_tim_vung(t, classes.load())


# ---- T13 nhat quan ten lop: prompt M1 · schema enum · card ----
def test_T13_m1_va_schema_trung_manifest(pj):
    ten = [c["name"] for c in sorted(classes.load()["classes"], key=lambda c: c["class_id"])]
    assert pj["schemas"]["m1"]["properties"]["label"]["enum"] == ten + ["uncertain"]
    for t in ten:
        assert t in pj["prompts"]["m1"]["system"]


def test_T13_prompt_m1_sua_ten_lop_thi_loi(tmp_path, pj):
    p = tmp_path / "prompts"
    declare.ghi_prompt(pj["tu_dien"], classes.load(), p)
    f = p / "vlm_chon_lop.yaml"
    f.write_text(f.read_text(encoding="utf-8").replace("spaced strand", "spaced strands"), encoding="utf-8")
    with pytest.raises(declare.DeclareError):
        declare.load_project(prompts_dir=p)


# ---- T5 schema M2 ----
def test_T5_schema_m2(pj):
    s = pj["schemas"]["m2"]
    assert s["additionalProperties"] is False and s["properties"]["attributes"]["additionalProperties"] is False
    pa = s["properties"]["attributes"]["properties"]
    assert list(pa) == list(declare.THUOC_TINH) and s["properties"]["attributes"]["required"] == list(declare.THUOC_TINH)
    assert pa["T9_extent"]["enum"] == ["short", "long", "unclear"] and pa["T1_gap"]["enum"] == ["yes", "no", "unclear"]
    assert "label" not in s["properties"] and list(s["properties"])[0] == "attributes"
    for ten in [c["name"] for c in classes.load()["classes"]]:
        assert ten not in pj["prompts"]["m2"]["system"] + pj["prompts"]["m2"]["user"]


# ---- T4 + T10: request nhieu anh, phien ban ----
def test_T4_T10_request_nhieu_anh_co_phien_ban(pj):
    req = declare.tao_request(pj, "m2", [("img_aaaa", b"x"), ("img_bbbb", b"y")])
    leak_guard.check_request(req)
    assert [i["opaque_image_id"] for i in req["images"]] == ["img_aaaa", "img_bbbb"]
    for k in ("tu_dien_version", "prompt_version", "schema_sha256", "anchor_set_version"):
        assert k in req["versions"]
    with pytest.raises(leak_guard.LeakGuardError):
        leak_guard.check_request(dict(req, versions={k: v for k, v in req["versions"].items() if k != "prompt_version"}))
    with pytest.raises(leak_guard.LeakGuardError):
        declare.tao_request(pj, "m2", [("C01_A01_frame_000003", b"x")])


def test_T10_ban_ghi_g5_co_phien_ban(pj):
    a = {k: "no" for k in declare.THUOC_TINH} | {"T9_extent": "unclear", "T10_span": "unclear", "T1_gap": "yes"}
    r = g5.decide([{"attributes": a, "evidence": "", "free_text": ""}] * 3, pj["tu_dien"], meta=pj["versions"]["m2"])
    assert r["versions"]["prompt_version"] == pj["versions"]["m2"]["prompt_version"] and r["versions"]["tu_dien_version"]


# ---- T9 anchor ----
def _anchor(**kw):
    a = {"anchor_id": "a1", "source_image_id": "C01_A01_frame_000003", "transformation": "crop", "sha256": "0" * 64, "audience": "model",
         "class_id": 6, "permitted_use": "model_anchor", "nhom": "C1:003_03", "ly_do": "seed"}
    a.update(kw)
    return a


@pytest.mark.skipif(not (SPLIT / "hydro_split_v1.csv").exists(), reason="khong co tep chia")
def test_T9_doc_tep_chia_khoa_that():
    sp = leak_guard.doc_tep_chia_khoa(SPLIT)
    assert sp["image_fold"]["C01_A01_frame_000003"] == 4 and "C01_A01" in sp["videos"]


@pytest.mark.parametrize("hong, ma", [
    (lambda a: a.pop("permitted_use"), "R30"),
    (lambda a: a.pop("nhom"), "R30"),
    (lambda a: a.update(class_id=9), "R30"),
    (lambda a: a.update(audience="human"), "R40"),
])
def test_T9_anchor_thieu_truong(hong, ma):
    a = _anchor()
    hong(a)
    with pytest.raises(leak_guard.LeakGuardError, match=ma):
        leak_guard.check_anchor_fid014([a], classes.load(), {"image_fold": {"C01_A01_frame_000003": 4}, "videos": {"C01_A01"}}, eval_fold=0)


def test_T9_anchor_fold_dang_cham_va_cung_nhom():
    sp = {"image_fold": {"C01_A01_frame_000003": 4, "C01_A01_frame_000006": 4, "C01_A01_frame_000009": 4}, "videos": {"C01_A01"}}
    with pytest.raises(leak_guard.LeakGuardError, match="R40"):
        leak_guard.check_anchor_fid014([_anchor()], classes.load(), sp, eval_fold=4)
    ba = [_anchor(anchor_id=f"a{i}", source_image_id=f"C01_A01_frame_00000{i}") for i in (3, 6, 9)]
    with pytest.raises(leak_guard.LeakGuardError, match="nhom"):
        leak_guard.check_anchor_fid014(ba, classes.load(), sp, eval_fold=0)
    assert leak_guard.check_anchor_fid014([_anchor()], classes.load(), sp, eval_fold=0) == 1


# ---- T11 chu khach ----
def test_T11_chu_khach(pj):
    khach = {"mo_ta": ["see val_anomaly_x.jpg for rust", "overheating marks"], "lop": ["overheating", "deposit"]}
    kq = declare.kiem_khach(khach, pj, classes.load())
    assert kq["ngoai_taxonomy"] == ["overheating"]
    for t in pj["prompts"].values():
        assert "overheating" not in t["system"] + t["user"] and "val_anomaly" not in t["system"] + t["user"]
    bad = dict(pj["prompts"]["tim_vung"], system=pj["prompts"]["tim_vung"]["system"] + " overheating marks")
    with pytest.raises(declare.DeclareError):
        declare.kiem_khach(khach, dict(pj, prompts={**pj["prompts"], "tim_vung": bad}), classes.load())


def test_T10_run_info_co_phien_ban_tu_dien():
    import importlib.util
    sp = importlib.util.spec_from_file_location("run_exp", ROOT / "scripts" / "run_exp.py")
    rx = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(rx)
    info, loi = rx.taxonomy_info(ROOT)
    assert loi is None and info["tu_dien_version"] == declare.load_tu_dien()["tu_dien_version"] and info["tu_dien_sha256"]
