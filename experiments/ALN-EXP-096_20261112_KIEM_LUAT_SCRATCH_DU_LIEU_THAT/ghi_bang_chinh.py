import sys
from pathlib import Path
ROOT = Path(r"D:\AutoLine"); sys.path.insert(0, str(ROOT / "scripts"))
import bang_chinh as BC
from openpyxl import load_workbook
wb = load_workbook(BC.XLSX)
rows = [list(r) for r in wb["BANG_CHINH"].iter_rows(min_row=2, values_only=True) if any(v not in (None, "") for v in r)]
ls = [list(r) for r in wb["LICH_SU"].iter_rows(min_row=2, values_only=True)]
C = {c: i for i, c in enumerate(BC.COT)}
NG = "experiments/ALN-EXP-096_20261112_KIEM_LUAT_SCRATCH_DU_LIEU_THAT/README.md (dữ liệu thật 7 lớp, bỏ-1-cáp)"
for r in rows:
    if r[C["Lớp"]] == "scratch" and r[C["Mã"]] == "luat_scratch":
        ls.append(["scratch", "luat_scratch", "QUYẾT (cũ)", r[C["HYDRO ngưỡng"]], r[C["HYDRO dải / μ ± σ"]], r[C["LINEVUE dải"]], r[C["Nguồn"]], r[C["Trạng thái"]]])
        r[C["HYDRO dải / μ ± σ"]] = ("EXP-096 dữ liệu thật 7 lớp, bỏ-1-cáp: P tự nhận 0,58 · R 0,63 (dài/rộng ≥ 2) | 0,71 · 0,54 (dài/rộng ≥ 6) — "
                                    "KHÔNG ĐẠT (P ≥ 0,90 & R ≥ 0,85). Nhầm chính: broken 37 % → 6 % · crushed 27 % → 19 % (dài/rộng ≥ 2 → ≥ 6). "
                                    "(Đo chỉ trên vùng scratch: 84 % / 4,9 % — đánh giá quá cao)")
        r[C["LINEVUE dải"]] = "box GPT, chỉ bề mặt: nhóm nhám đạt scratch 51 % · deposit 11 % · abrasion 20 % · nền 5,5 %"
        r[C["Ghi chú"]] = "Luật 1 lớp đứng riêng KHÔNG đủ → xét 7 lớp cùng lúc (chữ ký từng lớp), làm cùng khảo sát các lớp còn lại"
        r[C["Nguồn"]] = NG; r[C["Cập nhật"]] = BC.HOM_NAY
i = next(k for k, r in enumerate(rows) if r[C["Lớp"]] == "scratch" and r[C["Mã"]] == "goc_truc") + 1
if not any(r[C["Mã"]] == "dai_rong_mask" for r in rows):
    rows.insert(i, ["scratch", "1", "dai_rong_mask", "Độ thuôn vết: dài / rộng vùng vết (PCA mask)", "lần", ">", "≥ 6 (đề xuất EXP-096)",
                    "scratch p10 / p50 / p90 4,0 / 21,2 / 72,0 · 82 % ≥ 6 · crushed 26 % · broken 46 % · deposit 14 % · welded 0 %", "", 142,
                    "CHƯA (cần vùng đúng hình vết)", "", "", "", 6, "cổng hình học cùng góc trục", "giảm broken 37 % → 6 % bị gọi nhầm; mất R 0,63 → 0,54", "CHỜ ANDY REVIEW", NG, BC.HOM_NAY])
BC.ghi(wb, rows, ls); wb.save(BC.XLSX); print("ok", len(rows))
