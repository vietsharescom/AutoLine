"""Bang Excel dataset duy nhat cua AutoLine: data/DATASET_TABLE.xlsx (TU SINH — khong sua tay; ngoai git).
Chep tu docs/records/reports/ALN-RPT-003_.../build_chia_du_lieu_xlsx.py (Andy tin #156 / #159), noi vao quy dinh kho luon moi
(AIMS_MANUAL §13.2 D5): `python scripts/data_table.py` goi script nay cung luot voi data/DATASET_TABLE.md.
Sheet 2 lay so tep / GB / trang thai kho TRUC TIEP tu manifest (data_table.scan) -> du lieu doi thi bang doi theo.
O 0_Tong_quan!B3 = sha256 noi dung DATASET_TABLE.md -> `data_table.py --check` bao "bang cu" khi lech.
  python scripts/dataset_xlsx.py [out.xlsx]      # mac dinh data/DATASET_TABLE.xlsx"""
import csv, importlib.util, json, re, sys
import yaml
from datetime import datetime
from pathlib import Path
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
from openpyxl.comments import Comment

ROOT = Path(__file__).resolve().parent.parent
OUT = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "data" / "DATASET_TABLE.xlsx"
_spec = importlib.util.spec_from_file_location("data_table", ROOT / "scripts" / "data_table.py")
dt = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(dt)
KHO = dt.scan(ROOT)
KHO_BY_ID = {r["id"]: r for r in KHO["datasets"]}
KHO_SHA = dt.body_sha(dt.render(KHO))
BN = KHO.get("bo_nhan") or {}
BN_TOM = ("Bộ nhãn: " + " · ".join(f"{b['ten']} {b.get('so_anh', '?')} ảnh" + (f" / {b['so_box']} box" if b.get("so_box") is not None else " (chưa vẽ)")
                                    for b in BN.get("bo", [])) + " — sheet 9." if BN.get("bo") else "Chưa có box nào.")


def _luot_ten(v):                                   # ten luot quay (old_old_video_1_k_… · new_old_video_1_2024…) -> ten EXP-010 (old_video_1)
    m = re.search(r"old_video_(\d+)", v)
    return f"old_video_{m.group(1)}" if m else v


BN_LUOT = {}
for _b in BN.get("bo", []):
    _d = BN_LUOT.setdefault(_b["id"], {})
    for _k, _n in (_b.get("luot") or {}).items():
        _d[_luot_ten(_k)] = _d.get(_luot_ten(_k), 0) + _n
E10 = ROOT / "experiments/ALN-EXP-010_20261029_GROUP_EDA/results"
sens = json.load(open(E10 / "split_sensitivity.json", encoding="utf-8"))
HYLOCK = json.load(open(ROOT / "projects/autoline/split/split_hydro_lock.json", encoding="utf-8"))   # FID-001 tệp chia KHOÁ (thay mô phỏng EXP-010)
FOLD_KHOA = {g: x["fold"] for x in HYLOCK["fold_cum"] for g in x["nhom"]}
# QĐ 153 (Andy "A", 2026-11-06): LineVue chia theo TRỌN video — FID-002 v0.5 → V3.1 (QĐ 327 / 328 / 329, 15/11): vai trò + tiếp xúc đọc từ kết quả máy
V31 = ROOT / "docs/records/reports/ALN-RPT-046_20261113_KE_HOACH_TRIEN_KHAI_SAU_TU_VAN_CONS066/V3_KIEM_KE/V3_1"
def _csv(p):
    return list(csv.DictReader(open(p, encoding="utf-8"))) if p.exists() else []
def _k(v):                                           # tên video EXP-010 / manifest → khoá chung (inspection_09 · old_video_1 · old_defect)
    v = v.replace("new_", "").replace("old_old_", "old_")
    return "old_defect" if "defect" in v else ("_".join(v.split("_")[:3]) if v.startswith("old_video") else v)
VIDEO_MA = {_k(r): m for r, m in (yaml.safe_load(open(ROOT / "configs/gold_registry.yaml", encoding="utf-8")).get("video_ma_tap") or {}).items()}   # QĐ 359
M06 = {_k(r["video"]): r for r in _csv(V31 / "m06_lich_su_dung.csv")}
M04A = {_k(r["video"]): r for r in _csv(V31 / "m04a_luot_quay.csv")}
SOI_V = {_k(v): x for v, x in json.load(open(ROOT / "experiments/ALN-EXP-044_20261107_BE_RONG_SOI_LUAT_GOP_VET_DAI/soi_px.json", encoding="utf-8"))["video"].items()}
M07 = json.load(open(V31 / "m07_tom_tat.json", encoding="utf-8")) if (V31 / "m07_tom_tat.json").exists() else {}
LOAI_CAP = {"old_video_1": "C", "old_video_2": "B", "old_video_3": "B", "old_video_4": "B", "old_defect": "?"}
LUOT_NHOM = {"old_video_2": "buổi 17/06/2024 (v2 → v3 cách ~28 s)", "old_video_3": "buổi 17/06/2024 (v2 → v3 cách ~28 s)", "old_video_4": "buổi 17/06/2024"}
def soi_cap(k):
    if k in M07:
        sam, pix = (M07[k].get("soi_sam") or [None])[0], (M07[k].get("soi_pixel") or [None])[0]
        txt = f"{sam} px (mask SAM)" if sam else f"{pix} px pixel ≈ {round(pix * 1.07, 1)} chỉnh (PROVISIONAL)"
        return txt, "A" if sam else "A (PROVISIONAL)"
    s = (SOI_V.get(k) or {}).get("soi_px")
    return (f"{s} px" if s else "—"), LOAI_CAP.get(k, "A")
CHIA_LV = {"new_inspection_09": ("EF-LV-p09 — tập đo công pilot (tên cũ EFFORT_PILOT / 'gold _09') — pilot đo công có tiếp xúc (1 ảnh f72 đã loại); KHÔNG là số bàn giao (QĐ 327)", "effort"),
           "new_inspection_14": ("TG-LV-v1 — Test Gold v1 có hạn chế (tên cũ GOLD_V1_LIMITED / 'test _14' / 'Gold v1', QĐ 352), prior_exposure MEASURED (xếp nhóm + EXP-065 đo 94 ảnh + T1-15 thử 10 ảnh); chạy thử chấm, KHÔNG là bằng chứng good enough cuối (QĐ 327 / 328)", "gold_v1")}
C39 = ROOT / "runs/ALN-189/danh_sach_khoa.json"
C39_INFO = json.load(open(C39, encoding="utf-8")) if C39.exists() else None
CLASSES = ["spaced strand", "deposit", "broken strand", "crushed", "long scratch", "welded strand", "bent strand"]

F = "Arial"
H = Font(name=F, bold=True, color="FFFFFF", size=10)
HF = PatternFill("solid", fgColor="2F5D50")
TITLE = Font(name=F, bold=True, size=13)
B = Font(name=F, size=10)
BB = Font(name=F, size=10, bold=True)
NOTE = Font(name=F, size=9, italic=True, color="555555")
BLUE = Font(name=F, size=10, color="0000FF")
thin = Side(style="thin", color="BBBBBB")
BOX = Border(left=thin, right=thin, top=thin, bottom=thin)
ST = {"ĐÃ CHỐT": "C6E0B4", "ĐỀ XUẤT": "FFE699", "CHỜ ANDY": "F8CBAD", "MÔ PHỎNG": "DDEBF7", "CHƯA ĐO": "E7E6E6", "KHÔNG DÙNG": "D9D9D9"}
WRAP = Alignment(wrap_text=True, vertical="top")

