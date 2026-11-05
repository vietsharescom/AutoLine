"""ALN-EXP-029 v0.7 (QĐ 139) — hàm thuần tầng A (ta.py) + tầng B (tb.py): README §2.6 "kiểm tự động"."""
import math
import sys
from pathlib import Path

import numpy as np
import pytest

D = Path(__file__).resolve().parents[1] / "experiments" / "ALN-EXP-029_20261104_GOI_TEN_LOP_GOLD_E3"
sys.path.insert(0, str(D))
import ta  # noqa: E402
import tb  # noqa: E402


# ---------------------------------------------------------------- ánh xạ lớp 4 ↔ Hydro 7
def test_anh_xa_4_lop_sang_hydro7_dung_id():
    assert [tb.HYDRO7.index(tb.sang_hydro(l)) + 1 for l in ta.LOP] == [3, 4, 5, 7]
    for l in ta.LOP:
        assert tb.tu_hydro(tb.sang_hydro(l)) == l


def test_class_id_k3_va_r7k():
    # RF-DETR 1.8.3: class_id 0-based vào class_names (category id 1..N dồn về 0..N−1)
    assert [tb.ten_tu_class_id("K3", i) for i in (0, 1, 2, 3)] == ta.LOP
    assert tb.ten_tu_class_id("R7k", 2) == "crushed"
    assert tb.ten_tu_class_id("R7k", 4) == "long scratch"
    assert tb.ten_tu_class_id("R7k", 0) == "bent strand"          # lớp Hydro không có ở thước → luôn sai
    assert tb.ten_tu_class_id("R7k", 2, "crushed") == "crushed"
    assert tb.ten_tu_class_id("K3", 4) is None                    # ô no-object (= số lớp) → bỏ box
    assert tb.ten_tu_class_id("R7k", 7) is None
    with pytest.raises(ValueError):
        tb.ten_tu_class_id("K3", 5)
    with pytest.raises(ValueError):
        tb.ten_tu_class_id("R7k", 8)
    with pytest.raises(ValueError):
        tb.ten_tu_class_id("K3", 0, "deposit")                    # tên RF-DETR gắn kèm lệch → dừng
    with pytest.raises(ValueError):
        tb.sang_hydro("other")


# ---------------------------------------------------------------- crop
def test_crop_trong_anh_va_min():
    c = ta.crop_xyxy([500, 10, 5, 100], 1920, 1080, 1.10)
    assert c[0] >= 0 and c[2] - c[0] >= 32 and c[3] <= 1080
    c = ta.crop_xyxy([2, 10, 5, 100], 1920, 1080, 1.10)       # sát mép: kẹp trong ảnh (crop hẹp hơn min)
    assert c[0] == 0 and c[2] - c[0] < 32
    c = ta.crop_xyxy([1900, 1000, 20, 80], 1920, 1080, 1.50)
    assert c[2] <= 1920 and c[3] <= 1080
    with pytest.raises(ValueError):
        ta.crop_xyxy([3000, 3000, 5, 5], 1920, 1080, 1.1)


def test_patch_trong_box():
    # box chiếm nửa trái crop → chỉ patch cột 0..7
    idx = ta.patch_trong_box([0, 0, 50, 100], (0, 0, 100, 100))
    assert idx and all(i % 16 < 8 for i in idx)
    assert len(ta.patch_trong_box([0, 0, 100, 100], (0, 0, 100, 100))) == 256
    assert len(ta.patch_trong_box([50, 50, 0.1, 0.1], (0, 0, 100, 100))) == 1


def test_crop_b_vuong_va_box_dai():
    c = tb.crop_b([1000, 500, 20, 100], 1920, 1080)
    assert (c[2] - c[0], c[3] - c[1]) == (512, 512)
    c = tb.crop_b([1000, 0, 20, 900], 1920, 1080)
    assert c[3] - c[1] == 990 and c[1] >= 0 and c[3] <= 1080
    c = tb.crop_b([1000, 0, 20, 1080], 1920, 1080)
    assert (c[1], c[3]) == (0, 1080)


# ---------------------------------------------------------------- K5 không thứ nguyên
def test_k5_khong_thu_nguyen():
    a = ta.k5_dac_trung([0, 0, 10, 100], 1920, 1080)
    b = ta.k5_dac_trung([0, 0, 20, 200], 3840, 2160)
    assert np.allclose(a, b)
    assert a[0] == pytest.approx(10.0)


def test_k5_obb_canh_that():
    obb = [[0, 0], [10, 0], [10, 100], [0, 100]]
    assert ta.k5_dac_trung([0, 0, 999, 999], 1920, 1080, obb)[0] == pytest.approx(10.0)


# ---------------------------------------------------------------- bộ phân loại
def test_knn_phieu_va_tin():
    X = np.array([[1, 0], [1, 0.1], [1, -0.1], [0, 1], [0.1, 1]])
    y = ["a", "a", "a", "b", "b"]
    p = ta.knn(X, y, np.array([[1, 0.05]]), k=5)[0]
    assert p["lop"] == "a" and p["tin"] == pytest.approx(0.6)
    p = ta.knn(X, y, np.array([[1, 0.05]]), k=3)[0]
    assert p["lop"] == "a" and p["tin"] == 1.0


def test_prototype_va_lp_mot_lop():
    X = np.array([[1, 0], [0, 1]])
    assert ta.prototype(X, ["a", "b"], np.array([[1, 0.1]]))[0]["lop"] == "a"
    assert ta.linear_probe(X, ["a", "a"], np.array([[0, 1]]))[0] == {"lop": "a", "tin": 1.0}


