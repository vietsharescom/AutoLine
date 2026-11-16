"""Andy Tin #1787 — tổ chức lại TOÀN BỘ kết quả thử nghiệm đã có thành 6 bảng view (người đọc) + 1 nguồn máy đọc (code):
  V1 cáp / vật liệu · V2 đặc tính từng lớp · V3 cặp lớp khó · V4 vùng li ti / chồng lấn · V5 quy định đếm / vẽ box · V6 OTHER (âm / cờ)
Không đo mới: số tự động lấy từ tệp kết quả (EXP-095 thong_ke.json · EXP-044 soi_px.json · YAML sổ V3); số từ thử nghiệm không có tệp
máy đọc được chép từ sổ cái / README, mỗi dòng có `nguon` (SC / EXP) để kiểm.

    python scripts/bang_view.py   → configs/ref018_v3/bang_view.yaml  → python scripts/ref018_v3.py --excel (sheet V1_…V6_ đứng đầu Sổ V3)
Code đọc: from autoline.spec_pack import view; view("V3_cap_lop_kho")
"""
import json
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
R = ROOT / "configs/ref018_v3"
OUT = R / "bang_view.yaml"
T095 = ROOT / "experiments/ALN-EXP-095_20261112_BAN_DO_DAC_TRUNG_DEPOSIT_HYDRO/thong_ke.json"
SOI = ROOT / "experiments/ALN-EXP-044_20261107_BE_RONG_SOI_LUAT_GOP_VET_DAI/soi_px.json"
SC = "docs/records/Andy_Note/Main reports/SO_CAI_AUTOLINE.md#"


def _r(muc, noi_dung, so, nguon, trang_thai="ĐÃ ĐO", code=""):
    return {"muc": muc, "noi_dung": noi_dung, "so": so, "nguon": nguon, "trang_thai": trang_thai, "code": code}


def v1_cap(t):
    rows = [_r(f"{c['bo']} {c['video']}", "sợi · rộng cáp · số sợi ngang · L* nền · C* nền · nhám nền · coh toàn cáp",
               f"sợi {c['soi_px']} px · cáp {c['rong_cap_px']} px · {c['so_soi_ngang']} sợi · L {c['L_med']} · C* {c['C_med']} · nhám {c['nham_med']} · coh {c['coh_toan']}",
               "EXP-095 thong_ke.json dac_tinh_cap", code=f"cap.{c['bo']}.{c['video']}") for c in t["dac_tinh_cap"]]
    s = json.loads(SOI.read_text(encoding="utf-8"))
    rows += [_r(f"LineVue {v}", "bề rộng 1 sợi (đơn vị đo mọi kích thước lỗi)", f"{x['soi_px']} px · {x['nguon']}", "EXP-044 soi_px.json",
                code=f"soi_px.{v}") for v, x in s["video"].items()]
    rows += [
        _r("Tóm tắt 2 nguồn", "Hydro vs LineVue", "Hydro sợi ~35 px · C* nền 2–4 · cable 2 vân rối (coh 0,6) | LineVue sợi 55–70 px · C* nền 7–11",
           SC + "sc-20261112-20 (EXP-095)", code="cap.tom_tat"),
        _r("Loại cáp LineVue", "cáp A · B · C (bề rộng sợi)", "A 69 · B 56 · C 44 px · `_09` cáp A 71,2 px (SAM)", "REF-018 chuan_anh T1-04 · QĐ 328 M07", code="soi_px.loai"),
        _r("coh theo cáp (scratch)", "đặc tính đổi chiều theo cáp → không gộp", "C1 0,72 · C3 0,83 · C2 0,88 ngược chiều; gộp 0,60 do triệt tiêu",
           SC + "sc-20261114-02 (QĐ 298)", "CẦN ĐO THEO CÁP", "LONG_SCRATCH.coh"),
        _r("Ngưỡng chéo nguồn", "ngưỡng z không chuyển Hydro → LineVue", "deposit coh chéo 0,77 / 0,72 · cần hiệu chỉnh vài ảnh mỗi khách mới",
           SC + "sc-20261112-20 (EXP-095)", code="chuyen_nguon"),
    ]
    return rows


