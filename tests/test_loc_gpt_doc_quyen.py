"""ALN-EXP-055 (QĐ 206) — phần thuần lọc GPT độc quyền."""
import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sp = importlib.util.spec_from_file_location("gq055", next((ROOT / "experiments").glob("ALN-EXP-055_*/gq.py")))
M = importlib.util.module_from_spec(sp)
sp.loader.exec_module(M)

G = [100, 100, 20, 120]


def test_phan_loai():
    assert M.phan_loai_gpt(G, [{"box": [105, 120, 20, 100], "score": 0.4}]) == "co_ho_tro"
    assert M.phan_loai_gpt(G, [{"box": [105, 120, 20, 100], "score": 0.05}]) == "doc_quyen"     # RF yếu không tính đỡ
    assert M.phan_loai_gpt(G, [{"box": [500, 500, 20, 100], "score": 0.9}]) == "doc_quyen"


def test_tin_hieu():
    th = M.tin_hieu(G, [{"box": [105, 120, 20, 100], "score": 0.05}], soi=50.0, kc_bien_px=30.0)
    assert th == {"s1_rf_yeu": True, "s2_dai": True, "s3_giua_cap": True}
    th = M.tin_hieu([0, 0, 20, 20], [], soi=50.0, kc_bien_px=10.0)
    assert th == {"s1_rf_yeu": False, "s2_dai": False, "s3_giua_cap": False}
    assert M.tin_hieu(G, [], soi=50.0, kc_bien_px=None)["s3_giua_cap"] is False


def test_giu_doc_quyen():
    th = {"s1_rf_yeu": False, "s2_dai": True, "s3_giua_cap": False}
    assert M.giu_doc_quyen("G0", th) and not M.giu_doc_quyen("G1", th)
    assert not M.giu_doc_quyen("G2a", th) and M.giu_doc_quyen("G2b", th) and not M.giu_doc_quyen("G2c", th) and M.giu_doc_quyen("G2d", th)
