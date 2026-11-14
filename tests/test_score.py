"""ALN-FID-005 v1.3 §3.2 / §5 + ALN-FID-000 v0.6 §3.4, §5 — `score`. Du lieu dung tay, ket qua tinh tay (QD 42: khong sua
expected de test xanh). Box xywh, pixel anh goc. Phan 1: phep ghep (C01–C08, C18, S1, S2, S5–S9, S11, S15, S16)."""
import itertools
import json
import math
import os
import subprocess
import sys
from pathlib import Path

import numpy as np
import pytest
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import maximum_bipartite_matching

from autoline import score as S

ROOT = Path(__file__).resolve().parents[1]


def P(pid, box, lab="x", f="f1", sc=None):
    return S.Pred(pid, f, lab, tuple(box), sc)


def G(gid, box, lab="x", f="f1"):
    return S.GoldBox(gid, f, lab, tuple(box))


def tp(r):
    return len(r.pairs)


def cap(r):
    return {(p, g) for p, g, _ in r.pairs}


# ---------------------------------------------------------------- C01–C08 (FID-000 §5)
def test_t005_C01_mot_tp():
    r = S.match([P("p1", (0, 0, 10, 10))], [G("g1", (0, 0, 10, 10))])
    assert (tp(r), r.fp, r.fn) == (1, [], [])


def test_t005_C02_mot_fn():
    r = S.match([], [G("g1", (0, 0, 10, 10))])
    assert (tp(r), r.fp, r.fn) == (0, [], ["g1"])


def test_t005_C03_mot_fp():
    r = S.match([P("p1", (0, 0, 10, 10))], [])
    assert (tp(r), r.fp, r.fn) == (0, ["p1"], [])


def test_t005_C04_hai_tp():
    r = S.match([P("p1", (0, 0, 10, 10)), P("p2", (50, 50, 10, 10))], [G("g1", (0, 0, 10, 10)), G("g2", (50, 50, 10, 10))])
    assert cap(r) == {("p1", "g1"), ("p2", "g2")} and r.fp == [] and r.fn == []


def test_t005_C05_hai_du_doan_mot_gold_khong_tu_nms():
    r = S.match([P("p1", (0, 0, 10, 10)), P("p2", (0, 0, 10, 10))], [G("g1", (0, 0, 10, 10))])
    assert tp(r) == 1 and len(r.fp) == 1 and r.fn == []


def test_t005_C06_sai_lop_dung_vi_tri():
    r = S.match([P("p1", (0, 0, 10, 10), "a")], [G("g1", (0, 0, 10, 10), "b")])
    assert (tp(r), r.fp, r.fn) == (0, ["p1"], ["g1"])


def test_t005_C06b_chi_vi_tri_bo_qua_lop():
    r = S.match([P("p1", (0, 0, 10, 10), "a")], [G("g1", (0, 0, 10, 10), "b")], by_class=False)
    assert cap(r) == {("p1", "g1")}


def test_t005_C07_iou_dung_05_ghep():
    # giao 100, hop 100 + 200 - 100 = 200 -> 0,5
    assert S.iou((0, 0, 10, 20), (0, 0, 10, 10)) == 0.5
    assert tp(S.match([P("p1", (0, 0, 10, 20))], [G("g1", (0, 0, 10, 10))])) == 1


def test_t005_C08_iou_049_khong_ghep_S1():
    # giao 100, hop 205 -> 0,4878; mac dinh doi sang 0,3 (S1) thi ghep -> test do
    assert S.iou((0, 0, 10, 20.5), (0, 0, 10, 10)) == pytest.approx(100 / 205)
    r = S.match([P("p1", (0, 0, 10, 20.5))], [G("g1", (0, 0, 10, 10))])
    assert (tp(r), r.fp, r.fn) == (0, ["p1"], ["g1"])
    assert S.IOU_MAIN == 0.5


def test_t005_C18_khong_tu_gop_gold_S2():
    g = [G("g1", (0, 0, 10, 10)), G("g2", (12, 0, 10, 10))]
    r = S.match([P("p1", (0, 0, 10, 10))], g)                        # trung 1 trong 2
    assert (tp(r), r.fn) == (1, ["g2"])
    r = S.match([P("p1", (0, 0, 22, 10))], g)                        # phu ca hai: IoU 100 / 220 < 0,5 voi tung box
    assert S.iou((0, 0, 22, 10), (0, 0, 10, 10)) == pytest.approx(100 / 220)
    assert (tp(r), r.fp, r.fn) == (0, ["p1"], ["g1", "g2"])


# ---------------------------------------------------------------- S5–S8 ghep
def test_t005_S5_uu_tien_so_cap_khong_tham_lam():
    # IoU tinh tay (cung rong 10): P1–A 80 / 100 = 0,80 · P2–A 75 / 100 = 0,75 · P1–B 70 / 110 = 0,636 · P2–B 45 / 130 = 0,346
    A, B = G("gA", (0, 0, 10, 10)), G("gB", (0, -3, 10, 10))
    p1, p2 = P("p1", (0, 0, 10, 8)), P("p2", (0, 2.5, 10, 7.5))
    assert S.iou(p1.box, A.box) == pytest.approx(0.8) and S.iou(p2.box, A.box) == pytest.approx(0.75)
    assert S.iou(p1.box, B.box) == pytest.approx(70 / 110) and S.iou(p2.box, B.box) == pytest.approx(45 / 130)
    r = S.match([p1, p2], [A, B])                                    # tham lam (P1–A truoc) chi ra 1 cap
    assert cap(r) == {("p1", "gB"), ("p2", "gA")}


