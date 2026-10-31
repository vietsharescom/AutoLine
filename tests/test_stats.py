"""ALN-FID-005 v1.3 §3.2 hop dong bootstrap + canary 005.ST1–ST11; FID-000 §3.9. Ket qua tinh tay (QD 42)."""
from types import SimpleNamespace

import numpy as np
import pytest

from autoline import score as S, stats as T

U = T.Unit
SEED = 20261030


# ---------------------------------------------------------------- ST1 lay mau theo cum
def test_t005_ST1_theo_cum_khong_theo_khung():
    # 2 cum, moi cum 10 khung phu thuoc hoan toan. Rut 2 cum: gia tri chi 0 / 0,5 / 1, moi dau 1 / 4 -> KTC [0, 1].
    # Lay mau theo khung (20 khung doc lap) se cho KTC hep quanh 0,5.
    r = T.bootstrap_ci([U("a", 10, 10), U("b", 0, 10)], seed=SEED)
    assert (r.point, r.low, r.high) == (0.5, 0.0, 1.0)
    assert r.n_clusters == 2 and r.method == "percentile"


def test_t005_ST1_phan_vi_2_5_va_97_5():
    r = T.bootstrap_ci([U(f"u{i}", i % 2, 1) for i in range(40)], seed=SEED, return_values=True)
    lo, hi = np.percentile(r.values, [2.5, 97.5])
    assert (r.low, r.high) == (lo, hi)
    # nhi thuc (40, 0,5) / 40: do lech chuan 0,079 -> can ~ 0,5 -+ 1,96 x 0,079 = 0,345 / 0,655 (phan vi 5 / 95 se la 0,37 / 0,63)
    assert r.low == pytest.approx(0.345, abs=0.012) and r.high == pytest.approx(0.655, abs=0.012)


# ---------------------------------------------------------------- ST2 gold + du doan di cung
def test_t005_ST2_tu_mau_di_cung_cum():
    # a 3 / 3, b 0 / 1: chi co 3 gia tri 0 · 3 / 4 · 1. Rut tu, mau rieng se ra 3 / 2 = 1,5.
    r = T.bootstrap_ci([U("a", 3, 3), U("b", 0, 1)], seed=SEED, return_values=True)
    assert set(np.round(r.values, 6)) <= {0.0, 0.75, 1.0}


# ---------------------------------------------------------------- ST3 tai lap
def test_t005_ST3_cung_seed_cung_ktc():
    us = [U(f"u{i}", i % 3, 3) for i in range(9)]
    a, b = T.bootstrap_ci(us, seed=SEED), T.bootstrap_ci(us[::-1], seed=SEED)   # dao thu tu dau vao cung khong doi
    assert (a.low, a.high) == (b.low, b.high)
    c = T.bootstrap_ci(us, seed=SEED + 1)
    assert (a.low, a.high, a.n_attempted) != (None, None, 0) and c.n_attempted == 2000


def test_t005_ST3_seed_bat_buoc():
    with pytest.raises(T.StatsError):
        T.bootstrap_ci([U("a", 1, 1), U("b", 0, 1)], seed=None)


# ---------------------------------------------------------------- ST4 phan tang
def test_t005_ST4_giu_so_cum_moi_tang():
    # moi tang 2 cum dong nhat: rut trong tang -> luon 2 cum 1 + 2 cum 0 -> dung 0,5. Rut gop se dao dong.
    r = T.bootstrap_ci([U("a", 1, 1, "s1"), U("b", 1, 1, "s1"), U("c", 0, 1, "s2"), U("d", 0, 1, "s2")], seed=SEED)
    assert (r.low, r.high) == (0.5, 0.5)


def test_t005_D16_C22_cum_xuyen_tang():
    with pytest.raises(T.StatsError):
        T.bootstrap_ci([U("a", 1, 1, "s1"), U("a", 0, 1, "s2"), U("b", 1, 1, "s1")], seed=SEED)


def test_t005_tron_co_tang_khong_tang():
    with pytest.raises(T.StatsError):
        T.bootstrap_ci([U("a", 1, 1, "s1"), U("b", 0, 1)], seed=SEED)