wb = Workbook()


def sheet(name, title, sub=None):
    ws = wb.create_sheet(name)
    ws["A1"] = title; ws["A1"].font = TITLE
    if sub:
        ws["A2"] = sub; ws["A2"].font = NOTE
    ws.sheet_view.showGridLines = False
    return ws


def table(ws, r0, headers, rows, widths=None, status_col=None, blue_cols=()):
    for j, h in enumerate(headers, 1):
        c = ws.cell(r0, j, h); c.font = H; c.fill = HF; c.alignment = Alignment(wrap_text=True, vertical="center"); c.border = BOX
    for i, row in enumerate(rows, 1):
        for j, v in enumerate(row, 1):
            c = ws.cell(r0 + i, j, v); c.border = BOX; c.alignment = WRAP
            c.font = BLUE if (j in blue_cols and not (isinstance(v, str) and v.startswith("="))) else B
            if status_col and j == status_col and v in ST:
                c.fill = PatternFill("solid", fgColor=ST[v])
    if widths:
        for j, w in enumerate(widths, 1):
            ws.column_dimensions[get_column_letter(j)].width = w
    ws.freeze_panes = ws.cell(r0 + 1, 1)
    return r0 + len(rows)


# ---------- 0. Tổng quan ----------
ws = wb.active; ws.title = "0_Tong_quan"
ws["A1"] = "AutoLine — Chia dữ liệu theo mục đích sử dụng"; ws["A1"].font = TITLE
ws["A2"] = (f"TỰ SINH {datetime.now().isoformat(timespec='seconds')} bằng `python scripts/data_table.py` (→ scripts/dataset_xlsx.py) — KHÔNG sửa tay; "
            "dữ liệu đổi → sinh lại cùng lượt (AIMS_MANUAL §13.2 D5). Chỉ đọc kết quả đã có; KHÔNG chạy chia mới. "
            f"Hydro: chia KHOÁ theo vết / cụm (FID-001, split_hydro_lock.json sha {HYLOCK['sha256'][:8]}…, 5 fold, QĐ 25). "
            "LineVue: chia theo TRỌN VIDEO (QĐ 153) → vai trò V3.1 (QĐ 327 / 328): DEV 15 video · TG-LV-v1 (_14, Test Gold có hạn chế) · EF-LV-p09 (_09, pilot đo công) · TG-LV-v2 = video mới (T45) · mã tập QĐ 352: TR · VA · CA · EF · TG (chỉ TG là Gold) · RP · LG."); ws["A2"].font = NOTE
ws["A3"] = "sha256 kho (DATASET_TABLE.md)"; ws["A3"].font = NOTE
ws["B3"] = KHO_SHA; ws["B3"].font = NOTE
rows = [
    ("1_Muc_dich", "Định nghĩa từng mục đích sử dụng: dùng làm gì, có được train không, luật cứng, nguồn quyết định"),
    ("2_Dataset_x_Muc_dich", "9 bộ đã nhập + 2 chưa có: bộ nào dùng cho mục đích nào, trạng thái"),
    ("3_Hydro_theo_lop", "Hydro: số nhóm vết theo lớp — 5-fold theo cụm, không holdout (QĐ 25) · bỏ 1 cáp (chỉ số phụ)"),
    ("4_Hydro_theo_fold", "Hydro: từng fold 5-fold — nhóm chấm, box chấm, box / khung sạch train bị bỏ vì vùng đệm ±15 (không holdout — QĐ 25)"),
    ("5_Hydro_phuong_an", "Hydro: so phương án A / B / C / D + ý kiến Copilot · Grok · GPT (CONS-009) + trạng thái"),
    ("6_Hydro_tung_nhom", "Hydro: 193 nhóm vết, mỗi nhóm 1 dòng — cáp, lớp, box, khung, video, cụm, vai trò mô phỏng"),
    ("7_LineVue_theo_video", "LineVue (khách): 18 nhóm video — ảnh, anomaly / good, vai trò V3.1 + tiếp xúc + bề rộng sợi + lượt quay (QĐ 327–329)"),
    ("8_Cho_Andy_quyet", "Các quyết định còn mở về chia dữ liệu"),
    ("9_LineVue_bo_nhan", "LineVue: bộ nhãn Andy vẽ (pilot T11 · E2 · gold E3 · Q4 · L01) — ảnh / box / lớp / lượt quay / phần chia QĐ 153 + KIỂM RÒ theo cụm khung (QĐ 114)"),
    ("10_Bien_dong", "Biến động dữ liệu + cách chia gần nhất (ALN-176 · QĐ 152 · QĐ 153 · CA-033 · số đo gần trùng 05/11)"),
    ("11_Ket_qua_cu", "Kết quả cũ: dự đoán máy (GPT / RF) đã có người chấm từng box + bảng chéo người × máy — TRA TRƯỚC KHI đề xuất chạy / tiêu tiền mới (QĐ 338)"),
]
table(ws, 4, ["Sheet", "Nội dung"], rows, [26, 110])
r = 4 + len(rows) + 2
ws.cell(r, 1, "Chú giải trạng thái").font = BB
for i, (k, col) in enumerate(ST.items(), 1):
    c = ws.cell(r + i, 1, k); c.fill = PatternFill("solid", fgColor=col); c.font = B; c.border = BOX
    ws.cell(r + i, 2, {"ĐÃ CHỐT": "Andy đã duyệt (QĐ / FID APPROVED)",
                       "ĐỀ XUẤT": "Claude / tư vấn đề xuất, chưa duyệt",
                       "CHỜ ANDY": "cần Andy quyết",
                       "MÔ PHỎNG": "số từ mô phỏng trên nhãn (EXP-010), chưa phải tệp chia khoá",
                       "CHƯA ĐO": "chưa có số",
                       "KHÔNG DÙNG": "không dùng cho mục đích này"}[k]).font = B
r += len(ST) + 2
ws.cell(r, 1, "Chữ xanh = số nhập tay từ nguồn (V0); chữ đen = công thức.").font = NOTE
ws.cell(r + 1, 1, "Nguồn: experiments/ALN-EXP-010_20261029_GROUP_EDA/results/ (split_sensitivity.json, group_summary.csv, linevue_cluster_gap.csv) · data/DATASET_TABLE.md · ALN-RPT-003 v0.2 · ALN-FID-000 v0.4 · ALN-FID-001 v0.1 · ALN-CONS-009 + Andy_Note (Copilot / Grok / GPT).").font = NOTE

