"""Andy Tin #2405 Phần III: đường train Stage 2 — chỉ nhãn người xác nhận · chia theo video · test tách riêng · COCO 1 lớp · đánh giá · KHÔNG tự train."""
import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sp = importlib.util.spec_from_file_location("s2", ROOT / "scripts/stage2_train.py")
S2 = importlib.util.module_from_spec(sp)
sp.loader.exec_module(S2)


def _n(muc, nqd="andy_tung_box", nguon="RF_DETR", box=(10, 10, 20, 40)):
    return {"box": list(box), "lop": "LONG_SCRATCH", "muc": muc, "nguon": nguon, "nguon_qd": nqd}


def _lo(tmp, ten, duoc_train, anh):
    (tmp / f"{ten}.json").write_text(json.dumps({"lo": ten, "duoc_train": duoc_train, "anh": anh}), encoding="utf-8")


def _a(ma, video, vai="train_hieu_chinh", du=True, nhan=None, am=None):
    return {"ma": ma, "path": f"good/{ma}.jpg", "video": video, "cap": "A", "thu_muc": "good", "vai_tro": vai, "du": du,
            "nhan": nhan if nhan is not None else [_n("loi")], "am": am or []}


def test_chi_lay_quyet_dinh_nguoi_va_tach_test(tmp_path):
    _lo(tmp_path, "L1", True, [_a("a1", "v1", nhan=[_n("loi"), _n("chap_nhan"), _n("loi", nqd=None)]),
                               _a("a2", "v2", du=False), _a("a3", "v3", vai="danh_gia")])
    _lo(tmp_path, "L2", False, [_a("b1", "v4")])
    g = S2.gom_mau(thu_muc=tmp_path)
    assert [x["ma"] for x in g["train_hieu_chinh"]] == ["a1"] and [x["ma"] for x in g["danh_gia"]] == ["a3"]
    assert len(g["train_hieu_chinh"][0]["duong"]) == 2                 # box máy không có quyết định người bị loại
    assert g["bo"]["anh_chua_cham_du"] == 1 and g["bo"]["lo_chan_train"] == 1 and g["bo"]["box_khong_phai_quyet_dinh_nguoi"] == 1
    assert len(S2.gom_mau(chi_loi=True, thu_muc=tmp_path)["train_hieu_chinh"][0]["duong"]) == 1


def test_nguoi_ve_them_la_duong(tmp_path):
    _lo(tmp_path, "L1", True, [_a("a1", "v1", nhan=[_n("loi", nqd=None, nguon="NGUOI_VE")])])
    assert len(S2.gom_mau(thu_muc=tmp_path)["train_hieu_chinh"][0]["duong"]) == 1


def test_chia_valid_theo_video_on_dinh_khong_giao():
    vs = [f"v{i}" for i in range(10)]
    va = S2.chia_valid(vs, 0.2)
    assert va == S2.chia_valid(list(reversed(vs)), 0.2) and len(va) == 2
    assert S2.chia_valid(["v1"], 0.2) == set() and len(S2.chia_valid(["v1", "v2"], 0.2)) == 1


def test_dung_coco_dung_o_cua_nhap_b(tmp_path, monkeypatch):
    from PIL import Image
    kho = tmp_path / "kho"
    (kho / "good").mkdir(parents=True)
    Image.new("RGB", (600, 1080), (90, 90, 90)).save(kho / "good" / "a1.jpg")
    monkeypatch.setattr(S2, "KHO", kho)
    A = S2._A()
    anh = [{"ma": "a1", "path": "good/a1.jpg", "video": "v1", "duong": [[100, 100, 30, 200]], "am": [[100, 900, 20, 40]]}]
    t = S2.dung_coco(anh, tmp_path / "train", A, crop_cua=lambda a: [0, 0, 600, 1080], ti_le_am=1.0)
    coco = json.loads((tmp_path / "train" / "_annotations.coco.json").read_text(encoding="utf-8"))
    assert coco["categories"] == [{"id": 1, "name": "defect", "supercategory": "none"}]
    assert t["o_duong"] >= 1 and t["box"] >= 1 and t["o_am"] == t["o_duong"]
    b = coco["annotations"][0]["bbox"]
    assert 0 <= b[0] < 512 and 0 <= b[1] < 512 and b[2] == 30


