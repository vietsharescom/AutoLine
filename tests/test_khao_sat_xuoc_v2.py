"""ALN-372 (phiên 67): khảo sát xước v2 qua cổng mới — nạp MỌI kho nhãn người có số đo cùng phương pháp.
Hồi quy CA-057: v1 chỉ dùng OP04 + X141 (102 box), bỏ sót X113V1 / V2 dù đã có vet_X113V*.json."""
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import khao_sat_xuoc as K  # noqa: E402

CAN = [ROOT / "runs/ALN-EXP-140/vet_full.json", ROOT / "runs/ALN-EXP-140/vet_X113V1.json",
       ROOT / "runs/STAGE1/nhan_tich_luy/X113V2.json"]


def test_kho_v2_khong_gom_ve_mu():
    """GE20 vẽ mù không vào hiệu chỉnh ngưỡng (CLAUDE.md §5) — không được có trong KHO_V2; mỗi kho ghi rõ chuẩn chấm."""
    assert "GE20" not in K.KHO_V2
    assert {"OP04", "X141", "X113V1", "X113V2"} <= set(K.KHO_V2)
    assert all(v[3] for v in K.KHO_V2.values()), "mỗi kho phải ghi chuẩn chấm (nghĩa 'lỗi' khác nhau)"


@pytest.mark.skipif(not all(p.exists() for p in CAN), reason="thiếu số đo / kho nhãn trên máy này")
def test_nap_du_kho_va_dau_vao_khop():
    kd = K.kiem_dau_vao_v2()
    assert all(r["dat"] for r in kd), [r for r in kd if not r["dat"]]
    rows = K.nhan_box_tat_ca()
    kho = {r["kho"] for r in rows}
    assert kho == {"OP04", "X141", "X113V1", "X113V2"}, kho
    s1 = [r for r in rows if r["kho"] in ("OP04", "X141")]
    assert len(s1) == len(K.nhan_box()), "phần S1 phải trùng số box của v1 (nhan_box)"
    assert sum(r["kho"].startswith("X113") for r in rows) > 100, "X113V1 / V2 phải được nạp (CA-057)"
    assert all(r["cap"] in ("A", "B", "C") for r in rows if r["kho"].startswith("X113")), "cáp X113 lấy từ mask của đúng lô"
