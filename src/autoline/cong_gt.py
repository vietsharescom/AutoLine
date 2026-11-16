"""Thước good enough theo kiến trúc mới — ALN-FID-000 v1.0 §3.16 M1–M11 (QĐ 322 / 351 / 354 / 359).

- M1 kiem_dau_vao: thiếu fid000_version · hash cấu hình đã resolve · git commit · sha trọng số · mã + phiên bản tập → từ chối.
- M4 kiem_dap_an: đáp án sinh từ chính bản đang chấm (hash) → từ chối; cùng checkpoint / dữ liệu train → cờ cung_ho_he_cham (không cấm).
- M5 kiem_to_hop_m5: model_unseen + development_unseen + physical_segment_independent + B4 (1)–(4); cờ thiếu bằng chứng = FALSE;
  annotation_blind không bắt buộc. TG-LV-v1 (registry tg_khong_dat_to_hop) luôn không đạt.
- M3 trang_thai_cong → {cong_1, cong_2, tong, nguong, nghiem_thu_chinh_thuc, ket_qua, ly_do}; tong ưu tiên NO > NOT_EVALUABLE >
  INCONCLUSIVE > YES; thiếu một cổng không xoá cổng kia; PROVISIONAL → không nghiệm thu chính thức.
- M6 recall_theo_nguon · M7 mask_coverage · M8 la_am · M10 nhan_bao_cao / ket_luan_gop_nguon · M11 trang_thai_lop.
Trạng thái YES / NO / INCONCLUSIVE của từng cổng tính theo §3.3 / §3.8 (score.py) rồi đưa vào đây.
"""
from __future__ import annotations

YES, NO, INCONCLUSIVE, NOT_EVALUABLE = "YES", "NO", "INCONCLUSIVE", "NOT_EVALUABLE"
NOT_AVAILABLE, KHONG_CAM_KET = "NOT_AVAILABLE", "KHONG_CAM_KET"
INSUFFICIENT_AUDIT_SAMPLE = "INSUFFICIENT_AUDIT_SAMPLE"
CO_BAT_BUOC = ("model_unseen", "development_unseen", "physical_segment_independent")
B4 = ("b4_1_nguon_dong_bang", "b4_2_tron_an_nguon", "b4_3_xem_toan_anh", "b4_4_recall_theo_nguon")
DAU_VAO = ("fid000_version", "cau_hinh_sha256", "git_commit", "trong_so_sha256", "ma_tap", "phien_ban_tap")
TG_KHONG_DAT = frozenset({"TG-LV-v1"})          # đồng bộ configs/gold_registry.yaml tg_khong_dat_to_hop
_UU_TIEN = {NO: 0, NOT_EVALUABLE: 1, INCONCLUSIVE: 2, YES: 3}
NGUONG_M6 = {"chenh": 0.20, "n_toi_thieu": 10}  # TẠM (FID-000 M6)


class TuChoiCham(ValueError):
    """Không được chấm / không được gọi tên như vậy (FID-000 M1 / M4 / M10 / M11)."""


def kiem_dau_vao(cham: dict) -> None:
    thieu = [k for k in DAU_VAO if not cham.get(k)]
    if thieu:
        raise TuChoiCham(f"M1 từ chối chấm — thiếu {', '.join(thieu)}")


def kiem_dap_an(tg: dict, he_cham: dict) -> dict:
    de_xuat = tg.get("de_xuat") or []
    if any(d.get("cau_hinh_sha256") and d["cau_hinh_sha256"] == he_cham.get("cau_hinh_sha256") for d in de_xuat):
        raise TuChoiCham("M4 — đáp án Gold sinh từ chính bản đang chấm (trùng hash cấu hình)")
    cung = any((d.get("checkpoint") and d.get("checkpoint") == he_cham.get("checkpoint"))
               or (d.get("train_data_hash") and d.get("train_data_hash") == he_cham.get("train_data_hash")) for d in de_xuat)
    return {"cung_ho_he_cham": bool(cung), "annotation_blind": False if de_xuat else None,
            "machine_assisted": bool(de_xuat)}


def co_dung(tg: dict, ten: str) -> bool:
    """Cờ chỉ TRUE khi gia_tri is True VÀ có bằng chứng (lineage / log). Thiếu / UNKNOWN / không bằng chứng = FALSE."""
    c = (tg.get("co") or {}).get(ten) or {}
    return c.get("gia_tri") is True and bool(c.get("bang_chung"))


def kiem_to_hop_m5(tg: dict):
    ly_do = [f"{t} không đạt / thiếu bằng chứng" for t in CO_BAT_BUOC + B4 if not co_dung(tg, t)]
    if tg.get("ma_tap") in TG_KHONG_DAT:
        ly_do.append(f"{tg['ma_tap']} không đạt tổ hợp nghiệm thu (QĐ 351 B6)")
    if not str(tg.get("ma_tap", "")).startswith("TG-"):
        ly_do.append("không phải tập Test Gold (vai TG)")
    return not ly_do, ly_do


def ef_hop_le(ef: dict | None) -> tuple:
    if not ef:
        return False, "không có tập đo công EF"
    if not str(ef.get("ma_tap", "")).startswith("EF-"):
        return False, "tập không mang vai EF"
    if ef.get("doc_lap") is not True:
        return False, f"{ef.get('ma_tap')} chưa độc lập (pilot / người đo đã thấy ảnh)"
    return True, ""


def tong_hop(c1: str, c2: str) -> str:
    return min((c1, c2), key=lambda s: _UU_TIEN[s])


