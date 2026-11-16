"""Quy đổi tên GPT tự đặt → node cây lớp AutoLine.
NGUỒN DUY NHẤT (Andy Tin #1799, sửa trùng QĐ 341): configs/taxonomy/source_class_mapping_v0.1.yaml `nguon.gpt_tu_khoa` (APPROVED,
khớp chuỗi con, do_tin tối đa low — gợi ý, không làm nhãn). Sổ V3 sheet DT04 hiển thị đúng bảng này.

    from autoline.ten_lop import quy_doi
    quy_doi("surface gouging")  # -> "LONG_SCRATCH"  (QĐ 213 / 214)
    quy_doi("something odd")    # -> "KIEM"          (người xem)
"""
from functools import lru_cache
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]
MAPPING = ROOT / "configs/taxonomy/source_class_mapping_v0.1.yaml"
KIEM = "KIEM"
TEN_XUAT = {"LONG_SCRATCH": "scratch"}          # QĐ 214: tên xuất họ vết xước


@lru_cache(maxsize=1)
def bang():
    d = yaml.safe_load(MAPPING.read_text(encoding="utf-8"))["nguon"]["gpt_tu_khoa"]["nhan"]
    return tuple((r["dich"], tuple(k.lower() for k in r["nhan"])) for r in d)


def quy_doi(ten: str) -> str:
    t = (ten or "").strip().lower()
    if not t:
        return KIEM
    for node, kws in bang():
        if any(k in t for k in kws):
            return node
    return KIEM


OTHER_CON = {"DIRT_MOLD", "BLACK_SPOT", "GLARE", "SHADOW", "DISCOLORATION", "STRAND_GAP_DIRT", "NORMAL_TEXTURE", "ACCESSORY", "OUTSIDE_CABLE",
             "OXIDATION_PITTING", "CORROSION"}


def kiem_cheo(lop: str, mo_ta: str) -> dict:
    """Andy Tin #1802 / #1805 — Verification 4b: GPT chọn `lop` (enum) + tả tự do `mo_ta`; quy mô tả qua từ điển.
    Lệch → CONFLICT_REVIEW; mô tả không khớp từ khoá → KHONG_RO (không phạt). Node con OTHER coi như OTHER / NON_DEFECT."""
    suy = quy_doi(mo_ta)
    if suy == KIEM:
        return {"suy": suy, "trang_thai": "KHONG_RO"}
    goc = "OTHER" if suy in OTHER_CON else suy
    hop = goc == lop or (goc == "OTHER" and lop in ("OTHER", "NON_DEFECT"))
    return {"suy": suy, "trang_thai": "KHOP" if hop else "CONFLICT_REVIEW"}


def ten_xuat(node: str) -> str:
    return TEN_XUAT.get(node, node.lower())


__all__ = ["quy_doi", "ten_xuat", "bang", "kiem_cheo", "KIEM"]