def v2_lop():
    m = yaml.safe_load((R / "ma_tran_chuan.yaml").read_text(encoding="utf-8"))
    d = yaml.safe_load((R / "defect_spec.yaml").read_text(encoding="utf-8"))
    rows = []
    for L in d["lop"]:
        rows.append(_r(L["node"], "định nghĩa · dấu hiệu", f"{L.get('dinh_nghia')} — {str(L.get('dau_hieu_duong') or '')[:160]}", "Sổ V3 sheet A", "ĐỊNH NGHĨA", f"lop.{L['node']}"))
        for c in m["cot"]:
            if c["node"] != L["node"]:
                continue
            tot = sorted(((k, o) for k, o in c["o"].items() if o.get("tach_nen")), key=lambda x: -x[1]["auc"])
            rows.append(_r(f"{L['node']} · {c['nguon']} (n {c['n_vet']})", "chỉ tiêu tách khỏi nền (AUC, chiều) — đủ 17 chỉ tiêu ở 0_MA_TRAN_CHUAN",
                           " · ".join(f"{k} {o['auc']:.2f}{o.get('chieu') or ''}" for k, o in tot) or "—", "EXP-095 (ma_tran_chuan.yaml)",
                           code=f"ma_tran.{L['node']}.{c['nguon']}"))
    return rows


def v3_cap(t):
    rows = []
    for k, v in t["lop_vs_lop"].items():
        nguon, a, b = k.split("|")
        rows.append(_r(f"{a} ↔ {b} · {nguon}", "chỉ tiêu phân biệt 2 lớp (AUC)", " · ".join(f"{x['ma']} {x['auc']:.2f} ({x['chieu']})" for x in v[:4]),
                       "EXP-095 thong_ke.json lop_vs_lop", code=f"cap_lop.{nguon}.{a}|{b}"))
    d = yaml.safe_load((R / "defect_spec.yaml").read_text(encoding="utf-8"))
    rows += [_r(f"{x['node']} — phân biệt", "dễ nhầm với lớp nào, tách bằng gì (V2)", x.get("phan_biet") or "—", "Sổ V3 A3_thang_muc (từ V2)", "NGƯỠNG TẠM", f"phan_biet.{x['node']}")
             for x in d.get("thang_muc") or []]
    rows += [
        _r("welded ↔ deposit · Hydro", "luật 2 điều kiện", "rộng vết AUC 0,76; coh ≤ 0,79 VÀ rộng > 0,85 sợi → deposit nhầm 4 / 37 (trước 10 / 37), welded bắt 7 / 17; ngưỡng chọn trên chính mẫu",
           SC + "sc-20261110-25 (EXP-075)", "MỘT PHẦN", "cap_lop.Hydro.deposit|welded strand"),
        _r("welded ↔ deposit · Hydro", "phá vân", "welded coh 0,67 vs deposit 0,94, AUC 0,90", "Sổ V3 WELDED_STRAND.coh", "ĐÃ ĐO", "WELDED_STRAND.coh"),
        _r("bent ↔ broken · Hydro", "góc so sợi", "bent ≈ 3° vs broken ≈ 13°, AUC 0,92 (15 vết) · nhưng SC-20261110-27: thêm đầu khe / sợi lòi vẫn chưa tách", "Sổ V3 BENT_STRAND.goc · " + SC + "sc-20261110-27", "MÂU THUẪN — kiểm lại", "BENT_STRAND.goc"),
        _r("crushed ↔ abrasion", "chưa đo cùng nguồn (crushed chỉ Hydro, abrasion chỉ LineVue)", "EXP-069: khác bộ, chỉ mô tả · RPT-046 V9: chưa kết luận",
           SC + "sc-20261110-23 (EXP-069)", "CHƯA ĐO ĐƯỢC", ""),
        _r("scratch · deposit · abrasion · LineVue", "cổng lớp DINOv2 + đặc tính, 345 box nhãn v5", "F1 scratch 0,85 · deposit 0,70 · abrasion 0,49; abrasion bị gọi scratch 17 / 63, deposit 13 / 63",
           "EXP-118 §13 · " + SC + "sc-20261114-18", "KHÔNG ĐẠT 0,70", "cong_lop"),
    ]
    return rows