def trang_thai_cong(tg, ef, kq_cong_1, kq_cong_2, nguong: str = "PROVISIONAL") -> dict:
    ly_do = []
    ok_tg, ld = kiem_to_hop_m5(tg) if tg else (False, ["không có TG"])
    c1 = kq_cong_1 if (ok_tg and kq_cong_1 in (YES, NO, INCONCLUSIVE)) else NOT_EVALUABLE
    if not ok_tg:
        ly_do += [f"cổng 1: {x}" for x in ld]
    ok_ef, le = ef_hop_le(ef)
    c2 = kq_cong_2 if (ok_ef and kq_cong_2 in (YES, NO, INCONCLUSIVE)) else NOT_EVALUABLE
    if not ok_ef:
        ly_do.append(f"cổng 2: {le}")
    t = tong_hop(c1, c2)
    return {"cong_1": c1, "cong_2": c2, "tong": t, "nguong": nguong,
            "nghiem_thu_chinh_thuc": t == YES and nguong == "APPROVED",
            "ket_qua": "nghiem_thu" if ok_tg else "tham_khao", "ly_do": ly_do}


def recall_theo_nguon(boxes: list) -> dict:
    """boxes: [{nguon: may_de_xuat | nguoi_sua | nguoi_them, khop: bool}] (cùng luật ghép với R tổng). nguoi_sua = nhóm máy."""
    nhom = {"may_de_xuat": "may", "nguoi_sua": "may", "nguoi_them": "nguoi"}
    may = [b for b in boxes if nhom.get(b.get("nguon")) == "may"]
    ng = [b for b in boxes if nhom.get(b.get("nguon")) == "nguoi"]
    kpl = [b for b in boxes if b.get("nguon") not in nhom]
    r = lambda xs: sum(1 for b in xs if b.get("khop")) / len(xs) if xs else NOT_AVAILABLE  # noqa: E731
    phan_loai = may + ng
    out = {"R_all": r(phan_loai), "R_may_de_xuat": r(may), "R_nguoi_them": r(ng), "n_may_de_xuat": len(may),
           "n_nguoi_them": len(ng), "n_khong_phan_loai": len(kpl), "ti_le_nguoi_them": len(ng) / len(phan_loai) if phan_loai else NOT_AVAILABLE,
           "nguong": "TAM"}
    if not ng:
        out["trang_thai_audit"] = NOT_AVAILABLE
    elif len(ng) < NGUONG_M6["n_toi_thieu"]:
        out["trang_thai_audit"] = INSUFFICIENT_AUDIT_SAMPLE
    elif isinstance(out["R_all"], float) and out["R_all"] - out["R_nguoi_them"] > NGUONG_M6["chenh"]:
        out["trang_thai_audit"] = "CO_DIEU_TRA"      # chỉ là cờ cần điều tra, không phải kết luận rò
    else:
        out["trang_thai_audit"] = "KHONG_CO"
    return out


def mask_coverage(vets: list) -> dict:
    """vets: [{mask_hop_le: bool, co_rp: bool}] — mọi vết thật (NO_VALID_MASK trong mẫu số)."""
    n = len(vets)
    co = [v for v in vets if v.get("mask_hop_le")]
    cl = [v for v in co if v.get("co_rp")]
    return {"mask_coverage": len(co) / n if n else NOT_EVALUABLE, "n_vet": n, "n_mask_hop_le": len(co),
            "n_chat_luong": len(cl), "chat_luong": "TINH" if cl else NOT_EVALUABLE}


def la_am(trang_thai: str) -> bool:
    """Chỉ confirmed clean là âm / khung sạch (M8)."""
    return trang_thai == "CONFIRMED_CLEAN"


def nhan_bao_cao(ma_tap: str, nghiem_thu: bool = False) -> dict:
    vai = str(ma_tap).split("-", 1)[0]
    if nghiem_thu and vai != "TG":
        raise TuChoiCham(f"M10 — số trên {ma_tap} không được gọi là nghiệm thu")
    ten = {"VA": "số Validation (DEV)", "CA": "số Calibration", "TR": "số trên tập train", "EF": "số đo công",
           "RP": "số độ đúng mask (Reference)", "LG": "số Legacy (tham khảo)", "TG": "số Test Gold"}.get(vai, "không rõ vai")
    return {"ma_tap": ma_tap, "nhan": ten}


def ket_luan_gop_nguon(nguon: list) -> str:
    return "tham_khao" if len(set(nguon)) > 1 else "cong"


def trang_thai_lop(lop: str, pham_vi: list, so_vet: dict, co_dinh_nghia: bool = True, tg_dat_m5: bool = True):
    """M11 → (trạng thái, mức bằng chứng). Lớp phải là MỘT lớp của cây — gộp lớp để đủ 30 → từ chối."""
    if "+" in lop or lop.count(",") or lop not in pham_vi and any(p in lop for p in pham_vi if p != lop):
        raise TuChoiCham(f"M11 — không gộp lớp để đủ mẫu: {lop}")
    if lop not in pham_vi:
        return KHONG_CAM_KET, None
    n = int(so_vet.get(lop, 0))
    if n == 0:
        return NOT_AVAILABLE, None
    muc = "EXPLORATORY" if n < 10 else ("PRELIMINARY" if n < 30 else "DU_NGUONG")
    if not co_dinh_nghia or not tg_dat_m5:
        return NOT_EVALUABLE, muc
    if n < 30:
        return INCONCLUSIVE, muc
    return "CHAM", muc