def test_t005_S5b_cap_duoi_nguong_khong_chan_cap_hop_le():
    # cung rong 10, chi tinh theo truc y: P1 [0, 9] · P2 [4,5, 10] · A [0, 10] · B [-3,7, 10]
    # P1–A 9 / 10 = 0,90 · P2–A 5,5 / 10 = 0,55 · P1–B 9 / 13,7 = 0,657 · P2–B 5,5 / 13,7 = 0,401 (duoi nguong)
    # Hungarian tren IoU tho: 0,90 + 0,401 > 0,657 + 0,55 -> chon P1–A, P2–B roi loc -> 1 cap. Dung: 2 cap.
    A, B = G("gA", (0, 0, 10, 10)), G("gB", (0, -3.7, 10, 13.7))
    p1, p2 = P("p1", (0, 0, 10, 9)), P("p2", (0, 4.5, 10, 5.5))
    assert S.iou(p2.box, B.box) == pytest.approx(5.5 / 13.7) and S.iou(p1.box, B.box) == pytest.approx(9 / 13.7)
    assert cap(S.match([p1, p2], [A, B])) == {("p1", "gB"), ("p2", "gA")}


def test_t005_S5c_ba_cap_thap_thang_hai_cap_cao():
    # Canh 10 x 10, lech d theo x: IoU = (10 - d) / (10 + d). Vi tri x: Ga 13,4 · Gb 10 · Gc 6,6 · P1 10,5 · P2 7,1 · P3 3,7
    # Canh hop le: P1–Gb, P2–Gc d 0,5 -> 9,5 / 10,5 = 0,905 · P1–Ga, P2–Gb, P3–Gc d 2,9 -> 7,1 / 12,9 = 0,550
    # P1–Gc d 3,9 -> 6,1 / 13,9 = 0,439 (duoi nguong). 3 cap tong 1,651 < 2 cap tong 1,810, nhung so cap uu tien truoc.
    g = [G("ga", (13.4, 0, 10, 10)), G("gb", (10, 0, 10, 10)), G("gc", (6.6, 0, 10, 10))]
    p = [P("p1", (10.5, 0, 10, 10)), P("p2", (7.1, 0, 10, 10)), P("p3", (3.7, 0, 10, 10))]
    assert S.iou(p[0].box, g[1].box) == pytest.approx(9.5 / 10.5) and S.iou(p[0].box, g[0].box) == pytest.approx(7.1 / 12.9)
    assert S.iou(p[0].box, g[2].box) == pytest.approx(6.1 / 13.9)
    assert cap(S.match(p, g)) == {("p1", "ga"), ("p2", "gb"), ("p3", "gc")}


def test_t005_S6_cung_so_cap_chon_tong_iou_lon():
    # p1 trung hop gB, p2 trung hop gA; ghep cheo 90 / 110 = 0,818 moi cap (tong 1,636) < ghep dung (tong 2)
    r = S.match([P("p1", (1, 0, 10, 10)), P("p2", (0, 0, 10, 10))], [G("gA", (0, 0, 10, 10)), G("gB", (1, 0, 10, 10))])
    assert cap(r) == {("p1", "gB"), ("p2", "gA")}
    assert sum(i for *_, i in r.pairs) == pytest.approx(2.0)


HOA_P = [("p1", (1, 0, 10, 10)), ("p2", (1, 0, 10, 10)), ("p3", (40, 0, 10, 10))]
HOA_G = [("gA", (0, 0, 10, 10)), ("gB", (2, 0, 10, 10)), ("gC", (40, 0, 10, 10))]


def _hoa(perm_p, perm_g):
    r = S.match([P(i, b) for i, b in perm_p], [G(i, b) for i, b in perm_g])
    return sorted((p, g) for p, g, _ in r.pairs)


def test_t005_S7_hoa_tat_dinh_khi_dao_thu_tu():
    goc = _hoa(HOA_P, HOA_G)
    assert len(goc) == 3
    for pp in itertools.permutations(HOA_P):
        for gg in itertools.permutations(HOA_G):
            assert _hoa(pp, gg) == goc


def test_t005_S7_hoa_tat_dinh_hai_tien_trinh():
    ma = ("import json,sys;from autoline import score as S;"
          f"P={json.dumps(HOA_P[::-1])};G={json.dumps(HOA_G[::-1])};"
          "r=S.match([S.Pred(i,'f1','x',tuple(b)) for i,b in P],[S.GoldBox(i,'f1','x',tuple(b)) for i,b in G]);"
          "print(json.dumps(sorted([p,g] for p,g,_ in r.pairs)))")
    env = dict(os.environ, PYTHONPATH=str(ROOT / "src"), PYTHONHASHSEED="12345")
    out = subprocess.run([sys.executable, "-c", ma], capture_output=True, text=True, env=env, check=True).stdout
    assert [tuple(x) for x in json.loads(out)] == _hoa(HOA_P, HOA_G)


def test_t005_S8_du_doan_diem_khong_ghep():
    r = S.match([P("p1", (5, 5, 0, 0))], [G("g1", (0, 0, 10, 10))])   # diem o tam gold (LVL `_hit` cho 1 TP)
    assert (tp(r), r.fp, r.fn) == (0, ["p1"], ["g1"])


def test_t005_S9_match_khong_goi_nms():
    # 3 du doan trung nhau tren 1 gold: so chinh khong NMS -> 1 TP + 2 FP
    r = S.match([P(f"p{i}", (0, 0, 10, 10), sc=0.9 - i / 10) for i in range(3)], [G("g1", (0, 0, 10, 10))])
    assert tp(r) == 1 and len(r.fp) == 2


# ---------------------------------------------------------------- S11 sai so so thuc
def test_t005_S11_bien_1e9():
    g = G("g1", (0, 0, 10, 10))
    assert tp(S.match([P("p1", (0, 0, 10, 10 / 0.4999999999))], [g])) == 1      # IoU 0,4999999999 (lech 1e-10)
    assert tp(S.match([P("p1", (0, 0, 10, 10 / 0.5000000000000001))], [g])) == 1
    assert tp(S.match([P("p1", (0, 0, 10, 10 / 0.499999998))], [g])) == 0       # lech 2e-9 > 1e-9


