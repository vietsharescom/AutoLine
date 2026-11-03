"""QĐ 93: BỘ FINAL (configs/bo_chot.yaml) — tệp đủ, trạng thái đúng, mục lục trỏ đủ, CLAUDE.md + nhắc trỏ về bộ FINAL, không còn luật cũ."""
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import session_digest as digest  # noqa: E402

CFG = yaml.safe_load((ROOT / "configs" / "bo_chot.yaml").read_text(encoding="utf-8"))


def _khoi(item):
    text = (ROOT / item["tep"]).read_text(encoding="utf-8")
    if item.get("khoi"):
        return digest._block(text, item["khoi"])
    return text


def test_tep_bo_final_ton_tai_va_dung_trang_thai():
    for item in CFG["tep"]:
        p = ROOT / item["tep"]
        assert p.exists(), f"thieu tep bo FINAL: {item['tep']}"
        if item["phai_co"]:
            assert item["phai_co"] in p.read_text(encoding="utf-8"), f"{item['tep']} thieu '{item['phai_co']}'"


def test_muc_luc_tro_du_moi_tep():
    muc_luc = (ROOT / CFG["muc_luc"]).read_text(encoding="utf-8")
    for item in CFG["tep"]:
        if item["tep"] == CFG["muc_luc"]:
            continue
        assert Path(item["tep"]).name in muc_luc, f"muc luc RPT-012 khong tro {item['tep']}"


def test_cho_nhac_tro_ve_bo_final():
    for item in CFG["phai_tro"]:
        assert item["chu"] in _khoi(item), f"{item['tep']} {item.get('khoi', '')} khong tro bo FINAL ('{item['chu']}')"


def test_nhac_khong_con_luat_cu():
    for item in CFG["cam_chu"]:
        assert item["chu"] not in _khoi(item), f"{item['tep']} {item.get('khoi', '')} con '{item['chu']}'"


def test_claude_md_khong_con_detector_first_lam_luat():
    text = (ROOT / "CLAUDE.md").read_text(encoding="utf-8")
    for line in text.splitlines():
        if "detector-first" in line:
            assert re.search(r"đã bỏ|ĐÃ BỎ|không còn", line), f"CLAUDE.md con detector-first lam luat: {line[:120]}"


def test_qd_bo_final_co_trong_project_status():
    st = (ROOT / "PROJECT_STATUS.md").read_text(encoding="utf-8")
    assert re.search(rf"^\| {CFG['qd']} \| ", st, re.M), f"PROJECT_STATUS thieu dong QĐ {CFG['qd']}"
