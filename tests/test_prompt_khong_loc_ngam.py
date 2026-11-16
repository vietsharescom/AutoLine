"""SRS-CS-004 kiểm bằng code (Andy Tin #1835, bài học EXP-134 v1.1 §4.5 + RPT-013 §6 6b):
prompt gọi lớp v2.1 không được chứa thang mức / ngưỡng "no-defect" — GPT đọc ngưỡng mức nặng thành luật loại lỗi."""
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
P21 = ROOT / "configs/prompts/goi_ten_v2_1.yaml"
CAM = ("Severity", "no-defect", "below the threshold", "below threshold")


def _p():
    return yaml.safe_load(P21.read_text(encoding="utf-8"))


def test_v21_khong_thang_muc_loai_loi():
    p = _p()
    for k in ("system_A", "system_B"):
        for c in CAM:
            assert c not in p[k], f"{k} còn '{c}'"


def test_v21_chi_khac_v2_o_thang_muc():
    import re
    a = yaml.safe_load((ROOT / "configs/prompts/goi_ten_v2.yaml").read_text(encoding="utf-8"))
    b = _p()
    assert a["lop_enum"] == b["lop_enum"]
    for k, v in a["phan"].items():
        if k == "3_class_card":
            v = re.sub(r"\. Severity: [^\n]*", "", v)
        assert v == b["phan"][k], k
