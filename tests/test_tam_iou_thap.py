"""QĐ 203 (tư vấn GROK / GPT bổ sung RPT-033): tách 3 trạng thái ghép — đúng tâm IoU thấp · lệch tâm · không đại diện.
Kiểm `autoline.score.match` (IoU 1–1) và `autoline.tim_vung.ghep_tam` (tâm 1–1) độc lập nhau như EXP-046 `bieu_dien`."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from autoline import score  # noqa: E402
from autoline import tim_vung as tv  # noqa: E402

NO = (5, 0.25)                      # tam_no_px · tam_no_ti_le (cấu hình E1)
REF = (100.0, 100.0, 20.0, 200.0)   # vết dài mảnh


def _iou_cap(pred):
    m = score.match([score.Pred("p", "a", "x", pred)], [score.GoldBox("g", "a", "x", REF)], iou=0.3, by_class=False)
    return len(m.pairs)


def _tam_cap(pred):
    return len(tv.ghep_tam([("p", pred)], [("g", REF)], *NO))


def test_dung_tam_iou_thap_chi_ghep_tam():
    pred = (105.0, 190.0, 10.0, 20.0)          # mảnh nhỏ giữa vết: tâm trong, IoU ≈ 0,05
    assert score.iou(pred, REF) < 0.3
    assert _iou_cap(pred) == 0 and _tam_cap(pred) == 1


def test_box_qua_rong_dung_tam_iou_thap():
    pred = (40.0, 100.0, 140.0, 200.0)         # bao rộng gấp 7 lần: tâm đúng, IoU ≈ 0,14
    assert score.iou(pred, REF) < 0.3
    assert _iou_cap(pred) == 0 and _tam_cap(pred) == 1


def test_lech_tam_khong_ghep():
    pred = (160.0, 150.0, 20.0, 200.0)         # dịch ngang 60 px (> nới 5 px), không giao
    assert score.iou(pred, REF) == 0
    assert _iou_cap(pred) == 0 and _tam_cap(pred) == 0


def test_lech_tam_nhung_iou_du_van_ghep_iou():
    pred = (100.0, 160.0, 20.0, 200.0)         # dịch dọc 60 px: IoU = 140 / 260 ≈ 0,54, tâm (110, 260) vẫn trong vết
    assert _iou_cap(pred) == 1 and _tam_cap(pred) == 1


def test_tam_vua_ngoai_vung_noi():
    d = max(NO[0], NO[1] * min(REF[2], REF[3]))          # nới = 5 px
    pred = (REF[0] + REF[2] + d + 1 - 5, 180.0, 10.0, 40.0)  # tâm x = mép phải + d + 1
    assert _tam_cap(pred) == 0
    pred2 = (REF[0] + REF[2] + d - 1 - 5, 180.0, 10.0, 40.0)
    assert _tam_cap(pred2) == 1
