"""QĐ 382: bước ⑤ Stage 1 tự động — chỉ số §15.4b · nhãn đã xác nhận (chỉ quyết định người) · đề xuất ngưỡng 3 vùng theo cáp."""
import importlib.util
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
sp = importlib.util.spec_from_file_location("xl", ROOT / "scripts/stage1_xu_ly_lo.py")
X = importlib.util.module_from_spec(sp)
sp.loader.exec_module(X)


def _d(i, co, qd, lop=None, box=None, nguon="RF_DETR", nqd="andy_tung_box"):
    return {"id": f"T-01-p{i}", "box_may": [0, 0, 10, 10], "lop_may": "LONG_SCRATCH", "co": co, "nguon": nguon,
            "qd": qd, "nguon_qd": nqd if qd else None, "lop": lop, "box": box}


VF = {"luc": "2026-11-18T00:00:00Z", "roi": {
    "T-01": {"active_seconds": 60, "mo_duoi_nguong": True, "de_xuat": [_d(0, "do", "giu"), _d(1, "do", "bo"), _d(2, "xam", "chap_nhan", nqd="dong_y_may"),
                                               _d(3, "chua_do", "giu", lop="DEPOSIT"), _d(4, "chua_do", "trung"), _d(5, "chua_do", None)],
             "them": [{"box": [5, 5, 3, 3], "lop": "DEPOSIT"}]},
    "T-02": {"active_seconds": 0, "de_xuat": [_d(0, "xam", None)], "them": []}}}
MAY = {"chuan_sha256": "abc", "box": [{"id": f"T-01-p{i}", "cap": "C", "sang": s, "vung_ba": "x"} for i, s in enumerate([20, 18, 0.1, 5, 6, 7])]}
GOI = {"roi": [{"ma": "T-01", "cap": "C"}, {"ma": "T-02", "cap": "A"}]}


def test_chi_so_dem_dung():
    cs = X.chi_so(VF, MAY, GOI)
    assert cs["n_anh"] == 1                                    # T-02 chưa mở → không tính
    assert cs["cong_s_anh"] == 60 and cs["box_nhap_anh"] == 6
    assert cs["may_tu_quyet_dung"] == round(2 / 3, 3)          # do giu ✓ · do bo ✗ · xam chap_nhan ✓
    assert cs["lop_chap_nhan"] == 0.5                          # 2 box ✓: 1 đổi lớp
    assert cs["ve_them_anh"] == 1 and cs["box_trung"] == 0.2
    assert cs["box_nguoi_xem_anh"] == 4                        # 3 🟡 + 1 🔴 bị Andy đổi


def test_canh_bao_doc_lifecycle():
    lc = yaml.safe_load((ROOT / "configs/lifecycle.yaml").read_text(encoding="utf-8"))
    cs = X.chi_so(VF, MAY, GOI)
    cb = " ".join(X.canh_bao(cs, [{"cong_s_anh": 40}, {"cong_s_anh": 50}], lc))
    assert "may_tu_quyet_dung" in cb and "ve_them_anh" in cb and "cong_s_anh tăng 2 lô" in cb


def test_nhan_chi_lay_quyet_dinh_nguoi():
    ds = {"anh": [{"ma": "T-01", "path": "good/a.jpg", "sha256": "s", "run": "v", "thu_muc": "good"}]}
    L = X.nhan_xac_nhan("T", VF, MAY, GOI, ds, "vsha", "dsha")
    a = L["anh"][0]
    assert not a["du"]                                         # còn 1 box chưa chấm → ảnh chưa đủ, không vào COCO
    assert {n["muc"] for n in a["nhan"]} == {"loi", "chap_nhan"}
    assert sum(n["nguon"] == "NGUOI_VE" for n in a["nhan"]) == 1
    assert [m["id"] for m in a["am"]] == ["T-01-p1"]
    assert all(n.get("id") != "T-01-p5" for n in a["nhan"])    # box chưa chấm không thành nhãn
    assert next(n for n in a["nhan"] if n["id"] == "T-01-p3")["lop"] == "DEPOSIT"