# ---------- 1. Mục đích ----------
ws = sheet("1_Muc_dich", "Mục đích sử dụng dữ liệu — định nghĩa", "Gold không bao giờ train (slide James). Mọi lệnh train / chấm chỉ đọc tệp chia khoá (SRS-CS-003).")
rows = [
    ("Định nghĩa lớp", "Chuẩn 7 lớp + mức (bảng S1 Hydro, ảnh mẫu lớp)", "—", "Hydro", "ĐÃ CHỐT", "QĐ 2 / 18 · RPT-003 §1"),
    ("Train", "Nhãn đã kiểm đưa vào học", "CÓ", "Hydro (phần train mỗi fold) · LineVue nhãn Stage 1 · bộ phụ sau vẽ lại", "ĐÃ CHỐT", "SRS-DATA-013 · kiến trúc luật 2"),
    ("Hiệu chỉnh (calibration / validation)", "Chọn cấu hình, checkpoint, ngưỡng confidence. KHÔNG chọn trên phần chấm hay gold", "KHÔNG (ở lượt đó)", "Hydro: tách 1 fold trong 4 fold train khi cần (đề xuất 3 / 1 / 1) · LineVue: E3 20 + Q4 30 = kiểm nội bộ (dev, cùng video train — QĐ 153)", "CHỜ ANDY", "FID-000 §3.4 · CONS-009 Q5"),
    ("Phần chấm k-fold (phát triển)", "Giữ / bỏ model, so 2 ứng viên, kết luận theo lớp; mỗi nhóm chấm đúng 1 lần", "KHÔNG (ở lượt chấm nó)", "Hydro 5-fold theo cụm chung khung", "ĐÃ CHỐT", "QĐ 15 / 22 · EXP-010 R3"),
    ("Holdout Hydro", "BỎ (QĐ 25, phương án B): không tách holdout Hydro; mọi nhóm Hydro vào 5-fold, mỗi nhóm chấm đúng 1 lần. Số cuối 'sạch' = gold khách (cổng)", "—", "không có — dataset ít, holdout không có ý nghĩa (Andy Tin #183): 20 % làm 6 / 7 lớp còn 3–7 nhóm", "KHÔNG DÙNG", "QĐ 25 (thay QĐ 22 B2) · CONS-009 Q1"),
    ("Test Gold LineVue + tập đo công", "Test Gold = nghiệm thu good enough (ô 28a → 35), 1 lần / phiên bản đóng băng, không train / tune; tập đo công = đo giây / thao tác người (ô 04 → 34)", "KHÔNG BAO GIỜ", "Test Gold v1 có hạn chế: trọn video new_inspection_14 (GOLD_V1_LIMITED, prior_exposure MEASURED — chạy thử chấm, không là bằng chứng cuối) · pilot đo công: new_inspection_09 (EFFORT_PILOT) · Gold v2 = video mới (T45)", "ĐÃ CHỐT", "QĐ 153 → QĐ 154 (không vẽ gold _09) → QĐ 327 / 328 (V3.1) · CONS-075 B3"),
    ("Đánh giá lớp mới (cold start)", "Chỉ đánh giá khả năng nhận lớp mới, không train", "KHÔNG", "kinectrics_general_sector2 (ALN-DS-009)", "ĐÃ CHỐT", "RPT-003 §3 · Y-15"),
    ("Kho gộp model nền vN", "Tập train có phiên bản cho model nền (Stage 2)", "CÓ", "v1 Hydro train · v2 + LineVue · v3 + bộ phụ vẽ lại · v4 + Wire Rope", "ĐỀ XUẤT", "SRS-DATA-011 · RPT-003 §6"),
    ("Kiểm tụt (regression)", "Phát hiện model mới kém hơn trên miền nguồn", "KHÔNG", "Hydro phần chấm 5-fold (không holdout — QĐ 25)", "ĐỀ XUẤT", "FID-000 §3.1 · QĐ 25"),
    ("Tham khảo", "Chỉ xem / so, không train, không chấm", "KHÔNG", "andytest · OVERHEAT_CERT (dòng H = sổ bất đồng)", "ĐÃ CHỐT", "RPT-003 §3"),
]
table(ws, 4, ["Mục đích", "Dùng làm gì", "Được train?", "Dữ liệu dùng", "Trạng thái", "Nguồn quyết định"], rows, [30, 48, 16, 62, 13, 28], status_col=5)

# ---------- 2. Dataset × Mục đích ----------
ws = sheet("2_Dataset_x_Muc_dich", "Bộ dữ liệu × mục đích sử dụng",
           "Tệp / GB / usage / Kho = đọc trực tiếp configs/data_sources.yaml + manifest_sha256.json, so với đĩa lúc sinh (data_table.scan). ✓ = dùng · ✗ = không · ? = chưa quyết.")
hdr = ["Thẻ", "Bộ", "Tệp", "GB", "usage hôm nay", "Định nghĩa lớp", "Train", "Hiệu chỉnh", "Phần chấm k-fold", "Holdout (Hydro: bỏ — QĐ 25)", "Gold khách (cổng)", "Đánh giá lớp mới", "Kho gộp", "Trạng thái", "Ghi chú", "Kho (so đĩa)"]
rows = [
    ("ALN-DS-002", "[TR-HY] Hydro CableInspect-AD (fold ở fold_id, không phải mã tập — QĐ 353)", 4806, 12.98, "define_class, reference", "✓", "✓ phần train", "? cách tạo", "✓ 5-fold (mọi nhóm)", "✗ bỏ (QĐ 25)", "✗ (miền nguồn)", "✗", "✓ v1", "ĐÃ CHỐT", "4.798 khung · 193 vết · 236 cặp (vết, lớp) · 3.864 box · 18 video = 3 cáp × mặt A / B × 3 lượt. Chia KHOÁ theo 114 cụm vết (FID-001). Hở: khung trơn khác lượt (R08, đo 05/11: A01 ↔ A02 90 % gần trùng)"),
    ("ALN-DS-003", "LineVue (khách) — mã theo video (sheet 7)", 2241, 1.05, "reference", "✗", "✓ 15 video (1.782 ảnh) + 36 ảnh old_defect (QĐ 152)", "E3 · Q4 (kiểm nội bộ)", "—", "✓ Test Gold v1 có hạn chế _14 (226, 1 lần / phiên bản)", "_09 = pilot đo công (194), không phải gold", "✗", "✓ v2", "ĐÃ CHỐT", BN_TOM + " Chia theo trọn video (QĐ 153). Thư mục good / anomaly của khách không phải đáp án (SRS-DATA-014)."),
    ("ALN-DS-010", "LineVue ảnh cắt (bộ exp118_cong_lop)", 120, 0.02, "train", "✗", "✓ trong bộ exp118_cong_lop (trừ 7 ảnh loai_khoi_train)", "✗", "—", "✗", "✗", "✗", "✓ v2", "ĐÃ CHỐT", "QĐ 350 (ALN-331, Andy Tin #1879): 122 mã ảnh cắt từ ảnh LineVue ALN-DS-003, box vòng 1–3 RF-DETR + lớp Andy, toạ độ theo ảnh cắt; trước nằm ở Andy1011/. 122 mã = 120 tệp (X068 = X084 · X080 = X087 cùng byte — chia tập theo video của ảnh gốc, như ALN-DS-003)"),
    ("ALN-DS-004", "DS-005 transmission-line", 1190, 0.03, "reference", "✗", "✓ sau vẽ lại", "✗", "✗", "✗", "✗", "✗", "✓ v3", "ĐỀ XUẤT", "1 lớp Defect, vẽ lại theo chuẩn Hydro (SRS-DATA-007)"),
    ("ALN-DS-005", "DS-006 high-voltage lines", 1283, 0.07, "reference", "✗", "✓ nếu thấy vết", "✗", "✗", "✗", "✗", "✗", "✓ v3", "ĐỀ XUẤT", "nhãn cấp ảnh Stains / Cracks"),
    ("ALN-DS-006", "OVERHEAT_CERT", 35, 0.02, "reference", "tham khảo", "✗", "✗", "✗", "✗", "✗", "✗", "✗", "ĐÃ CHỐT", "chỉ 56 dòng H = sổ bất đồng với nhãn Hydro"),
    ("ALN-DS-007", "Wire Rope", 16529, 1.07, "reference", "✗", "✓ trọng số thấp (tuỳ chọn)", "✗", "✗", "✗", "✗", "✗", "✓ v4", "ĐỀ XUẤT", "cáp thép, 6 lớp khác Hydro"),
    ("ALN-DS-008", "araz (drone)", 3963, 0.18, "reference", "✗", "? qua EXP", "✗", "✗", "✗", "✗", "✗", "? ứng viên", "CHỜ ANDY", "licence chưa đọc (V3)"),
    ("ALN-DS-009", "kinectrics_general_sector2", 2527, 0.21, "eval_only", "✗", "✗ KHÔNG", "✗", "✗", "✗", "✗", "✓ EXP-009", "✗", "ĐÃ CHỐT", "ống — chỉ đánh giá lớp mới"),
    ("ALN-DS-001", "andytest", 43, 0.00, "reference", "✗", "✗", "✗", "✗", "✗", "✗", "✗", "✗", "ĐÃ CHỐT", "chỉ tham khảo"),
    ("—", "DS-003 RF100 · DS-004 cable-damage-algo", None, None, "chưa nhập", "✗", "✓ sau quy đổi", "✗", "✗", "✗", "✗", "✗", "✓ v3", "CHỜ ANDY", "không còn trên máy — tải lại Roboflow"),
    ("—", "DS-007 MPCD drone", None, None, "không tìm thấy", "✗", "?", "✗", "✗", "✗", "✗", "✗", "?", "CHƯA ĐO", "OPN-05"),
]
def _kho(row):                                   # so tep / GB / usage / trang thai lay tu manifest, khong ghi cung
    k = KHO_BY_ID.get(row[0])
    if k is None:
        return row + ("—",)
    gb = None if k["bytes"] is None else round(k["bytes"] / 1e9, 2)
    return (row[0], row[1], k["so_tep"], gb, ", ".join(k["usage"] or []) or row[4]) + row[5:] + (dt._state(k),)
