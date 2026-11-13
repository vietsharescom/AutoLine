"""ALN-EXP-104 §5c (QĐ 270) — lưới gate × ngưỡng điểm × top-k: tổ hợp gốc = Hạng 1 vận hành · siết tham số không tăng box ·
luật chọn · bỏ-1-video không dùng video giữ lại. Ảnh tổng hợp, không đọc tệp."""
import importlib.util
import random
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "scripts"))


def _nap(glob, ten):
    p = next((ROOT / "experiments").glob(glob))
    sp = importlib.util.spec_from_file_location(ten, p)
    m = importlib.util.module_from_spec(sp)
    sys.path.insert(0, str(p.parent))
    sp.loader.exec_module(m)
    return m


G = _nap("ALN-EXP-046_*/g.py", "g046_t104")
T = _nap("ALN-EXP-104_*/tv104.py", "tv104_t")
import stage1_lo as SL  # noqa: E402


def _rf(rd, n):
    return [{"id": f"R{i}", "box": [rd.uniform(0, 400), rd.uniform(0, 400), rd.uniform(5, 120), rd.uniform(5, 120)],
             "score": round(rd.uniform(0.01, 0.95), 3)} for i in range(n)]


def _final(rf, c):
    t = G.truy_vet_anh([], T.loc_diem(rf, c[1]), {"gate": c[0], "iom": 0.5, "top_k": c[2]}, nms="iou", u2="iou")
    return sorted(tuple(round(v, 6) for v in f["final_xywh"]) for f in t["final"])


def test_goc_la_hang1_van_hanh():
    rd = random.Random(270)
    for _ in range(100):
        rf = _rf(rd, rd.randint(0, 30))
        R = {"a": SL.lay_nhap_iou(rf, gate=0.3, nguong=0.5, top_k=7)}
        van_hanh = sorted(tuple(round(v, 6) for v in b) for b in SL.gop_u2_iou({"a": []}, R)["a"])
        assert _final(rf, T.GOC) == van_hanh


def test_siet_khong_tang_box():
    rd = random.Random(2701)
    for _ in range(60):
        rf = _rf(rd, rd.randint(0, 40))
        for g in T.GATE:
            for t in T.NGUONG:
                n = [len(_final(rf, (g, t, k))) for k in (None, 20, 15, 10, 7)]
                assert all(b <= a for a, b in zip(n, n[1:]))
        assert len(_final(rf, (None, None, None))) >= len(_final(rf, (0.3, None, None)))


def test_loc_diem():
    rf = [{"score": 0.04}, {"score": 0.05}, {"score": 0.5}]
    assert len(T.loc_diem(rf, None)) == 3 and len(T.loc_diem(rf, 0.05)) == 2


def test_chon_theo_luat():
    bang = {"goc": {"R": 0.4, "thao_tac_anh": 3.0}, "a": {"R": 0.5, "thao_tac_anh": 2.9}, "b": {"R": 0.45, "thao_tac_anh": 2.6},
            "c": {"R": 0.39, "thao_tac_anh": 1.0}, "d": {"R": 0.48, "thao_tac_anh": 2.64}}
    assert T.chon(bang, "goc") == "d"          # c bị loại (R < gốc); b, d trong ± 0,05 của 2,6 → R cao hơn = d


def test_lovo_khong_dung_video_giu():
    seeds = (0,)
    video_of = {"a1": "v1", "a2": "v1", "b1": "v2", "c1": "v3"}
    # tổ hợp "x" chỉ tốt trên v1 (không có vết ở chỗ khác) — khi giữ v1 thì không được chọn vì dữ liệu train không thấy
    def ct(tp, vet, xoa):
        return Counter(TP=tp, vet=vet, xoa=xoa, box=tp + xoa)
    res = {"goc": {0: {"a1": ct(1, 2, 1), "a2": ct(1, 2, 1), "b1": ct(1, 2, 1), "c1": ct(1, 2, 1)}},
           "x": {0: {"a1": ct(2, 2, 0), "a2": ct(2, 2, 0), "b1": ct(0, 2, 9), "c1": ct(0, 2, 9)}}}
    luot, ngoai, ngoai_goc = T.lovo(res, video_of, seeds, "goc")
    giu_v1 = next(x for x in luot if x["video_giu"] == "v1")
    assert giu_v1["chon"] == "goc"
    assert sum(ngoai[0]["vet"] for _ in [0]) == 8 and ngoai_goc[0]["TP"] == 4


def test_ket_luan():
    g = {"R": 0.40, "thao_tac_anh": 3.0}
    assert T.ket_luan(g, {"R": 0.46, "thao_tac_anh": 3.05}, g, {"R": 0.40, "thao_tac_anh": 3.1}) == "ĐẠT"
    assert T.ket_luan(g, {"R": 0.46, "thao_tac_anh": 3.5}, g, g) == "MỘT PHẦN"
    assert T.ket_luan(g, {"R": 0.43, "thao_tac_anh": 2.0}, g, g) == "KHÔNG ĐẠT"
