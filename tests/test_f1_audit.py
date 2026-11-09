"""ALN-EXP-045 v0.2 (QĐ 169) — F1 + FN audit: kiểm phần thuần của f1.py (mù nguồn · 2 lượt · BOX / PATCH tách · chặn rò · kết luận)."""
import importlib.util
import json
import re
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
F1 = next((ROOT / "experiments").glob("ALN-EXP-045_*/f1.py"))


@pytest.fixture(scope="module")
def f1():
    sp = importlib.util.spec_from_file_location("f1", F1)
    m = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)
    return m


def _o(nhom, i, video="v1", don_vi=None, ma=None):
    loai = {"A": "may", "B": "may", "C": "may", "D": "may", "F+": "may", "E": "nguoi", "F-": "patch", "G": "patch"}[nhom]
    return {"id_noi": f"{nhom}-{i}", "nhom": nhom, "don_vi": don_vi or ("PATCH" if loai == "patch" else "BOX"), "loai": loai,
            "bo": {"A": "pilot", "B": "l01", "C": "q4", "D": "e3", "E": "q4", "F+": "pilot", "F-": "pilot", "G": "q4"}[nhom],
            "ma": ma or f"M{i}", "video": video, "box": [10, 10, 5, 20], "soi": 60.0, "cap": "A", "nguon": "gpt_v23", "diem": 0.9}


# ---------------------------------------------------------------- chọn mẫu theo video
def test_chon_theo_video_rai_deu_va_tat_dinh(f1):
    xs = [_o("A", i, video=f"v{i % 4}") for i in range(40)]
    a = f1.chon_theo_video(xs, 8, seed=0)
    b = f1.chon_theo_video(xs, 8, seed=0)
    assert [x["id_noi"] for x in a] == [x["id_noi"] for x in b]
    assert len(a) == 8
    assert {x["video"] for x in a} == {"v0", "v1", "v2", "v3"}          # mỗi video ≥ 1 trước khi lấy thêm
    assert max(sum(x["video"] == v for x in a) for v in ("v0", "v1", "v2", "v3")) == 2


def test_chon_theo_video_thieu_thi_lay_het(f1):
    xs = [_o("B", i) for i in range(10)]
    assert len(f1.chon_theo_video(xs, 15, seed=0)) == 10


# ---------------------------------------------------------------- mù nguồn
CAM = ("pilot", "q4", "l01", "e3", "gpt", "hydro", "rf", "nhom", "nguon", "diem", "score", "id_noi", "dirt", "nhom_claude",
       "anomaly", "new_inspection", "old_video", "inspection_", '"A"', '"B"', '"C"', '"D"', '"E"', '"F+"', '"F-"', '"G"')


def test_cong_khai_khong_lo_nguon(f1):
    xs = [_o(n, i) for i, n in enumerate(("A", "B", "C", "E", "F+", "F-", "G"))]
    pub, bang = f1.ma_hoa(xs, seed=0)
    assert len(pub) == len(xs) and len(bang) == len(xs)
    s = json.dumps(pub, ensure_ascii=False).lower()
    for w in CAM:
        assert w.lower() not in s, w
    assert {v[1] for v in bang.values()} == {x["id_noi"] for x in xs}
    assert {v[0] for v in bang.values()} == {x["nhom"] for x in xs}
    for p in pub:
        assert set(p) <= {"k", "t", "c1", "c2", "s1", "s2", "goi_y"}
        assert re.fullmatch(r"F\d{3}", p["k"])


def test_xao_khong_theo_nhom(f1):
    xs = [_o("A", i) for i in range(30)] + [_o("C", i) for i in range(30)]
    pub, bang = f1.ma_hoa(xs, seed=0)
    dau = [bang[p["k"]][0] for p in pub[:30]]
    assert 0 < dau.count("A") < 30                                        # đã xáo, không xếp theo nhóm


def test_html_mu_nguon_va_2_luot(f1):
    xs = [_o(n, i) for i, n in enumerate(("A", "B", "C", "E", "F+", "F-", "G"))]
    pub, _ = f1.ma_hoa(xs, seed=0)
    h = f1.html_trang(pub, ten_csv="f1_andy_v1")
    lo = h.lower()
    for w in ("pilot", "q4", "l01", "e3", "gpt", "hydro", "nhom_claude", "dirt", "new_inspection", "id_noi"):
        assert w not in lo, w
    assert "khoa1" in h                                                   # tầng 1 khoá khi sang lượt 2
    for p in pub:                                                         # lượt 1 chỉ dùng ảnh không box (c1 / s1)
        assert p["c1"].endswith("_1.jpg") and p["c2"].endswith("_2.jpg")