rows = [_kho(r) for r in rows]
moi = sorted(set(KHO_BY_ID) - {r[0] for r in rows})          # bo moi trong data_sources.yaml chua co dong muc dich
rows += [(i, KHO_BY_ID[i]["ten"], KHO_BY_ID[i]["so_tep"], None if KHO_BY_ID[i]["bytes"] is None else round(KHO_BY_ID[i]["bytes"] / 1e9, 2),
          ", ".join(KHO_BY_ID[i]["usage"] or []), "?", "?", "?", "?", "?", "?", "?", "?", "CHỜ ANDY",
          "BỘ MỚI trong data_sources.yaml — chưa xếp mục đích (thêm dòng vào scripts/dataset_xlsx.py)", dt._state(KHO_BY_ID[i])) for i in moi]
last = table(ws, 4, hdr, rows, [11, 30, 9, 7, 20, 11, 18, 12, 14, 13, 18, 13, 10, 12, 52, 26], status_col=14, blue_cols=(3, 4))
for rr in range(5, last + 1):
    v = str(ws.cell(rr, 16).value or "")
    if v[:1] in "✅❌⚪":
        ws.cell(rr, 16).fill = PatternFill("solid", fgColor={"✅": "C6E0B4", "❌": "F8CBAD", "⚪": "E7E6E6"}[v[:1]])
n_nhap = sum(1 for r in KHO["datasets"])
ws.cell(last + 1, 2, f"Tổng ({n_nhap} bộ trong data_sources.yaml)").font = BB
ws.cell(last + 1, 3, f"=SUM(C5:C{last})").font = BB
ws.cell(last + 1, 4, f"=SUM(D5:D{last})").font = BB
ws.cell(last + 1, 4).number_format = "0.00"
tot_t = sum(r["so_tep"] or 0 for r in KHO["datasets"]); tot_b = sum(r["bytes"] or 0 for r in KHO["datasets"])
bd = dt.issues(KHO)
ws.cell(last + 2, 2, f"Đối chiếu DATASET_TABLE.md lúc sinh: {tot_t:,}".replace(",", ".") + f" tệp · {tot_b / 1e9:.2f}".replace(".", ",") + f" GB · {len(bd)} biến động"
        + (" — " + "; ".join(bd) if bd else "")).font = NOTE
for rr in range(5, last + 1):
    ws.cell(rr, 3).number_format = "#,##0"; ws.cell(rr, 4).number_format = "0.00"

# ---------- 3. Hydro theo lớp ----------
ws = sheet("3_Hydro_theo_lop", "Hydro — số NHÓM vết theo lớp: 5-fold theo cụm, KHÔNG holdout (QĐ 25) — min / max fold theo TỆP KHOÁ",
           "Đơn vị = nhóm (cáp, anomaly_id); 1 nhóm nhiều lớp đếm ở mỗi lớp. Cả 193 nhóm vào 5-fold theo 114 cụm chung khung, mỗi nhóm chấm đúng 1 lần (QĐ 25). Fold min / max = split_hydro_lock.json (FID-001); KTC + bỏ cáp = mô phỏng EXP-010.")
folds = sens["kfold"]["fold"]
loco = sens["giu_1_cap"]
ci_pool = sens["kfold"]["ktc_gop_theo_lop"]
hdr = ["Lớp", "Tổng nhóm", "Fold chấm: min", "Fold chấm: max", "5-fold gộp (mỗi nhóm chấm 1 lần)", "KTC ± (gộp, recall 0,7)",
       "Bỏ cáp 1: nhóm chấm", "Bỏ cáp 2: nhóm chấm", "Bỏ cáp 3: nhóm chấm", "≥ 30 nhóm? (cổng theo lớp, QĐ 11)"]
tot = sens["kfold"]["nhom_cham_gop_theo_lop"]
rows = []
for i, c in enumerate(CLASSES):
    r = 5 + i
    fv = HYLOCK["bang_lop"][c]                                  # tệp khoá thật (không dùng mô phỏng)
    rows.append((c, tot[c], min(fv), max(fv), tot[c], ci_pool[c],
                 loco[0]["nhom_cham_theo_lop"][c], loco[1]["nhom_cham_theo_lop"][c], loco[2]["nhom_cham_theo_lop"][c],
                 f'=IF(B{r}>=30,"đủ","CHƯA ĐỦ")'))
last = table(ws, 4, hdr, rows, [16, 10, 10, 10, 14, 12, 11, 11, 11, 14], blue_cols=(2, 3, 4, 5, 6, 7, 8, 9))
for rr in range(5, last + 1):
    ws.cell(rr, 6).number_format = "0.000"
ws.cell(last + 1, 1, "Tổng nhóm (thật)").font = BB
ws.cell(last + 1, 2, 193).font = BLUE
for j, v in zip((7, 8, 9), (l["nhom_cham"] for l in loco)):
    ws.cell(last + 1, j, v).font = BLUE
ws.cell(last + 2, 1, "Cộng theo lớp (cặp nhóm–lớp)").font = BB
for j in (2, 5, 7, 8, 9):
    col = get_column_letter(j)
    ws.cell(last + 2, j, f"=SUM({col}5:{col}{last})").font = BB
ws.cell(last + 3, 1, "Dòng 'Tổng nhóm' = 193 nhóm thật; dòng 'Cộng theo lớp' = 236 cặp (nhóm, lớp) vì 37 nhóm có ≥ 2 lớp.").font = NOTE
ws.cell(last + 4, 1, "KTC ± = nửa độ rộng Wilson 95 % giả định recall 0,7 (EXP-010 S7) — minh hoạ cỡ mẫu, không phải kết quả model. Lý do bỏ holdout: sổ cái SC-20261030-01 / -05.").font = NOTE

# ---------- 4. Hydro theo fold ----------
ws = sheet("4_Hydro_theo_fold", "Hydro — từng phần chấm 5-fold (MÔ PHỎNG EXP-010, seed 20261029; không holdout — QĐ 25)",
           "Box / khung sạch train bị bỏ = khung train nằm trong ±15 khung gốc (cùng video) quanh nhóm chấm. ±15 khung gốc = ±5 ảnh ở 16 video, ±15 ảnh ở C01_A03 / C01_B03 (V0 2026-10-30).")
