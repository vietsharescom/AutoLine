"""ALN-EXP-102 §5b (QĐ 269) — truy vết vết mất Hạng 1: bước mất đầu tiên theo 'còn phủ', vòng đời box, bất biến. Ảnh tổng hợp, không đọc tệp."""
import importlib.util
import random
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))


def _nap(glob, ten):
    p = next((ROOT / "experiments").glob(glob))
    sp = importlib.util.spec_from_file_location(ten, p)
    m = importlib.util.module_from_spec(sp)
    sys.path.insert(0, str(p.parent))
    sp.loader.exec_module(m)
    return m


G = _nap("ALN-EXP-046_*/g.py", "g046_t102")
T = _nap("ALN-EXP-102_*/tv102.py", "tv102_t")
CF = {"gate": 0.3, "iom": 0.5, "top_k": 7}


def _chay(rf, refs, mask=None, khe=None, thr=0.3):
    t = G.truy_vet_anh([], rf, CF, mask=mask, khe_px=khe, nms="iou", u2="iou")
    bb = T.bo_theo_buoc(t)
    return t, bb, T.truy_vet_vet(t, bb, refs, thr)


def _rf(i, box, sc):
    return {"id": f"R{i}", "box": list(box), "score": sc}


def test_khong_box_mat_o_tho():
    _, _, o = _chay([], [{"id": "g", "box": [10, 10, 20, 20]}])
    assert o["g"]["buoc_mat_dau_tien"] == "tho"


def test_gate_ca_anh():
    _, _, o = _chay([_rf(0, (10, 10, 20, 20), 0.2)], [{"id": "g", "box": [10, 10, 20, 20]}])
    assert o["g"]["buoc_mat_dau_tien"] == "gate" and o["g"]["ly_do"] == "gate"


def test_box_thang_nms_van_phu_khong_mat():
    rf = [_rf(0, (10, 10, 20, 20), 0.9), _rf(1, (11, 11, 20, 20), 0.5)]     # R1 bị NMS, R0 vẫn phủ
    t, _, o = _chay(rf, [{"id": "g", "box": [10, 10, 20, 20]}])
    assert next(r for r in t["box"] if r["source_box_id"] == "R1")["drop_reason"] == "nms_iou"
    assert o["g"]["buoc_mat_dau_tien"] is None


def test_nms_lam_mat_ghi_box_thang():
    rf = [_rf(0, (0, 0, 40, 40), 0.9), _rf(1, (5, 5, 31, 31), 0.5)]         # IoU R0–R1 0,60 → R1 bị loại; vết 20×20: R1 0,42 · R0 0,25
    _, _, o = _chay(rf, [{"id": "g", "box": [10, 10, 20, 20]}])
    assert o["g"]["buoc_mat_dau_tien"] == "nms" and o["g"]["box_bi_loai"] == "R1" and o["g"]["box_thang"] == "R0"
    assert o["g"]["iou_box_thang"] < 0.6


def test_top7_loai_box_thu_8():
    rf = [_rf(i, (i * 100, 0, 20, 20), 0.9 - i * 0.01) for i in range(8)]     # 8 box rời, box thứ 8 điểm thấp nhất
    _, _, o = _chay(rf, [{"id": "g", "box": [700, 0, 20, 20]}])
    assert o["g"]["buoc_mat_dau_tien"] == "top7" and o["g"]["ly_do"] == "topk"


def test_dai_cap_loai_box_tam_ngoai_mask():
    mk = np.zeros((200, 200), bool)
    mk[0:200, 0:50] = True                                                     # box 30–80: phần lớn trong mask nhưng tâm x=55 ngoài
    _, _, o = _chay([_rf(0, (30, 10, 50, 20), 0.9)], [{"id": "g", "box": [30, 10, 50, 20]}], mask=mk)
    assert o["g"]["buoc_mat_dau_tien"] == "dai_cap" and o["g"]["ly_do"] == "mask"


def test_gop_dai_phu_lai():
    rf = [_rf(0, (10, 0, 10, 40), 0.9), _rf(1, (10, 42, 10, 40), 0.8)]       # 2 mảnh dọc, khe 2 px
    t, bb, o = _chay(rf, [{"id": "g", "box": [10, 0, 10, 82]}], khe=5)
    assert len(bb["gop_dai"]) == 1 and o["g"]["buoc_mat_dau_tien"] is None
    assert set(t["final"][0]["merge_parent_ids"]) == {"R0", "R1"}


def test_gop_dai_lam_hong():
    rf = [_rf(0, (10, 0, 10, 10), 0.9), _rf(1, (10, 12, 10, 60), 0.8)]       # vết nhỏ trên R0; gộp → box 72 px cao
    _, _, o = _chay(rf, [{"id": "g", "box": [10, 0, 10, 10]}], khe=5)
    assert o["g"]["buoc_mat_dau_tien"] == "gop_dai" and o["g"]["ly_do"] == "gop_dai_lam_hong"


def test_bat_bien_va_dao_thu_tu():
    rd = random.Random(269)
    for _ in range(150):
        n = rd.randint(0, 20)
        rf = [_rf(i, (rd.uniform(0, 300), rd.uniform(0, 300), rd.uniform(5, 80), rd.uniform(5, 80)), round(rd.uniform(0.05, 0.95), 2))
              for i in range(n)]
        refs = [{"id": f"g{j}", "box": [rd.uniform(0, 300), rd.uniform(0, 300), rd.uniform(5, 80), rd.uniform(5, 80)]} for j in range(4)]
        t, bb, o = _chay(rf, refs, khe=6)
        assert T.kiem_bat_bien(t) == []
        assert set(o) == {r["id"] for r in refs}                               # số vết không đổi
        for s, s2 in zip(T.BUOC[:-2], T.BUOC[1:-1]):                           # không tăng trừ bước gộp
            assert set(bb[s2]) <= set(bb[s])
        rf2 = list(rf)
        rd.shuffle(rf2)
        if len({r["score"] for r in rf}) == len(rf):                           # điểm khác nhau → thứ tự vào không đổi kết quả
            _, _, o2 = _chay(rf2, refs, khe=6)
            assert {k: v["buoc_mat_dau_tien"] for k, v in o.items()} == {k: v["buoc_mat_dau_tien"] for k, v in o2.items()}
        _, _, o3 = _chay(rf, refs, khe=6)
        assert o3 == o                                                          # chạy lại cùng đầu vào → cùng đầu ra
