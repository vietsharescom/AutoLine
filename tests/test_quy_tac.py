"""ALN-371 · QĐ 393 — tầng G (RPT-056 §H): Sổ quy tắc hợp lệ · ngân sách ngữ cảnh không tăng · phát hiện xung đột /
memory hỏng · máy nhắc nói đúng (đếm CA, digest không nạp việc cũ) · nhật ký hook chặn cho bias audit."""
import datetime as dt
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import chan_hanh_dong as C  # noqa: E402
import quy_tac as Q  # noqa: E402
import session_digest as S  # noqa: E402


def test_so_that_hop_le():
    so = Q.doc_so()
    assert Q.kiem_truong(so) == []


def test_ngan_sach_khong_vuot_tran():
    """Chốt chặn tăng dần: ký tự tự nạp + số quy tắc tự nạp không được vượt trần trong sổ (chỉ được giảm)."""
    so = Q.doc_so()
    loi, _ = Q.kiem_ngan_sach(so, Q.do_ngu_canh())
    assert loi == [], loi


def test_tuyen_bo_cuong_che_phai_co_bo_kiem(tmp_path):
    so = {"quy_tac": [{"ma": "X1", "noi_dung": "a", "nguon": "b", "tang": 4, "pham_vi": "moi", "chu_de": "c",
                       "chieu": "than_trong", "noi_nap": "claude_du_an", "thuc_thi": "hook", "bo_kiem": "scripts/khong_co.py"}]}
    assert any("bo_kiem" in x for x in Q.kiem_truong(so, tmp_path))


def _q(ma, chieu, cd="x", **k):
    return {"ma": ma, "noi_dung": ma, "nguon": "t", "tang": 4, "pham_vi": "moi", "chu_de": cd, "chieu": chieu,
            "noi_nap": "claude_du_an", "thuc_thi": "AI", **k}


def test_xung_dot_va_phan_xu():
    so = {"quy_tac": [_q("A", "than_trong"), _q("B", "di_tiep")]}
    assert len(Q.xung_dot(so)) == 1
    assert Q.xung_dot({"quy_tac": [_q("A", "than_trong"), _q("B", "di_tiep", doi_trong=["A"])]}) == []
    assert Q.xung_dot({"quy_tac": so["quy_tac"] + [_q("P", "trung_tinh", phan_xu=True)]}) == []
    # khác phạm vi (PILOT ↔ OPERATE) thì không chồng
    assert Q.xung_dot({"quy_tac": [_q("A", "than_trong", pham_vi="PILOT"), _q("B", "di_tiep", pham_vi="OPERATE")]}) == []


def test_kiem_memory_phat_hien(tmp_path):
    (tmp_path / "a.md").write_text("xem `scripts/khong_ton_tai.py`", encoding="utf-8")
    (tmp_path / "b.md").write_text("x", encoding="utf-8")
    (tmp_path / "MEMORY.md").write_text("- [A](a.md)\n- [Z](z.md)\n", encoding="utf-8")
    so = {"han_ra_ngay": 30, "quy_tac": [
        _q("M1", "trung_tinh", tep="a.md", loai="luat", noi_nap="memory_muc_luc", ngay_ra="2026-01-01")]}
    ra = " | ".join(Q.kiem_memory(so, tmp_path, ROOT, dt.date(2026, 11, 19)))
    for y in ("b.md chưa có trong Sổ", "z.md không tồn tại", "b.md không có trong mục lục", "quá hạn rà",
              "LUẬT chỉ nằm trong memory", "khong_ton_tai.py"):
        assert y in ra, y


def test_memory_that_dang_ky_du():
    """Memory mới phải đăng ký vào Sổ; mục lục không trỏ tệp chết (quản trị memory)."""
    if not Q.MEM.exists():
        return
    hong = [x for x in Q.kiem_memory(Q.doc_so()) if "chưa có trong Sổ" in x or "không tồn tại" in x or "không còn" in x]
    assert hong == [], hong


def test_dem_ca_mo_ca_chu_mo():
    st = ("## SAI SÓT (CA)\n| ID | Ngày | x | y | Trạng thái |\n|---|---|---|---|---|\n"
          "| CA-3 | d | a | b | MỞ |\n| CA-2 | d | a | b | **ĐÓNG** 2026 |\n| CA-1 | d | a | b | OPEN |\n| CA-0 | d | a | b | Mở — chờ |\n")
    assert S.ca_mo(st) == ["CA-3", "CA-1", "CA-0"]


def test_digest_khong_nap_viec_cu():
    t = S.build()
    assert "Cuối phiên 4" not in t and "Cuối phiên 5" not in t, "VIỆC CẦN LÀM TIẾP cũ (phiên 40–60) không được nạp"
    wo = [l for l in t.splitlines() if l.startswith("WORKING_ON:")][0]
    assert len(wo) <= S.WO_TOI_DA + 80


def test_nhat_ky_chan(tmp_path):
    f = tmp_path / "chan.jsonl"
    C.ghi_nhat_ky_chan("PowerShell", {"command": "git commit -m x"}, "K4: commit", f)
    d = json.loads(f.read_text(encoding="utf-8").splitlines()[0])
    assert d["tool"] == "PowerShell" and "commit" in d["lenh"]


def test_dong_audit_hai_chieu():
    r = {"phien": 66, "check_docs_moi": 1, "ca_mo": 2, "hang_doi_chua_xong": 0, "waiting_andy": 3,
         "exp_draft_chua_hoan": 0, "lan_chan_hom_nay": 1}
    s = Q.dong_audit(r)
    assert "ĐI TẮT" in s and "KIỂM MÃI" in s