# ---------------------------------------------------------------- ST5, ST8 lan lap mau so 0
def test_t005_ST5_ST8_lan_lap_mau_so_0():
    # b mau so 0: rut (b, b) xac suat 1 / 4 -> khoang 500 / 2.000 lan bo, > 5 %
    r = T.bootstrap_ci([U("a", 1, 1), U("b", 0, 0)], seed=SEED)
    assert r.n_attempted == 2000                         # so lan thu co dinh, khong rut bu
    assert r.n_valid + r.n_invalid == 2000 and 400 < r.n_invalid < 600
    assert r.invalid_rate == pytest.approx(r.n_invalid / 2000)
    assert r.point_status == "DEFINED" and r.point == 1.0   # diem van co
    assert r.ci_status == "INCONCLUSIVE" and r.low is None and r.high is None and r.ci_reason


# ---------------------------------------------------------------- ST6 so 2 model
def test_t005_ST6_cung_chi_so_cum():
    us = [U("a", 1, 1), U("b", 0, 1), U("c", 1, 2), U("d", 3, 4)]
    r = T.paired_ci(us, list(us), seed=SEED)             # hai model giong het: hieu moi lan = 0 neu cung chi so cum
    assert (r.point, r.low, r.high) == (0.0, 0.0, 0.0)


def test_t005_ST6_hieu_moi_tru_moc():
    moc = [U("a", 0, 1), U("b", 0, 1)]
    moi = [U("a", 1, 1), U("b", 1, 1)]
    r = T.paired_ci(moc, moi, seed=SEED)
    assert (r.point, r.low, r.high) == (1.0, 1.0, 1.0)


def test_t005_ST6_khac_tap_don_vi_tu_choi():
    with pytest.raises(T.StatsError):
        T.paired_ci([U("a", 1, 1), U("b", 1, 1)], [U("a", 1, 1)], seed=SEED)


# ---------------------------------------------------------------- ST7 khong du
def test_t005_ST7_khong_cum():
    r = T.bootstrap_ci([], seed=SEED)
    assert r.point_status == "UNDEFINED" and r.ci_status == "UNDEFINED" and r.n_clusters == 0


def test_t005_ST7_mot_cum_khong_co_ktc():
    r = T.bootstrap_ci([U("a", 1, 2)], seed=SEED)
    assert r.point == 0.5 and r.ci_status == "INCONCLUSIVE" and r.low is None


def test_t005_ST7_moi_mau_so_0():
    r = T.bootstrap_ci([U("a", 0, 0), U("b", 0, 0)], seed=SEED)
    assert r.point_status == "UNDEFINED" and r.ci_status == "INCONCLUSIVE" and r.n_valid == 0


# ---------------------------------------------------------------- ST9 bien 5 %
def test_t005_ST9_bien_100_tren_2000():
    assert T.ci_status_from_counts(2000, 100)[0] == "DEFINED"
    assert T.ci_status_from_counts(2000, 101)[0] == "INCONCLUSIVE"
    assert T.INVALID_MAX_TAM is True                     # QD 45: nguong 5 % con tam


def test_t005_ST9_ket_qua_mang_provisional():
    assert T.bootstrap_ci([U("a", 1, 1), U("b", 0, 1)], seed=SEED).threshold_status == "PROVISIONAL"


# ---------------------------------------------------------------- Wilson chi de lap ke hoach (FID-000 §3.9)
@pytest.mark.parametrize("n,w", [(81, 0.10), (17, 0.20), (15, 0.21)])
def test_t005_wilson_khop_bang_du_kien_fid000(n, w):
    assert T.wilson_halfwidth(0.7, n) == pytest.approx(w, abs=0.005)


# ---------------------------------------------------------------- noi voi score: don vi lay mau theo chi so
def Fr(fid, st, cl, no, video="v1", content=None):
    return SimpleNamespace(frame_id=fid, pass_id="p1", clean_status=st, video=video, independence_cluster_id=cl, frame_no=no, image_content_id=content)


def Gg(gid, f, grp, lab="x"):
    return S.GoldBox(gid, f, lab, (0, 0, 10, 10), grp)


def Pp(pid, f, box=(0, 0, 10, 10)):
    return S.Pred(pid, f, "x", box)


def _bo():
    fr = [Fr("f1", S.DEFECT, "c1", 0), Fr("f2", S.DEFECT, "c2", 3), Fr("f3", S.CLEAN, None, 6), Fr("f4", S.CLEAN, None, 9),
          Fr("f5", S.DEFECT, "c3", 12), Fr("f6", S.CLEAN, None, 15), Fr("f7", S.UNKNOWN, None, 18)]
    gold = [Gg("g1", "f1", "n1"), Gg("g2", "f2", "n2"), Gg("g3", "f5", "n3")]
    return S.EvalSet("hydro", {f.frame_id: f for f in fr}, gold)