# ---------------------------------------------------------------- đọc CSV (tầng 2 chỉ khi tầng 1 = co_vet)
def test_doc_csv_tu_choi_tang2_khi_khong_co_vet(f1, tmp_path):
    p = tmp_path / "x.csv"
    p.write_text("ma_o,tang1,ma_n,tang2,co_phu,giay_l1,giay_l2,ghi_chu\nF001,khong_vet,N01,vet_dung,,3,2,\n", encoding="utf-8")
    with pytest.raises(ValueError):
        f1.doc_csv(p)


def test_doc_csv_nhan_hop_le(f1, tmp_path):
    p = tmp_path / "x.csv"
    p.write_text("ma_o,tang1,ma_n,tang2,co_phu,giay_l1,giay_l2,ghi_chu\n"
                 "F001,co_vet,,vet_chua_ve,trung,3,2,\nF002,khong_vet,N03,,,4,,\nF003,bat_dinh,,,,5,,\n", encoding="utf-8")
    r = f1.doc_csv(p)
    assert r["F001"]["tang2"] == "vet_chua_ve" and r["F001"]["co_phu"] == ["trung"]
    assert r["F002"]["ma_n"] == "N03"


# ---------------------------------------------------------------- tổng hợp
def _ket(f1, ds):
    """ds: list (nhom, tang1, ma_n, tang2, video) → (meta, nhan)."""
    meta, nhan = {}, {}
    for i, (n, t1, mn, t2, v) in enumerate(ds):
        k = f"F{i + 1:03d}"
        meta[k] = _o(n, i, video=v)
        nhan[k] = {"tang1": t1, "ma_n": mn, "tang2": t2, "co_phu": [], "giay_l1": 1.0, "giay_l2": 1.0}
    return meta, nhan


def test_mau_so_box_patch_tach(f1):
    ds = [("A", "khong_vet", "N01", "", "v1")] * 4 + [("F-", "khong_vet", "", "", "v1")] * 8 + [("F-", "co_vet", "", "co_gt_co_may", "v1")] * 2
    meta, nhan = _ket(f1, ds)
    k = f1.tong_hop(meta, nhan)
    assert k["T2b"]["n"] == 10 and k["T2b"]["dem"] == 8                  # chỉ PATCH F− vào mẫu số T2b
    assert k["pareto"]["box"]["N01"] == 4                                # PATCH không vào Pareto rác


def test_t3_theo_nguon_va_cong(f1):
    ds = ([("A", "co_vet", "", "vet_chua_ve", "v1")] * 10 + [("A", "khong_vet", "N01", "", "v1")] * 30
          + [("C", "co_vet", "", "vet_chua_ve", "v2")] * 15 + [("C", "khong_vet", "N02", "", "v2")] * 25)
    meta, nhan = _ket(f1, ds)
    k = f1.tong_hop(meta, nhan)
    assert k["T3"]["theo_nhom"]["A"] == {"dem": 10, "n": 40}
    assert k["T3"]["theo_nhom"]["C"] == {"dem": 15, "n": 40}
    assert k["T3"]["gop"]["dem"] == 25 and k["T3"]["gop"]["n"] == 80
    assert k["T3"]["kich_hoat"]                                           # gộp 31 % ≥ 25 %


def test_ba_khoi(f1):
    ds = [("C", "khong_vet", "N03", "", "v1"), ("C", "co_vet", "", "vet_lech", "v1"), ("C", "co_vet", "", "manh_vo", "v1"),
          ("C", "co_vet", "", "vet_chua_ve", "v1"), ("C", "bat_dinh", "", "", "v1")]
    meta, nhan = _ket(f1, ds)
    b = f1.tong_hop(meta, nhan)["ba_khoi"]
    assert b == {"rac_that": 1, "hinh_hoc": 2, "thuoc_thieu": 1, "vet_dung": 0, "bat_dinh": 1, "n": 5}


