"""QĐ 262 (Andy Tin #1195–#1197) — dựng / cập nhật sheet BANG_CHINH (sheet ĐẦU) + LICH_SU trong file chính
docs/records/references/ALN-REF-018/ALN-REF-018_TIEU_CHUAN_KY_THUAT_V2.xlsx.
BANG_CHINH: mỗi dòng = lớp × chỉ tiêu. Cột người đọc (Hydro · LineVue · Chuẩn chung) + cột MÁY ĐỌC (ma · chieu · tang · chung_nguong_z)
để src/autoline/tieu_chuan.py dùng. Sau khi dựng, ANDY SỬA THẲNG TRONG EXCEL; scripts/tieu_chuan_v2.py giữ nguyên 2 sheet này khi sinh lại.
Nguồn số lần đầu: scratch = khảo sát đủ ALN-278 (mask chuyên gia Hydro + so cùng thước box) · lớp khác = configs/tieu_chuan_ky_thuat.yaml bang_loi
(gộp mỗi mã 1 dòng, nguồn mới nhất; mọi dòng gốc sang LICH_SU).
    python scripts/bang_chinh.py            (CHỈ dựng khi chưa có BANG_CHINH; --ghi-de để dựng lại từ đầu)
"""
import csv, json, sys
from datetime import date
from pathlib import Path
import yaml

ROOT = Path(__file__).resolve().parents[1]
XLSX = ROOT / "docs/records/references/ALN-REF-018/ALN-REF-018_TIEU_CHUAN_KY_THUAT_V2.xlsx"
YAML = ROOT / "configs/tieu_chuan_ky_thuat.yaml"
COT = ["Lớp", "Tầng", "Mã", "Chỉ tiêu", "Đơn vị", "Chiều",
       "HYDRO ngưỡng", "HYDRO dải / μ ± σ", "HYDRO AUC", "HYDRO n",
       "LINEVUE ngưỡng", "LINEVUE dải", "LINEVUE AUC", "LINEVUE n",
       "CHUNG ngưỡng z (máy đọc)", "CHUNG hành động", "Ghi chú", "Trạng thái", "Nguồn", "Cập nhật"]
HOM_NAY = date.today().isoformat()


