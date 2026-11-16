"""QĐ 341 (Andy Tin #1771 / #1772 "ok"): chuyển 5 phần còn ở REF-018 V2 sang Sổ đặc tính V3 — CHỈ THÊM khoá mới vào YAML V3,
không sửa / xoá dòng cũ; V2 (configs/tieu_chuan_ky_thuat.yaml + ALN-REF-018_TIEU_CHUAN_KY_THUAT_V2.xlsx) giữ nguyên để truy vết.

  python scripts/chuyen_v2_v3.py        # thêm (bỏ qua khoá đã có) rồi: python scripts/ref018_v3.py --excel

  defect_spec.yaml      + quy_doi_ten_gpt (T2-N1…N3 + bảng từ khoá máy đọc) · thang_muc (9 lớp: không lỗi / nhẹ / rõ / nặng + phân biệt)
                        · khong_loi_sat_nguong (T2-B* · T2-C* · T2-D* · T2-S15 · T2-S3)
  annotation_spec.yaml  + quy_uoc_box (T2-G* · T2-12 · T2-13)
  feature_dictionary.yaml + chuan_anh (tầng 1: độ phân giải · cắt dải · bề rộng sợi …)
Không chuyển "hồ sơ dữ liệu" (tầng 3: ngưỡng RF 0,3 · top-7 …) — tham số pipeline, ở cấu hình nháp B (Tin #1771).
"""
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
V2 = ROOT / "configs/tieu_chuan_ky_thuat.yaml"
DIR = ROOT / "configs/ref018_v3"
NGUON = "REF-018 V2 configs/tieu_chuan_ky_thuat.yaml (QĐ 262, đóng băng QĐ 292) → V3 theo QĐ 341"

NODE = {"scratch": "LONG_SCRATCH", "abrasion": "ABRASION", "crushed": "CRUSHED", "deposit": "DEPOSIT",
        "welded strand": "WELDED_STRAND", "spaced strand": "SPACED_STRAND", "bent strand": "BENT_STRAND",
        "broken strand": "BROKEN_STRAND", "corrosion": "CORROSION"}

# T2-N2 viết thành bảng máy đọc (thứ tự = ưu tiên; khớp chuỗi con, chữ thường). Gộp theo QĐ 213 / 214 · OTHER theo QĐ 286.
BANG_TEN = [
    {"node": "WELDED_STRAND", "tu_khoa": ["melt", "fused", "weld"]},
    {"node": "SPACED_STRAND", "tu_khoa": ["gap", "spaced", "separation"]},
    {"node": "BROKEN_STRAND", "tu_khoa": ["broken", "break", "snapped"]},
    {"node": "BENT_STRAND", "tu_khoa": ["bent", "kink"]},
    {"node": "CRUSHED", "tu_khoa": ["dent", "crush", "flatten"]},
    {"node": "DEPOSIT", "tu_khoa": ["coating", "residue", "deposit", "overheat", "burn", "scorch"]},
    {"node": "CORROSION", "tu_khoa": ["corrosion", "rust"]},
    {"node": "ABRASION", "tu_khoa": ["abrasion", "abraded", "worn", "wear"]},
    {"node": "LONG_SCRATCH", "tu_khoa": ["scratch", "scrap", "gouge", "nick"]},
    {"node": "OTHER", "tu_khoa": ["dirt", "mold", "mould", "dust", "stain", "shadow", "glare", "reflection"]},
]


QUY_UOC_REF016 = [  # chép nguyên từ scripts/tieu_chuan_v2.py (REF-016 v1.4) — phần cuối sheet V2 "5 Quy uoc box"
    ("V1", "1 box = 1 vùng vết liền mạch; box thẳng, chỉ xoay khi vết xiên rõ", "QĐ 133"),
    ("V2", "Hai đoạn CÙNG TRỤC (chồng ngang ≥ 50 %), khe dọc trục ≤ 0,5 sợi → 1 box; khe > 0,5 sợi → 2 box", "QĐ 164"),
    ("V3b", "Hai LOẠI lỗi khác nhau sát nhau → mỗi loại 1 box, kể cả khe < 0,5 sợi", "QĐ 133 Q3"),
    ("V6b", "Scratch đứt quãng (qua ngưỡng) → nhiều box theo đoạn; KHÔNG 1 box dài trùm cả sợi", "Andy F141"),
    ("V8 / V8b", "Vùng dày đặc: (a) LỖI TRƯỚC (qua tiêu chí lớp) · (b) vết rõ riêng → box riêng · (c) li ti cùng loại khe < 0,5 sợi không tách được → 1 box vùng `day_dac` mỗi loại; lẫn loại → nhiều box vùng chồng; không rõ loại → bat_dinh", "QĐ 174 / 176 / 177"),
    ("V9", "Box ÔM SÁT phần vết, không trùm vùng không lỗi 'cho chắc'", "Andy F131"),
    ("bat_dinh", "Vùng người không chắc → box bat_dinh: không tính TP / FP / FN; ảnh có bat_dinh không dùng làm ảnh âm", "REF-016 §3"),
    ("Ảnh âm", "Chỉ khi: đã rà hết dải cáp · không box vết · không box bat_dinh", "REF-016 §3.3"),
    ("Chấm vùng", "region_box chấm riêng, không trộn P / R instance; box máy trong vùng (IoMin ≥ 0,7) không tính FP; luôn báo cả số chấm cũ", "REF-016 §3.4"),
]


