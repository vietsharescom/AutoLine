"""EXP-141 B0b (QĐ 378): áp chuẩn LineVue v0.2 (QĐ 372) — MỌI ngưỡng / tham số đọc từ configs/chuan_v02_khoa.yaml (Sổ DT15),
quyền hành động đọc từ configs/ref018_v3/decision_spec.yaml (DT09). Không viết cứng số nào ở đây.

Thay số viết cứng trong experiments/ALN-EXP-140_…/vung_abrasion.py + ve_ap_chuan.py (lệch L1 / L1b, ALN-RPT-053 §4).
  doc_chuan()                    → dict cấu hình đã khoá (+ sha256 tệp)
  la_loi(vets, ck)               → (True / False, giá trị cạnh lớn nhất)   — bước 2
  lop_sau_chan(lop, vet_lon, ck) → lớp sau chặn ABRASION                   — bước 3
  vung_abrasion(im, cap, ck, soi) → [(x, y, w, h)]                         — bước 4 (soi = px / sợi của ảnh)
  hanh_dong_duoc_phep(feature_id) → 'gan_co' / 'xep_hang' / …              — DT09
"""
from __future__ import annotations

import hashlib
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]
CHUAN = ROOT / "configs/chuan_v02_khoa.yaml"
DECISION = ROOT / "configs/ref018_v3/decision_spec.yaml"
MACHINE = ROOT / "configs/ref018_v3/machine_spec.yaml"
THANG = ("CANDIDATE", "MEASURED", "MEASUREMENT_REVIEWED", "SEMANTIC_VALIDATED", "THRESHOLD_VALIDATED",
         "TRANSFER_VALIDATED", "OPERATIONAL_VALIDATED", "FINAL")


def doc_chuan(p: Path = CHUAN) -> dict:
    ck = yaml.safe_load(p.read_text(encoding="utf-8"))
    ck["_sha256"] = hashlib.sha256(p.read_bytes()).hexdigest()
    for khoa in ("buoc_2_la_loi", "buoc_3_lop", "buoc_4_abrasion_vung", "tham_so_an"):
        if khoa not in ck:
            raise KeyError(f"{p.name} thiếu mục {khoa}")
    return ck


def ban_dang_dung(ck: dict) -> str:
    """Bản ngưỡng bước 2 đang dùng — đọc từ YAML `buoc_2_dang_dung` (QĐ 379), không đặt trong code."""
    ban = ck.get("buoc_2_dang_dung", "qd372")
    if ban not in ("qd372", "qd368"):
        raise ValueError(f"buoc_2_dang_dung lạ: {ban}")
    return ban


def nguong_la_loi(ck: dict, ban: str = "qd372", lop: str | None = None) -> float:
    """Ngưỡng bước 2: 'qd372' = một số cho mọi lớp (buoc_2_la_loi) · 'qd368' = theo lớp (buoc_2_la_loi_qd368, Andy Tin #2318)."""
    if ban == "qd372":
        return float(ck["buoc_2_la_loi"]["nguong"])
    b = ck["buoc_2_la_loi_qd368"]
    return float(b["nguong_theo_lop"].get(lop, b["lop_khac"]))


def la_loi(vets: list[dict], ck: dict, ban: str = "qd372", lop: str | None = None) -> tuple[bool, float]:
    """Bước 2: chỉ tiêu (mặc định d_canh) — giá trị lớn nhất các vết trong box ≥ ngưỡng → lỗi."""
    ct = ck["buoc_2_la_loi" if ban == "qd372" else "buoc_2_la_loi_qd368"]["chi_tieu"]
    gt = max([float(v.get(ct) or 0) for v in vets], default=0.0)
    return gt >= nguong_la_loi(ck, ban, lop), gt


VUNG = ("chac_chap_nhan", "co_nguoi_quyet", "chac_loi")


def nguong_ba_vung(ck: dict, cap: str | None = None) -> tuple[float, float]:
    """(dưới, trên) của luật 3 vùng: `theo_cap.<cap>` nếu YAML có (QĐ 382 IMPROVE theo cáp), không thì ngưỡng chung."""
    b = ck["buoc_2_ba_vung_tam"]
    r = (b.get("theo_cap") or {}).get(cap) or {}
    return float(r.get("chac_chap_nhan_duoi", b["chac_chap_nhan_duoi"])), float(r.get("chac_loi_tren", b["chac_loi_tren"]))


def vung_ba(vets: list[dict], ck: dict, cap: str | None = None) -> tuple[str, float]:
    """QĐ 380 luật 3 vùng (YAML `buoc_2_ba_vung_tam`): chỉ tiêu (mặc định `sang`) lớn nhất các vết trong box
    < dưới → chắc chấp nhận · > trên → chắc lỗi · còn lại → cờ, người quyết. Box không có vết → cờ (chưa đo được).
    `cap` (A / B / C …) → ngưỡng riêng `theo_cap` nếu có."""
    b = ck["buoc_2_ba_vung_tam"]
    if not vets:
        return "co_nguoi_quyet", float("nan")
    gt = max(float(v.get(b["chi_tieu"]) or 0) for v in vets)
    duoi, tren = nguong_ba_vung(ck, cap)
    if gt < duoi:
        return "chac_chap_nhan", gt
    if gt > tren:
        return "chac_loi", gt
    return "co_nguoi_quyet", gt


