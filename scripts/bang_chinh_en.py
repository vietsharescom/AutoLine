"""Andy Tin #1224 / #1225 "xuất kèm sheet tiếng anh" · "chỉ cần bang chinh tiếng anh" — sinh sheet BANG_CHINH_EN (bản dịch tiếng Anh
của sheet BANG_CHINH) trong file chính ALN-REF-018 V2 xlsx (QĐ 262). BANG_CHINH tiếng Việt vẫn là bản gốc Andy sửa; chạy lại script
sau mỗi lần sửa BANG_CHINH. Câu chưa có trong bảng dịch → giữ nguyên, đánh dấu "[VI] …" và in ra (không dịch đoán).
    python scripts/bang_chinh_en.py
"""
import re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT / "src"))
from autoline.tieu_chuan import FILE_CHINH  # noqa: E402

SHEET = "BANG_CHINH_EN"
HDR = {"Lớp": "Class", "Tầng": "Tier", "Mã": "Code", "Chỉ tiêu": "Metric", "Đơn vị": "Unit", "Chiều": "Direction",
       "HYDRO ngưỡng": "HYDRO threshold", "HYDRO dải / μ ± σ": "HYDRO range / μ ± σ", "HYDRO AUC": "HYDRO AUC", "HYDRO n": "HYDRO n",
       "LINEVUE ngưỡng": "LINEVUE threshold", "LINEVUE dải": "LINEVUE range", "LINEVUE AUC": "LINEVUE AUC", "LINEVUE n": "LINEVUE n",
       "CHUNG ngưỡng z (máy đọc)": "COMMON z threshold (machine-read)", "CHUNG hành động": "COMMON action", "Ghi chú": "Notes",
       "Trạng thái": "Status", "Nguồn": "Source", "Cập nhật": "Updated"}

