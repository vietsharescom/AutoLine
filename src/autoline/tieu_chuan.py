"""QĐ 292 (2026-11-13): REF-018 V3 (configs/ref018_v3/, doc_v3) là bản CHÍNH THỨC; V2 dưới đây ĐÓNG BĂNG — chỉ đọc lịch sử, không thêm ngưỡng.
QĐ 262 — đọc BẢNG CHÍNH đặc tính kỹ thuật (sheet BANG_CHINH của file chính duy nhất ALN-REF-018 V2 xlsx).
Code KHÔNG ghi cứng ngưỡng: mọi ngưỡng / tầng lấy từ đây. Andy sửa thẳng trong Excel.
@req QĐ 262"""
from pathlib import Path

FILE_CHINH = Path(__file__).resolve().parents[2] / "docs/records/references/ALN-REF-018/ALN-REF-018_TIEU_CHUAN_KY_THUAT_V2.xlsx"
COT_BAT_BUOC = ("Lớp", "Tầng", "Mã", "Chỉ tiêu", "Chiều", "HYDRO ngưỡng", "LINEVUE ngưỡng", "CHUNG ngưỡng z (máy đọc)", "CHUNG hành động", "Trạng thái", "Nguồn")
TANG_HOP_LE = {"1", "2", "LOẠI", "QUYẾT", "z (sơ bộ)"}


def doc_bang_chinh(path=FILE_CHINH):
    """→ list[dict] mỗi dòng BANG_CHINH (khoá = tên cột)."""
    from openpyxl import load_workbook
    ws = load_workbook(path, read_only=True, data_only=True)["BANG_CHINH"]
    it = ws.iter_rows(values_only=True)
    cot = [str(c) for c in next(it)]
    return [dict(zip(cot, r)) for r in it if any(v not in (None, "") for v in r)]


def kiem(rows):
    """→ danh sách lỗi cấu trúc (rỗng = đúng)."""
    loi = []
    if not rows:
        return ["BANG_CHINH rỗng"]
    thieu = [c for c in COT_BAT_BUOC if c not in rows[0]]
    if thieu:
        loi.append(f"thiếu cột {thieu}")
    seen = set()
    for i, r in enumerate(rows, 2):
        k = (r.get("Lớp"), r.get("Mã"))
        if k in seen:
            loi.append(f"dòng {i}: trùng lớp × mã {k}")
        seen.add(k)
        if str(r.get("Tầng")) not in TANG_HOP_LE:
            loi.append(f"dòng {i}: tầng '{r.get('Tầng')}' không hợp lệ")
        if r.get("Chiều") not in (None, "", ">", "<", "—"):
            loi.append(f"dòng {i}: chiều '{r.get('Chiều')}'")
        v = r.get("CHUNG ngưỡng z (máy đọc)")
        if v not in (None, "") and not isinstance(v, (int, float)):
            loi.append(f"dòng {i}: CHUNG ngưỡng phải là số, đang là '{v}'")
    return loi


def nguong_chung(lop, rows=None):
    """→ {ma: (tang, chieu, nguong_z)} các chỉ tiêu lớp `lop` có ngưỡng chung dạng số."""
    rows = rows if rows is not None else doc_bang_chinh()
    return {r["Mã"]: (str(r["Tầng"]), r["Chiều"], float(r["CHUNG ngưỡng z (máy đọc)"]))
            for r in rows if r["Lớp"] == lop and isinstance(r.get("CHUNG ngưỡng z (máy đọc)"), (int, float))}


def doc_v3():
    """REF-018 V3 (ALN-301, QĐ 277 D10) — Machine Spec 3 phần; V2 BANG_CHINH giữ để đọc lịch sử, ngừng thêm ngưỡng."""
    from autoline import ref018_v3
    return ref018_v3.load_machine()


__all__ = ["FILE_CHINH", "doc_bang_chinh", "kiem", "nguong_chung", "doc_v3"]