hdr = ["Phương án / fold", "Nhóm chấm", "Box chấm"] + CLASSES + ["Box train bỏ (vùng đệm)", "Khung có box train bỏ", "Khung sạch train bỏ", "Khung dùng chung train ↔ chấm", "Lớp < 10 nhóm (R2)"]
def frow(x, name=None):
    return ([name or x["phuong_an"], x["nhom_cham"], x["box_cham"]] + [x["nhom_cham_theo_lop"][c] for c in CLASSES] +
            [x["train_bo_vung_dem"]["box"], x["train_bo_vung_dem"]["khung"], x["train_bo_vung_dem"]["khung_sach"], x["khung_dung_chung_train_cham"], len(x["lop_R2_khong_ket_luan"])])
rows = [frow(f, f"5-fold: {f['phuong_an']}") for f in folds]
last = table(ws, 4, hdr, rows, [26, 10, 10] + [11] * 7 + [13, 13, 13, 13, 11], blue_cols=tuple(range(2, 16)))
ws.cell(last + 1, 1, "Cộng 5 fold").font = BB
for j in range(2, 14):
    col = get_column_letter(j); ws.cell(last + 1, j, f"=SUM({col}5:{col}{last})").font = BB
ws.cell(last + 2, 1, "Trung bình / fold").font = BB
for j in (11, 12, 13):
    col = get_column_letter(j); ws.cell(last + 2, j, f"=AVERAGE({col}5:{col}{last})").font = BB; ws.cell(last + 2, j).number_format = "0"
r2 = last + 4
ws.cell(r2 - 1, 1, "Báo thêm: giữ 1 cáp làm phần chấm (chỉ số phụ, không làm chia chính)").font = BB
rows = [frow(l) for l in loco]
table(ws, r2, hdr, rows, blue_cols=tuple(range(2, 16)))
ws.freeze_panes = "A5"
ws.cell(r2 + len(rows) + 1, 1, "Kiểm: 'Cộng 5 fold' cột Nhóm chấm phải = 193 (mỗi nhóm chấm đúng 1 lần); box chấm phải = 3.864.").font = NOTE

# ---------- 5. Phương án ----------
ws = sheet("5_Hydro_phuong_an", "Hydro — phương án chia + ý kiến tư vấn (CONS-009)", "ĐÃ CHỌN B — không holdout Hydro (QĐ 25, Andy Tin #183). Còn mở: tập hiệu chỉnh · vùng đệm · khung sạch · seed (ALN-026 / 027). Tổng hợp chính thức ở CONS-010.")
rows = [
    ("A — FID-001 v0.1", "Holdout ~20 % cụm khoá + 5-fold trên 80 % còn lại; hiệu chỉnh = fold kế tiếp; vùng đệm ±15 khung gốc", "~154 nhóm phát triển (193 − 39); lớp hiếm còn 12–14 nhóm", "Phản đối 20 %", "Phản đối 20 %", "Phản đối", "KHÔNG DÙNG"),
    ("B — không holdout Hydro", "5-fold theo cụm trên cả 193 nhóm, mỗi nhóm chấm 1 lần; số cuối 'sạch' = gold khách", "193 nhóm phát triển", "Chọn (+ holdout 5–10 % kiểm tụt)", "Chọn", "Chọn", "ĐÃ CHỐT"),
    ("C — holdout nhỏ", "Holdout ~10 % (≥ 2 nhóm / lớp) + 5-fold phần còn lại", "~174 nhóm (V3, chưa mô phỏng)", "Chấp nhận 5–10 %", "Chấp nhận 10–12 %", "Không khuyến nghị", "KHÔNG DÙNG"),
    ("D — bỏ 1 cáp", "Chỉ là báo cáo thêm (stress test), không làm chia chính", "mỗi cáp thiếu 3–5 lớp ≥ 10 nhóm (R4 không đạt)", "—", "—", "Báo theo cáp", "KHÔNG DÙNG"),
    ("Vùng đệm", "±15 khung gốc quanh nhóm chấm, bỏ khỏi train", "tốn 204–254 box train / fold", "Giữ nếu bước 2 chứng minh", "Bỏ (lý do sai: Hydro không thu gọn khung)", "Tạm bỏ, thử lại", "CHỜ ANDY"),
    ("Tập hiệu chỉnh", "Fold kế tiếp (train 3 / hiệu chỉnh 1 / chấm 1)", "train chỉ 60 % dữ liệu phát triển", "OOF lồng nhau trong 4 fold train", "OOF tất cả fold (RÒ — không nhận)", "Tách bên trong 4 fold + train lại", "CHỜ ANDY"),
    ("Seed", "1 cách chia khoá", "—", "Lặp 5 seed", "1 chính + 2–3 seed đo độ ổn định", "1 chính + seed đo độ nhạy", "ĐỀ XUẤT"),
    ("Khung sạch", "Theo nhóm gần nhất cùng video", "2.159 khung sạch", "Đoạn liền", "Đoạn liền; đo khoảng cách trước", "Khối liền; khối lẫn vai trò → chặn", "CHƯA ĐO"),
]
table(ws, 4, ["Phương án / chủ đề", "Mô tả", "Hệ quả số liệu", "Copilot", "Grok", "GPT", "Trạng thái"], rows, [24, 52, 34, 28, 30, 30, 12], status_col=7)
ws.cell(14, 1, "Đã chọn B (QĐ 25). Còn: mô phỏng EXP-012 (CPU) vùng đệm × tập hiệu chỉnh × khung sạch × seed trên phương án B, rồi FID-001 v0.2 (ALN-027 → ALN-025).").font = NOTE

# ---------- 6. Hydro từng nhóm ----------
ws = sheet("6_Hydro_tung_nhom", "Hydro — 193 nhóm vết · fold = TỆP KHOÁ split_hydro_lock.json (FID-001); không holdout — QĐ 25", "Nguồn: EXP-010 results/group_summary.csv (box / khung / video / mã cụm) + fold từ tệp khoá. Lọc / sắp được (AutoFilter). Cột fold cũ (mô phỏng EXP-010) giữ ở cột M để đối chiếu.")
gs = list(csv.DictReader(open(E10 / "group_summary.csv", encoding="utf-8")))
hdr = ["Nhóm", "Cáp", "Lớp", "Số lớp", "Mức", "Box", "Khung", "Số video", "Video", "Mặt", "Mã cụm chung khung (EXP-010)", "Fold KHOÁ (0–4)", "Fold mô phỏng cũ (EXP-010)"]
rows = []
for g in gs:
    rows.append((g["nhom"], int(g["cap"]), g["lop"], int(g["so_lop"]), g["muc"], int(g["box"]), int(g["khung"]), int(g["so_video"]), g["video"], g["mat"],
                 int(g["cum_chung_khung"]), FOLD_KHOA.get(g["nhom"], "?"), int(g["fold"]) if g["fold"].isdigit() else g["fold"]))
last = table(ws, 4, hdr, rows, [12, 6, 34, 7, 14, 7, 7, 8, 30, 6, 12, 12, 14])
ws.auto_filter.ref = f"A4:M{last}"
ws.cell(last + 1, 1, "Cộng").font = BB
ws.cell(last + 1, 6, f"=SUM(F5:F{last})").font = BB
ws.cell(last + 1, 7, f"=SUM(G5:G{last})").font = BB
ws.cell(last + 2, 1, "Số nhóm").font = BB
ws.cell(last + 2, 2, f"=COUNTA(A5:A{last})").font = BB
ws.cell(last + 3, 1, "Kiểm: Box cộng phải = 3.864; số nhóm = 193. Cột Khung cộng = 3.290 cặp (nhóm, khung), không phải số khung riêng (2.639). 'Mã cụm' là mã số của cụm, không phải số vết trong cụm (ALN-REF-010 đề nghị e).").font = NOTE

