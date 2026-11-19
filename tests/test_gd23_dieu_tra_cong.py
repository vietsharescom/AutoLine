"""RPT-056 GĐ 2 + 3 (ALN-369 / 370 · QĐ 394): nhật ký đọc + độ phủ G2 · quan hệ code (N5) · hồ sơ đầu vào (N10) ·
kiểm trích dẫn (N6) · cổng kết thúc lượt (N7). Nghiệm thu = ra lại đúng các mắt xích / cờ đã biết của khảo sát xước."""
import json
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import cong_ket_thuc as CK  # noqa: E402
import ho_so_dau_vao as H  # noqa: E402
import kiem_trich_dan as KT  # noqa: E402
import nhat_ky_doc as N  # noqa: E402
import quan_he_code as Q  # noqa: E402


# ---------------- N4 nhật ký đọc + G2
def test_nhat_ky_va_do_phu(tmp_path):
    f = tmp_path / "da_doc.jsonl"
    N.ghi("Read", {"file_path": str(ROOT / "experiments/A/README.md")}, f)
    N.ghi("Grep", {"pattern": "scratch", "path": str(ROOT / "scripts")}, f)
    kk = {"method": [{"tep": "experiments/A/README.md", "diem_phu": 2}, {"tep": "docs/B/README.md", "diem_phu": 2},
                     {"tep": "docs/C/README.md", "diem_phu": 0}]}
    r = N.phu_nguon(kk, None, f)
    assert r["hang_dau"] == 2 and r["da_mo"] == 1 and r["chua_mo"] == ["docs/B/README.md"] and not r["dat"]
    assert N.da_mo(None, f) == {"experiments/A/README.md"}, "Grep là tìm, không tính là mở"
    assert N.phu_nguon(kk, "2999-01-01", f)["da_mo"] == 0, "chỉ tính đọc SAU mốc bắt đầu khảo sát"


def test_hang_dau_co_tran():
    kk = {"method": [{"tep": f"x{i}.md", "diem_phu": 0, "so_lan_nhac": i} for i in range(50)]}
    assert len(N.hang_dau(kk)) == 10                # điểm phụ 0 → 10 nguồn nhắc nhiều nhất (tránh 'đọc mãi')


# ---------------- N5 quan hệ code — nghiệm thu: mắt xích xước đã biết (Tin #2539.2)
def test_quan_he_code_ra_mat_xich_xuoc():
    r = Q.tim(["LONG_SCRATCH", "vung_ba", "do_vet_v4"])
    for m in ("top_k", "gop_vet_dai", "soi_px", "lop_sau_chan"):
        assert Q.co_moc(r, m), m
    assert "DEPOSIT" in r["dong_loai"] and not Q.co_moc(r, "DEPOSIT"), "lớp cùng bảng là đồng loại, không lan"


# ---------------- N10 hồ sơ đầu vào
def test_co_lech_tu_chung_tham_khao():
    rows = [{"thu_muc": "anomaly", "cap": "A"}] * 323 + [{"thu_muc": "anomaly", "cap": "B"}] * 3 + \
           [{"thu_muc": "anomaly", "cap": "C"}] + [{"thu_muc": "good", "cap": x} for x in "ABC" for _ in range(60)]
    c = H.co_lech(rows, "thu_muc", "cap")
    assert len(c) == 1 and "323 / 327" in c[0] and "cap=A" in c[0]
    assert "TỰ CHỨNG" in H.co_gt("may")[0] and H.co_gt("gold") == []
    reg = {"g": {"ma_tap": "X", "ten": "GE20 — CHỈ ĐÁNH GIÁ", "ghi_chu": "_14 là ỐNG KIM LOẠI"}, "t": {"ma_tap": "Y", "ten": "train"}}
    assert H.co_tham_khao(["g", "t"], reg)[0].startswith("CHỈ THAM KHẢO") and len(H.co_tham_khao(["g", "t"], reg)) == 1


def test_ho_so_that_x140f():
    """Nghiệm thu RPT-056 §F.4 GĐ 2: tự gắn cờ anomaly 323 / 327 ở cáp A · GT tự chứng · GE20 chỉ tham khảo."""
    if not (ROOT / "runs/STAGE1/lo_X140F/dai_cap/mask").exists():
        pytest.skip("không có mask dải cáp X140F trên máy này")
    h = H.ho_so("cohort_x140f", ["thu_muc", "loai_cap"], gt="may", tham_chieu=["lo_ge20"])
    co = " | ".join(h["co"])
    assert h["sha"]["dat"] and "323 / 327" in co and "TỰ CHỨNG" in co and "lo_ge20" in co


# ---------------- N6 kiểm trích dẫn
BAO_CAO_DU = """# R
## Kết luận
1. Chiều dài không tách lỗi (AUC 0,55, `runs/STAGE1/khao_sat_xuoc/tom_tat.json`).
2. Bám bẩn tách good / anomaly — EXP-140 v0.5.
## Bằng chứng ngược / giả thuyết khác
- Nhãn Andy gần hết cáp A — cáp B / C có thể khác.
GT tự chứng (lớp máy gọi).
| Gate | Trạng thái |
|---|---|
| G1 | đạt |
| G2 | chưa |
| G3 | đạt |
| G4 | chưa |
| G5 | không áp dụng |
| G6 | chưa |
"""


def test_kiem_trich_dan_dat_va_do():
    assert KT.kiem(BAO_CAO_DU) == []
    thieu = BAO_CAO_DU.replace("— EXP-140 v0.5", "")
    assert any("thiếu nguồn" in x for x in KT.kiem(thieu))
    assert any("Bằng chứng ngược" in x for x in KT.kiem(BAO_CAO_DU.replace("## Bằng chứng ngược / giả thuyết khác", "## Khác")))
    assert any("G6" in x for x in KT.kiem(BAO_CAO_DU.replace("| G6 | chưa |", "")))


# ---------------- N7 cổng kết thúc
def test_cong_ket_thuc(tmp_path):
    tt_chua = {"dat": False, "da_mo": 3, "hang_dau": 15, "chua_mo": ["experiments/ALN-EXP-065/README.md"]}
    assert "G2" in CK.quyet("Khảo sát xước XONG — kết luận …", tt_chua)
    assert CK.quyet("Đang đọc tiếp nguồn", tt_chua) is None, "không tuyên bố xong → không chặn"
    assert CK.quyet("XONG", None) is None, "ngoài khảo sát → không chặn gì"
    assert CK.quyet("XONG", {"dat": True}) is None
    assert "G3" in CK.quyet("kết luận", {"dat": True}, ["thiếu cờ GT"])
    tr = tmp_path / "t.jsonl"
    tr.write_text("\n".join(json.dumps(x, ensure_ascii=False) for x in (
        {"type": "assistant", "message": {"content": [{"type": "text", "text": "cũ"}]}},
        {"type": "user", "message": {"content": "x"}},
        {"type": "assistant", "message": {"content": [{"type": "text", "text": "mới XONG"}]}})), encoding="utf-8")
    assert CK.cau_cuoi(str(tr)) == "mới XONG"