def _pred():
    return [Pp("tp", "f1"), Pp("fa", "f1", (50, 50, 10, 10)), Pp("fb", "f4"), Pp("fc", "f7")]


def bang(us):
    return {u.id: (u.num, u.den) for u in us}


def test_t005_ST10_model_thieu_du_doan_cum_van_tinh():
    e = _bo()
    a = S.metric_units(S.score_set(_pred(), e), "recall_detect_pair")[0]
    b = S.metric_units(S.score_set([], e), "recall_detect_pair")[0]
    assert bang(a) == {"c1": (1, 1), "c2": (0, 1), "c3": (0, 1)}
    assert bang(b) == {"c1": (0, 1), "c2": (0, 1), "c3": (0, 1)}      # c1 khong bi bo, gold thanh FN
    assert T.paired_ci(a, b, seed=SEED).n_clusters == 3


def test_t005_don_vi_precision_cum_va_doan_sach():
    # Doan sach: f3 + f4 lien nhau (1 FP o f4) · f6 rieng (bi f5 chan). f7 UNKNOWN khong vao don vi nao.
    us = S.metric_units(S.score_set(_pred(), _bo()), "precision")[0]
    assert bang(us) == {"c1": (1, 2), "c2": (0, 0), "c3": (0, 0), "sach:v1:6": (0, 1), "sach:v1:15": (0, 0)}


def test_t005_don_vi_khung_sach():
    us = S.metric_units(S.score_set(_pred(), _bo()), "clean_fp_per_frame")[0]
    assert bang(us) == {"sach:v1:6": (1, 2), "sach:v1:15": (0, 1)}


def test_t005_don_vi_coverage_cong_lai_bang_so_gop():
    s = S.score_set(_pred(), _bo())
    us = S.metric_units(s, "coverage_raw")[0]
    m = S.coverage(s, "raw")
    assert sum(u.num for u in us) == pytest.approx(m.numerator) and sum(u.den for u in us) == m.denominator


def test_t005_attach_ci_lech_so_gop_bi_tu_choi():
    s = S.score_set(_pred(), _bo())
    m = S.recall_detect_pair(s)
    with pytest.raises(S.ScoreError):
        S.attach_ci(m, [T.Unit("c1", 5, 9), T.Unit("c2", 0, 1)], seed=SEED)


def test_t005_attach_ci_dien_truong_metric():
    s = S.score_set(_pred(), _bo())
    m = S.attach_ci(S.recall_detect_pair(s), S.metric_units(s, "recall_detect_pair")[0], seed=SEED)
    assert m.ci_status == "DEFINED" and m.bootstrap_n_attempted == 2000 and m.bootstrap_n_valid == 2000
    assert m.n_clusters == 3 and m.threshold_status == "PROVISIONAL" and m.ci_low <= m.value <= m.ci_high


def test_t005_ST11_anh_trung_o_2_cum_gop_khi_lay_mau():
    fr = {"a": Fr("a", S.DEFECT, "c1", 0, content="X"), "b": Fr("b", S.DEFECT, "c2", 3, content="X"), "c": Fr("c", S.DEFECT, "c3", 6, content="Y")}
    e = S.EvalSet("hydro", fr, [Gg("g1", "a", "n1"), Gg("g2", "b", "n2"), Gg("g3", "c", "n3")])
    s = S.score_set([], e)
    us, info = S.metric_units(s, "recall_detect_pair")
    assert info == {"n_clusters_truoc": 3, "n_clusters_sau": 2}
    assert sorted((u.num, u.den) for u in us) == [(0, 1), (0, 2)]        # c1 + c2 gop; so chinh van 3 cap
    assert S.recall_detect_pair(s).denominator == 3


def test_t005_ST11_gop_bac_cau():
    assert len(set(T.merge_clusters({"a": "c1", "b": "c2", "c": "c2", "d": "c3"}, {"a": "X", "b": "X", "c": "Y", "d": "Y"}).values())) == 1


def test_t005_ST11_gop_xuyen_tang_tu_choi():
    with pytest.raises(T.StatsError):
        T.merge_clusters({"a": "c1", "b": "c2"}, {"a": "X", "b": "X"}, stratum_of={"c1": "s1", "c2": "s2"})
