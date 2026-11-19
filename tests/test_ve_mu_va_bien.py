"""Tin #2409: GT vẽ mù (tách khỏi nhãn xác nhận, chỉ đánh giá) + trường hợp biên Stage 2 dễ làm sai nhãn / toạ độ."""
import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def _m(ten, p):
    sp = importlib.util.spec_from_file_location(ten, ROOT / p)
    m = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)
    return m


X = _m("xl_mu", "scripts/stage1_xu_ly_lo.py")
S2 = _m("s2_mu", "scripts/stage2_train.py")

DS = {"anh": [{"ma": "L-01", "path": "good/a.jpg", "sha256": "s", "run": "v1", "thu_muc": "good", "che_do": "xac_nhan"},
              {"ma": "L-02", "path": "good/b.jpg", "sha256": "t", "run": "v2", "thu_muc": "good", "che_do": "ve_mu"}]}
GOI = {"roi": [{"ma": "L-01", "cap": "A", "ve_mu": False}, {"ma": "L-02", "cap": "B", "ve_mu": True}]}
MAY = {"box": [{"id": "L-01-p0", "anh": "L-01", "box_xyxy": [0, 0, 10, 10], "cap": "A", "sang": 1.0},
               {"id": "L-02-p0", "anh": "L-02", "box_xyxy": [100, 100, 120, 140], "cap": "B", "sang": 2.0, "hien": False}]}


def _vf(xong=True):
    return {"luc": "t", "roi": {
        "L-01": {"active_seconds": 30, "mo_duoi_nguong": True, "log": [],
                 "de_xuat": [{"id": "L-01-p0", "box_may": [0, 0, 10, 10], "lop_may": "DEPOSIT", "co": "do", "nguon": "RF_DETR",
                              "qd": "giu", "nguon_qd": "andy_tung_box", "lop": None, "box": None}], "them": []},
        "L-02": {"active_seconds": 90, "log": [[5.0, "xong_ve_mu", None]] if xong else [], "de_xuat": [],
                 "them": [{"box": [100, 100, 20, 40], "lop": "LONG_SCRATCH"}, {"box": [300, 300, 10, 30], "lop": "DEPOSIT"}]}}}


def test_chon_lo_van_lay_du_anh_ve_mu_khi_tran_video_day(monkeypatch):
    """Tin #2409 (OP04 thật: 0 ảnh vẽ mù): trần 2 ảnh / video của phần xác nhận không được chặn phần vẽ mù."""
    C = _m("cl_mu", "scripts/stage1_chon_lo.py")
    pool = [{"ma": f"X-{v}{k}", "stem": f"s{v}{k}", "path": f"good/{v}{k}.jpg", "sha256": "h", "run": f"v{v}", "frame": k,
             "thu_muc": "good"} for v in range(3) for k in range(5)]
    monkeypatch.setattr(C.SL, "_danh_sach", lambda nguon: {"anh": pool})
    monkeypatch.setattr(C.SL, "DA_DUNG", ())
    monkeypatch.setattr(C.SL, "_sha", lambda p: "h")
    monkeypatch.setattr(C.SL, "_r", lambda p: {"anh": []})
    monkeypatch.setattr(C, "EXP118", ROOT / "tests" / "__khong_co__.json")
    monkeypatch.setattr(C.G, "load_registry", lambda: {"gold": set()})
    monkeypatch.setattr(C.G, "gold_lock", lambda r: None)
    monkeypatch.setattr(C.G, "gold_hit", lambda *a, **k: False)
    monkeypatch.setattr(C.G, "lv_clusters", lambda p: {})
    monkeypatch.setattr(C, "COHORT", ROOT / "tests" / "__khong_co__.json")
    monkeypatch.setattr(C.yaml, "safe_load", lambda s: {"quarantined_videos": []})   # gold_registry giả: không video cách ly
    real_read = Path.read_text
    monkeypatch.setattr(Path, "read_text", lambda self, *a, **k: '{"anh": []}' if "__khong_co__" in str(self) else real_read(self, *a, **k))
    out = C.chon("T", "N", n=6, seed=1, n_cap_bc=0, n_ve_mu=3)
    assert out["theo_che_do"] == {"xac_nhan": 6, "ve_mu": 3}            # 3 video × 2 = 6 xác nhận, vẫn đủ 3 vẽ mù


def test_ve_mu_la_nhan_doc_lap_chi_danh_gia():
    L = X.nhan_xac_nhan("L", _vf(), MAY, GOI, DS, "v", "d")
    mu = next(a for a in L["anh"] if a["ma"] == "L-02")
    assert mu["vai_tro"] == "danh_gia_mu" and mu["du"] and {n["nguon"] for n in mu["nhan"]} == {"BLIND_HUMAN"}
    assert {n["muc"] for n in mu["nhan"]} == {"vet_that"}
    chua = next(a for a in X.nhan_xac_nhan("L", _vf(False), MAY, GOI, DS, "v", "d")["anh"] if a["ma"] == "L-02")
    assert not chua["du"]                                               # chưa bấm "Xong ảnh này" → chưa đủ


def test_chi_so_tach_ve_mu_va_danh_gia_mu():
    cs = X.chi_so(_vf(), MAY, GOI)
    assert cs["n_anh"] == 1 and cs["cong_s_anh"] == 30 and cs["ve_them_anh"] == 0   # ảnh vẽ mù không lẫn vào chỉ số xác nhận
    m = X.danh_gia_mu(_vf(), MAY, GOI)
    assert m["n_anh"] == 1 and m["n_gt"] == 2 and m["nhan_doc_lap_voi_may"]
    assert m["iou_0.5"]["tp"] == 1 and m["iou_0.5"]["fn"] == 1 and m["iou_0.5"]["bo_sot"] == [{"anh": "L-02", "box": [300, 300, 10, 30]}]