# Câu nguyên văn → tiếng Anh (khớp TOÀN BỘ ô)
EXACT = {
    "Góc trục vết lệch hướng sợi": "Defect axis angle vs strand direction",
    "độ": "degrees",
    "≥ 10° (mask chuyên gia)": "≥ 10° (expert mask)",
    "μ 18,6° σ 8,1° · p10 / p50 / p90 10,4 / 16,3 / 32,0 · 100 % vết > 10° · bent 1,9° · spaced 2,1°":
        "μ 18.6° σ 8.1° · p10 / p50 / p90 10.4 / 16.3 / 32.0 · 100 % of defects > 10° · bent 1.9° · spaced 2.1°",
    "CHƯA đo tin cậy (mask pixel KHÔNG ĐẠT IoU)": "NOT yet reliably measured (pixel mask FAILED IoU check)",
    "tham khảo mask pixel: trung vị 11.3° · 56% > 10°": "pixel-mask reference: median 11.3° · 56% > 10°",
    "đạt → ứng viên scratch (tách bent / spaced < 6°)": "pass → scratch candidate (separates bent / spaced < 6°)",
    "AUC Hydro = so bent + spaced; cần vùng đúng hình vết": "Hydro AUC = vs bent + spaced; needs a defect-shaped region",
    "CHỜ ANDY REVIEW": "PENDING ANDY REVIEW",
    "Độ thuôn vết: dài / rộng vùng vết (PCA mask)": "Defect elongation: length / width of defect region (mask PCA)",
    "lần": "ratio",
    "≥ 6 (đề xuất EXP-096)": "≥ 6 (proposed by EXP-096)",
    "scratch p10 / p50 / p90 4,0 / 21,2 / 72,0 · 82 % ≥ 6 · crushed 26 % · broken 46 % · deposit 14 % · welded 0 %":
        "scratch p10 / p50 / p90 4.0 / 21.2 / 72.0 · 82 % ≥ 6 · crushed 26 % · broken 46 % · deposit 14 % · welded 0 %",
    "CHƯA (cần vùng đúng hình vết)": "NOT YET (needs a defect-shaped region)",
    "cổng hình học cùng góc trục": "geometric gate, together with axis angle",
    "giảm broken 37 % → 6 % bị gọi nhầm; mất R 0,63 → 0,54": "broken mislabelled as scratch drops 37 % → 6 %; R falls 0.63 → 0.54",
    "Độ nhám |Laplace|": "Roughness |Laplacian|",
    "z ≥ 2,37 (p95 nền, mask)": "z ≥ 2.37 (background p95, mask)",
    "tầng 1 bề mặt: nhám HOẶC cạnh": "tier-1 surface: roughness OR edge",
    "CÙNG CHIỀU 2 nguồn · đo box: Hydro AUC 0.73 bắt 23% · LineVue bắt 61% ở z chung":
        "SAME DIRECTION in both sources · box measurement: Hydro AUC 0.73 catches 23% · LineVue catches 61% at common z",
    "Năng lượng cạnh": "Edge energy",
    "z ≥ 2,18 (p95 nền, mask)": "z ≥ 2.18 (background p95, mask)",
    "gộp với nhám (1 phiếu)": "combined with roughness (one vote)",
    "gần trùng nhám": "nearly redundant with roughness",
    "Độ vàng b* (thấp hơn nền)": "Yellowness b* (lower than background)",
    "z ≤ −2,01 (p5 nền, mask)": "z ≤ −2.01 (background p5, mask)",
    "dấu hiệu xác nhận": "confirming sign",
    "cùng chiều 2 nguồn · bắt Hydro 3% / LineVue 30% (box)": "same direction in both sources · catches Hydro 3% / LineVue 30% (box)",
    "Tỉ lệ pixel sáng": "Bright-pixel fraction",
    "z ≥ 3,15 (mask) — yếu ở C1": "z ≥ 3.15 (mask) — weak on C1",
    "NGƯỢC chiều / yếu (box AUC 0,60)": "OPPOSITE direction / weak (box AUC 0.60)",
    "chỉ Hydro (ngưỡng theo nguồn)": "Hydro only (source-specific threshold)",
    "Hydro sáng (kim loại cạo / vết trắng C2) · LineVue không sáng hơn nền":
        "Hydro is brighter (scraped metal / white marks on C2) · LineVue not brighter than background",
    "Độ sáng chỗ sáng nhất (L* p90)": "Brightness of brightest part (L* p90)",
    "z ≥ 1,86 (mask)": "z ≥ 1.86 (mask)",
    "chỉ Hydro": "Hydro only",
    "Độ sáng chỗ tối nhất (L* p10)": "Brightness of darkest part (L* p10)",
    "yếu (box AUC 0,58)": "weak (box AUC 0.58)",
    "chỉ LineVue": "LineVue only",
    "LineVue tối hơn nền": "LineVue darker than background",
    "Hướng vân lệch sợi": "Texture direction deviates from strand",
    "z ≥ 3,27 (mask)": "z ≥ 3.27 (mask)",
    "LOẠI": "EXCLUDED",
    "Độ đồng hướng vân (coh)": "Texture coherence (coh)",
    "đổi chiều theo cáp (C2 + / C3 −)": "direction flips by cable (C2 + / C3 −)",
    "không dùng": "not used",
    "Độ sáng trung bình L*": "Mean brightness L*",
    "mask AUC 0,85 nhưng yếu C1": "mask AUC 0.85 but weak on C1",
    "NGƯỢC chiều (box AUC 0,41)": "OPPOSITE direction (box AUC 0.41)",
    "không dùng chung": "not used as common",
    "QUYẾT": "DECISION",
    "LUẬT QUYẾT ĐỊNH": "DECISION RULE",
    "—": "—",
    "góc ≥ 10° + (nhám HOẶC cạnh) + ≥ 1 dấu hiệu tầng 2 → tự nhận; chỉ tầng 1 → báo người":
        "angle ≥ 10° + (roughness OR edge) + ≥ 1 tier-2 sign → auto-label; tier 1 only → flag for human",
    "EXP-096 dữ liệu thật 7 lớp, bỏ-1-cáp: P tự nhận 0,58 · R 0,63 (dài/rộng ≥ 2) | 0,71 · 0,54 (dài/rộng ≥ 6) — KHÔNG ĐẠT (P ≥ 0,90 & R ≥ 0,85). Nhầm chính: broken 37 % → 6 % · crushed 27 % → 19 % (dài/rộng ≥ 2 → ≥ 6). (Đo chỉ trên vùng scratch: 84 % / 4,9 % — đánh giá quá cao)":
        "EXP-096 real data, 7 classes, leave-one-cable-out: auto-label P 0.58 · R 0.63 (length/width ≥ 2) | 0.71 · 0.54 (length/width ≥ 6) — FAILED (P ≥ 0.90 & R ≥ 0.85). Main confusions: broken 37 % → 6 % · crushed 27 % → 19 % (length/width ≥ 2 → ≥ 6). (Measured on scratch regions only: 84 % / 4.9 % — overestimated)",
    "chưa kiểm": "not yet tested",
    "box GPT, chỉ bề mặt: nhóm nhám đạt scratch 51 % · deposit 11 % · abrasion 20 % · nền 5,5 %":
        "GPT boxes, surface only: roughness group passes scratch 51 % · deposit 11 % · abrasion 20 % · background 5.5 %",
    "tự nhận / báo người / bỏ": "auto-label / flag for human / drop",
    "Luật 1 lớp đứng riêng KHÔNG đủ → xét 7 lớp cùng lúc (chữ ký từng lớp), làm cùng khảo sát các lớp còn lại":
        "A single-class rule alone is NOT enough → consider all 7 classes together (per-class signature), done with the survey of the remaining classes",
    "Phá vân (coh)": "Texture disruption (coh)",
    "lần (≈1 = như nền)": "ratio (≈1 = like background)",
    "≤ 0,98 (≥ 0,99 = vân nguyên → loá, KHÔNG lỗi)": "≤ 0.98 (≥ 0.99 = intact texture → glare, NOT a defect)",
    "— (Hydro không có lớp)": "— (class absent in Hydro)",
    "0,96 [0,69–1,04] (47 box Andy)": "0.96 [0.69–1.04] (47 Andy boxes)",
    "chờ khảo sát đủ (ALN-278)": "awaiting full survey (ALN-278)",
    "từ yaml bang_loi — chưa khảo sát theo quy trình mới": "from yaml bang_loi — not yet surveyed with the new procedure",
    "Sáng nổi": "Raised brightness",
    "lần MAD": "× MAD",
    "> nền (vành)": "> background (rim)",
    "2,41 [0,98–4,91]": "2.41 [0.98–4.91]",
    "Bóng mịn": "Smooth gloss",
    "tỉ lệ 0–1": "fraction 0–1",
    "≥ 0,05": "≥ 0.05",
    "0,12 [0–0,32]": "0.12 [0–0.32]",
    "Rộng": "Width",
    "sợi": "strands",
    "≥ 1 sợi = rõ (nhỏ hơn = nhẹ / mòn nhẹ T2-B2)": "≥ 1 strand = clear (smaller = light / light wear T2-B2)",
    "GPT box 1,2 × 5,2 sợi": "GPT box 1.2 × 5.2 strands",
    "Cạnh (mép sắc)": "Edge (sharp rim)",
    "1,33 [1,10–1,67]": "1.33 [1.10–1.67]",
    "z (sơ bộ)": "z (preliminary)",
    "z (MAD nền cùng video)": "z (background MAD, same video)",
    "chỉ một nguồn — chưa kiểm chéo": "single source — not cross-checked",
    "Dài / rộng": "Length / width",
    "< 3,5 (và dài ≤ 1,5 sợi → cờ)": "< 3.5 (and length ≤ 1.5 strands → flag)",
    "box 1,9 · dài 4,2": "box 1.9 · length 4.2",
    "box 2,8 · dài 0,93 [0,76–5,15] · ngang 0,32 [0,24–0,88]": "box 2.8 · length 0.93 [0.76–5.15] · width 0.32 [0.24–0.88]",
    "< 1,05 (điểm G13) · Q23 F038 0,76": "< 1.05 (G13 score) · Q23 F038 0.76",
    "0,87 [0,63–1,00] (AUC 0,87)": "0.87 [0.63–1.00] (AUC 0.87)",
    "1,14 [1,02–1,37]": "1.14 [1.02–1.37]",
    "Lõm viền cáp / bề rộng sợi tại chỗ": "Cable-edge indentation / local strand width",
    "px · lần": "px · ratio",
    "lõm ≥ X px trên ≥ Y sợi (X, Y CHƯA) — áp TRƯỚC luật bỏ bóng mép": "indent ≥ X px over ≥ Y strands (X, Y NOT SET) — apply BEFORE the edge-shadow removal rule",
    "420andy V1-8: lõm 8 px": "420andy V1-8: 8 px indent",
    "ΔL* (âm = tối)": "ΔL* (negative = darker)",
    "tối hơn nền (AUC 0,77)": "darker than background (AUC 0.77)",
    "−22,94 [−41,45 … −12,02] · Q23 −38 · [EXP-094 KHÔNG DÙNG — QĐ 261: mảng −30 [−46 … −19] (98) · chấm −27 = vết tối khác −26]":
        "−22.94 [−41.45 … −12.02] · Q23 −38 · [EXP-094 NOT USED — Decision 261: patch −30 [−46 … −19] (98) · dot −27 = other dark marks −26]",
    "Diện tích tối": "Dark area",
    "sợi²": "strand²",
    "≥ 0,014 sợi² và rộng ≥ 0,07 sợi (chọn trên 18 mẫu — CHƯA kiểm)": "≥ 0.014 strand² and width ≥ 0.07 strand (chosen on 18 samples — NOT yet tested)",
    "10,33 [1,16–30,25]": "10.33 [1.16–30.25]",
    "6,30 [0,43–16,69] · [EXP-094 KHÔNG DÙNG — QĐ 261: mảng 0,42 [0,12–1,12] · chấm 0,027 vs vết tối khác 0,016]":
        "6.30 [0.43–16.69] · [EXP-094 NOT USED — Decision 261: patch 0.42 [0.12–1.12] · dot 0.027 vs other dark marks 0.016]",
    "≈ 1 (vân nguyên) — Q23 0,99–1,01": "≈ 1 (intact texture) — Q23 0.99–1.01",
    "0,94 [0,74–1,06]": "0.94 [0.74–1.06]",
    "thấp (không bóng)": "low (no gloss)",
    "0,06 [0,01–0,25]": "0.06 [0.01–0.25]",
    "3,06 [1,09–5,18]": "3.06 [1.09–5.18]",
    "1,97 [0,59–4,12]": "1.97 [0.59–4.12]",
    "phá vân mạnh (welded 0,67 vs deposit 0,94, AUC 0,90)": "strong texture disruption (welded 0.67 vs deposit 0.94, AUC 0.90)",
    "0,67 [0,55–0,78]": "0.67 [0.55–0.78]",
    "2 vết (0,71)": "2 defects (0.71)",
    "coh + cạnh ≥ 1,35 (Hydro 12 / 17 · deposit nhầm 2 / 39)": "coh + edge ≥ 1.35 (Hydro 12 / 17 · deposit confused 2 / 39)",
    "1,63 [1,17–1,82]": "1.63 [1.17–1.82]",
    "−34,51 [−50,51 … −29,49]": "−34.51 [−50.51 … −29.49]",
    "2,67 [1,67–5,64]": "2.67 [1.67–5.64]",
    "Góc so với sợi": "Angle vs strand",
    "khe song song sợi, đều (G5) · không đáy tối (G4 AUC 0,84)": "gap parallel to strands, even (G5) · no dark bottom (G4 AUC 0.84)",
    "— (2 ảnh)": "— (2 images)",
    "≈ 3° (vs broken 13°, AUC 0,92)": "≈ 3° (vs broken 13°, AUC 0.92)",
    "≈ 13° (cắt xiên sợi)": "≈ 13° (cuts across strands obliquely)",
    "31 vết (9 có khe)": "31 defects (9 with gap)",
    "Độ màu C*": "Chroma C*",
    "docs/records/Andy_Note/KHAO_SAT_SCRATCH_HYDRO/ket_luan_thong_ke.md · runs/ALN-278/so_cung_thuoc_box.json (T2-K1, QĐ 262)":
        "docs/records/Andy_Note/KHAO_SAT_SCRATCH_HYDRO/ket_luan_thong_ke.md · runs/ALN-278/so_cung_thuoc_box.json (T2-K1, Decision 262)",
    "experiments/ALN-EXP-096_20261112_KIEM_LUAT_SCRATCH_DU_LIEU_THAT/README.md (dữ liệu thật 7 lớp, bỏ-1-cáp)":
        "experiments/ALN-EXP-096_20261112_KIEM_LUAT_SCRATCH_DU_LIEU_THAT/README.md (real data, 7 classes, leave-one-cable-out)",
    "CHƯA (bão hoà +6,5 · đỏ +1,2 trên 2 chỗ)": "NOT YET (saturation +6.5 · red +1.2 at 2 spots)",
    "5 ảnh = 2 chỗ chụp lặp": "5 images = 2 repeatedly captured spots",
}