def v4_vung():
    a = yaml.safe_load((R / "annotation_spec.yaml").read_text(encoding="utf-8"))
    rows = [_r(x["id"], x.get("ten"), x.get("nguong") or x.get("thong_so") or "", "Sổ V3 B2_quy_uoc_box", x.get("trang_thai") or "", f"quy_uoc.{x['id']}")
            for x in a.get("quy_uoc_box") or [] if x["id"] in ("T2-12", "T2-13", "T2-G1")]
    rows += [_r(x["id"], x["quy_uoc"], "", x["nguon"], "QUY ƯỚC", f"ref016.{x['id']}") for x in a.get("quy_uoc_ve_ref016") or [] if x["id"].startswith(("V8", "V2", "V3b"))]
    rows += [
        _r("EXP-072", "ngưỡng vùng li ti theo nhãn Andy", "KHÔNG có ngưỡng: thước vết tối đo 0 vết ở 3 / 5 ô vùng — vùng li ti = vạch SÁNG mảnh", SC + "sc-20261114-04", "KHÔNG ĐẠT"),
        _r("EXP-114", "vạch mảnh / tản hướng / giao cắt", "giao cắt AUC 0,87 nhưng máy bắt mép sợi, không bắt mạng vạch xước mảnh (0 đoạn lệch > 10°) → không đưa vào sổ", SC + "sc-20261114-06", "KHÔNG ĐẠT"),
        _r("EXP-115", "vùng li ti ở thang người", "phần A KHÔNG ĐẠT (sheet F: tập A 4 V → không ổn định); phần B chờ V4 pilot", "experiments/ALN-EXP-115_20261114_VUNG_LI_TI_THANG_NGUOI/README.md", "KHÔNG ĐẠT"),
        _r("EXP-116", "nhô lên / lõm xuống (bóng đổ)", "S yếu (Hydro 0,58 · LineVue 0,47); đúng thứ tự trên mẫu Andy", SC + "sc-20261114-08", "KHÔNG ĐẠT"),
        _r("EXP-117", "độ sâu hõm", "KHÔNG ĐẠT tập A", "experiments/ALN-EXP-117_20261114_DO_SAU_HOM/README.md", "KHÔNG ĐẠT"),
        _r("Ca trộn lớp (Andy, EXP-118)", "lỗi chồng / gần nhau", "chấm trắng trên nền deposit → tính hết là deposit · abrasion / scratch trên khu vực deposit nhóm A · bụi đen giữa dây không phải lỗi",
           "EXP-118 §11 / §12", "QUY ƯỚC ANDY"),
    ]
    return rows


def v5_box():
    a = yaml.safe_load((R / "annotation_spec.yaml").read_text(encoding="utf-8"))
    rows = [_r(x["id"], x["quy_uoc"], "", x["nguon"], "QUY ƯỚC", f"ref016.{x['id']}") for x in a.get("quy_uoc_ve_ref016") or []]
    rows += [_r(x["id"], x.get("ten"), x.get("nguong") or "", (x.get("thong_so") or "")[:200], x.get("trang_thai") or "", f"quy_uoc.{x['id']}") for x in a.get("quy_uoc_box") or []]
    rows.append(_r("V4 / EXP-113", "quy chuẩn vẽ box chính thức", "spec v0.1 — chờ V4 pilot 2 lượt (T01 / T02)", "experiments/ALN-EXP-113_20261113_EXP_A_QUY_CHUAN_VE_BOX/README.md", "CHỜ V4"))
    return rows


