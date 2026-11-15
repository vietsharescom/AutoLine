"""ALN-EXP-120 — phần thuần: ghép 1–1 toàn ảnh, nhãn A₁, thứ tự bất biến."""
import importlib.util
import random
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
_p = next((ROOT / "experiments").glob("ALN-EXP-120_*/tv120.py"))
_sp = importlib.util.spec_from_file_location("tv120_test", _p)
V = importlib.util.module_from_spec(_sp)
sys.path.insert(0, str(_p.parent))
_sp.loader.exec_module(V)


def test_ghep_1_1_mot_box_khong_nhan_hai_vet():
    # 1 box phủ 2 vết sát nhau + 1 box chỉ phủ vết 2 → ghép tối đa số cặp: box0–vết0, box1–vết1
    vets = [[0, 0, 10, 10], [6, 0, 10, 10]]
    boxes = [[3, 0, 10, 10], [6, 0, 10, 10]]
    g = V.ghep_1_1(boxes, vets)
    assert len(g) == 2 and len(set(g.values())) == 2


def test_nhan_a1_uncertain_cho_box_trung():
    vets = [[0, 0, 10, 10]]
    boxes = [[0, 0, 10, 10], [1, 0, 10, 10], [100, 100, 5, 5]]
    assert V.nhan_a1(boxes, vets) == [1, None, 0]


def test_nhan_a1_moi_vet_toi_da_mot_duong():
    rd = random.Random(1)
    for _ in range(200):
        vets = [[rd.uniform(0, 200), rd.uniform(0, 200), rd.uniform(5, 60), rd.uniform(5, 60)] for _ in range(rd.randint(0, 5))]
        boxes = [[v[0] + rd.uniform(-5, 5), v[1] + rd.uniform(-5, 5), v[2], v[3]] for v in vets for _ in range(rd.randint(0, 3))]
        boxes += [[rd.uniform(0, 300), rd.uniform(0, 300), 20, 20] for _ in range(rd.randint(0, 5))]
        y = V.nhan_a1(boxes, vets)
        assert sum(1 for v in y if v == 1) <= len(vets)
        g = V.ghep_1_1(boxes, vets)
        assert len(set(g.values())) == len(g)


def test_bat_bien_thu_tu_dau_vao():
    rd = random.Random(2)
    vets = [[10, 10, 30, 30], [100, 10, 30, 30]]
    boxes = [[12, 10, 30, 30], [11, 9, 30, 30], [100, 12, 30, 30], [200, 200, 10, 10]]
    y0 = V.nhan_a1(boxes, vets)
    p = list(range(len(boxes)))
    rd.shuffle(p)
    y1 = V.nhan_a1([boxes[i] for i in p], vets)
    assert sorted(y0, key=str) == sorted(y1, key=str)
    diem = {"a": 0.5, "b": 0.5, "c": 0.9}
    assert V.thu_tu(["b", "a", "c"], diem) == V.thu_tu(["c", "a", "b"], diem) == ["c", "a", "b"]


def test_nhom_hang():
    assert V.nhom_hang(None) == "không có box" and V.nhom_hang(7) == "1–7" and V.nhom_hang(8) == "8–15" and V.nhom_hang(60) == "> 50"