# ---------------------------------------------------------------- S15 dau vao hong
@pytest.mark.parametrize("preds,golds", [
    ([P("p1", (0, 0, 1, 1)), P("p1", (5, 5, 1, 1))], []),          # pred_id trung
    ([], [G("g1", (0, 0, 1, 1)), G("g1", (5, 5, 1, 1))]),          # gt_id trung
    ([P("", (0, 0, 1, 1))], []),                                    # pred_id rong
    ([], [G(None, (0, 0, 1, 1))]),                                  # gt_id thieu
    ([P("p1", (0, 0, math.nan, 1))], []),
    ([P("p1", (0, 0, math.inf, 1))], []),
    ([P("p1", (0, 0, -1, 1))], []),
    ([], [G("g1", (0, 0, 1, -2))]),
    ([P("p1", (0, 0, 1))], []),                                     # thieu toa do
    ([P("p1", (0, 0, 1, 1), f="f1")], [G("g1", (0, 0, 1, 1), f="f2")]),  # tron khung
])
def test_t005_S15_dau_vao_hong(preds, golds):
    with pytest.raises(S.ScoreError):
        S.match(preds, golds)


def test_t005_S15_khung_la_trong_match_frames():
    with pytest.raises(S.ScoreError):
        S.match_frames([P("p1", (0, 0, 1, 1), f="lac")], [G("g1", (0, 0, 1, 1))], frames={"f1"})


def test_t005_match_frames_theo_khung():
    r = S.match_frames([P("p1", (0, 0, 10, 10), f="f1"), P("p2", (0, 0, 10, 10), f="f2")],
                       [G("g1", (0, 0, 10, 10), f="f1"), G("g2", (0, 0, 10, 10), f="f2")], frames={"f1", "f2", "f3"})
    assert {k: tp(v) for k, v in r.items()} == {"f1": 1, "f2": 1, "f3": 0}   # khong ghep cheo khung


# ---------------------------------------------------------------- S16 doi chieu doc lap
def _ngau_nhien(rng, n):
    g = [(float(x), float(y), float(w), float(h)) for x, y, w, h in
         zip(rng.uniform(0, 80, n), rng.uniform(0, 80, n), rng.uniform(5, 20, n), rng.uniform(5, 20, n))]
    p = [(x + rng.normal(0, 2), y + rng.normal(0, 2), w * rng.uniform(.8, 1.2), h * rng.uniform(.8, 1.2)) for x, y, w, h in g]
    return [tuple(map(float, b)) for b in p], g


def test_t005_S16_so_cap_bang_maximum_bipartite_matching():
    rng = np.random.default_rng(20261030)
    for _ in range(20):
        pb, gb = _ngau_nhien(rng, 30)
        r = S.match([P(f"p{i:02d}", b) for i, b in enumerate(pb)], [G(f"g{j:02d}", b) for j, b in enumerate(gb)])
        adj = csr_matrix(np.array([[1 if S.iou(a, b) >= 0.5 - 1e-9 else 0 for b in gb] for a in pb]))
        assert tp(r) == int((maximum_bipartite_matching(adj, perm_type="column") >= 0).sum())


def test_t005_S16_nho_vet_can():
    rng = np.random.default_rng(7)
    for _ in range(30):
        n, k = int(rng.integers(1, 7)), int(rng.integers(1, 7))
        pb, gb = _ngau_nhien(rng, max(n, k))
        pb, gb = pb[:n], gb[:k]
        M = [[S.iou(a, b) for b in gb] for a in pb]
        best = (0, 0.0)
        for perm in itertools.permutations(range(max(n, k)), n):        # moi cach gan pred -> gold (hoac khong)
            ok = [(i, j) for i, j in enumerate(perm) if j < k and M[i][j] >= 0.5 - 1e-9]
            best = max(best, (len(ok), sum(M[i][j] for i, j in ok)))
        r = S.match([P(f"p{i}", b) for i, b in enumerate(pb)], [G(f"g{j}", b) for j, b in enumerate(gb)])
        assert tp(r) == best[0]
        assert sum(i for *_, i in r.pairs) == pytest.approx(best[1], abs=1e-9)


# ================================================================ Phan 2: chi so (FID-000 §3.3, §3.6, §3.14)
from types import SimpleNamespace  # noqa: E402

ST_D, ST_C, ST_U = "DEFECT_PRESENT", "CONFIRMED_CLEAN", "UNKNOWN_OR_UNOBSERVABLE"
B0, B1, BX = (0, 0, 10, 10), (50, 50, 10, 10), (200, 200, 10, 10)


def F(fid, pass_id="p1", status=ST_D, video="v1", cluster="c1"):
    return SimpleNamespace(frame_id=fid, pass_id=pass_id, clean_status=status, video=video, independence_cluster_id=cluster)


def GG(gid, f, grp="g1", lab="x", box=B0):
    return S.GoldBox(gid, f, lab, box, grp)


def tap(frames, golds, domain="hydro"):
    return S.EvalSet(domain, {f.frame_id: f for f in frames}, golds)


def ms(preds, frames, golds):
    return S.score_set(preds, tap(frames, golds))


def test_t005_C09_mot_khung_trung_coverage_khong_100():
    fr = [F("f1"), F("f2"), F("f3")]
    s = ms([P("p1", B0, f="f1")], fr, [GG(f"g{i}", f"f{i}") for i in (1, 2, 3)])
    r = S.recall_detect_pair(s)
    assert (r.numerator, r.denominator, r.value) == (1, 1, 1.0)
    c = S.coverage(s, "raw")
    assert c.value == pytest.approx(1 / 3)


def test_t005_C10_hai_lop_mot_nhom():
    s = ms([P("p1", B0, "a")], [F("f1")], [GG("g1", "f1", lab="a"), GG("g2", "f1", lab="b", box=B1)])
    r = S.recall_detect_pair(s)
    assert (r.numerator, r.denominator, r.value) == (1, 2, 0.5)
    g = S.recall_detect_group(s)
    assert (g.numerator, g.denominator, g.value) == (1, 1, 1.0)
    assert g.role == "secondary" and r.role == "primary"