def test_ve_mu_khong_vao_hieu_chinh_nguong_va_train(tmp_path, monkeypatch):
    L = X.nhan_xac_nhan("L", _vf(), MAY, GOI, DS, "v", "d")
    L["duoc_train"] = True
    (tmp_path / "L.json").write_text(json.dumps(L), encoding="utf-8")
    monkeypatch.setattr(X, "TICH", tmp_path)
    monkeypatch.setattr(X, "S1", tmp_path / "khong")
    assert all(c != "B" for c, _, _ in X.mau_tich_luy())                 # ảnh vẽ mù (cáp B) không vào mẫu chỉnh ngưỡng
    g = S2.gom_mau(thu_muc=tmp_path)
    assert [a["ma"] for a in g["danh_gia_mu"]] == ["L-02"] and all(a["ma"] != "L-02" for a in g["train_hieu_chinh"])
    assert g["danh_gia_mu"][0]["duong_nguon"] == ["BLIND_HUMAN", "BLIND_HUMAN"]
    assert S2.gom_mau(chi_loi=True, thu_muc=tmp_path)["danh_gia_mu"][0]["duong"] == []   # vẽ mù không tách lỗi → không dùng ở --chi-loi


def test_nguon_do_lo_tu_nhap_va_lo_muon_so(tmp_path, monkeypatch):
    for lo, ds in (("A", {"nguon": "N", "anh": [{"ma": "A-01", "ma_goc": "N-07"}]}), ("B", {"nguon": "N", "anh": [{"ma": "B-01"}]})):
        (tmp_path / f"lo_{lo}").mkdir()
        (tmp_path / f"lo_{lo}" / "danh_sach.json").write_text(json.dumps(ds), encoding="utf-8")
    (tmp_path / "lo_N").mkdir()
    (tmp_path / "lo_N" / "preds_rf.json").write_text("{}", encoding="utf-8")
    (tmp_path / "lo_B" / "preds_rf.json").write_text("{}", encoding="utf-8")
    monkeypatch.setattr(S2, "S1", tmp_path)
    assert S2._nguon_do({"lo": "A", "ma": "A-01"}, "preds_rf.json") == (tmp_path / "lo_N" / "preds_rf.json", "N-07")
    assert S2._nguon_do({"lo": "B", "ma": "B-01"}, "preds_rf.json") == (tmp_path / "lo_B" / "preds_rf.json", "B-01")
    assert S2._nguon_do({"lo": "B", "ma": "B-01"}, "dai_cap/dai_cap.json") is None


def test_box_vat_qua_hai_o_va_cat_mep(tmp_path, monkeypatch):
    from PIL import Image
    (tmp_path / "good").mkdir()
    Image.new("RGB", (600, 1000)).save(tmp_path / "good" / "c.jpg")
    monkeypatch.setattr(S2, "KHO", tmp_path)
    A = S2._A()
    o = A.square_tiles([0, 0, 600, 1000], 600, 1000, 512, 0.10)
    assert [t[1] for t in o] == [0, 244.0, 488.0]                        # 3 ô chồng nhau dọc dải
    anh = [{"ma": "c", "path": "good/c.jpg", "video": "v", "duong": [[50, 480, 20, 100], [50, -3, 10, 50]], "am": []}]
    S2.dung_coco(anh, tmp_path / "o", A, crop_cua=lambda a: [0, 0, 600, 1000], ti_le_am=0)
    coco = json.loads((tmp_path / "o" / "_annotations.coco.json").read_text(encoding="utf-8"))
    for an in coco["annotations"]:
        x, y, w, h = an["bbox"]
        assert x >= 0 and y >= 0 and x + w <= 512.01 and y + h <= 512.01   # không toạ độ âm / tràn ô
    bb = [an["bbox"] for an in coco["annotations"]]
    assert [6.0, 0, 10, 47] in bb                                        # y = −3 cắt về 0, cao 47 (x 50 − ô x 44)
    assert [6.0, 236.0, 20, 100] in bb                                   # box 480–580: trọn trong ô 2 (y 244) → y 236
    assert not any(b[3] == 32 for b in bb)                               # ô 1 chỉ chứa 32 % box → KHÔNG giữ mảnh 32 px


def test_lenh_danh_gia_chay_het_khong_loi(tmp_path, monkeypatch, capsys):
    """Tin #2409: bản trước in kết quả lặp qua cả khoá `gioi_han` (list) → TypeError ở bước cuối."""
    t = [{"ma": "a", "lo": "Z", "video": "v", "thu_muc": "good", "duong": [], "duong_nguon": []}]
    (tmp_path / "test_anh.json").write_text(json.dumps(t), encoding="utf-8")
    (tmp_path / "test_mu_anh.json").write_text(json.dumps(t), encoding="utf-8")
    monkeypatch.setattr(S2, "pred_nhap_b", lambda tt: {})
    monkeypatch.setattr(S2, "pred_p23", lambda tt: {})
    assert S2.main(["danh_gia", "--ds", str(tmp_path)]) == 0
    kq = json.loads((tmp_path / "danh_gia.json").read_text(encoding="utf-8"))
    assert set(kq) == {"test", "test_mu", "gioi_han"}
