"""Andy Tin #2535: khảo sát xước phải KIỂM ĐẦU VÀO (sha registry · số đo đúng box nháp · nhãn đúng danh sách lô) trước khi tính."""
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import khao_sat_xuoc as K  # noqa: E402

CAN = [ROOT / "runs/ALN-EXP-140/vet_full.json", ROOT / "configs/data_sources.yaml", ROOT / "runs/STAGE1/nhan_tich_luy/OP04.json"]


@pytest.mark.skipif(not all(p.exists() for p in CAN), reason="thiếu dữ liệu runs/ (máy khác)")
def test_dau_vao_hien_tai_khop():
    rows = K.kiem_dau_vao()
    assert len(rows) >= 4
    assert all(r["dat"] for r in rows), [r for r in rows if not r["dat"]]


def test_nap_dung_khi_dau_vao_lech(monkeypatch):
    monkeypatch.setattr(K, "kiem_dau_vao", lambda: [{"muc": "giả lệch", "tep": "x", "ky_vong": "a", "thuc_te": "b", "dat": False}])
    with pytest.raises(RuntimeError, match="ĐẦU VÀO KHÔNG KHỚP"):
        K.nap()