def test_t005_C13_nhom_khong_du_doan_khong_bo_khoi_mau_so():
    s = ms([], [F("f1")], [GG("g1", "f1")])
    r = S.recall_detect_pair(s)
    assert (r.numerator, r.denominator, r.value, r.value_status) == (0, 1, 0.0, "DEFINED")
    assert S.coverage(s, "raw").value == 0.0


def _coverage_mau():
    # FID-000 §5: nhom 2 luot — A: 4 box trung 2; B: 1 box trung 1
    fr = [F(f"a{i}", "A") for i in range(1, 5)] + [F("b1", "B")]
    gold = [GG(f"g{f.frame_id}", f.frame_id) for f in fr]
    pred = [P("p1", B0, f="a1"), P("p2", B0, f="a2"), P("p3", B0, f="b1")]
    return ms(pred, fr, gold)


def test_t005_coverage_hai_loai_FID000():
    s = _coverage_mau()
    assert S.coverage(s, "raw").value == pytest.approx(0.75)                   # (0,5 + 1,0) / 2
    assert S.coverage(s, "raw", per="box").value == pytest.approx(0.6)         # 3 / 5
    assert S.coverage(s, "workflow", kept={"a1", "a3", "b1"}).value == pytest.approx(0.75)  # A: 2 box trung 1; B: 1 / 1


def test_t005_C20_retention_giam_khi_loai_khung_co_gold():
    s = _coverage_mau()
    r = S.retention_coverage(s, {"a1", "a3", "b1"})
    assert (r.numerator, r.denominator) == (3, 5) and r.value == pytest.approx(0.6)
    assert S.coverage(s, "workflow", kept={"a1", "b1"}).value == pytest.approx(1.0)  # Workflow dep...
    assert S.retention_coverage(s, {"a1", "b1"}).value == pytest.approx(0.4)         # ...Retention lo ra


def test_t005_coverage_workflow_thieu_kept_tu_choi():
    with pytest.raises(S.ScoreError):
        S.coverage(_coverage_mau(), "workflow")
    with pytest.raises(S.ScoreError):
        S.coverage(_coverage_mau(), "raw", kept={"a1"})
    with pytest.raises(S.ScoreError):
        S.retention_coverage(_coverage_mau(), {"lac"})


def test_t005_coverage_luot_khong_quan_sat_khong_vao_mau_so():
    fr = [F("a", "A"), F("b", "B"), F("c", "C", ST_C)]
    s = ms([P("p1", B0, f="a")], fr, [GG("g1", "a"), GG("g2", "b")])
    assert S.coverage(s, "raw").value == pytest.approx(0.5)                    # 2 luot, khong phai 3


def test_t005_coverage_trung_binh_theo_nhom_khong_theo_luot():
    # x: 2 luot deu trung (1,0) · y: 1 luot truot (0) -> theo nhom (1 + 0) / 2 = 0,5; theo (nhom, luot) phang = 2 / 3
    fr = [F("a", "A"), F("b", "B"), F("c", "A")]
    s = ms([P("p1", B0, f="a"), P("p2", B0, f="b")], fr, [GG("g1", "a", "x"), GG("g2", "b", "x"), GG("g3", "c", "y")])
    assert S.coverage(s, "raw").value == pytest.approx(0.5)


def _ba_nhom_fp():
    fr = [F("f1"), F("f2", status=ST_C), F("f3", status=ST_U), F("f4", status=ST_C)]
    pred = [P("tp", B0, f="f1"), P("fa", B1, f="f1"), P("fb", B1, f="f2"), P("fc", B1, f="f3")]
    return ms(pred, fr, [GG("g1", "f1")])


def test_t005_C21_S12_unknown_ngoai_precision_va_khung_sach():
    s = _ba_nhom_fp()
    r = S.precision(s)
    assert (r.numerator, r.denominator) == (1, 3) and r.value == pytest.approx(1 / 3)   # TP 1, FP a + b; khong FP c
    assert S.fp_groups(s) == {"a_frame_co_gold": 1, "b_confirmed_clean": 1, "c_unknown": 1}
    c = S.clean_fp(s)
    assert (c["fp_per_frame"].numerator, c["fp_per_frame"].denominator) == (1, 2)      # 2 khung sach, khong gom UNKNOWN
    assert c["frames_with_fp"].value == pytest.approx(0.5)


def test_t005_Q3_trang_thai_khung_sai_tu_choi():
    with pytest.raises(S.ScoreError):
        ms([], [F("f1", status="customer_good_flag")], [])       # good flag khong bao gio la bang chung am
    with pytest.raises(S.ScoreError):
        ms([], [F("f1", status=ST_C)], [GG("g1", "f1")])         # khung sach co gold
    with pytest.raises(S.ScoreError):
        ms([], [F("f1", status=ST_U)], [GG("g1", "f1")])
    with pytest.raises(S.ScoreError):
        ms([], [F("f1", status=ST_D)], [])                       # DEFECT_PRESENT khong gold


def test_t005_gold_thieu_nhom_tu_choi():
    with pytest.raises(S.ScoreError):
        ms([], [F("f1")], [GG("g1", "f1", grp="")])


def test_t005_S13_mau_so_0_undefined():
    s = ms([], [F("f1", status=ST_C)], [])
    for m in (S.recall_detect_pair(s), S.recall_detect_group(s), S.coverage(s, "raw"), S.precision(s)):
        assert m.value_status == "UNDEFINED" and m.value is None and m.denominator == 0
    s = ms([], [F("f1")], [GG("g1", "f1")])
    assert S.clean_fp(s)["fp_per_frame"].value_status == "UNDEFINED"


