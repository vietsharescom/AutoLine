"""Bang Excel dataset duy nhat cua AutoLine: data/DATASET_TABLE.xlsx (TU SINH — khong sua tay; ngoai git).
Chep tu docs/records/reports/ALN-RPT-003_.../build_chia_du_lieu_xlsx.py (Andy tin #156 / #159), noi vao quy dinh kho luon moi
(AIMS_MANUAL §13.2 D5): `python scripts/data_table.py` goi script nay cung luot voi data/DATASET_TABLE.md.
Sheet 2 lay so tep / GB / trang thai kho TRUC TIEP tu manifest (data_table.scan) -> du lieu doi thi bang doi theo.
O 0_Tong_quan!B3 = sha256 noi dung DATASET_TABLE.md -> `data_table.py --check` bao "bang cu" khi lech.
  python scripts/dataset_xlsx.py [out.xlsx]      # mac dinh data/DATASET_TABLE.xlsx"""
import csv, importlib.util, json, sys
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


def _luot_ten(v):                                   # ten luot quay trong danh sach (old_old_video_1_k_…) -> ten EXP-010 (old_video_1)
    return "old_video_" + v.split("old_old_video_")[1].split("_")[0] if v.startswith("old_old_video_") else v


BN_LUOT = {b["id"]: {_luot_ten(k): n for k, n in (b.get("luot") or {}).items()} for b in BN.get("bo", [])}
E10 = ROOT / "experiments/ALN-EXP-010_20261029_GROUP_EDA/results"
sens = json.load(open(E10 / "split_sensitivity.json", encoding="utf-8"))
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
            "Tệp chia Hydro CHƯA KHOÁ (FID-001 v0.1 DRAFT; CONS-009 đang tư vấn)."); ws["A2"].font = NOTE