# Ô dạng công thức → thay theo cụm (thứ tự: dài trước)
CUM = [
    (r"box GPT: trung vị z", "GPT box: median z"),
    (r"chiều > nền", "direction > background"), (r"chiều < nền", "direction < background"),
    (r"nhất quán", "consistent"), (r"z vết", "defect z"), (r"\((\d+) vết\)", r"(\1 defects)"), (r"^(\d+) vết$", r"\1 defects"),
    (r"chéo:", "cross-source:"), (r" — dạng tương đối", " — relative form"),
    (r"^năng lượng cạnh", "edge energy"), (r"^độ nhám \|Laplace\|", "roughness |Laplacian|"), (r"^coh đồng hướng vân", "coh texture coherence"),
    (r"^tỉ lệ pixel sáng", "bright-pixel fraction"), (r"^tỉ lệ pixel tối", "dark-pixel fraction"), (r"^C\* độ màu", "C* chroma"),
    (r"^L\* p10 \(chỗ tối nhất\)", "L* p10 (darkest part)"), (r"^bề rộng dải tối \(sợi\)", "dark-band width (strands)"),
    (r"^dải tối dọc sợi", "dark band along strand"), (r"^lệch hướng so sợi \(°\)", "direction deviation vs strand (°)"),
]


def dich(v):
    if not isinstance(v, str) or not any(ord(c) > 127 and c not in "≥≤−…–·×μσ°²≈→—|∗*" for c in v):
        return v, True
    if v in EXACT:
        return EXACT[v], True
    s = v
    for a, b in CUM:
        s = re.sub(a, b, s)
    con = re.sub(r"[≥≤−…–·×μσ°²≈→—]", "", s)
    if any(ord(c) > 127 for c in con):
        return "[VI] " + v, False
    return s, True