def test_danh_gia_iou_va_fp_anh_good():
    test = [{"ma": "a", "video": "v1", "cap": "A", "thu_muc": "anomaly", "duong": [[0, 0, 10, 10]]},
            {"ma": "b", "video": "v2", "cap": "B", "thu_muc": "good", "duong": []}]
    pred = {"a": [{"box": [1, 1, 10, 10], "score": 0.9}, {"box": [50, 50, 5, 5], "score": 0.9}], "b": [{"box": [0, 0, 5, 5], "score": 0.9}]}
    r = S2.danh_gia(test, pred)
    assert r["iou_0.5"]["tong"]["tp"] == 1 and r["iou_0.5"]["tong"]["fp"] == 2 and r["iou_0.5"]["tong"]["fn"] == 0
    assert r["iou_0.5"]["fp_moi_anh_good"] == 1.0 and r["iou_0.5"]["theo_video"]["v1"]["R"] == 1.0


def test_vung_bo_qua_khong_thanh_fp_va_khong_vao_o(tmp_path, monkeypatch):
    """Tin #2406: ⚪ chưa người xem = vùng bỏ qua — dự đoán trúng không tính FP; ô chạm vùng không dùng làm âm."""
    test = [{"ma": "b", "video": "v2", "cap": "B", "thu_muc": "good", "duong": [], "bo_qua": [[0, 0, 10, 10]]}]
    r = S2.danh_gia(test, {"b": [{"box": [0, 0, 10, 10], "score": 0.9}]})
    assert r["iou_0.5"]["tong"]["fp"] == 0 and r["iou_0.5"]["fp_moi_anh_good"] == 0.0
    from PIL import Image
    kho = tmp_path / "kho"
    (kho / "good").mkdir(parents=True)
    Image.new("RGB", (600, 600), (90, 90, 90)).save(kho / "good" / "c.jpg")
    monkeypatch.setattr(S2, "KHO", kho)
    anh = [{"ma": "c", "path": "good/c.jpg", "video": "v1", "duong": [], "am": [], "bo_qua": [[50, 50, 20, 20]]}]
    t = S2.dung_coco(anh, tmp_path / "x", S2._A(), crop_cua=lambda a: [0, 0, 600, 600])
    assert len(S2._A().square_tiles([0, 0, 600, 600], 600, 600, 512, 0.10)) == 2
    assert t["o"] == 1                                                   # 2 ô: ô chạm vùng bỏ qua bị bỏ, ô kia còn làm âm


def test_box_vuot_mep_it_chi_canh_bao_va_gt_vong_tron_bi_bao(tmp_path):
    """Tin #2407 (chạy thật X141): box y = −2,6 từng chặn dựng dataset → nay chỉ cảnh báo; GT phần lớn từ p23 → cảnh báo vòng tròn."""
    from PIL import Image
    (tmp_path / "good").mkdir()
    Image.new("RGB", (100, 100)).save(tmp_path / "good" / "a.jpg")
    a = {"ma": "a", "path": "good/a.jpg", "video": "v", "cap": "A", "lo": "L", "thu_muc": "good",
         "duong": [[10, -2.6, 20, 50], [200, 200, 10, 10]], "duong_nguon": ["RF_DETR", "RF_DETR"]}
    r = S2.kiem_mau([a], kho=tmp_path, kiem_sha=False)
    assert len(r["loi"]) == 1 and "200" in r["loi"][0]                 # box ngoài ảnh hẳn = lỗi; vượt mép ít = không lỗi
    assert any("vượt mép" in c for c in r["canh_bao"]) and any("VÒNG TRÒN" in c for c in r["canh_bao"])


def test_r_tren_gt_khong_tu_p23():
    test = [{"ma": "a", "video": "v", "thu_muc": "anomaly", "duong": [[0, 0, 10, 10], [50, 50, 10, 10]],
             "duong_nguon": ["RF_DETR", "NGUOI_VE"]}]
    r = S2.danh_gia(test, {"a": [{"box": [0, 0, 10, 10], "score": 1}]})
    assert r["iou_0.5"]["tong"]["R"] == 0.5 and r["iou_0.5"]["R_gt_khong_tu_p23"] == {"tp": 0, "n": 1, "R": 0.0}


def test_khong_tu_train_khi_chua_du_hoac_chua_duyet(monkeypatch, capsys):
    monkeypatch.setattr(S2, "_san_sang", lambda: {"san_sang": False, "thieu": ["ảnh đủ 0 / 200"]})
    assert S2.main(["train", "--ds", "runs/STAGE2/x", "--andy", "Tin #9999"]) == 2
    monkeypatch.setattr(S2, "_san_sang", lambda: {"san_sang": True, "thieu": []})
    assert S2.main(["train", "--ds", "runs/STAGE2/x"]) == 2          # đủ điều kiện nhưng CHƯA có Andy duyệt → vẫn không train
    assert "KHÔNG TRAIN" in capsys.readouterr().out
