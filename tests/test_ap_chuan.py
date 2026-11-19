"""EXP-141 B0b (QĐ 378): autoline.ap_chuan đọc mọi ngưỡng từ configs/chuan_v02_khoa.yaml + quyền từ decision_spec (không viết cứng)."""
import copy
import json
import re
from pathlib import Path

from autoline import ap_chuan as A

ROOT = Path(__file__).resolve().parents[1]


def test_doc_chuan_du_muc():
    ck = A.doc_chuan()
    assert ck["buoc_2_la_loi"]["chi_tieu"] == "d_canh"
    assert set(ck["tham_so_an"]["soi_px_theo_cap"]) == {"A", "B", "C"}


def test_nguong_doc_tu_yaml_khong_viet_cung():
    ck = A.doc_chuan()
    vets = [{"d_canh": 90.0}]
    assert A.la_loi(vets, ck)[0] is True
    ck2 = copy.deepcopy(ck)
    ck2["buoc_2_la_loi"]["nguong"] = 95                 # đổi YAML → kết quả phải đổi theo
    assert A.la_loi(vets, ck2)[0] is False
    src = (ROOT / "src/autoline/ap_chuan.py").read_text(encoding="utf-8")
    for so in ("88", "0.13", "69.3", "-8"):              # các số của QĐ 372 không được nằm trong code
        assert not re.search(rf"(?<![\w.]){re.escape(so)}(?![\w.])", src), f"số {so} viết cứng trong ap_chuan.py"


def test_chan_abrasion_theo_yaml():
    ck = A.doc_chuan()
    assert A.lop_sau_chan("ABRASION", {"d_L_tb": -10, "d_ti_sang": 0, "dt": 0.5}, ck) == "DEPOSIT"
    assert A.lop_sau_chan("ABRASION", {"d_L_tb": 5, "d_ti_sang": 0.2, "dt": 0.5}, ck) == "ABRASION"
    assert A.lop_sau_chan("LONG_SCRATCH", None, ck) == "LONG_SCRATCH"


def test_quyen_chi_gan_co_khi_measured():
    assert A.hanh_dong_duoc_phep("LONG_SCRATCH.d_canh") == "gan_co"


def test_tuong_duong_lo2_dat_neu_da_chay():
    p = ROOT / "runs/ALN-EXP-141/tuong_duong.json"
    if not p.exists():
        return
    k = json.loads(p.read_text(encoding="utf-8"))
    assert k["dat"], k["loi"][:5]
    assert k["bon_o_moi"] == k["bon_o_chuan"]


def test_ban_dang_dung_doc_tu_yaml_qd379():
    """QĐ 379 / Andy Tin #2323: bản ngưỡng đang dùng nằm trong YAML; qd368 theo lớp, ngưỡng lấy từ YAML."""
    ck = A.doc_chuan()
    assert A.ban_dang_dung(ck) == "qd368"
    vets = [{"d_canh": 200.0}]
    assert A.la_loi(vets, ck, "qd368", "LONG_SCRATCH")[0] is False      # 200 < 331,55
    assert A.la_loi(vets, ck, "qd368", "ABRASION")[0] is True            # 200 ≥ 150,98
    assert A.la_loi(vets, ck, "qd372")[0] is True                         # 200 ≥ 88
    ck2 = copy.deepcopy(ck)
    ck2["buoc_2_la_loi_qd368"]["nguong_theo_lop"]["ABRASION"] = 250
    assert A.la_loi(vets, ck2, "qd368", "ABRASION")[0] is False
    ck2["buoc_2_dang_dung"] = "qd372"
    assert A.ban_dang_dung(ck2) == "qd372"

def test_vung_ba_qd380_doc_yaml():
    """QĐ 380: luật 3 vùng đọc 2 ngưỡng từ YAML; đổi YAML → vùng đổi; box không vết → cờ."""
    ck = A.doc_chuan()
    b = ck["buoc_2_ba_vung_tam"]
    lo, hi = b["chac_chap_nhan_duoi"], b["chac_loi_tren"]
    assert A.vung_ba([{"sang": lo / 2}], ck)[0] == "chac_chap_nhan"
    assert A.vung_ba([{"sang": (lo + hi) / 2}], ck)[0] == "co_nguoi_quyet"
    assert A.vung_ba([{"sang": hi + 1}], ck)[0] == "chac_loi"
    assert A.vung_ba([], ck)[0] == "co_nguoi_quyet"
    ck2 = copy.deepcopy(ck)
    ck2["buoc_2_ba_vung_tam"]["chac_loi_tren"] = hi + 10
    assert A.vung_ba([{"sang": hi + 1}], ck2)[0] == "co_nguoi_quyet"


def test_vung_ba_theo_cap_qd382():
    """QĐ 382: ngưỡng riêng theo cáp (`theo_cap`) đè ngưỡng chung chỉ cho cáp đó; cáp khác / None giữ ngưỡng chung."""
    ck = copy.deepcopy(A.doc_chuan())
    b = ck["buoc_2_ba_vung_tam"]
    hi = float(b["chac_loi_tren"])
    b["theo_cap"] = {"C": {"chac_loi_tren": hi + 20}}
    assert A.vung_ba([{"sang": hi + 1}], ck, cap="C")[0] == "co_nguoi_quyet"
    assert A.vung_ba([{"sang": hi + 1}], ck, cap="A")[0] == "chac_loi"
    assert A.vung_ba([{"sang": hi + 1}], ck)[0] == "chac_loi"
    assert A.nguong_ba_vung(ck, "C") == (float(b["chac_chap_nhan_duoi"]), hi + 20)