def test_t005_metric_truong_bat_buoc():
    m = S.precision(_ba_nhom_fp())
    for k in ("name", "domain", "role", "numerator", "denominator", "value", "value_status", "ci_status", "ci_reason", "ci_low", "ci_high", "unit",
              "resample_unit", "n_clusters", "bootstrap_n_attempted", "bootstrap_n_valid", "bootstrap_n_invalid", "bootstrap_invalid_rate",
              "threshold_status", "fid000_version", "scoring_config_sha256"):
        assert hasattr(m, k), k
    assert m.fid000_version == "v0.6" and m.domain == "hydro" and m.unit == "box"


def test_t005_precision_doi_ra_fp_tp():
    assert S.fp_per_tp(0.30) == pytest.approx(2.33, abs=0.01)
    assert S.fp_per_tp(0) is None


# ---------------------------------------------------------------- R@10 (FID-000 §3.6)
def _c17():
    g = [GG("g1", "f1", "a", box=(0, 0, 20, 20)), GG("g2", "f1", "b", box=(12, 0, 20, 20))]      # 2 vet sat nhau: IoU 160 / 640 = 0,25
    dup = [P(f"d{i}", (0, 0, 20, 20), sc=0.99 - i / 1000) for i in range(10)]                    # 10 ban trung vet 1, diem cao
    vet2 = P("v2", (12, 0, 20, 20), sc=0.5)
    fp = [P(f"z{i}", (100 + 30 * i, 100, 20, 20), sc=0.4 - i / 1000) for i in range(9)]
    return dup + [vet2] + fp, [F("f1")], g


def test_t005_C17_S3_nms_truoc_top_k():
    pr, fr, g = _c17()
    r = S.r_at_k(pr, tap(fr, g))
    assert (r.numerator, r.denominator) == (2, 2)      # NMS sau top-10: 10 ban trung chiem het -> 1 / 2
    assert r.role == "secondary"


def test_t005_r_at_k_10_box_toan_anh_khong_theo_lop():
    # 2 lop, moi lop 6 box rieng. Sau NMS 12 box; top 10 toan anh bo 2 box diem thap nhat (deu lop b)
    a = [P(f"a{i}", (30 * i, 0, 20, 20), "a", sc=0.9 - i / 100) for i in range(6)]
    b = [P(f"b{i}", (30 * i, 40, 20, 20), "b", sc=0.5 - i / 100) for i in range(6)]
    g = [GG("g1", "f1", "n1", "b", (150, 40, 20, 20))]          # dung box diem thap nhat: top 10 / lop thi tim thay
    assert S.r_at_k(a + b, tap([F("f1")], g)).numerator == 0


def test_t005_r_at_k_nms_cung_lop_khong_xoa_khac_lop():
    pr = [P("a", (0, 0, 20, 20), "a", sc=0.9), P("b", (0, 0, 20, 20), "b", sc=0.8)]
    g = [GG("g1", "f1", "n1", "b", (0, 0, 20, 20))]
    assert S.r_at_k(pr, tap([F("f1")], g)).numerator == 1


def test_t005_r_at_k_khong_co_diem_undefined():
    r = S.r_at_k([P("p1", B0)], tap([F("f1")], [GG("g1", "f1")]))
    assert r.value_status == "UNDEFINED" and "diem" in r.ci_reason


def test_t005_S18_S9_nms_r_at_k_khong_cham_so_chinh():
    pr, fr, g = _c17()
    goc = list(pr)
    e = tap(fr, g)
    p0 = S.precision(S.score_set(pr, e))
    S.r_at_k(pr, e)
    assert pr == goc
    p1 = S.precision(S.score_set(pr, e))
    assert (p0.numerator, p0.denominator) == (p1.numerator, p1.denominator) == (2, 20)   # 20 du doan, khong NMS

# ================================================================ Phan 3: cong, so sanh, nguong, chong ro, bao cao (FID-000 §3.7–§3.12)
from autoline import leak_guard as LG, stats as TK  # noqa: E402

NG = {"recall_detect_pair": {"value": 0.5, "tam": True}, "coverage": {"value": 0.5, "tam": True}, "precision": {"value": 0.3, "tam": True},
      "clean_fp_per_frame": {"value": None, "tam": True}, "time_saving": {"value": 0.2, "tam": True}, "recall_diff": {"value": -0.03, "tam": True}}
DU = {"rule_id": "OPN-thu", "min_units": 30, "source": "test"}


def Mx(name, low, high, den=100, domain="linevue", ci="DEFINED"):
    return S.MetricResult(name, domain, "primary", den / 2, den, value=(None if low is None else (low + high) / 2), value_status="DEFINED",
                          ci_status=ci, ci_low=low, ci_high=high)


def T1(rc=(.7, .9), cv=(.7, .9), pr=(.5, .7), **kw):
    return {"recall_detect_pair": Mx("recall_detect_pair", *rc, **kw), "coverage_raw": Mx("coverage_raw", *cv, **kw), "precision": Mx("precision", *pr, **kw)}


def T2(ts=(.3, .4), diff=(-.02, .05)):
    return {"time_saving": Mx("time_saving", *ts), "recall_diff:spaced strand": Mx("recall_diff:spaced strand", *diff)}


def test_t005_3_trang_thai():
    assert S.domain_status(T1(), NG, 1, DU).status == "YES"                        # can duoi >= nguong
    assert S.domain_status(T1(rc=(.2, .4)), NG, 1, DU).status == "NO"              # can tren < nguong
    assert S.domain_status(T1(rc=(.4, .6)), NG, 1, DU).status == "INCONCLUSIVE"    # cat qua


def test_t005_C14_khong_co_luat_du_du_lieu_khong_YES():
    d = S.domain_status(T1(), NG, 1, None)
    assert d.status == "INCONCLUSIVE" and any("du du lieu" in x for x in d.reasons)


def test_t005_C14_it_vet_inconclusive():
    assert S.domain_status(T1(den=10), NG, 1, DU).status == "INCONCLUSIVE"