# ---------- 7. LineVue ----------
ws = sheet("7_LineVue_theo_video", "LineVue (khách) — theo video + VAI TRÒ V3.1 (QĐ 327 / 328 / 329: DEV 15 video · Gold v1 có hạn chế _14 · pilot đo công _09)",
           "Số = V0 EXP-010 linevue_cluster_gap.csv. Vai trò / tiếp xúc / lượt quay / cáp đọc từ kết quả máy V3.1 (V3_KIEM_KE/V3_1: m06 · m04a · m07) — không ghi tay. "
           "Không còn tập độc lập sạch: CALIBRATION độc lập trống · Gold v2 + tập đo công sạch = video mới (T45). Cột cuối = số ảnh từng bộ nhãn Andy theo lượt quay — chi tiết sheet 9. Dữ liệu khách riêng.")
lv = list(csv.DictReader(open(E10 / "linevue_cluster_gap.csv", encoding="utf-8")))
hdr = ["Video", "Ảnh", "anomaly (cờ khách)", "good (cờ khách)", "Vai trò V3.1 (split_role)", "Trạng thái", "Ghi chú", "Phần chia",
       "prior_exposure (M06)", "Bề rộng sợi (M07 / EXP-044)", "Loại cáp", "Lượt quay (M04a)"] + [f"{b['ten']} (ảnh)" for b in BN.get("bo", [])]
rows = []
for x in sorted(lv, key=lambda x: -int(x["anh"])):
    v = x["video"]
    k = _k(v)
    if v in CHIA_LV:
        ro, phan = CHIA_LV[v]
    elif v == "old_defect_folder":
        n36 = len(C39_INFO["anh"]) if C39_INFO else "?"
        ro, phan = f"REFERENCE_ONLY — chỉ học / tham khảo: {n36} ảnh (bỏ 3 trùng byte), nguồn chưa rõ (QĐ 152 / 327)", "reference"
    elif k.startswith("old_video"):
        ro, phan = "DEV_REFERENCE · CALIBRATION_DEV — phát triển / hiệu chỉnh có ghi lịch sử; KHÔNG là CALIB độc lập (QĐ 327)", "dev"
    else:
        ro, phan = "DEV — phát triển (pilot · E2 · L01 · lô Stage 1); E3 = DEV_REGRESSION (so model ↔ model, không test cuối)", "dev"
    co_gold = any(BN_LUOT[b["id"]].get(v) for b in BN.get("bo", []) if b["vai_tro"] in ("gold", "validation"))
    if co_gold:
        ro += " · có ảnh E3: ảnh E3 + ảnh sát nó (≤ 30 khung) không train (QĐ 114)"
    # QĐ 352: mã tập thống nhất đứng đầu ô vai trò (không thêm cột để giữ công thức SUMIF)
    ma = VIDEO_MA.get(k)                       # QĐ 359: đọc registry gold_registry.yaml `video_ma_tap` (một nguồn), không đoán
    if not ma:
        raise SystemExit(f"[dataset_xlsx] video {v} (khoá {k}) chưa có trong gold_registry.yaml video_ma_tap")
    ro = f"[{ma}] " + ro
    sp, lc = soi_cap(k)
    m4 = M04A.get(k) or {}
    luot = LUOT_NHOM.get(k) or ((f"ghi {m4['bat_dau_ghi']}" if m4.get("bat_dau_ghi") else "bộ đếm khung riêng, tên không có ngày") if m4 else "—")
    rows.append((v, int(x["anh"]), int(x["anomaly"]), int(x["good"]), ro, "ĐÃ CHỐT", x["ghi_chu"], phan,
                 (M06.get(k) or {}).get("prior_exposure", "—"), sp, lc, luot) +
                tuple(BN_LUOT[b["id"]].get(v) or "" for b in BN.get("bo", [])))
nb = len(BN.get("bo", []))
last = table(ws, 4, hdr, rows, [22, 8, 12, 12, 56, 12, 26, 10, 34, 20, 12, 30] + [11] * nb, status_col=6,
             blue_cols=(2, 3, 4) + tuple(range(13, 13 + nb)))
ws.cell(last + 1, 1, "Tổng").font = BB
for j in (2, 3, 4) + tuple(range(13, 13 + nb)):
    col = get_column_letter(j); ws.cell(last + 1, j, f"=SUM({col}5:{col}{last})").font = BB
for k2, (ten, khoa) in enumerate((("DEV (15 video)", "dev"), ("Gold v1 có hạn chế _14", "gold_v1"), ("Pilot đo công _09", "effort"), ("Reference old_defect", "reference"))):
    rr = last + 2 + k2
    ws.cell(rr, 1, ten).font = BB
    for j in (2, 3, 4):
        col = get_column_letter(j); ws.cell(rr, j, f'=SUMIF($H$5:$H${last},"{khoa}",{col}5:{col}{last})').font = BB
    c = ws.cell(rr, 5, f"=B{rr}/B{last + 1}"); c.number_format = "0.0%"; c.font = BB
ws.cell(last + 6, 1, "Kiểm: ảnh = 2.241 (17 video 2.202 + old_defect_folder 39). DEV 1.782 (gồm E3 20 · Q4) · Gold v1 _14 226 · pilot đo công _09 194 (dùng 193, bỏ f72) · reference 39. "
        "V3.1: [V3_KIEM_KE §7] · QĐ 327 / 328 / 329 · EXP-135 dừng (QĐ 330).").font = NOTE