def test_xam_dong_y_hang_loat_chua_mo_khong_phai_xac_nhan_nguoi():
    """Tin #2406: ⚪ được 'Máy đúng cả ảnh' gán ◐ khi mục ⚪ chưa mở → không tính tự quyết đúng, không thành nhãn, ảnh chưa đủ."""
    r = {"active_seconds": 10, "mo_duoi_nguong": False, "log": [],
         "de_xuat": [_d(0, "do", "giu", nqd="dong_y_may"), _d(1, "xam", "chap_nhan", nqd="dong_y_may")], "them": []}
    vf = {"luc": "x", "roi": {"T-01": r}}
    cs = X.chi_so(vf, MAY, GOI)
    assert cs["_dem"]["tu_quyet"] == [1, 1] and cs["xam_dong_y_chua_xem"] == 1
    ds = {"anh": [{"ma": "T-01", "path": "good/a.jpg", "sha256": "s", "run": "v", "thu_muc": "good"}]}
    a = X.nhan_xac_nhan("T", vf, MAY, GOI, ds, "v", "d")["anh"][0]
    assert [n["id"] for n in a["nhan"]] == ["T-01-p0"] and a["bo_qua"] == [[0, 0, 10, 10]]   # ⚪ chưa xem → vùng bỏ qua
    r["log"] = [[3.0, "mo_duoi_nguong", None]]                         # đã mở mục ⚪ (dù sau đó đóng lại) → tính
    assert X.chi_so(vf, MAY, GOI)["_dem"]["tu_quyet"] == [2, 2]
    b = X.nhan_xac_nhan("T", vf, MAY, GOI, ds, "v", "d")["anh"][0]
    assert b["bo_qua"] == [] and len(b["nhan"]) == 2


def test_lo_chan_train_theo_registry():
    assert X.chan_train("Y143") is False                       # QĐ 383: Andy cho nhãn xác nhận Y143 vào kho train
    assert X.chan_train("x141") is False                       # QĐ 386 (Andy Tin #2463): X141 ra khỏi chặn train
    assert X.chan_train("OP04M") is True                       # lô vẽ mù vẫn CHẶN TRAIN (chỉ đánh giá)


def test_vai_tro_theo_video_on_dinh_va_co_ca_hai():
    vs = [f"inspection_{i:02d}" for i in range(60)]
    r = [X.vai_tro(v) for v in vs]
    assert r == [X.vai_tro(v) for v in vs]                     # cùng video → cùng vai trò mọi lần / mọi lô
    assert 0.05 < r.count("danh_gia") / len(r) < 0.40 and "train_hieu_chinh" in r


def test_san_sang_train_khong_chi_so_anh(monkeypatch):
    """QĐ 383 mục 7: đủ 200 ảnh nhưng chỉ 1 lớp / ít video → CHƯA sẵn sàng."""
    a = [{"du": True, "vai_tro": "train_hieu_chinh", "video": "v1", "nhan": [{"muc": "loi", "lop": "DEPOSIT"}]} for _ in range(250)]
    monkeypatch.setattr(X, "_lo_nhan", lambda: iter([{"duoc_train": True, "anh": a}]))
    s = X.san_sang_train()
    assert not s["san_sang"] and s["anh_train"] == 250
    t = " ".join(s["thieu"])
    assert "LONG_SCRATCH" in t and "video" in t and "lớp chiếm" in t and "đánh giá" in t


def test_de_xuat_nguong_theo_cap():
    mau = [("C", s, s > 10) for s in range(0, 21)] + [("A", 1.0, False)] * 3
    dx = X.de_xuat_nguong(mau, min_box=20, do_sach=0.9)
    assert dx["A"]["du_mau"] is False
    c = dx["C"]
    assert c["du_mau"] and c["chac_chap_nhan_duoi"] <= c["chac_loi_tren"]
    assert 8 <= c["chac_loi_tren"] <= 11                      # độ sạch 90 % cho phép lấn 1 box quanh ranh giới 10 / 11
    assert c["chac_chap_nhan_duoi"] >= 8