def scratch_rows():
    tk = {r["ma"]: r for r in csv.DictReader(open(ROOT / "docs/records/Andy_Note/KHAO_SAT_SCRATCH_HYDRO/scratch_thong_ke.csv", encoding="utf-8-sig"))}
    tkc = {(r["ma"], r["nhom"]): r for r in []}
    b = json.loads((ROOT / "runs/ALN-278/so_cung_thuoc_box.json").read_text(encoding="utf-8"))
    ng = "docs/records/Andy_Note/KHAO_SAT_SCRATCH_HYDRO/ket_luan_thong_ke.md · runs/ALN-278/so_cung_thuoc_box.json (T2-K1, QĐ 262)"

    def hy(m):
        r = tk.get(m)
        return (f"mask p10 / p50 / p90: {r['mask_p10']} / {r['mask_p50']} / {r['mask_p90']} (z)", r["auc_mask"], r["n_mask"]) if r else ("—", "", "")

    def lv(m):
        r = b.get(m)
        return (f"box GPT: trung vị z {r['vet_lv_tv']:+.2f} (Hydro box {r['vet_hy_tv']:+.2f})", round(r["auc_lv"], 2), r["n_lv"]) if r else ("—", "", "")

    R = []
    def add(tang, ma, ten, dv, chieu, hy_ng, lv_ng, chung, hanh, ghi, tt):
        h, l = hy(ma), lv(ma)
        R.append(["scratch", tang, ma, ten, dv, chieu, hy_ng, h[0], h[1], h[2], lv_ng, l[0], l[1], l[2], chung, hanh, ghi, tt, ng, HOM_NAY])
    R.append(["scratch", "1", "goc_truc", "Góc trục vết lệch hướng sợi", "độ", ">", "≥ 10° (mask chuyên gia)",
              "μ 18,6° σ 8,1° · p10 / p50 / p90 10,4 / 16,3 / 32,0 · 100 % vết > 10° · bent 1,9° · spaced 2,1°", 0.97, 140,
              "CHƯA đo tin cậy (mask pixel KHÔNG ĐẠT IoU)", f"tham khảo mask pixel: trung vị {b['_goc_lv_mask_pixel']['tv']:.1f}° · {b['_goc_lv_mask_pixel']['tren_10']:.0%} > 10°", "", 200,
              10, "đạt → ứng viên scratch (tách bent / spaced < 6°)", "AUC Hydro = so bent + spaced; cần vùng đúng hình vết", "CHỜ ANDY REVIEW", ng, HOM_NAY])
    add("1", "nham", "Độ nhám |Laplace|", "z", ">", "z ≥ 2,37 (p95 nền, mask)", f"box: AUC {b['nham']['auc_lv']:.2f}",
        round(b["nham"]["nguong_chung"], 2), "tầng 1 bề mặt: nhám HOẶC cạnh", f"CÙNG CHIỀU 2 nguồn · đo box: Hydro AUC {b['nham']['auc_hy']:.2f} bắt {b['nham']['bat_hy']:.0%} · LineVue bắt {b['nham']['bat_lv']:.0%} ở z chung", "CHỜ ANDY REVIEW")
    add("1", "canh", "Năng lượng cạnh", "z", ">", "z ≥ 2,18 (p95 nền, mask)", f"box: AUC {b['canh']['auc_lv']:.2f}",
        round(b["canh"]["nguong_chung"], 2), "gộp với nhám (1 phiếu)", "gần trùng nhám", "CHỜ ANDY REVIEW")
    add("2", "b", "Độ vàng b* (thấp hơn nền)", "z", "<", "z ≤ −2,01 (p5 nền, mask)", f"box: AUC {b['b']['auc_lv']:.2f}",
        round(b["b"]["nguong_chung"], 2), "dấu hiệu xác nhận", f"cùng chiều 2 nguồn · bắt Hydro {b['b']['bat_hy']:.0%} / LineVue {b['b']['bat_lv']:.0%} (box)", "CHỜ ANDY REVIEW")
    add("2", "ti_sang", "Tỉ lệ pixel sáng", "z", ">", "z ≥ 3,15 (mask) — yếu ở C1", "NGƯỢC chiều / yếu (box AUC 0,60)", "", "chỉ Hydro (ngưỡng theo nguồn)",
        "Hydro sáng (kim loại cạo / vết trắng C2) · LineVue không sáng hơn nền", "CHỜ ANDY REVIEW")
    add("2", "L_p90", "Độ sáng chỗ sáng nhất (L* p90)", "z", ">", "z ≥ 1,86 (mask)", "box AUC 0,61", "", "chỉ Hydro", "", "CHỜ ANDY REVIEW")
    add("2", "L_p10", "Độ sáng chỗ tối nhất (L* p10)", "z", "<", "yếu (box AUC 0,58)", f"box: AUC {b['L_p10']['auc_lv']:.2f}", "", "chỉ LineVue", "LineVue tối hơn nền", "CHỜ ANDY REVIEW")
    add("2", "lech_huong", "Hướng vân lệch sợi", "z", ">", "z ≥ 3,27 (mask)", "box AUC 0,68", "", "Hydro (mask)", "", "CHỜ ANDY REVIEW")
    add("LOẠI", "coh", "Độ đồng hướng vân (coh)", "z", "<", "đổi chiều theo cáp (C2 + / C3 −)", "box AUC 0,40", "", "không dùng", "", "CHỜ ANDY REVIEW")
    add("LOẠI", "L_tb", "Độ sáng trung bình L*", "z", ">", "mask AUC 0,85 nhưng yếu C1", "NGƯỢC chiều (box AUC 0,41)", "", "không dùng chung", "", "CHỜ ANDY REVIEW")
    R.append(["scratch", "QUYẾT", "luat_scratch", "LUẬT QUYẾT ĐỊNH", "—", "—",
              "góc ≥ 10° + (nhám HOẶC cạnh) + ≥ 1 dấu hiệu tầng 2 → tự nhận; chỉ tầng 1 → báo người", "Hydro mask: luật ≥ 2 / 5 bắt 84 % box · 91 % vết · báo nhầm 4,9 %", "", 142,
              "chưa kiểm", "", "", "", "", "tự nhận / báo người / bỏ", "chưa kiểm cáp mới + vùng máy tạo (ALN-279)", "CHỜ ANDY REVIEW", ng, HOM_NAY])
    return R


