"""luat_anh (Andy Tin #2657–#2660): luật cấp ảnh xước gom lại / deposit / keo + gộp box 0,5 sợi."""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import luat_anh as LA  # noqa: E402

SOI = 69.3
CFG = LA.nap()


def _b(lop, x0, y0, x1, y1):
    return {"lop": lop, "xyxy": [x0, y0, x1, y1]}


def test_mot_duong_suot_chieu_dai_khong_dat():
    """Y143-08: 1 box 14,8 sợi (95 % ảnh) → không đạt; chấm đen nhỏ không ảnh hưởng."""
    r = LA.ket_luan([_b("LONG_SCRATCH", 1059, 0, 1087, 1023), _b("LONG_SCRATCH", 1159, 317, 1201, 430)], SOI, CFG)
    assert r["ket_luan"] == "khong_dat"


def test_vai_box_nho_rai_rac_dat():
    """Box xước nhỏ rải rác, gom lại < 1/2 ảnh → đạt."""
    box = [_b("LONG_SCRATCH", 900 + 150 * i, 100 * i, 920 + 150 * i, 100 * i + 60) for i in range(5)]
    assert LA.ket_luan(box, SOI, CFG)["ket_luan"] == "dat"


def test_deposit_lon_khong_dat_nho_dat():
    """Y143-06: deposit 6,2 sợi² không đạt · box 6 (0,37 sợi²) chấp nhận."""
    assert LA.ket_luan([_b("DEPOSIT", 1100, 285, 1191, 505), _b("DEPOSIT", 1168, 176, 1227, 258), _b("DEPOSIT", 1175, 442, 1229, 537)],
                       SOI, CFG)["ket_luan"] == "khong_dat"
    assert LA.ket_luan([_b("DEPOSIT", 1189, 775, 1224, 826)], SOI, CFG)["ket_luan"] == "dat"


def test_keo_nguoi_xem():
    assert LA.ket_luan([], SOI, CFG, nghi_keo=True)["ket_luan"] == "nguoi_xem"


def test_chuoi_di_theo_vet_xien():
    """Y143-10: 3 đoạn xiên (tâm trôi 1045 → 1065 → 1098) vẫn một chuỗi."""
    ch = LA.chuoi([[1034, 41, 1056, 262], [1053, 284, 1077, 367], [1078, 478, 1118, 588]], SOI, CFG["chuoi"])
    assert len(ch) == 1


def test_gop_box_05_soi_y143_04():
    """Andy (b) áp đúng: đường trái 5 box → 2 · đường phải 3 box → 3 (Andy: 'vẽ đúng 2 hoặc 3 box mỗi line')."""
    trai = [[878, 1, 907, 249], [908, 251, 929, 370], [878, 272, 900, 475], [871, 505, 906, 690], [869, 873, 894, 1041]]
    phai = [[1108, 33, 1126, 164], [1110, 322, 1128, 452], [1113, 528, 1130, 658]]
    g = np.zeros((1080, 1920), np.float32)
    assert len(LA.gop_box(trai, g, SOI, CFG)) == 2
    assert len(LA.gop_box(phai, g, SOI, CFG)) == 3


def test_mai_mon_lom_dom_4_dom_khong_dat():
    """Y143-10 (case 5, Tin #2662): 4 đốm mài mòn ngắn rải rác → không đạt; 3 đốm ngắn → chưa đủ."""
    dom = [_b("ABRASION", 1060, 100 + 250 * i, 1086, 160 + 250 * i) for i in range(4)]
    assert LA.ket_luan(dom, SOI, CFG)["ket_luan"] == "khong_dat"
    assert LA.ket_luan(dom[:3], SOI, CFG)["ket_luan"] == "dat"


def test_xuoc_noi_deposit_cung_duong_khong_dat():
    """Y143-16 (Tin #2663): xước 350–796 + deposit cùng sợi 956–1080 → gom lại ≥ 7,8 sợi → không đạt."""
    box = [_b("LONG_SCRATCH", 1072, 350, 1120, 508), _b("LONG_SCRATCH", 1083, 516, 1104, 681), _b("LONG_SCRATCH", 1023, 568, 1080, 719),
           _b("LONG_SCRATCH", 1080, 651, 1120, 796), _b("LONG_SCRATCH", 974, 1006, 992, 1080), _b("DEPOSIT", 1083, 956, 1123, 1080)]
    assert LA.ket_luan(box, SOI, CFG)["ket_luan"] == "khong_dat"


def test_co_be_mat_nguoi_xem_khong_ghi_de_khong_dat():
    """QĐ 396: cờ bề mặt cũ → người xem; nếu đã không đạt theo luật thì vẫn không đạt."""
    assert LA.ket_luan([], SOI, CFG, co_xem=["sợi biến màu"])["ket_luan"] == "nguoi_xem"
    r = LA.ket_luan([_b("LONG_SCRATCH", 1059, 0, 1087, 1023)], SOI, CFG, co_xem=["rỗ bề mặt"])
    assert r["ket_luan"] == "khong_dat" and any("người xem" in x for x in r["ly_do"])