def test_t005_B3_domain_status_khong_tu_dat_nguong():
    with pytest.raises(S.ScoreError):
        S.domain_status(T1(), NG, 1, {"min_units": 30})                            # luat khong co nguon


def test_t005_GA4_ktc_khong_tinh_duoc():
    m = T1()
    m["precision"] = Mx("precision", None, None, ci="INCONCLUSIVE")
    assert S.domain_status(m, NG, 1, DU).status == "INCONCLUSIVE"


def test_t005_mot_chi_so_NO_du_chi_so_khac_khong_ro():
    m = T1(rc=(.2, .4))
    m["precision"] = Mx("precision", None, None, ci="INCONCLUSIVE")
    assert S.domain_status(m, NG, 1, None).status == "NO"


def test_t005_C25_chua_co_nguong_khong_vao_cong():
    m = T1()
    m["clean_fp_per_frame"] = Mx("clean_fp_per_frame", .9, .95)
    d = S.domain_status(m, NG, 1, DU)
    assert d.status == "YES" and "clean_fp_per_frame" in d.not_gated
    assert S.domain_status({"clean_fp_per_frame": m["clean_fp_per_frame"]}, NG, 1, DU).status == "INCONCLUSIVE"


def test_t005_thieu_chi_so_bat_buoc():
    m = T1()
    del m["precision"]
    assert S.domain_status(m, NG, 1, DU).status == "INCONCLUSIVE"


def test_t005_C26_GA1_nguong_tam_provisional():
    d = S.domain_status(T1(), NG, 1, DU)
    assert d.status == "YES" and d.threshold_status == "PROVISIONAL" and d.official is False


def test_t005_nguong_khoa_moi_chinh_thuc():
    ng = {k: {**v, "tam": False} for k, v in NG.items()}
    d = S.domain_status(T1(), ng, 1, DU)
    assert d.threshold_status == "LOCKED" and d.official is True


def test_t005_C24_tang_2_thieu_moc_gio():
    d = S.domain_status({}, NG, 2, DU)
    assert d.status == "INCONCLUSIVE"
    r = S.release_gate([S.DomainResult("linevue", "target", S.domain_status(T1(), NG, 1, DU), d)], "A")
    assert r.status == "INCONCLUSIVE"


def test_t005_A4_tang_2_ca_hai_dieu_kien():
    assert S.domain_status(T2(), NG, 2, DU).status == "YES"
    assert S.domain_status(T2(ts=(.05, .15)), NG, 2, DU).status == "NO"
    assert S.domain_status(T2(diff=(-.2, -.1)), NG, 2, DU).status == "NO"
    assert S.domain_status(T2(diff=(-.05, .05)), NG, 2, DU).status == "INCONCLUSIVE"


def _dom(name="linevue", role="target", t1=None, t2=None):
    return S.DomainResult(name, role, S.domain_status(t1 or T1(), NG, 1, DU), S.domain_status(t2 or T2(), NG, 2, DU))


def test_t005_phan_chung_8_cong():
    xau = T1(rc=(.1, .2))
    assert S.release_gate([_dom()], "A").status == "YES"                                       # 4 tot ca hai
    assert S.release_gate([_dom("hydro", "source"), _dom(t1=xau)], "A").status == "NO"         # 1 tot Hydro, kem LineVue
    r = S.release_gate([_dom("hydro", "source", t1=xau), _dom()], "A")                         # 3 tot LineVue, kem Hydro
    assert r.status == "YES" and any("hydro" in w for w in r.warnings)
    assert S.release_gate([_dom(t1=T1(pr=(.05, .1)))], "A").status == "NO"                     # 5 recall cao, precision thap
    assert S.release_gate([_dom(t1=T1(cv=(.1, .2)))], "A").status == "NO"                      # 6 recall tot, coverage kem
    assert S.release_gate([_dom(t2=T2(ts=(-.2, -.1)))], "A").status == "NO"                    # 8 tang 1 dat, tang 2 khong


def test_t005_cong_ket_qua_mang_provisional():
    r = S.release_gate([_dom()], "A")
    assert r.status == "YES" and r.threshold_status == "PROVISIONAL" and r.official is False


def test_t005_C15_GA3_policy_D_mot_mien_khong():
    xau = T1(rc=(.1, .2))
    r = S.release_gate([_dom("kh1", t1=xau), _dom("kh2")], "D", required=["kh1", "kh2"])
    assert r.status == "NO" and r.n_ok == 1 and r.n_total == 2


def test_t005_GA2_mien_bat_buoc_thieu():
    assert S.release_gate([_dom("kh1")], "D", required=["kh1", "kh2"]).status == "INCONCLUSIVE"
    assert S.release_gate([_dom("hydro", "source")], "A").status == "INCONCLUSIVE"


def test_t005_C16_them_mien_khong_doi_mien_cu():
    d = _dom("kh1")
    truoc = (d.tier1.status, d.tier2.status)
    S.release_gate([d, _dom("kh2", t1=T1(rc=(.1, .2)))], "D", required=["kh1", "kh2"])
    assert (d.tier1.status, d.tier2.status) == truoc


def test_t005_cong_khong_nhan_so_gop():
    with pytest.raises(S.ScoreError):
        S.release_gate([_dom()], "B")


def test_t005_lop_duoi_30_nhom_inconclusive():
    assert S.class_status(Mx("x", .8, .9), 29, .5) == "INCONCLUSIVE"
    assert S.class_status(Mx("x", .8, .9), 30, .5) == "YES"
    assert S.class_status(Mx("x", .1, .2), 30, .5) == "NO"
    assert S.class_status(Mx("x", .8, .9), 40, .5, n_video=1) == "INCONCLUSIVE"      # B3: LineVue 1 / 2 video