def main():
    from openpyxl import load_workbook
    from openpyxl.styles import Font, PatternFill
    wb = load_workbook(FILE_CHINH)
    src = wb["BANG_CHINH"]
    if SHEET in wb.sheetnames:
        del wb[SHEET]
    ws = wb.create_sheet(SHEET, index=wb.sheetnames.index("BANG_CHINH") + 1)
    thieu = []
    for r, row in enumerate(src.iter_rows(values_only=True), 1):
        for c, v in enumerate(row, 1):
            if r == 1:
                out, ok = HDR.get(v, v), v in HDR or v is None
            else:
                out, ok = dich(v)
            if not ok:
                thieu.append((r, c, v))
            ws.cell(r, c, out)
    for c in range(1, src.max_column + 1):
        L = src.cell(1, c).column_letter
        ws.column_dimensions[L].width = src.column_dimensions[L].width or 18
        ws.cell(1, c).font = Font(bold=True); ws.cell(1, c).fill = PatternFill("solid", fgColor="DDEBF7")
    ws.freeze_panes = "A2"
    ws.cell(src.max_row + 2, 1, "English translation of sheet BANG_CHINH (Vietnamese original = master; regenerate with scripts/bang_chinh_en.py).")
    wb.save(FILE_CHINH)
    print(f"{SHEET}: {src.max_row} dòng · chưa dịch {len(thieu)}")
    for t in thieu:
        print("  [VI]", t)


if __name__ == "__main__":
    main()
