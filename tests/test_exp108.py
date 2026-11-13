"""ALN-EXP-108 §5c (QĐ 271) — lớp xếp hạng: (X0, G1, 7) = Hạng 1 vận hành · đổi điểm sắp không đổi toạ độ · đặc trưng ·
học bỏ-1-video không thấy video giữ lại · chạy lại cùng kết quả. Ảnh tổng hợp, không đọc tệp."""
import importlib.util
import random
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "scripts"))


def _nap(glob, ten):
    p = next((ROOT / "experiments").glob(glob))
    sp = importlib.util.spec_from_file_location(ten, p)
    m = importlib.util.module_from_spec(sp)
    sys.path.insert(0, str(p.parent))
    sys.modules[ten] = m
    sp.loader.exec_module(m)
    return m


G = _nap("ALN-EXP-046_*/g.py", "g046_t108")
T = _nap("ALN-EXP-108_*/xh108.py", "xh108_t")
import stage1_lo as SL  # noqa: E402


def _rf(rd, n):
    return [{"id": f"R{i}", "box": [rd.uniform(0, 400), rd.uniform(0, 400), rd.uniform(5, 120), rd.uniform(5, 120)],
             "score": round(rd.uniform(0.01, 0.95), 3)} for i in range(n)]


def _r(b):
    return sorted(tuple(round(v, 6) for v in x) for x in b)


def test_x0_g1_la_hang1():
    rd = random.Random(271)
    for _ in range(100):
        rf = _rf(rd, rd.randint(0, 30))
        moi = T.ap_cau_hinh(G, rf, {b["id"]: b["score"] for b in rf}, "G1", 7)
        R = {"a": SL.lay_nhap_iou(rf, gate=0.3, nguong=0.5, top_k=7)}
        assert _r(moi) == _r(SL.gop_u2_iou({"a": []}, R)["a"])


def test_doi_diem_khong_doi_toa_do():
    rd = random.Random(2711)
    for _ in range(50):
        rf = _rf(rd, rd.randint(1, 30))
        dm = {b["id"]: rd.random() for b in rf}
        tho = {tuple(round(v, 6) for v in b["box"]) for b in rf}
        for b in T.ap_cau_hinh(G, rf, dm, "G0", 7):                 # không gộp dài (khe None) → box cuối là box thô
            assert tuple(round(v, 6) for v in b) in tho
        assert len(T.ap_cau_hinh(G, rf, dm, "G0", 7)) <= 7


def test_g0_khong_bo_trang_anh_diem_thap():
    rf = [{"id": "R0", "box": [0, 0, 10, 10], "score": 0.1}]
    assert T.ap_cau_hinh(G, rf, {"R0": 0.1}, "G1", 7) == []
    assert len(T.ap_cau_hinh(G, rf, {"R0": 0.1}, "G0", 7)) == 1


def test_dac_trung():
    vet = [{"tam_xy": [5, 5], "ti_le_tuong_phan": 0.4, "z_tb": -3.0}, {"tam_xy": [50, 50], "ti_le_tuong_phan": 0.9, "z_tb": 5.0}]
    d = T.dac_trung([0, 0, 10, 40], 0.2, vet, 10.0)
    assert d["p1"] == 0.4 and d["p2"] == 3.0 and d["p3"] == 1 and d["dai_soi"] == 4.0 and d["rong_soi"] == 1.0 and d["ti_le_canh"] == 4.0
    assert T.dac_trung([100, 100, 5, 5], 0.2, vet, 10.0)["p1"] == 0.0


def test_hoc_khong_thay_video_giu_va_tai_lap():
    rd = random.Random(2712)
    rows = []
    for v in ("v1", "v2", "v3"):
        for i in range(60):
            y = int(rd.random() < 0.4)
            rows.append({"id": f"{v}_{i}", "video": v, "y": y, "hoc": True, "rf": rd.random(), "p1": y * 0.5 + rd.random() * 0.3,
                         "p2": rd.random(), "p3": rd.randint(0, 3), "dai_soi": rd.random() * 5, "rong_soi": rd.random(), "ti_le_canh": 1 + rd.random()})
    te = [r for r in rows if r["video"] == "v1"]
    hoc = [r for r in rows if r["video"] != "v1"]
    for bo in ("X2", "X3"):
        a = T.cham_diem(hoc, te, bo)
        b = T.cham_diem(hoc, te, bo)
        assert a == b and set(a) == {r["id"] for r in te}
        # đổi nhãn video giữ lại không làm đổi điểm (mô hình không thấy video giữ)
        te2 = [dict(r, y=1 - r["y"]) for r in te]
        assert T.cham_diem(hoc, te2, bo) == a
