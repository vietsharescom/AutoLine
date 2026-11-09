"""ALN-EXP-061 (QĐ 208) — phần thuần: đổi GPT độc quyền lấy RF yếu · lọc RF theo lớp · gộp nhầm."""
import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sp = importlib.util.spec_from_file_location("kp061", next((ROOT / "experiments").glob("ALN-EXP-061_*/kp.py")))
M = importlib.util.module_from_spec(sp)
sp.loader.exec_module(M)


def test_doi_rf_yeu():
    g = [[100, 100, 20, 120], [500, 500, 20, 100], [800, 100, 20, 100]]
    rf = [{"box": [102, 110, 20, 100], "score": 0.5},            # đỡ box 1
          {"box": [505, 510, 18, 90], "score": 0.04},            # RF yếu cho box 2
          {"box": [1500, 100, 20, 100], "score": 0.05}]
    out, dq, doi = M.doi_rf_yeu(g, rf, cho_doi=True)
    assert dq == 2 and doi == 1
    assert out == [(100, 100, 20, 120), (505, 510, 18, 90)]   # box 3 không có RF yếu → bỏ
    out2, dq2, doi2 = M.doi_rf_yeu(g, rf, cho_doi=False)
    assert out2 == [(100, 100, 20, 120)] and doi2 == 0


def test_loc_rf_lop():
    rf = [{"score": 0.2, "lop": "long scratch"}, {"score": 0.04, "lop": "crushed"}, {"score": 0.04, "lop": "deposit"}, {"score": 0.005, "lop": "crushed"}]
    assert len(M.loc_rf_lop(rf)) == 1
    assert [b["lop"] for b in M.loc_rf_lop(rf, t_crushed=0.03)] == ["long scratch", "crushed"]


def test_gop_nham():
    vet = [[100, 100, 10, 50], [100, 160, 10, 50], [100, 600, 10, 50]]
    c = M.gop_nham([[90, 90, 30, 130]], vet, khe_px=20)           # 2 vết cách 10 px → hợp lệ
    assert c == {"hop_le": 1}
    c = M.gop_nham([[90, 90, 30, 600]], vet, khe_px=20)           # gồm vết cách xa → nhầm
    assert c == {"nham": 1}
    assert M.gop_nham([[90, 90, 30, 40]], vet, khe_px=20) == {}
