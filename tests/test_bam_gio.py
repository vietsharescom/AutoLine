"""ALN-135 / D7 — test script bấm giờ (scripts/bam_gio.py) bằng đồng hồ giả + nhập giả."""
import hashlib
import json
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import bam_gio as g  # noqa: E402


class Gio:
    def __init__(self):
        self.t = 0.0

    def __call__(self):
        return self.t


def _dh(gio):
    return g.DongHo(clock=gio, utc=lambda: f"T{gio.t:.0f}")


def test_hai_pha_va_tam_dung_khong_tinh_gio():
    gio = Gio()
    dh = _dh(gio)
    dh.bat_dau()
    gio.t = 30
    assert dh.doi_tam_dung() is True          # dừng ở box sau 30 s
    gio.t = 90
    assert dh.doi_tam_dung() is False         # tiếp sau 60 s dừng
    gio.t = 100
    assert dh.xong_pha() is False             # box = 30 + 10
    gio.t = 125
    assert dh.xong_pha() is True              # mask = 25
    k = dh.ket_qua()
    assert k["giay"] == {"box": 40.0, "mask": 25.0} and k["giay_tong"] == 65.0
    assert k["giay_tam_dung"] == 60.0 and k["so_lan_tam_dung"] == 1


def test_xong_pha_khi_dang_dung_tu_tiep():
    gio = Gio()
    dh = _dh(gio)
    dh.bat_dau()
    gio.t = 10
    dh.doi_tam_dung()
    gio.t = 50
    dh.xong_pha()
    assert dh.ket_qua()["giay"]["box"] == 10.0


def test_chua_bat_dau_thi_loi():
    with pytest.raises(RuntimeError):
        _dh(Gio()).xong_pha()


def _ds():
    return [{"ma": f"E2-0{i}", "path": f"a/{i}.jpg", "sha256": str(i), "run": "r", "cum": f"r:a00{i}"} for i in (1, 2)]


def test_chay_ghi_jsonl_va_chay_tiep(tmp_path):
    tep = tmp_path / "gio_e2.jsonl"
    vao = iter(["", "", "", "3", "", "2", "ok",          # ảnh 1: bắt đầu · xong box · xong mask · 3 box · bỏ qua thao tác · khó 2 · ghi chú
                "q"])                                     # ảnh 2: thoát trước khi bắt đầu
    assert g.chay(_ds(), "e2", tep, "sha", "Andy", nhap=lambda _: next(vao)) == 1
    r = json.loads(tep.read_text(encoding="utf-8"))
    assert r["ma"] == "E2-01" and r["so_box"] == 3 and r["so_thao_tac"] is None and r["do_kho"] == 2 and not r["bo"]
    vao = iter(["", "b", "mờ", ""])                       # chạy lại: chỉ còn ảnh 2, bỏ ảnh
    assert g.chay(_ds(), "e2", tep, "sha", "Andy", nhap=lambda _: next(vao)) == 1
    r2 = json.loads(tep.read_text(encoding="utf-8").splitlines()[1])
    assert r2["ma"] == "E2-02" and r2["bo"] and r2["ly_do_bo"] == "mờ"


def test_nap_danh_sach_lech_sha_thi_dung(tmp_path):
    f = tmp_path / "e2_e3_danh_sach.json"
    f.write_text(json.dumps({"e2": _ds(), "e3": []}), encoding="utf-8")
    (tmp_path / "e2_e3_danh_sach.sha256").write_text(hashlib.sha256(f.read_bytes()).hexdigest() + "  x\n", encoding="utf-8")
    assert len(g.nap_danh_sach("e2", tmp_path)[0]) == 2
    f.write_text("{}", encoding="utf-8")
    with pytest.raises(SystemExit):
        g.nap_danh_sach("e2", tmp_path)