def v6_other():
    d = yaml.safe_load((R / "defect_spec.yaml").read_text(encoding="utf-8"))
    o = next((L for L in d["lop"] if L["node"] == "OTHER"), {})
    rows = [_r("OTHER — định nghĩa", "gom gì", str(o.get("dinh_nghia") or ""), "Sổ V3 sheet A", "ĐỊNH NGHĨA", "lop.OTHER")]
    rows += [_r(f"{L['node']} — âm", "không phải lớp này khi …", str(L.get("dinh_nghia_am") or ""), "Sổ V3 sheet A dinh_nghia_am", "ĐỊNH NGHĨA", f"am.{L['node']}") for L in d["lop"] if L["node"] != "OTHER"]
    rows += [_r(x["id"], x.get("ten"), x.get("nguong") or "", "Sổ V3 A4_khong_loi_sat_nguong", x.get("trang_thai") or "", f"khong_loi.{x['id']}") for x in d.get("khong_loi_sat_nguong") or []]
    rows += [
        _r("Cờ khong_thay_vet · moc_bui (EXP-081)", "gắn cờ rác, không xoá", "pilot: khong_thay_vet 17 / 17 là rác · moc_bui 13 / 14 là rác", SC + "sc-20261111-09", "ĐÃ ĐO (tín hiệu)", "co.khong_thay_vet|moc_bui"),
        _r("Lọc tương phản (EXP-079 v2, T2-L1)", "box máy đúng ↔ sai", "tương phản p95 < 0,33 → Q4 thao tác −0,30 / ảnh, R tâm −0,006", SC + "sc-20261111-04", "ĐÃ ĐO", "T2-L1"),
        _r("Mốc / bụi ↔ deposit", "dạng + cỡ", "mốc / bụi = chấm / vạch mảnh rộng ~3 px; deposit = mảng ~⅓ sợi; rõ + diện tích ≥ 0,014 sợi² → deposit; 0,01–0,03 → người xem",
           "sổ cái (27 deposit vs 18 mốc Andy chấm) · Sổ V3 DEPOSIT.dien_tich_toi", "NGƯỠNG TẠM", "DEPOSIT.dien_tich_toi"),
        _r("Mốc (QĐ 231)", "2 ảnh LineVue 'deposit' là mốc", "4 box", SC + "sc-20261110-29", "QĐ"),
        _r("Sủi bọt (QĐ 282)", "deposit D-f sủi bọt → OTHER (oxy hoá / rỗ)", "", SC + "sc-20261113-31", "QĐ"),
        _r("Khe / mép sợi (EXP-068)", "vết giả do khe / mép", "LineVue vết giả giảm 70 % sau lọc khe / mép (pixel v4)", SC + "sc-20261110-26", "MỘT PHẦN"),
        _r("Corrosion", "màu", "CHƯA (bão hoà +6,5 · đỏ +1,2 trên 2 chỗ)", "Sổ V3 CORROSION.C", "CHƯA ĐỦ MẪU", "CORROSION.C"),
        _r("Ích lợi OTHER", "dùng làm gì", "(1) mẫu âm để GPT / máy không khoanh loá · khe · bụi · mốc (2) cờ cho người, không xoá box (QĐ 286: OTHER = vùng âm, nghi lỗi → REVIEW)",
           "QĐ 286 · EXP-081", "HƯỚNG DÙNG"),
    ]
    return rows


def main():
    t = json.loads(T095.read_text(encoding="utf-8"))
    view = {"V1_cap_vat_lieu": ("Đặc trưng cáp / vật liệu theo nguồn, video, loại cáp", v1_cap(t)),
            "V2_dac_tinh_lop": ("Đặc tính từng lớp (8 lớp): định nghĩa + chỉ tiêu tách khỏi nền", v2_lop()),
            "V3_cap_lop_kho": ("Phân biệt 2 lớp ở ngưỡng khó (lớp ↔ lớp)", v3_cap(t)),
            "V4_vung_li_ti": ("Vùng li ti dày đặc · lỗi chồng / gần nhau", v4_vung()),
            "V5_quy_dinh_box": ("Quy định đếm lỗi / vẽ box (khoảng cách theo sợi)", v5_box()),
            "V6_other_am_co": ("OTHER · mẫu âm · cờ (bóng, loá, bụi, mốc, corrosion, khe)", v6_other())}
    d = {"ref": "ALN-REF-018 V3 — 6 bảng view (Andy Tin #1787)", "luat": "chỉ tổng hợp kết quả đã có; mỗi dòng có nguồn; code đọc qua autoline.spec_pack.view()",
         "view": {k: {"ten": ten, "dong": rows} for k, (ten, rows) in view.items()}}
    OUT.write_text(yaml.safe_dump(d, allow_unicode=True, sort_keys=False, width=200), encoding="utf-8")
    print("ghi", OUT.relative_to(ROOT), {k: len(v[1]) for k, v in view.items()})


if __name__ == "__main__":
    main()