def test_am_kho_chan_cde(f1):
    ds = [(n, "khong_vet", "N01", "", "v1") for n in ("A", "B", "C", "D", "E")]
    meta, nhan = _ket(f1, ds)
    am = f1.am_kho(meta, nhan, du_train=lambda o: True)
    assert {meta[k]["nhom"] for k in am} == {"A", "B"}
    assert f1.am_kho(meta, nhan, du_train=lambda o: False) == []


def test_ket_luan_ba_trang_thai(f1):
    ok = {"T1": {"dat": True}, "T2a": {"dat": True}, "T2b": {"dat": True}, "T3": {"kich_hoat": False}, "T5": {"dat": True}}
    assert f1.ket_luan(ok) == "ĐẠT"
    assert f1.ket_luan({**ok, "T3": {"kich_hoat": True}}) == "GT AUDIT REQUIRED"
    assert f1.ket_luan({**ok, "T2b": {"dat": False}}) == "INCONCLUSIVE"
    assert f1.ket_luan({**ok, "T5": {"dat": False}}) == "INCONCLUSIVE"
    assert f1.ket_luan({**ok, "T5": {"dat": None}}) == "CHỜ T5"


def test_dong_thuan_lap(f1):
    a = {"F001": {"tang1": "co_vet", "tang2": "vet_dung"}, "F002": {"tang1": "khong_vet", "tang2": ""}}
    b = {"G001": {"tang1": "co_vet", "tang2": "vet_lech"}, "G002": {"tang1": "khong_vet", "tang2": ""}}
    d = f1.dong_thuan(a, b, {"G001": "F001", "G002": "F002"})
    assert d["tang1"] == {"dem": 2, "n": 2} and d["tang2"] == {"dem": 0, "n": 1}


# ---------------------------------------------------------------- ghi chú sửa tầng 1 (§4.1)
def _n(t1, t2="", gc="", mn=""):
    return {"tang1": t1, "ma_n": mn, "tang2": t2, "co_phu": [], "giay_l1": 0.0, "giay_l2": 0.0, "ghi_chu": gc}


def test_sua_theo_ghi_chu(f1):
    nh = {"F1": _n("co_vet", "vet_chua_ve", "khong_vet N01 mold."), "F2": _n("co_vet", "", "bat_dinh N01 nho_duoi_nguong"),
          "F3": _n("co_vet", "vet_dung", "gt_rong"), "F4": _n("co_vet", "", "khong_vet nho_duoi_nguong"),
          "F5": _n("khong_vet", "", "khong_vet N02", "N02")}
    moi, sua = f1.sua_theo_ghi_chu(nh)
    assert moi["F1"]["tang1"] == "khong_vet" and moi["F1"]["ma_n"] == "N01" and moi["F1"]["tang2"] == ""
    assert moi["F2"]["tang1"] == "bat_dinh" and moi["F2"]["ma_n"] == ""
    assert moi["F3"] == nh["F3"] and moi["F5"] == nh["F5"]
    assert moi["F4"]["tang1"] == "khong_vet" and moi["F4"]["ma_n"] == ""
    assert [s[0] for s in sua] == ["F1", "F2", "F4"]
    assert nh["F1"]["tang1"] == "co_vet"          # nhãn gốc không bị sửa


def test_dem_ghi_chu(f1):
    meta = {"F1": _o("A", 1), "F2": _o("E", 2)}
    nh = {"F1": _n("co_vet", "", "khong_vet N01 mold, mold"), "F2": _n("co_vet", "may_lech", "gt_rong khong_gt_khong_may vết dơ")}
    d = f1.dem_ghi_chu(meta, nh)
    assert d["tong"] == {"mold": 1, "gt_rong": 1}
    assert d["theo_loai"] == {"may": {"mold": 1}, "nguoi": {"gt_rong": 1}}


def test_goc_khung(f1):
    ds = f1.goc_khung([0, 0, 100, 40])
    assert len(ds) == 8 and all(abs(x1 - x0) + abs(y1 - y0) == 10 for x0, y0, x1, y1 in ds)


def test_lap_dung_nhan_da_sua(f1):
    nh = {"F1": _n("co_vet", "vet_dung", "bat_dinh N01")}
    assert f1.chon_lap_nhan(nh)["F1"]["tang1"] == "bat_dinh"