def lop_khac_rows(d):
    CT = {c["ma"]: c for c in d["chi_tieu"]}
    TANG = {"chinh": "1", "phu": "2", "tong_quat": "z (sơ bộ)"}
    R = []
    for L in d["bang_loi"]:
        if L["lop"] == "scratch":
            continue
        gop = {}
        for c in L["chi_tieu"]:
            g = gop.setdefault(c["ma"], dict(c))
            for k in ("dai_hy", "dai_lv", "nguong"):
                if c.get(k) and c[k] != "—":
                    g[k] = c[k]
            if c["vai_tro"] == "chinh":
                g["vai_tro"] = "chinh"
        for ma, c in gop.items():
            ct = CT.get(ma, {})
            R.append([L["lop"], TANG.get(c["vai_tro"], c["vai_tro"]), ma, ct.get("ten", ma), ct.get("don_vi", ""), "",
                      c.get("nguong", ""), c.get("dai_hy", "—"), "", "", "", c.get("dai_lv", "—"), "", "",
                      "", "chờ khảo sát đủ (ALN-278)", "từ yaml bang_loi — chưa khảo sát theo quy trình mới", c.get("trang_thai", ""),
                      f"configs/tieu_chuan_ky_thuat.yaml · {c.get('nguon', '')}", HOM_NAY])
    return R


def lich_su_rows(d):
    return [[L["lop"], c["ma"], c["vai_tro"], c.get("nguong", ""), c.get("dai_hy", ""), c.get("dai_lv", ""), c.get("nguon", ""), c.get("trang_thai", "")]
            for L in d["bang_loi"] for c in L["chi_tieu"]]


def ghi(wb, bang, lich_su):
    from openpyxl.styles import Font, PatternFill, Alignment
    for s in ("BANG_CHINH", "LICH_SU"):
        if s in wb.sheetnames:
            del wb[s]
    ws = wb.create_sheet("BANG_CHINH", 0)
    ws.append(COT)
    for r in bang:
        ws.append(r)
    mau = {"HYDRO": "DDEBF7", "LINEVUE": "FCE4D6", "CHUNG": "E2EFDA"}
    for c in ws[1]:
        c.font = Font(bold=True); c.alignment = Alignment(wrap_text=True, vertical="top")
        c.fill = PatternFill("solid", fgColor=next((v for k, v in mau.items() if str(c.value).startswith(k)), "D9D9D9"))
    for row in ws.iter_rows(min_row=2):
        for c in row:
            c.alignment = Alignment(wrap_text=True, vertical="top")
        if row[1].value in ("1", "QUYẾT"):
            row[1].font = Font(bold=True, color="C00000")
    for i, w in enumerate([12, 8, 14, 26, 8, 6, 26, 34, 8, 7, 26, 30, 8, 7, 12, 26, 34, 14, 30, 11], 1):
        ws.column_dimensions[ws.cell(1, i).column_letter].width = w
    ws.freeze_panes = "D2"; ws.auto_filter.ref = ws.dimensions
    w2 = wb.create_sheet("LICH_SU", 1); w2.append(["Lớp", "Mã", "Vai trò", "Ngưỡng", "Dải Hydro", "Dải LineVue", "Nguồn", "Trạng thái"])
    for r in lich_su:
        w2.append(r)
    for c in w2[1]:
        c.font = Font(bold=True)


def main():
    from openpyxl import load_workbook
    wb = load_workbook(XLSX)
    if "BANG_CHINH" in wb.sheetnames and "--ghi-de" not in sys.argv:
        print("BANG_CHINH đã có — Andy sửa thẳng trong Excel; dùng --ghi-de để dựng lại."); return
    d = yaml.safe_load(YAML.read_text(encoding="utf-8"))
    bang = scratch_rows() + lop_khac_rows(d)
    ghi(wb, bang, lich_su_rows(d))
    wb.save(XLSX)
    print("BANG_CHINH:", len(bang), "dòng →", XLSX.relative_to(ROOT))


if __name__ == "__main__":
    main()
