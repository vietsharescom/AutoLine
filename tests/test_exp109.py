"""ALN-EXP-109 §5c (QĐ 274) — biến thể luật gộp vết dài trên box tổng hợp (xyxy, cáp dọc). Không đọc tệp dữ liệu."""
import importlib.util
import random
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))
from autoline import be_rong_soi as BR  # noqa: E402


def _nap(glob, ten):
    p = next((ROOT / "experiments").glob(glob))
    sp = importlib.util.spec_from_file_location(ten, p)
    m = importlib.util.module_from_spec(sp)
    sys.path.insert(0, str(p.parent))
    sys.modules[ten] = m
    sp.loader.exec_module(m)
    return m


T = _nap("ALN-EXP-109_*/gd109.py", "gd109_t")
SOI = 40.0


def _chuoi(n, w=20, h=60, khe=5):
    return [[100, i * (h + khe), 100 + w, i * (h + khe) + h] for i in range(n)]


def test_v0_bang_be_rong_soi():
    rd = random.Random(274)
    for _ in range(100):
        bx = []
        for _ in range(rd.randint(0, 15)):
            x, y = rd.uniform(0, 300), rd.uniform(0, 600)
            bx.append([x, y, x + rd.uniform(5, 60), y + rd.uniform(10, 120)])
        a = sorted(tuple(round(v, 6) for v in b) for b, _ in T.gop(bx, "V0", SOI))
        b = sorted(tuple(round(v, 6) for v in q) for q in BR.gop_vet_dai(bx, 0.5 * SOI))
        assert a == b


def test_v1_khong_gop_va_soi_none():
    bx = _chuoi(5)
    assert len(T.gop(bx, "V1", SOI)) == 5 and len(T.gop(bx, "V0", None)) == 5


def test_v0_noi_chuoi_v2_v3_chan():
    bx = _chuoi(12)                                     # 12 mảnh liền nhau, mỗi mảnh 60 px (1,5 sợi)
    assert len(T.gop(bx, "V0", SOI)) == 1               # luật cũ nối hết thành 1 box ~ 775 px
    for b, _ in T.gop(bx, "V2a", SOI):
        assert b[3] - b[1] <= 10 * SOI + 1e-6
    for b, con in T.gop(bx, "V3a", SOI):
        assert len(con) <= 2
    for b, con in T.gop(bx, "V3b", SOI):
        assert len(con) <= 3


def test_v4_chi_noi_manh_cung_duong():
    hai = [[100, 0, 120, 60], [102, 72, 122, 130]]      # mảnh mảnh, khe 12 px = 0,3 sợi, lệch tâm 2 px
    assert len(T.gop(hai, "V4", SOI)) == 1
    long_nhau = [[100, 0, 160, 200], [110, 50, 130, 100]]   # box nhỏ nằm trong box to → V0 gộp, V4 không
    assert len(T.gop(long_nhau, "V0", SOI)) == 1 and len(T.gop(long_nhau, "V4", SOI)) == 2
    lech = [[100, 0, 120, 60], [125, 70, 145, 130]]     # lệch tâm 25 px > 0,5 sợi
    assert len(T.gop(lech, "V4", SOI)) == 2
    rong = [[100, 0, 150, 60], [100, 70, 150, 130]]     # rộng 50 px > 1 sợi
    assert len(T.gop(rong, "V4", SOI)) == 2


def test_v5_mot_luot_v6_gioi_han():
    bx = _chuoi(6)
    assert all(len(con) <= 2 for _, con in T.gop(bx, "V5", SOI))
    for b, _ in T.gop(_chuoi(30, w=20, h=60, khe=5), "V6", SOI):
        assert b[3] - b[1] <= 20 * SOI + 1e-6


def test_truy_duoc_box_con_va_tai_lap():
    rd = random.Random(2741)
    for v in T.BIEN_THE:
        bx = [[rd.uniform(0, 200), y, 0, 0] for y in range(0, 900, 70)]
        bx = [[b[0], b[1], b[0] + rd.uniform(10, 40), b[1] + rd.uniform(30, 80)] for b in bx]
        g = T.gop(bx, v, SOI)
        assert sorted(i for _, con in g for i in con) == list(range(len(bx)))   # mọi box con có mặt đúng 1 lần
        assert g == T.gop(bx, v, SOI)