def _dong(rows, cond):
    return [{**{k: r[k] for k in ("id", "ten", "nguong", "thong_so", "mo_ta", "don_vi", "trang_thai", "viec", "tai_lieu", "nguon") if r.get(k) not in (None, "", [])},
             "nguon_v2": NGUON} for r in rows if cond(r)]


def _them(p: Path, khoa: dict) -> list:
    d = yaml.safe_load(p.read_text(encoding="utf-8")) or {}
    moi = {k: v for k, v in khoa.items() if k not in d}
    if moi:
        with p.open("a", encoding="utf-8") as f:
            f.write(f"\n# ---- QĐ 341 (2026-11-15): chuyển từ REF-018 V2 — {', '.join(moi)} ----\n")
            f.write(yaml.safe_dump(moi, allow_unicode=True, sort_keys=False, width=200))
    return list(moi)


def main():
    v2 = yaml.safe_load(V2.read_text(encoding="utf-8"))
    rows = v2["dong"]
    n_rows = {r["id"]: r for r in rows if r["id"].startswith("T2-N")}
    defect = {
        "quy_doi_ten_gpt": {
            "nguon_v2": NGUON,
            "luat": "chữ thường, khớp chuỗi con theo thứ tự bảng; không khớp → KIEM (người xem). Họ vết xước → LONG_SCRATCH, tên xuất 'scratch' (QĐ 213 / 214); "
                    "dirt / mold → OTHER (V2 ghi 'bỏ' — QĐ 286: OTHER = vùng âm). Code: src/autoline/ten_lop.py",
            "dong_v2": _dong(rows, lambda r: r["id"].startswith("T2-N")),
            "ghi_chu_v3": "T2-N1 V2 ghi '7 Hydro + abrasion, không other' — đã thay bằng cây 8 lớp + OTHER (QĐ 324 / 285). T2-N2 'surface / strand abrasion' chờ Andy (V2) — nay khớp ABRASION (QĐ 212).",
            "bang": BANG_TEN,
        } if n_rows else None,
        "thang_muc": [{"node": NODE.get(b["lop"], b["lop"].upper()), "ten_v2": b["ten"], **{k: b["muc"].get(k) for k in ("khong_loi", "nhe", "ro", "nang", "trang_thai")},
                       "phan_biet": b.get("phan_biet"), "nguon_v2": NGUON} for b in v2["bang_loi"]],
        "khong_loi_sat_nguong": _dong(rows, lambda r: r["id"][:4] in ("T2-D", "T2-C", "T2-B") or r["id"] in ("T2-S15", "T2-S3")),
    }
    defect = {k: v for k, v in defect.items() if v}
    print("defect_spec.yaml +", _them(DIR / "defect_spec.yaml", defect))
    print("annotation_spec.yaml +", _them(DIR / "annotation_spec.yaml",
                                          {"quy_uoc_box": _dong(rows, lambda r: r["id"].startswith("T2-G") or r["id"] in ("T2-12", "T2-13")),
                                           "quy_uoc_ve_ref016": [{"id": m, "quy_uoc": nd, "nguon": ng, "nguon_v2": "REF-018 V2 sheet '5 Quy uoc box' (scripts/tieu_chuan_v2.py QUY_UOC_REF016) → V3 QĐ 341"}
                                                                 for m, nd, ng in QUY_UOC_REF016]}))
    print("feature_dictionary.yaml +", _them(DIR / "feature_dictionary.yaml",
                                             {"chuan_anh": _dong(rows, lambda r: r["tang"].startswith("1"))}))


if __name__ == "__main__":
    main()
