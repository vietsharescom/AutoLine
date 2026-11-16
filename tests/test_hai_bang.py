"""QĐ 336 / 337 — HAI BẢNG BẮT BUỘC: tài liệu kiến trúc + FID ≥ 023 + EXP ≥ 134 link DATASET_TABLE + Sổ đặc tính,
không dùng tên trạng thái đặc tính cũ, script EXP mới không đọc nhãn thay thế, sổ không cũ. Hook báo mỗi tin (session_digest)."""
import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
_s = importlib.util.spec_from_file_location("check_docs", ROOT / "scripts/check_docs.py")
CD = importlib.util.module_from_spec(_s)
_s.loader.exec_module(CD)


def test_hai_bang_sach():
    loi = CD.hai_bang_thieu()
    assert not loi, "\n".join(loi)


def test_bat_duoc_thieu_link(tmp_path):
    (tmp_path / "docs/features").mkdir(parents=True)
    (tmp_path / "experiments/ALN-EXP-999_20261116_X").mkdir(parents=True)
    (tmp_path / "experiments/ALN-EXP-999_20261116_X/README.md").write_text("chỉ DATASET_TABLE", encoding="utf-8")
    (tmp_path / "experiments/ALN-EXP-999_20261116_X/a.py").write_text("x = 'DESCRIPTIVE_ONLY'\nnap_q4()\n", encoding="utf-8")
    (tmp_path / "configs").mkdir()
    (tmp_path / "configs/data_sources.yaml").write_text("nhan_thay_the: []\n", encoding="utf-8")
    loi = CD.hai_bang_thieu(tmp_path)
    assert any("thiếu link SO_DAC_TINH" in x for x in loi)
    assert any("DESCRIPTIVE_ONLY" in x for x in loi)
    assert any("loader EXP cũ" in x for x in loi)
    assert any("Sổ đặc tính" in x for x in loi)
    assert any("Kết quả cũ đã tra" in x for x in loi)       # QĐ 339 — AIMS E0


def test_co_muc_ket_qua_cu_thi_sach(tmp_path):
    d = tmp_path / "experiments/ALN-EXP-999_20261116_X"
    d.mkdir(parents=True)
    (tmp_path / "docs/features").mkdir(parents=True)
    (d / "README.md").write_text("## 0. Kết quả cũ đã tra\nsheet 11", encoding="utf-8")
    assert not any("Kết quả cũ đã tra" in x for x in CD.hai_bang_thieu(tmp_path))