# ---------- 8. Chờ Andy ----------
ws = sheet("8_Cho_Andy_quyet", "Quyết định còn mở về chia dữ liệu")
rows = [
    (1, "Holdout Hydro: giữ 20 % (QĐ 22 B2) · bỏ (B) · holdout nhỏ (C)?", "ĐÃ CHỐT: bỏ — phương án B (QĐ 25, Andy Tin #183); gold khách vẫn là holdout / cổng", "ĐÃ CHỐT"),
    (2, "Vùng đệm Hydro ±15 khung có đủ?", "Đo 05/11 (dHash): Hydro gần như không giảm theo khoảng khung (10–18 % gần trùng tới 300 khung) → đệm ±15 gần như vô tác dụng; đề xuất thêm kiểm để-một-cáp-ra (FID-001 v1.4)", "CHỜ ANDY"),
    (3, "Tập hiệu chỉnh Hydro: fold kế tiếp hay tách bên trong 4 fold train?", "Tách bên trong (GPT / Copilot) — tốn GPU ~2×", "CHỜ ANDY"),
    (4, "Khung sạch: nhóm gần nhất hay khối liền?", "Đo số khối lẫn vai trò ở EXP-012", "CHƯA ĐO"),
    (5, "Chia LineVue thế nào?", "QĐ 153 theo trọn video → **V3.1 (QĐ 327 / 328)**: DEV 15 video · Gold v1 có hạn chế _14 (MEASURED) · pilot đo công _09 · E3 DEV_REGRESSION · CALIB độc lập trống", "ĐÃ CHỐT"),
    (12, "Hai mã video có cùng lượt quay / cùng đoạn cáp?", "M04a metadata (QĐ 329): _09 / _14 không liên kết với DEV; old_video_2 + 3 (+4) một buổi (đều DEV) → không đổi chia; cùng đoạn cáp (EXP-135) dừng (QĐ 330)", "ĐÃ CHỐT"),
    (13, "Gold v2 + tập đo công sạch lấy từ đâu?", "Xin khách video mới, gán vai trò trước khi mở ảnh (QĐ 327 mục 10, T45) + hỏi ngày / tuyến quay", "CHỜ ANDY"),
    (6, "old_video_1…4 (chỉ good) dùng làm gì?", "Phía train (QĐ 153)", "ĐÃ CHỐT"),
    (8, "R08 Hydro: khung trơn cùng chỗ khác lượt 1 / 2 / 3 rơi khác fold?", "Đo số cặp gần trùng khác fold toàn Hydro (0 USD) — thay QĐ 35 cho phần này", "CHỜ ANDY"),
    (9, "Đo gần trùng GIỮA 17 video LineVue trước khi khoá FID-002?", "Có (FID-002 §6 câu 3)", "CHỜ ANDY"),
    (10, "E3 / Q4 sau QĐ 153: kiểm nội bộ hay cho học?", "Kiểm nội bộ, chưa học (FID-002 §6 câu 2)", "ĐỀ XUẤT"),
    (11, "Duyệt FID-002 v0.5 (gold _09 40–60 khung)?", "Bỏ — QĐ 154 không vẽ gold _09; FID-002 v0.6 APPROVED (QĐ 155); V3.1 _09 = pilot đo công (QĐ 327)", "ĐÃ CHỐT"),
    (7, "Cho viết README EXP-012 mô phỏng chia (CPU, 0 USD)?", "Có", "CHỜ ANDY"),
]
table(ws, 3, ["#", "Câu hỏi", "Đề xuất của Claude", "Trạng thái"], rows, [5, 62, 62, 12], status_col=4)

# ---------- 9. LineVue bộ nhãn + kiểm rò theo cụm ----------
if BN.get("bo"):
    ws = sheet("9_LineVue_bo_nhan", "LineVue — bộ nhãn Andy vẽ theo chuẩn Hydro + KIỂM RÒ theo cụm khung (TỰ SINH từ configs/data_sources.yaml `bo_nhan`)",
               "Đọc danh sách + tệp nhãn khoá, kiểm sha. Cụm = gom TOÀN kho LineVue, khoảng hở > 30 khung → cụm mới, gộp anomaly / good cùng lượt quay (QĐ 114). "
               "Ảnh bộ train / đo giờ cùng cụm với ảnh gold → phải 'loại khỏi train', nếu không `data_table.py --check` báo biến động (CA-028). Dữ liệu khách riêng.")
    PHAN9 = {"gold_e3": "DEV_REGRESSION — so model ↔ model, không test cuối, không RAG / prompt (QĐ 327)", "q4_exp032": "DEV · kiểm nội bộ (không học)", "e2": "DEV · đo giờ (chưa cho học — RPT-024 §6 câu 5)"}
    MA_PHAN = {"TR": "train-side · học", "VA": "validation — chặn train (QĐ 352)", "CA": "hiệu chỉnh ngưỡng / quy chuẩn — CHẶN TRAIN (QĐ 352 / 358)",
               "EF": "đo công — chặn train", "TG": "Test Gold — KHÔNG BAO GIỜ train", "RP": "Reference Pixel GT — chặn train", "LG": "Legacy — theo luật riêng"}
    rows = [(b["ten"], b["vai_tro"], PHAN9.get(b["id"]) or MA_PHAN.get((b.get("ma_tap") or "TR")[:2], "train-side · học"), b.get("so_anh"), b.get("so_box") if b.get("so_box") is not None else "chưa vẽ",
             " · ".join(f"{k} {v}" for k, v in (b.get("lop") or {}).items()) or "—", len(b.get("luot") or {}),
             ", ".join(b["loai_khoi_train"]) or "—", b["viec"], b["danh_sach"], b["nhan"] or "—",
             "ĐÃ CHỐT" if not b["loi"] else "CHỜ ANDY", " · ".join(b["loi"]) or b.get("ghi_chu", ""))
            for b in BN["bo"]]
    if C39_INFO:
        rows.append(("old_defect (ALN-189, QĐ 152)", "train", "train-side · học", len(C39_INFO["anh"]), "chưa vẽ", "Andy: phần lớn welded · C38 bent", 0, "—", "ALN-189",
                     "runs/ALN-189/danh_sach_khoa.json", "—", "CHỜ ANDY", "CVAT task 56 — chờ vẽ; 3 ảnh trùng byte đã bỏ (C26 · C27 · C28)"))
    last = table(ws, 4, ["Bộ", "Vai trò", "Phần chia (V3.1, QĐ 327)", "Ảnh", "Box", "Box theo lớp", "Lượt quay", "Loại khỏi train", "Việc", "Danh sách", "Nhãn khoá", "Trạng thái", "Ghi chú"],
                 rows, [16, 9, 20, 7, 8, 40, 9, 14, 9, 34, 40, 11, 44], status_col=12, blue_cols=(4, 5, 7))
    r = last + 2
    ws.cell(r, 1, "Kiểm rò theo cụm khung — ảnh bộ khác nằm trong cụm của ảnh gold").font = BB
    rows = [(x["gold"], x["bo"], x["anh"], x["cum"], x["delta_khung"], x["trang_thai"]) for x in BN["ro"]] or [("—", "", "0 ảnh cùng cụm gold", "", "", "")]
    last = table(ws, r + 1, ["Gold", "Bộ", "Ảnh cùng cụm", "Cụm", "Δ khung", "Trạng thái"], rows, blue_cols=(5,))
    r = last + 2
    ws.cell(r, 1, "Cụm chứa ảnh gold (mọi ảnh kho trong cụm này không được vào train / lô Stage 1)").font = BB
    rows = [(c["cum"], ", ".join(c["gold"]), c["so_anh_kho"], f"{c['khung'][0]}–{c['khung'][1]}") for c in BN.get("cum_gold", [])]
    last = table(ws, r + 1, ["Cụm", "Gold", "Ảnh kho trong cụm", "Khung"], rows, blue_cols=(3,))
    ws.cell(last + 1, 1, "Tổng").font = BB
    ws.cell(last + 1, 3, f"=SUM(C{r + 2}:C{last})").font = BB
    r = last + 3
    ws.cell(r, 1, "Ảnh gold → ảnh bộ khác gần nhất cùng lượt quay (khung đọc từ tên tệp; fps chưa biết)").font = BB
    rows = [(g["gold"], g["luot"], g["gan_nhat"], g["delta_khung"]) for g in BN.get("gan_nhat", [])]
    table(ws, r + 1, ["Gold", "Lượt quay", "Gần nhất", "Δ khung"], rows, blue_cols=(4,))
    ws.freeze_panes = "A5"

# ---------- 10. Biến động + cách chia gần nhất ----------
ws = sheet("10_Bien_dong", "Biến động dữ liệu + cách chia (cập nhật tay theo QĐ — nguồn ở cột cuối)",
           "Số V0 = đếm / đo thật; V2 = suy. Đo gần trùng: dHash 256 bit, ≤ 20 bit = gần trùng (scratchpad phiên 23, ghi ở SC-20261105-20).")
