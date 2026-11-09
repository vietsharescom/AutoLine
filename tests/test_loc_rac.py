"""ALN-EXP-048 (ALN-209, QĐ 193) — lọc rác: test phần thuần, viết trước code."""
import importlib.util
import sys
from pathlib import Path

import numpy as np
import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sp = importlib.util.spec_from_file_location("lr048", next((ROOT / "experiments").glob("ALN-EXP-048_*/lr.py")))
L = importlib.util.module_from_spec(sp)
sp.loader.exec_module(L)


def test_1_dac_trung_thuan(monkeypatch):
    def cam(*a, **k):
        raise AssertionError("không đọc tệp")
    monkeypatch.setattr("builtins.open", cam)
    f = L.dac_trung([10, 10, 20, 100], "rf", 0.6, 50.0, cac_box=[[10, 10, 20, 100], [15, 20, 10, 10]], kc_bien_px=25.0)
    assert len(f) == len(L.TEN_DAC_TRUNG) and f[0] == 0.0 and f[1] == pytest.approx(0.6)
    g = L.dac_trung([10, 10, 20, 100], "gpt", None, 50.0, cac_box=[[10, 10, 20, 100]], kc_bien_px=None)
    assert g[0] == 1.0 and g[1] == 0.0


def test_2_nhan_andy_ghi_de():
    assert L.gan_nhan(nhan_yeu=1, nhan_andy="rac_that") == 0
    assert L.gan_nhan(nhan_yeu=0, nhan_andy="thuoc_thieu") == 1
    assert L.gan_nhan(nhan_yeu=1, nhan_andy="bat_dinh") is None
    assert L.gan_nhan(nhan_yeu=0, nhan_andy=None) == 0


def test_3_chon_nguong():
    p = np.array([0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 0.95] * 10)
    y = np.array([0, 0, 0, 1, 1, 1, 1, 1, 1, 1] * 10)
    t = L.chon_nguong(p, y, mat_toi_da=0.05)
    assert ((p < t) & (y == 1)).sum() / (y == 1).sum() <= 0.05
    assert t > 0.3                                                # đã lọc được phần rác điểm thấp


def test_4_loc_giu_nguyen_box():
    U = {"a": [(0, 0, 1, 1), (5, 5, 1, 1)]}
    P = {"a": [0.9, 0.1]}
    giu, bo = L.ap_loc(U, P, 0.5)
    assert giu == {"a": [(0, 0, 1, 1)]} and bo == {"a": [(5, 5, 1, 1)]}


def test_5_giu_lai_1_video():
    rng = np.random.default_rng(0)
    X = rng.normal(size=(60, 3))
    y = (X[:, 0] > 0).astype(int)
    vid = np.array(["v1"] * 20 + ["v2"] * 20 + ["v3"] * 20)
    p = L.oof_theo_video(X, y, vid)
    assert p.shape == (60,) and np.all((p >= 0) & (p <= 1))
    # dự đoán cho v1 chỉ dùng mô hình học trên v2 + v3 → đổi NHÃN v1 không đổi p của v1
    y3 = y.copy()
    y3[vid == "v1"] = 1 - y3[vid == "v1"]
    p3 = L.oof_theo_video(X, y3, vid)
    assert np.allclose(p[vid == "v1"], p3[vid == "v1"])


# ---- vòng 2 (§2b v1.1, QĐ 197) — viết trước code
def test_6_chia_giu_video_khong_de_video_v_o_phia_hoc():
    vh = np.array(["a", "a", "b", "c", "c", "x"])          # x = video chỉ có ở pilot → luôn ở phía học
    vc = np.array(["a", "b", "b", "c"])
    folds = L.chia_giu_video(vh, vc)
    assert [v for v, _, _ in folds] == ["a", "b", "c"]
    for v, hoc, cham in folds:
        assert not np.any(vh[hoc] == v) and np.all(vc[cham] == v)
        assert hoc[vh == "x"].all()
    assert np.array_equal(np.sort(np.concatenate([np.where(c)[0] for _, _, c in folds])), np.arange(len(vc)))


def test_7_bo_nhan_yeu_rac_chong_vet():
    vet = [(100, 100, 20, 100)]
    assert L.bo_yeu_chong(0, "yeu", (105, 150, 20, 40), vet) is None      # rác yếu chồng vết → bỏ
    assert L.bo_yeu_chong(0, "yeu", (400, 400, 20, 40), vet) == 0         # rác yếu xa vết → giữ
    assert L.bo_yeu_chong(0, "andy", (105, 150, 20, 40), vet) == 0        # Andy gán rác → giữ dù chồng
    assert L.bo_yeu_chong(1, "yeu", (105, 150, 20, 40), vet) == 1         # có vết → giữ
    assert L.bo_yeu_chong(None, "andy", (0, 0, 1, 1), vet) is None


def test_8_crop_mo_rong_nam_trong_anh():
    x0, y0, x1, y1 = L.crop_mo_rong((10, 20, 40, 80), 1000, 800, 0.25)
    assert (x0, y0, x1, y1) == (0, 0, 60, 120)
    x0, y0, x1, y1 = L.crop_mo_rong((980, 790, 30, 30), 1000, 800, 0.25)
    assert 0 <= x0 < x1 <= 1000 and 0 <= y0 < y1 <= 800
    x0, y0, x1, y1 = L.crop_mo_rong((500, 400, 0.2, 0.2), 1000, 800, 0.25)
    assert x1 - x0 >= 1 and y1 - y0 >= 1


def test_9_nguong_chi_tu_phan_hoc():
    rng = np.random.default_rng(1)
    Xh = rng.normal(size=(80, 3)); yh = (Xh[:, 0] > 0).astype(int); vh = np.repeat(["v1", "v2", "v3", "v4"], 20)
    Xc = rng.normal(size=(10, 3))
    t1, p1 = L.hoc_mot_fold(Xh, yh, vh, Xc, "logistic")
    t2, p2 = L.hoc_mot_fold(Xh, yh, vh, Xc * 50 + 7, "logistic")    # đổi phía chấm không đổi ngưỡng
    assert t1 == t2 and p1.shape == (10,)
    t3, p3 = L.hoc_mot_fold(Xh, yh, vh, Xc, "knn")
    assert 0 <= t3 <= 1 and np.all((p3 >= 0) & (p3 <= 1))