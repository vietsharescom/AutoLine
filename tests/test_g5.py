"""ALN-FID-014 v1.3 §3.6, §3.12 + T5 (kiem dau ra), T6, T7, T8, T14 (engine g5). Viet TRUOC g5.py (test do truoc)."""
from pathlib import Path

import pytest

from autoline import classes, declare, g5

ROOT = Path(__file__).resolve().parents[1]
TD = declare.load_tu_dien(ROOT / "configs/class_cards/hydro7_tu_dien.yaml", classes.load())
T = declare.THUOC_TINH


def a(**kw):
    """12 thuoc tinh mac dinh 'no' (T9, T10 'unclear' -> doi ra gia tri hop le), ghi de bang kw (ten ngan: T1=..)."""
    base = {k: "no" for k in T}
    base["T9_extent"] = "unclear"
    base["T10_span"] = "unclear"
    for k, v in kw.items():
        base[next(x for x in T if x.startswith(k + "_"))] = v
    return base


def out(attrs, free_text="", **extra):
    return {"attributes": attrs, "evidence": "e", "free_text": free_text, **extra}


def run(attrs, che_do="chinh", variant="M2", free_text=""):
    return g5.decide([out(attrs, free_text)] * 3, TD, variant=variant, che_do=che_do)


# ---- §3.12 luat cap co bang chung (QĐ 76) ----
def test_H01_bent_spaced():
    assert run(a(T1="yes", T4="yes"))["suggested_class"] == "bent strand"
    assert run(a(T1="yes", T4="no"))["suggested_class"] == "spaced strand"
    r = run(a(T1="yes", T4="unclear"))
    assert r["status"] == "uncertain" and r["uncertainty_reason"] == "thieu_thong_tin"


def test_H04_spaced_broken():
    assert run(a(T1="yes", T3="yes"))["suggested_class"] == "broken strand"


def test_H03_spaced_welded():
    assert run(a(T1="yes", T6="yes"))["suggested_class"] == "welded strand"


def test_deposit_welded_unresolved_ca_che_do_thi_nghiem():
    for cd in ("chinh", "thi_nghiem"):
        r = run(a(T5="yes", T6="yes"), che_do=cd)
        assert r["status"] == "uncertain" and r["uncertainty_type"] == "chua_co_luat" and r["uncertainty_reason"] == "luat_cap_chua_co"


# ---- T14: HYPOTHESIS chi o che do thi nghiem ----
def test_hypothesis_chi_chay_thi_nghiem():
    x = a(T7="yes", T9="short", T10="several")
    r = run(x)
    assert r["status"] == "uncertain" and r["uncertainty_type"] == "chua_co_luat"
    assert run(x, che_do="thi_nghiem")["suggested_class"] == "crushed"


def test_bent_broken_luat_cap_gia_thuyet():
    r = run(a(T4="yes", T3="yes"))
    assert r["status"] == "uncertain" and r["uncertainty_reason"] == "luat_cap_chua_co"
    assert run(a(T4="yes", T3="yes", T10="one"), che_do="thi_nghiem")["suggested_class"] == "broken strand"   # A.2: broken can T10 one


def test_thieu_thong_tin_khong_phai_khong_dau_hieu():
    r = run(a(T5="unclear"), che_do="thi_nghiem")
    assert r["uncertainty_reason"] == "thieu_thong_tin"
    assert run(a())["uncertainty_reason"] == "khong_dau_hieu"


# ---- buoc 1: T11 ----
def test_T11_nhanh():
    r = run(a(T11b="yes"))
    assert (r["status"], r["uncertainty_type"], r["uncertainty_reason"]) == ("not_defect", "ngoai_pham_vi", "khong_phai_loi")
    r = run(a(T11a="yes"))
    assert (r["status"], r["uncertainty_reason"]) == ("out_of_scope", "ngoai_7_lop")
    r = run(a(T11a="yes", T3="yes"))
    assert (r["status"], r["uncertainty_reason"]) == ("uncertain", "thuoc_tinh_xung_dot")


def test_ban_ghi_bat_dinh_du_3_truong_D1b():
    for r in (run(a()), run(a(T11b="yes")), run(a(T5="yes", T6="yes"))):
        assert r["uncertainty_type"] and r["uncertainty_reason"]
        assert r["uncertainty_source"]["tu_dien_version"] == TD["tu_dien_version"] and r["uncertainty_source"]["engine"] == "g5"
    assert run(a(T1="yes"))["uncertainty_type"] is None


# ---- T5: kiem dau ra ----
@pytest.mark.parametrize("hong", [
    lambda o: o["attributes"].update(T1_gap="maybe"),
    lambda o: o["attributes"].pop("T1_gap"),
    lambda o: o["attributes"].update(class_name="bent strand"),
    lambda o: o.update(label="bent strand"),
])
def test_T5_dau_ra_sai_schema_thi_error(hong):
    o = out(a(T1="yes"))
    o["attributes"] = dict(o["attributes"])
    hong(o)
    assert g5.decide([o] * 3, TD)["status"] == "error"


def test_T6_doi_thu_tu_truong_va_confidence_khong_doi_ket_qua():
    x = a(T1="yes", T4="yes")
    nguoc = dict(reversed(list(x.items())))
    r1 = g5.decide([out(x)] * 3, TD)
    r2 = g5.decide([out(nguoc, confidence=0.01)] * 3, TD)
    assert r1["suggested_class"] == r2["suggested_class"] == "bent strand"


# ---- T7: bo phieu 3 luot ----
def test_T7_lech_3_truong_thi_phieu_lech():
    x = a(T1="yes")
    y = a(T1="yes", T5="yes", T7="yes", T8="unclear")             # 3 / 12 truong lech, unclear vs no tinh lech
    r = g5.decide([out(x), out(x), out(y)], TD)
    assert r["status"] == "uncertain" and r["uncertainty_reason"] == "phieu_lech"


def test_T7_da_so_tung_truong():
    x, y = a(T1="yes", T4="yes"), a(T1="yes", T4="no")
    r = g5.decide([out(x), out(x), out(y)], TD)
    assert r["suggested_class"] == "bent strand" and r["votes"]["T4_off_path"] == "yes"


# ---- T8: tu dien M3a / M3b ----
def test_T8_tu_dien():
    x = a(T1="yes")
    assert run(x, variant="M3a", free_text="strange wobble")["suggested_class"] == "spaced strand"
    assert run(x, variant="M3a", free_text="looks normal")["uncertainty_reason"] == "phu_dinh"
    assert run(x, variant="M3a", free_text="some damage")["suggested_class"] == "spaced strand"
    assert run(x, variant="M3b", free_text="a gouge")["uncertainty_reason"] == "tu_dien_phu_quyet"
    c = a(T7="yes", T9="short", T10="several")
    assert run(c, variant="M3b", free_text="a gouge", che_do="thi_nghiem")["suggested_class"] == "crushed"
    assert run(x, variant="M2", free_text="looks normal")["suggested_class"] == "spaced strand"   # M2 khong dung tu dien


def test_engine_khong_doan_muc():
    r = run(a(T1="yes", T2="yes"))
    assert "muc" not in r and r["size_source"] == "vlm_coarse"