def test_moc_hoa_ten_nho():
    assert ta.moc(["b", "a", "b", "a"]) == "a"
    assert ta.moc(["c", "b", "b"]) == "b"


def test_macro_f1_nhu_score():
    from autoline import score
    yt = ["crushed", "crushed", "long scratch", "deposit"]
    yp = ["crushed", "long scratch", "long scratch", "crushed"]
    assert ta.macro_f1(yt, yp) == pytest.approx(score.class_metrics(yt, yp, ta.LOP)["macro_f1"])


# ---------------------------------------------------------------- cờ "kiểm kỹ"
def test_chon_nguong_thap_nhat_dat():
    oof = [{"tin": 0.9, "lop": "a", "that": "a"}] * 20 + [{"tin": 0.5, "lop": "a", "that": "b"}] * 10
    assert ta.chon_nguong(oof) == pytest.approx(0.9)
    oof2 = oof + [{"tin": 0.6, "lop": "a", "that": "a"}] * 30
    assert ta.chon_nguong(oof2) == pytest.approx(0.5)         # 60 box ≥ 0,5: 50 đúng = 0,83 ≥ 0,80 → thấp nhất
    assert ta.chon_nguong(oof[:19]) is None                   # < 20 box → không đạt → cờ mọi box


def test_co_kiem_ky():
    assert ta.co_kiem_ky(0.9, None) and ta.co_kiem_ky(None, 0.5)
    assert ta.co_kiem_ky(0.4, 0.5) and not ta.co_kiem_ky(0.5, 0.5)


def test_da_so_va_trung_vi():
    assert ta.da_so(["s50", "s50", "s10", "s50", "s10"]) == "s50"
    assert ta.da_so(["s50", "s10"]) == "s10"
    assert ta.trung_vi_nguong([0.6, None, 0.4, None, None]) is None
    assert ta.trung_vi_nguong([0.6, 0.8, 0.4, None, 0.5]) == pytest.approx(0.6)


def test_chon_crop_hoa():
    assert ta.chon_crop({"s10": 0.5, "s50": 0.6}) == "s50"
    assert ta.chon_crop({"s10": 0.5, "s50": 0.5}) == "s10"
    assert ta.chon_crop({"s10": None, "s50": None}) == "s10"


def test_oof_khong_dung_luot_cua_chinh_no():
    tr = [{"id": i, "lop": "a" if i < 3 else "b", "run": f"r{i % 3}", "k5": [1, 1, 1, 1]} for i in range(6)]
    feat = {(i, "s10"): {"patch": np.array([1.0, 0.0]) if i < 3 else np.array([0.0, 1.0])} for i in range(6)}
    oof = ta.oof_theo_luot("A3", tr, feat, "s10")
    assert len(oof) == 6 and all(p["that"] == x["lop"] for p, x in zip(oof, tr))
    assert ta.oof_theo_luot("A3", [x for x in tr if x["run"] == "r0"], feat, "s10") == []


def test_chon_khop():
    g = [100, 100, 20, 100]
    d = [{"box": [100, 100, 20, 100], "score": 0.2, "lop": "crushed"}, {"box": [102, 98, 20, 100], "score": 0.5, "lop": "long scratch"},
         {"box": [500, 500, 20, 20], "score": 0.9, "lop": "deposit"}]
    b, n = tb.chon_khop(g, d)
    assert n == 2 and b["lop"] == "long scratch"
    assert tb.chon_khop(g, d[2:]) == (None, 0)
    assert math.isclose(tb.iou(g, g), 1.0)


# ---------------------------------------------------------------- luật quyết §2.5 (gt.quyet)
def _cs(e3, q4):
    import gt
    return {f"pilot|{e}|{th}": {"macro_f1": v[e]} for th, v in (("E3", e3), ("Q4", q4)) for e in gt.ENGINE_A + gt.ENGINE_B}


def test_quyet_chon_engine_inconclusive_chua_tot():
    import gt
    base = {"A1": 0.4, "A2": 0.6, "A3": 0.5, "K5": 0.3, "moc": 0.2, "K3": 0.5, "R7k": 0.45}
    q = gt.quyet(_cs(base, base))
    assert q["ket_luan_tang_A"] == "ENGINE_DIEN_LOP" and q["thang"] == {"E3": "A2", "Q4": "A2"}
    assert q["tang_B_thay_A"] == {"K3": False, "R7k": False}
    q = gt.quyet(_cs(base, {**base, "A3": 0.7}))                  # hai thước chọn hai engine khác nhau
    assert q["ket_luan_tang_A"] == "INCONCLUSIVE"
    q = gt.quyet(_cs({**base, "A2": 0.38}, {**base, "A2": 0.38, "K5": 0.55}))   # E3 thắng A3 0,5 hơn K5 0,2; Q4 không ai hơn K5 ≥ 0,10
    assert q["ket_luan_tang_A"] == "INCONCLUSIVE"
    low = {"A1": 0.35, "A2": 0.38, "A3": 0.36, "K5": 0.3, "moc": 0.2, "K3": 0.3, "R7k": 0.3}
    assert gt.quyet(_cs(low, low))["ket_luan_tang_A"] == "CHUA_CO_ENGINE_TOT"
    assert gt.quyet(_cs({**base, "K3": 0.75}, {**base, "K3": 0.71}))["tang_B_thay_A"]["K3"] is True