ws["A3"] = "sha256 kho (DATASET_TABLE.md)"; ws["A3"].font = NOTE
ws["B3"] = KHO_SHA; ws["B3"].font = NOTE
rows = [
    ("1_Muc_dich", "Định nghĩa từng mục đích sử dụng: dùng làm gì, có được train không, luật cứng, nguồn quyết định"),
    ("2_Dataset_x_Muc_dich", "9 bộ đã nhập + 2 chưa có: bộ nào dùng cho mục đích nào, trạng thái"),
    ("3_Hydro_theo_lop", "Hydro: số nhóm vết theo lớp — 5-fold theo cụm, không holdout (QĐ 25) · bỏ 1 cáp (chỉ số phụ)"),
    ("4_Hydro_theo_fold", "Hydro: từng fold 5-fold — nhóm chấm, box chấm, box / khung sạch train bị bỏ vì vùng đệm ±15 (không holdout — QĐ 25)"),
    ("5_Hydro_phuong_an", "Hydro: so phương án A / B / C / D + ý kiến Copilot · Grok · GPT (CONS-009) + trạng thái"),
    ("6_Hydro_tung_nhom", "Hydro: 193 nhóm vết, mỗi nhóm 1 dòng — cáp, lớp, box, khung, video, cụm, vai trò mô phỏng"),
    ("7_LineVue_theo_video", "LineVue (khách): 18 nhóm video — ảnh, anomaly / good, cụm, vai trò đề xuất"),
    ("8_Cho_Andy_quyet", "Các quyết định còn mở về chia dữ liệu"),
    ("9_LineVue_bo_nhan", "LineVue: bộ nhãn Andy vẽ (pilot T11 · E2 · gold E3) — ảnh / box / lớp / lượt quay + KIỂM RÒ theo cụm khung (QĐ 114, CA-027 / CA-028)"),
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
    ("Hiệu chỉnh (calibration / validation)", "Chọn cấu hình, checkpoint, ngưỡng confidence. KHÔNG chọn trên phần chấm hay gold", "KHÔNG (ở lượt đó)", "Hydro: cách tạo CHƯA CHỐT (FID-001 v0.1 = fold kế tiếp; GPT / Copilot = tách bên trong 4 fold train) · LineVue: chưa có → dùng ngưỡng Hydro", "CHỜ ANDY", "FID-000 §3.4 · CONS-009 Q5"),
    ("Phần chấm k-fold (phát triển)", "Giữ / bỏ model, so 2 ứng viên, kết luận theo lớp; mỗi nhóm chấm đúng 1 lần", "KHÔNG (ở lượt chấm nó)", "Hydro 5-fold theo cụm chung khung", "ĐÃ CHỐT", "QĐ 15 / 22 · EXP-010 R3"),
    ("Holdout Hydro", "BỎ (QĐ 25, phương án B): không tách holdout Hydro; mọi nhóm Hydro vào 5-fold, mỗi nhóm chấm đúng 1 lần. Số cuối 'sạch' = gold khách (cổng)", "—", "không có — dataset ít, holdout không có ý nghĩa (Andy Tin #183): 20 % làm 6 / 7 lớp còn 3–7 nhóm", "KHÔNG DÙNG", "QĐ 25 (thay QĐ 22 B2) · CONS-009 Q1"),
    ("Gold khách = holdout khách (CỔNG nghiệm thu)", "Cổng 'Good enough?' — đo đúng nơi giao hàng. Video riêng, không bao giờ train", "KHÔNG BAO GIỜ", "LineVue: ứng viên video new_inspection_09 + new_inspection_14 (FID-002 chưa viết)", "ĐỀ XUẤT", "FID-000 §3.1 / §3.12(c) · CONS-007"),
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
    ("ALN-DS-002", "Hydro CableInspect-AD", 4806, 12.98, "define_class, reference", "✓", "✓ phần train", "? cách tạo", "✓ 5-fold (mọi nhóm)", "✗ bỏ (QĐ 25)", "✗ (miền nguồn)", "✗", "✓ v1", "CHỜ ANDY", "4.798 khung · 193 nhóm · 236 cặp · 3.864 box. Chia theo cụm chung khung (114)"),
    ("ALN-DS-003", "LineVue (khách)", 2241, 1.05, "reference", "✗", "✓ nhãn Stage 1 vẽ mới", "chưa có", "? (khi có nhãn train)", "giống gold", "✓ ứng viên ni_09 + ni_14", "✗", "✓ v2", "ĐỀ XUẤT", BN_TOM + " Thư mục good / anomaly của khách không phải đáp án (SRS-DATA-014)"),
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
ws = sheet("3_Hydro_theo_lop", "Hydro — số NHÓM vết theo lớp: 5-fold theo cụm, KHÔNG holdout (QĐ 25) — mô phỏng EXP-010",
           "Đơn vị = nhóm (cáp, anomaly_id); 1 nhóm nhiều lớp đếm ở mỗi lớp. Cả 193 nhóm vào 5-fold theo 114 cụm chung khung, mỗi nhóm chấm đúng 1 lần (phương án B — QĐ 25). Tệp chia khoá: chưa có (ALN-028).")
folds = sens["kfold"]["fold"]
loco = sens["giu_1_cap"]
ci_pool = sens["kfold"]["ktc_gop_theo_lop"]
hdr = ["Lớp", "Tổng nhóm", "Fold chấm: min", "Fold chấm: max", "5-fold gộp (mỗi nhóm chấm 1 lần)", "KTC ± (gộp, recall 0,7)",
       "Bỏ cáp 1: nhóm chấm", "Bỏ cáp 2: nhóm chấm", "Bỏ cáp 3: nhóm chấm", "≥ 30 nhóm? (cổng theo lớp, QĐ 11)"]
tot = sens["kfold"]["nhom_cham_gop_theo_lop"]
rows = []
for i, c in enumerate(CLASSES):
    r = 5 + i
    fv = [f["nhom_cham_theo_lop"][c] for f in folds]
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
ws = sheet("6_Hydro_tung_nhom", "Hydro — 193 nhóm vết (fold = MÔ PHỎNG EXP-010, chưa khoá; không holdout — QĐ 25)", "Nguồn: EXP-010 results/group_summary.csv. Lọc / sắp được (AutoFilter).")
gs = list(csv.DictReader(open(E10 / "group_summary.csv", encoding="utf-8")))
hdr = ["Nhóm", "Cáp", "Lớp", "Số lớp", "Mức", "Box", "Khung", "Số video", "Video", "Mặt", "Mã cụm chung khung", "Fold chấm (mô phỏng 5-fold)"]
rows = []
for g in gs:
    rows.append((g["nhom"], int(g["cap"]), g["lop"], int(g["so_lop"]), g["muc"], int(g["box"]), int(g["khung"]), int(g["so_video"]), g["video"], g["mat"],
                 int(g["cum_chung_khung"]), int(g["fold"]) if g["fold"].isdigit() else g["fold"]))
last = table(ws, 4, hdr, rows, [12, 6, 34, 7, 14, 7, 7, 8, 30, 6, 12, 14])
ws.auto_filter.ref = f"A4:L{last}"
ws.cell(last + 1, 1, "Cộng").font = BB
ws.cell(last + 1, 6, f"=SUM(F5:F{last})").font = BB
ws.cell(last + 1, 7, f"=SUM(G5:G{last})").font = BB
ws.cell(last + 2, 1, "Số nhóm").font = BB
ws.cell(last + 2, 2, f"=COUNTA(A5:A{last})").font = BB
ws.cell(last + 3, 1, "Kiểm: Box cộng phải = 3.864; số nhóm = 193. Cột Khung cộng = 3.290 cặp (nhóm, khung), không phải số khung riêng (2.639). 'Mã cụm' là mã số của cụm, không phải số vết trong cụm (ALN-REF-010 đề nghị e).").font = NOTE

# ---------- 7. LineVue ----------
ws = sheet("7_LineVue_theo_video", "LineVue (khách) — theo nhóm video + vai trò ĐỀ XUẤT",
           "Số = V0 EXP-010 linevue_cluster_gap.csv (cụm: khoảng hở > 30 khung). Cột cuối = số ảnh từng bộ nhãn Andy đã vẽ (pilot T11 · E2 · gold E3) theo lượt quay — chi tiết box / lớp / kiểm rò ở sheet 9. Holdout khách (gold) GIỮ — QĐ 25 chỉ bỏ holdout Hydro. Cách chia LineVue chốt ở FID-002 (ALN-030). Dữ liệu khách riêng — không gửi ra ngoài.")
lv = list(csv.DictReader(open(E10 / "linevue_cluster_gap.csv", encoding="utf-8")))
role = {"new_inspection_09": ("Gold khách = HOLDOUT khách (cổng, giữ — QĐ 25) — ứng viên", "ĐỀ XUẤT"), "new_inspection_14": ("Gold khách = HOLDOUT khách (cổng, giữ — QĐ 25) — ứng viên", "ĐỀ XUẤT")}
hdr = ["Video", "Ảnh", "anomaly (cờ khách)", "good (cờ khách)", "Cụm anomaly", "Vai trò đề xuất", "Trạng thái", "Ghi chú"] + \
      [f"{b['ten']} (ảnh)" for b in BN.get("bo", [])]
rows = []
for x in sorted(lv, key=lambda x: -int(x["anh"])):
    v = x["video"]
    if v in role:
        ro, st = role[v]
    elif v.startswith("old_video"):
        ro, st = "Nguồn train Stage 1 / mẫu âm (chỉ có good)", "CHỜ ANDY"
    elif v == "old_defect_folder":
        ro, st = "Chưa quyết (không phải video, không có số khung)", "CHỜ ANDY"
    else:
        ro, st = "Nguồn lô vẽ Stage 1 (train) + hiệu chỉnh LineVue sau này · được chọn ảnh pilot luật vẽ (ALN-044)", "ĐỀ XUẤT"
    co_gold = any(BN_LUOT[b["id"]].get(v) for b in BN.get("bo", []) if b["vai_tro"] == "gold")
    if co_gold:
        ro += " · CÓ gold E3: ảnh cùng cụm gold không train (QĐ 114, sheet 9)"
    rows.append((v, int(x["anh"]), int(x["anomaly"]), int(x["good"]), int(x["cum"]), ro, st, x["ghi_chu"]) +
                tuple(BN_LUOT[b["id"]].get(v) or "" for b in BN.get("bo", [])))
last = table(ws, 4, hdr, rows, [22, 8, 12, 12, 11, 48, 12, 30] + [11] * len(BN.get("bo", [])), status_col=7,
             blue_cols=(2, 3, 4, 5) + tuple(range(9, 9 + len(BN.get("bo", [])))))
ws.cell(last + 1, 1, "Tổng").font = BB
for j in (2, 3, 4, 5):
    col = get_column_letter(j); ws.cell(last + 1, j, f"=SUM({col}5:{col}{last})").font = BB
ws.cell(last + 2, 1, "Gold ứng viên (2 video)").font = BB
for j in (2, 3, 4, 5):
    col = get_column_letter(j); ws.cell(last + 2, j, f'=SUMIF($F$5:$F${last},"Gold*",{col}5:{col}{last})').font = BB
ws.cell(last + 3, 1, "% gold / tổng").font = BB
for j in (2, 3, 4, 5):
    col = get_column_letter(j); c = ws.cell(last + 3, j, f"={col}{last+2}/{col}{last+1}"); c.number_format = "0%"; c.font = BB
ws.cell(last + 4, 1, "Kiểm: ảnh = 2.241; cụm = 120 khi tính cả old_defect_folder (13), 107 khi bỏ (EXP-000). FID-002 chưa viết — vai trò chưa khoá.").font = NOTE

# ---------- 8. Chờ Andy ----------
ws = sheet("8_Cho_Andy_quyet", "Quyết định còn mở về chia dữ liệu")
rows = [
    (1, "Holdout Hydro: giữ 20 % (QĐ 22 B2) · bỏ (B) · holdout nhỏ (C)?", "ĐÃ CHỐT: bỏ — phương án B (QĐ 25, Andy Tin #183); gold khách vẫn là holdout / cổng", "ĐÃ CHỐT"),
    (2, "Vùng đệm: ±15 khung gốc · ±5 ảnh · bỏ?", "Mô phỏng ở EXP-012, xác nhận bằng model ở lát mỏng EXP-004 (chỉ chẩn đoán)", "CHỜ ANDY"),
    (3, "Tập hiệu chỉnh Hydro: fold kế tiếp hay tách bên trong 4 fold train?", "Tách bên trong (GPT / Copilot) — tốn GPU ~2×", "CHỜ ANDY"),
    (4, "Khung sạch: nhóm gần nhất hay khối liền?", "Đo số khối lẫn vai trò ở EXP-012", "CHƯA ĐO"),
    (5, "Gold LineVue = new_inspection_09 + new_inspection_14?", "Có (FID-002) — 420 ảnh, 19 cụm", "ĐỀ XUẤT"),
    (6, "old_video_1…4 (chỉ good) dùng làm gì?", "Mẫu âm cho train / đo báo nhầm — quyết ở FID-002", "CHỜ ANDY"),
    (7, "Cho viết README EXP-012 mô phỏng chia (CPU, 0 USD)?", "Có", "CHỜ ANDY"),
]
table(ws, 3, ["#", "Câu hỏi", "Đề xuất của Claude", "Trạng thái"], rows, [5, 62, 62, 12], status_col=4)

# ---------- 9. LineVue bộ nhãn + kiểm rò theo cụm ----------
if BN.get("bo"):
    ws = sheet("9_LineVue_bo_nhan", "LineVue — bộ nhãn Andy vẽ theo chuẩn Hydro + KIỂM RÒ theo cụm khung (TỰ SINH từ configs/data_sources.yaml `bo_nhan`)",
               "Đọc danh sách + tệp nhãn khoá, kiểm sha. Cụm = gom TOÀN kho LineVue, khoảng hở > 30 khung → cụm mới, gộp anomaly / good cùng lượt quay (QĐ 114). "
               "Ảnh bộ train / đo giờ cùng cụm với ảnh gold → phải 'loại khỏi train', nếu không `data_table.py --check` báo biến động (CA-028). Dữ liệu khách riêng.")
    rows = [(b["ten"], b["vai_tro"], b.get("so_anh"), b.get("so_box") if b.get("so_box") is not None else "chưa vẽ",
             " · ".join(f"{k} {v}" for k, v in (b.get("lop") or {}).items()) or "—", len(b.get("luot") or {}),
             ", ".join(b["loai_khoi_train"]) or "—", b["viec"], b["danh_sach"], b["nhan"] or "—",
             "ĐÃ CHỐT" if not b["loi"] else "CHỜ ANDY", " · ".join(b["loi"]) or b.get("ghi_chu", ""))
            for b in BN["bo"]]
    last = table(ws, 4, ["Bộ", "Vai trò", "Ảnh", "Box", "Box theo lớp", "Lượt quay", "Loại khỏi train", "Việc", "Danh sách", "Nhãn khoá", "Trạng thái", "Ghi chú"],
                 rows, [16, 9, 7, 8, 40, 9, 14, 9, 34, 40, 11, 44], status_col=11, blue_cols=(3, 4, 6))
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

for w in wb.worksheets:
    w.sheet_properties.pageSetUpPr = None
OUT.parent.mkdir(parents=True, exist_ok=True)
try:
    wb.save(OUT)
except PermissionError:
    sys.exit(f"LỖI: không ghi được {OUT} (tệp đang mở trong Excel?) — đóng tệp rồi chạy lại")
print("saved", OUT)