def lop_sau_chan(lop: str, vet_lon: dict | None, ck: dict) -> str:
    """Bước 3: box máy gọi ABRASION mà không sáng → DEPOSIT nếu đủ tối, còn lại LONG_SCRATCH."""
    if lop != "ABRASION" or vet_lon is None:
        return lop
    s = ck["buoc_3_lop"]["chan_abrasion"]["so"]
    L = float(vet_lon.get("d_L_tb") or 0)
    ti = float(vet_lon.get("d_ti_sang") or 0)
    dt = float(vet_lon.get("dt") or 0)
    if (ti >= s["ti_sang_min"] or L >= s["dL_sang_min"]) and dt >= s["dt_min_soi2"]:
        return lop
    return "DEPOSIT" if L <= s["dL_toi_max"] else "LONG_SCRATCH"


def vung_abrasion(im, cap, ck: dict, soi: float, loc: bool = True) -> list[tuple[int, int, int, int]]:
    """Bước 4: vùng ABRASION theo pixel sáng — cùng thuật toán vung_abrasion.vung (EXP-140), tham số từ YAML.
    `cap` = mask dải cáp (bool) đã co theo tham_so_an.co_mask_px (xem co_mask). `soi` = px / sợi của ảnh."""
    import cv2
    import numpy as np
    b4, an = ck["buoc_4_abrasion_vung"], ck["tham_so_an"]
    L = cv2.cvtColor(im, cv2.COLOR_BGR2LAB)[:, :, 0].astype(np.float32)
    g = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY).astype(np.float32)
    Lc = np.where(cap, L, np.nan)
    med = np.nanmedian(Lc, axis=0)
    mad = np.nanmedian(np.abs(Lc - med), axis=0) + 1e-3
    sang = (L > med + float(b4["k_mad"]) * mad) & cap
    k = int(soi) | 1
    kw = int(int(b4["cua_so_soi"]) * soi) | 1
    dens = cv2.boxFilter(sang.astype(np.float32), -1, (kw, kw))
    gx, gy = cv2.Sobel(g, cv2.CV_32F, 1, 0), cv2.Sobel(g, cv2.CV_32F, 0, 1)
    jxx, jyy, jxy = (cv2.GaussianBlur(v, (0, 0), soi / 3) for v in (gx * gx, gy * gy, gx * gy))
    coh = np.sqrt((jxx - jyy) ** 2 + 4 * jxy ** 2) / (jxx + jyy + 1e-6)
    m = (dens >= float(b4["mat_do_min"])) & (coh < float(an["coh_max"])) & cap
    m = cv2.morphologyEx(m.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((k // 2, k // 2), np.uint8)) > 0
    _, _, st, _ = cv2.connectedComponentsWithStats(m.astype(np.uint8), 8)
    out = [tuple(int(v) for v in s[:4]) for s in st[1:] if s[4] / soi ** 2 >= float(b4["dien_tich_vung_min_soi2"])]
    if not loc:
        return out
    xs = np.nonzero(cap.any(0))[0]
    Lmed = float(np.nanmedian(Lc))
    keep = []
    for x, y, w, h in out:
        mm = cap[y:y + h, x:x + w]
        dL = float(np.nanmean(L[y:y + h, x:x + w][mm])) - Lmed if mm.any() else 99
        canh = min(abs(x - xs.min()), abs(xs.max() - (x + w))) / soi
        if dL <= float(b4["bo_vung_sang_chung_dL"]) and canh > float(b4["bo_sat_mep_soi"]):
            keep.append((x, y, w, h))
    return keep


def co_mask(cap, ck: dict):
    import cv2
    import numpy as np
    n = int(ck["tham_so_an"]["co_mask_px"])
    return cv2.erode(cap.astype(np.uint8), np.ones((n, n), np.uint8)) > 0


def soi_px(loai_cap: str | None, ck: dict, che_do: str = "theo_cap") -> float:
    """px / sợi: 'theo_cap' = đúng Sổ (A / B / C) · 'code_cu' = 69,3 cố định (chỉ để kiểm tương đương B0b)."""
    an = ck["tham_so_an"]
    if che_do == "code_cu" or not loai_cap:
        return float(an["soi_px_code_cu"])
    return float(an["soi_px_theo_cap"][loai_cap])


def hanh_dong_duoc_phep(feature_id: str) -> str:
    """DT09: quyền tối đa của một feature_id theo trạng thái trong machine_spec (chưa THRESHOLD_VALIDATED → chỉ gắn cờ)."""
    ds = yaml.safe_load(DECISION.read_text(encoding="utf-8"))
    ms = yaml.safe_load(MACHINE.read_text(encoding="utf-8"))
    tt = next((f["trang_thai"] for f in ms["features"] if f["feature_id"] == feature_id), "CANDIDATE")
    duoc = [h for h, v in ds["hanh_dong"].items() if THANG.index(tt) >= THANG.index(v["trang_thai_toi_thieu"])]
    for h in ("loai_box", "xep_hang", "goi_lop", "cham_muc", "gan_co"):
        if h in duoc:
            return h
    return "khong"