rows = [
    ("2026-11-05", "Nhãn crushed LineVue sửa (ALN-176)", "139 box crushed xem lại: đổi 119 sang long scratch · giữ 20 (pilot 12 · L01 6 · E3 2 · E2 0 · Q4 0)", "Mọi bộ nhãn có bản *_qd138.json; bản cũ → nhan_thay_the", "ĐÃ CHỐT", "QĐ 138 · RPT-021 v1.1 · SC-20261105-07"),
    ("2026-11-05", "39 ảnh old_old_defect_folder thả cách ly (chỉ học)", "3 cặp trùng byte (C13 = C26 · C15 = C28 · C16 = C27) → 36 ảnh; Andy: C38 bent strand, phần lớn welded", "gold_registry releases (muc_dich: train) · CVAT task 56 chờ vẽ", "ĐÃ CHỐT", "QĐ 152 · ALN-189 · SC-20261105-19"),
    ("2026-11-06", "Chia LineVue theo trọn video", "train 15 video 1.782 ảnh (+ 39 old_defect) · gold _09 194 · test _14 226", "E3 / Q4 → kiểm nội bộ; FID-002 v0.5 DRAFT chờ duyệt", "ĐÃ CHỐT", "QĐ 153 · SC-20261106-01"),
    ("2026-11-05", "CA-033: thử nghiệm LineVue chạy trước khi có phép chia chính thức", "Thước E3 20 / Q4 30 so ảnh học (pilot 23 + L01): 0 ảnh gần trùng (gần nhất 32 / 27 bit)", "Số EXP-021 … 038 giữ, gọi là số dev cùng video", "ĐÃ CHỐT", "CA-033 · SC-20261105-20"),
    ("2026-11-05", "Đo gần trùng LineVue theo khoảng khung (cùng video)", "96 % @1–3 khung · 29 % @21–30 · 12 % @61–120 · 5 % @121–300 · 1 % @301–1.000 · 0 % > 1.000", "Đệm 30 khung (E3) hở; chia trọn video không cần đệm", "ĐÃ CHỐT", "SC-20261105-20"),
    ("2026-11-05", "Đo gần trùng Hydro", "Theo khoảng khung: 18 % @13–20 · 10 % @121–300 (gần như không giảm) · khác lượt A01 → A02: 90 % ≤ 20 bit", "Đệm ±15 khung gần như vô tác dụng; R08 có thật → đề xuất kiểm để-một-cáp-ra", "CHỜ ANDY", "SC-20261105-20 · FID-001 R08"),
    ("2026-11-05", "Số lần đọc thước", "Gold E3: 12 lần (so_doc_gold.jsonl) · Q4: ≥ 4 lần", "E3 / Q4 mòn → gold _09 (QĐ 153)", "ĐÃ CHỐT", "RPT-024 §4"),
    ("2026-11-15", "Rà chéo V3 (GPT ×2 + Grok) → V3.1", "DEV 15 video 1.782 · Gold v1 _14 226 (có hạn chế) · pilot đo công _09 193 · reference 39 · CALIB độc lập trống", "Không còn tập độc lập sạch → Gold v2 = video mới (T45); sheet 7 đọc vai trò từ V3_1/m06", "ĐÃ CHỐT", "QĐ 327 · CONS-074 REPORT v1.0 · SC-20261115-11"),
    ("2026-11-15", "M05 quét ảnh dẫn xuất · _14 MEASURED", "533 ảnh dẫn xuất _09 / _14 · EXP-065 đo 94 ảnh _14 · luật bóng T1-15 thử 10 ảnh _14 · 5 ảnh từng xếp Deposit", "_14 không dùng đánh giá luật bóng / deposit-trong-bóng", "ĐÃ CHỐT", "QĐ 328 · SC-20261115-12"),
    ("2026-11-15", "M07 bề rộng sợi · M04a lượt quay", "_09 cáp A 71,2 px (SAM) · _14 A PROVISIONAL (pixel) · không EXIF; old_video_2 → 3 cách ~28 s (một buổi)", "Không đổi chia tập; cùng đoạn cáp không cần (EXP-135 dừng)", "ĐÃ CHỐT", "QĐ 329 / 330 · SC-20261115-14"),
    ("2026-11-15", "CA-052: EXP-134 đọc nhãn cũ", "Q4 bản trước QĐ 138 (12 crushed) thay bản khoá (0 crushed)", "AIMS §13.2 D6: mọi EXP đọc qua data_sources.yaml / bảng này, kiểm sha", "ĐÃ CHỐT", "CA-052 · SC-20261115-19"),
    ("2026-11-06", "Sheet 6 cột fold", "Trước: fold MÔ PHỎNG EXP-010 (lệch tệp khoá, vd C3:109_00 ghi 5 / khoá 3) → nay lấy fold từ split_hydro_lock.json", "Cột mô phỏng cũ giữ để đối chiếu", "ĐÃ CHỐT", "phiên 23"),
]
table(ws, 4, ["Ngày", "Biến động", "Số", "Hệ quả", "Trạng thái", "Nguồn"], rows, [11, 40, 70, 46, 12, 30], status_col=5)

# ---------- 11. Kết quả cũ (QĐ 338) ----------
KQ = KHO.get("ket_qua_cu") or []
ws = sheet("11_Ket_qua_cu", "Kết quả cũ — dự đoán máy đã có người chấm từng box (TỰ SINH từ configs/data_sources.yaml `ket_qua_cu`)",
           "QĐ 338 (Andy Tin #1760 / #1761): TRA Ở ĐÂY TRƯỚC KHI đề xuất thử nghiệm / tiêu tiền mới. Bài học: EXP-134 định gọi GPT ≈ 2 USD "
           "trong khi RPT-030 đã có 702 box tên GPT + Andy đánh dấu. Thêm kết quả có người chấm → thêm dòng `ket_qua_cu` + `python scripts/data_table.py`.")
rows = [(k["ten"], k.get("may", ""), k.get("nguoi", ""), k["so_dong"], " · ".join(f"{b or '—'} {n}" for b, n in sorted(k["theo_bo"].items())),
         k.get("dung_cho", ""), k.get("viec", ""), k["tep"], "ĐÃ CHỐT" if not k["loi"] else "CHỜ ANDY", " · ".join(k["loi"]) or k.get("ghi_chu", ""))
        for k in KQ]
r = table(ws, 4, ["Bộ", "Máy", "Người", "Dòng", "Theo bộ", "Dùng cho", "Việc", "Tệp", "Trạng thái", "Ghi chú"], rows,
          [26, 40, 34, 7, 20, 44, 9, 50, 11, 44], status_col=9, blue_cols=(4,)) + 2
for k in KQ:
    for bo in sorted(k["theo_bo"]):
        ws.cell(r, 1, f"Bảng chéo {k['ten']} — {bo or 'tất cả'}: người ({k['cot_nguoi']}) × máy ({k['cot_may']})").font = BB
        cheo = {(n, m): c for (b, n, m), c in k["cheo"].items() if b == bo}
        nguoi = sorted({n for n, _ in cheo}, key=lambda n: -sum(c for (a, _), c in cheo.items() if a == n))
        may = sorted({m for _, m in cheo}, key=lambda m: -sum(c for (_, b), c in cheo.items() if b == m))
        rows = [[n] + [cheo.get((n, m), "") for m in may] + [sum(cheo.get((n, m), 0) for m in may)] for n in nguoi]
        r = table(ws, r + 1, ["Người \\ Máy"] + may + ["Tổng"], rows) + 2
ws.freeze_panes = "A5"

for w in wb.worksheets:
    w.sheet_properties.pageSetUpPr = None
OUT.parent.mkdir(parents=True, exist_ok=True)
try:
    wb.save(OUT)
except PermissionError:
    sys.exit(f"LỖI: không ghi được {OUT} (tệp đang mở trong Excel?) — đóng tệp rồi chạy lại")
print("saved", OUT)