def test_t005_pham_vi_lop_khong_duoc_noi_du_7():
    assert S.class_summary({f"l{i}": "YES" for i in range(6)} | {"l6": "INCONCLUSIVE"}) == "du bang chung cho 6 / 7 lop"


def _meta(**kw):
    return {"gold_version": "g1", "split_sha256": "s", "inference_config": "i", "confidence_threshold": 0.3, "scoring_config_sha256": "c"} | kw


UA = [TK.Unit(f"u{i}", 5, 10) for i in range(30)]


def test_t005_compare_3_trang_thai():
    tot = [TK.Unit(f"u{i}", 8, 10) for i in range(30)]
    kem = [TK.Unit(f"u{i}", 2, 10) for i in range(30)]
    d = {"value": 0.03, "tam": True}
    assert S.compare(UA, tot, _meta(), _meta(), d, seed=1).status == "DAT"
    assert S.compare(UA, kem, _meta(), _meta(), d, seed=1).status == "KHONG_DAT"
    nho = [TK.Unit(f"u{i}", 5 + (i % 2) * 0.1, 10) for i in range(30)]                # hieu duong nhung < delta
    r = S.compare(UA, nho, _meta(), _meta(), d, seed=1)
    assert r.status == "INCONCLUSIVE" and r.official is False and r.threshold_status == "PROVISIONAL"


def test_t005_A2_delta_tren_uoc_luong_diem():
    # 30 cum: nua hieu 0, nua hieu 0,1 -> diem 0,05; do lech chuan ~ 0,1 x 0,5 / can(30) = 0,0091 -> can duoi ~ 0,032.
    # delta 0,045: diem >= delta, can duoi > 0 nhung < delta -> van DAT (A2 khong doi can duoi >= delta).
    moi = [TK.Unit(f"u{i}", 5 + (i % 2), 10) for i in range(30)]
    r = S.compare(UA, moi, _meta(), _meta(), {"value": 0.045, "tam": True}, seed=1)
    assert r.delta_point == pytest.approx(0.05) and 0 < r.ci_low < 0.045 and r.status == "DAT"


def test_t005_compare_hieu_bang_0_khong_dat():
    assert S.compare(UA, list(UA), _meta(), _meta(), {"value": 0.03, "tam": True}, seed=1).status == "KHONG_DAT"   # can tren = 0


@pytest.mark.parametrize("k", ["gold_version", "split_sha256", "inference_config", "confidence_threshold", "scoring_config_sha256"])
def test_t005_D5_C28_compare_khac_cau_hinh_tu_choi(k):
    with pytest.raises(S.ScoreError):
        S.compare(UA, UA, _meta(), _meta(**{k: "khac"}), {"value": 0.03, "tam": True}, seed=1)


def test_t005_S10_khong_co_duong_quet_nguong():
    assert not any(hasattr(S, x) for x in ("SWEEP", "evaluate", "sweep"))
    with pytest.raises(S.ScoreError):
        S.apply_confidence([], [0.3, 0.5])


NGUONG = {"value": 0.4, "calibration_manifest_sha256": "a" * 64, "fold_chon": [1], "criterion": "F1 tren tap hieu chinh", "chosen_by": "run_x",
          "config_version": "v1", "config_sha256": "b" * 64, "locked_at": "2026-10-30"}


def test_t005_nguong_mot_gia_tri():
    pr = [P("a", B0, sc=0.5), P("b", B1, sc=0.3)]
    assert [p.pred_id for p in S.apply_confidence(pr, NGUONG)] == ["a"]
    with pytest.raises(S.ScoreError):
        S.apply_confidence([P("a", B0)], NGUONG)                                     # du doan khong diem


@pytest.mark.parametrize("v", [[0.3, 0.5], "0.4", True])
def test_t005_S10_du_nguon_nhung_khong_phai_mot_so(v):
    with pytest.raises(S.ScoreError):
        S.apply_confidence([], NGUONG | {"value": v})


@pytest.mark.parametrize("k", list(NGUONG))
def test_t005_S17_nguong_thieu_nguon(k):
    with pytest.raises(S.ScoreError):
        S.apply_confidence([], {x: v for x, v in NGUONG.items() if x != k})


def test_t005_C19_S17_fold_cham_dung_chon_nguong(tmp_path):
    p = tmp_path / "selection.json"
    p.write_text(json.dumps(NGUONG), encoding="utf-8")
    assert S.official_preflight(p, 2, "b" * 64)["status"] == "PASS"
    # QĐ 275: R26 (fold đã dùng chọn ngưỡng / cấu hình khác khoá) vẫn phát hiện nhưng chỉ cảnh báo, không dừng
    with pytest.warns(UserWarning, match="QĐ 275"):
        r = S.official_preflight(p, 1, "b" * 64)
    assert r["status"] == "WARN" and r["code"] == "R26"
    with pytest.warns(UserWarning, match="QĐ 275"):
        assert S.official_preflight(p, 2, "c" * 64)["status"] == "WARN"              # cau hinh khac cau hinh khoa


def test_t005_C11_C12_S14_nhom_o_ca_hai_phia():
    a = tap([F("f1", video="v1")], [GG("g1", "f1", "n1")])
    b = tap([F("f2", video="v2")], [GG("g2", "f2", "n1")])                           # cung nhom, khac video / luot
    with pytest.raises(LG.LeakGuardError):
        S.check_disjoint(a, b)


def test_t005_check_disjoint_khung_va_video_holdout():
    a = tap([F("f1", video="v1")], [GG("g1", "f1", "n1")])
    with pytest.raises(LG.LeakGuardError):
        S.check_disjoint(a, tap([F("f1", video="v9")], [GG("g2", "f1", "n2")]))
    b = tap([F("f2", video="v1")], [GG("g2", "f2", "n2")])
    S.check_disjoint(a, b)                                                           # Hydro: khac nhom cung video duoc
    with pytest.raises(LG.LeakGuardError):
        S.check_disjoint(a, b, holdout_videos={"v1"})


def test_t005_S4_chinh_thuc_khoa_iou():
    assert S.scoring_config()["iou"] == 0.5
    with pytest.raises(S.ScoreError):
        S.scoring_config(iou=0.3)
    assert S.scoring_config(iou=0.3, official=False)["iou"] == 0.3
    assert S.scoring_config_sha(S.scoring_config()) != S.scoring_config_sha(S.scoring_config(iou=0.3, official=False))
    assert "numpy" in S.scoring_config()["env"] and "scipy" in S.scoring_config()["env"]


def _bao_cao(**kw):
    m = {"recall_detect_pair": Mx("recall_detect_pair", .7, .9), "recall_detect_group": Mx("recall_detect_group", .7, .9),
         "coverage_raw": Mx("coverage_raw", .7, .9), "coverage_raw_box": Mx("coverage_raw_box", .7, .9), "precision": Mx("precision", .5, .7)}
    v = {"gate": {"tier1": "YES", "tier2": "INCONCLUSIVE", "tong": "INCONCLUSIVE", "mien_dat": "0 / 1"}, "metrics": m, "by_class": {"so_cap": {}, "ket_luan": "du bang chung cho 0 / 7 lop"},
         "by_strata": {"video": {}}, "kfold": {"so_lan_cham_moi_nhom": 1, "gop": "gop du doan 5 fold"}, "diagnostics": {"iou_075": 0.1, "ghep_tam": 0.2, "iou_03": 0.3, "gold_cung_lop_nhom_khung": 85},
         "versions": {"fid000_version": "v0.6", "gold_version": "g", "confidence_threshold": 0.4, "calibration_set": "c", "class_scope": ["a"]},
         "reference": {}, "conclusion": "tren tap video gold v1", "hashes": {"data_sha256": "d", "split_sha256": "s", "scoring_config_sha256": "c"},
         "duplicates": {"n_khung": 0, "n_nhom": 0, "frame_ids": [], "near_duplicates": 0}, "clean_status_counts": {}, "policy": {"nguong": "tam", "nms": "khong"},
         "bootstrap": {"seed": 1, "n": 2000}, "leak_guard_status": "PASS", "provenance_status": "CHUA_NOI"}
    return v | kw


def test_t005_report_du():
    r = S.report_block(**_bao_cao())
    assert r["status"] == "COMPLETE" and r["missing"] == []
    assert "Recall phat hien" in r["ghi_chu_a7"]


@pytest.mark.parametrize("k", ["gate", "by_class", "by_strata", "kfold", "diagnostics", "versions", "reference", "conclusion", "hashes", "duplicates",
                               "clean_status_counts", "policy", "bootstrap", "leak_guard_status", "provenance_status"])
def test_t005_GA5_thieu_truong(k):
    v = _bao_cao()
    del v[k]
    r = S.report_block(**v)
    assert r["status"] == "INCOMPLETE" and k in r["missing"]


@pytest.mark.parametrize("k", ["fid000_version", "gold_version", "calibration_set"])
def test_t005_GA5_thieu_phien_ban(k):
    v = _bao_cao()
    del v["versions"][k]
    assert S.report_block(**v)["status"] == "INCOMPLETE"


def test_t005_A7_phai_bao_cung_ba_so():
    v = _bao_cao()
    del v["metrics"]["coverage_raw_box"]
    assert S.report_block(**v)["status"] == "INCOMPLETE"


def test_t005_C20_workflow_khong_bao_mot_minh():
    v = _bao_cao()
    v["metrics"]["coverage_workflow"] = Mx("coverage_workflow", .7, .9)
    assert S.report_block(**v)["status"] == "INCOMPLETE"
    v["metrics"]["retention_coverage"] = Mx("retention_coverage", .7, .9)
    assert S.report_block(**v)["status"] == "COMPLETE"


def test_t005_S4_so_chinh_iou_khac_bi_tu_choi():
    v = _bao_cao()
    v["metrics"]["precision"].iou = 0.3
    with pytest.raises(S.ScoreError):
        S.report_block(**v)


def test_t005_ST8_report_in_ca_hai_trang_thai():
    v = _bao_cao()
    v["metrics"]["precision"] = S.MetricResult("precision", "linevue", "primary", 1, 2, value=.5, value_status="DEFINED", ci_status="INCONCLUSIVE")
    d = S.report_block(**v)["metrics"]["precision"]
    assert d["value_status"] == "DEFINED" and d["ci_status"] == "INCONCLUSIVE" and d["ci_low"] is None

# ---------------------------------------------------------------- bo sung doi chieu ma canary
def test_t005_C27_diem_o_tam_gold_khong_tinh_recall():
    s = ms([P("p1", (5, 5, 0, 0), f="f1")], [F("f1")], [GG("g1", "f1")])
    assert S.recall_detect_pair(s).numerator == 0 and S.precision(s).denominator == 1


def test_t005_C23_linevue_chua_co_ma_vet_khong_tu_tinh():
    # B4: don vi vet do FID-002 cap; chua co thi tu choi lay mau, khong tu gop ma trung giua 2 video
    s = S.score_set([], S.EvalSet("linevue", {"f1": F("f1", video="v1"), "f2": F("f2", video="v2")}, [GG("g1", "f1", "m1"), GG("g2", "f2", "m1")]))
    with pytest.raises(S.ScoreError, match="FID-002"):
        S.metric_units(s, "recall_detect_pair")


def test_t005_phan_chung_2_trung_binh_ca_hai():
    d = S.domain_status(T1(rc=(.4, .6), cv=(.4, .6), pr=(.2, .4)), NG, 1, DU)
    assert d.status == "INCONCLUSIVE"


def test_t005_phan_chung_7_so_tong_dat_mot_lop_hong():
    assert S.domain_status(T1(), NG, 1, DU).status == "YES"
    assert S.class_status(Mx("spaced strand", .1, .3), 81, .5) == "NO"               # bao theo lop, cong tong khong che