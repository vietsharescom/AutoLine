#!/usr/bin/env python3
"""Sinh BẢNG YÊU CẦU KỸ THUẬT AutoLine (Excel có link) từ nguồn duy nhất configs/tieu_chuan_ky_thuat.yaml.

    python scripts/tieu_chuan.py            # sinh docs/records/references/ALN-REF-018/ALN-REF-018_TIEU_CHUAN_KY_THUAT.xlsx
    python scripts/tieu_chuan.py --kiem     # chỉ kiểm: id trùng · cột thiếu · link ảnh / tài liệu không tồn tại → exit 1

Sửa ngưỡng: sửa YAML (git ghi lịch sử) rồi chạy lại. KHÔNG sửa tay tệp Excel.
"""
import argparse
import os
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
NGUON = ROOT / "configs" / "tieu_chuan_ky_thuat.yaml"
OUT = ROOT / "docs" / "records" / "references" / "ALN-REF-018" / "ALN-REF-018_TIEU_CHUAN_KY_THUAT.xlsx"
COT = [("id", "Mã", 8), ("tang", "Tầng", 14), ("nhom", "Nhóm", 11), ("ten", "Tên yêu cầu", 30), ("don_vi", "Đơn vị", 11),
       ("thong_so", "Thông số kỹ thuật (giá trị chuẩn / đo được)", 42), ("nguong", "Ngưỡng detect / chấp nhận", 36),
       ("tc_hydro", "TIÊU CHUẨN HYDRO", 40), ("tc_linevue", "TIÊU CHUẨN LINEVUE", 40), ("tc_tong_hop", "TIÊU CHUẨN TỔNG HỢP (AutoLine)", 40),
       ("mo_ta", "Mô tả nhận dạng", 42), ("dac_trung", "Đặc trưng đã trích (số đo thật)", 32), ("anh", "Ảnh mẫu (link)", 30),
       ("tai_lieu", "Tài liệu (link)", 30), ("nguon", "Nguồn (V0 đo · V1 tài liệu · V3 ước)", 13), ("trang_thai", "Trạng thái", 10),
       ("viec", "Việc kế / cách cập nhật", 32), ("dung_cho", "Dùng cho", 20)]
DUNG_CHO_NHOM = {"Khoảng cách": "Build box", "Nhiều vết": "Build box", "Cỡ box": "Build box", "Mask": "Build box (không vận hành)",
                 "Vỏ bao": "Kiểm box (chặn cực đoan)", "Tách lớp": "Đặt tên", "Vận hành": "Vận hành detect", "Chấm": "Chấm / nghiệm thu",
                 "Đo công": "Đo công người", "Train": "Train", "Hồ sơ": "Hồ sơ bộ", "Quy ước vẽ": "Build box", "Quy ước": "Build box"}
DUNG_CHO_DT = {"Hình học": "Build box (gộp / tách / vỏ bao) · Đặt tên (tách lớp theo dáng)",
               "Ánh sáng": "Đặt tên — gợi ý, yếu (cần thêm dữ liệu)", "Pixel": "Đặt tên (vd crushed / welded theo vân) · gắn cờ nhãn nghi sai"}


def dung_cho(r):
    if r.get("dung_cho"):
        return r["dung_cho"]
    t = r["tang"]
    if t.startswith("1"):
        return "Chuẩn ảnh (trước detect)"
    if t.startswith("2 Lỗi (A)"):
        return DUNG_CHO_NHOM.get(r.get("nhom"), "Detect · Đặt tên · Build box")
    if t.startswith("2 Lỗi (B)"):
        return "Detect (ngưỡng báo)"
    if t.startswith("2 Không lỗi"):
        return "Lọc (không vẽ)"
    if t.startswith("2 Đặt tên"):
        return "Đặt tên"
    return DUNG_CHO_NHOM.get(r.get("nhom"), "")
MAU = {"CO": "C6EFCE", "TAM": "FFEB9C", "CHUA": "FFC7CE"}
BAT_BUOC = ("id", "tang", "ten", "don_vi", "trang_thai")


def kiem(d):
    """→ danh sách lỗi (chuỗi)."""
    loi, thay = [], set()
    for r in d["dong"]:
        for k in BAT_BUOC:
            if not str(r.get(k, "")).strip():
                loi.append(f"{r.get('id', '?')}: thiếu cột {k}")
        if r["id"] in thay:
            loi.append(f"{r['id']}: trùng id")
        thay.add(r["id"])
        if r.get("trang_thai") not in MAU:
            loi.append(f"{r['id']}: trang_thai phải là CO / TAM / CHUA")
        for k in ("anh", "tai_lieu"):
            for p in r.get(k) or []:
                if not (ROOT / p).exists():
                    loi.append(f"{r['id']}: link {k} không tồn tại → {p}")
    return loi


def sinh(d):
    from openpyxl import Workbook
    from openpyxl.styles import Alignment, Font, PatternFill
    wb = Workbook()
    ws = wb.active
    ws.title = "Tieu chuan ky thuat"
    ws.append([f"AutoLine — BẢNG YÊU CẦU KỸ THUẬT v{d['phien_ban']} ({d['ngay']}) · nguồn: configs/tieu_chuan_ky_thuat.yaml · "
               "sửa YAML rồi chạy scripts/tieu_chuan.py — không sửa tay tệp này"])
    ws["A1"].font = Font(bold=True, size=12)
    ws.append([c[1] for c in COT])
    for i, (_, _, w) in enumerate(COT, start=1):
        ws.column_dimensions[ws.cell(row=2, column=i).column_letter].width = w
        c = ws.cell(row=2, column=i)
        c.font = Font(bold=True, color="FFFFFF")
        c.fill = PatternFill("solid", fgColor="1F4E78")
        c.alignment = Alignment(wrap_text=True, vertical="center")
    goc = OUT.parent
    for r in d["dong"]:
        hang = ws.max_row + 1
        for j, (k, _, _) in enumerate(COT, start=1):
            v = r.get(k, "")
            c = ws.cell(row=hang, column=j)
            if k in ("anh", "tai_lieu"):
                ds = v or []
                c.value = "\n".join(Path(p).name for p in ds)
                if ds:
                    c.hyperlink = os.path.relpath(ROOT / ds[0], goc).replace("\\", "/")
                    c.font = Font(color="0563C1", underline="single")
                    if len(ds) > 1:
                        c.value += f"\n(+{len(ds) - 1} — xem cột ghi chú / YAML)"
            elif k == "dung_cho":
                c.value = dung_cho(r)
            else:
                c.value = str(v) if v is not None else ""
            c.alignment = Alignment(wrap_text=True, vertical="top")
        ws.cell(row=hang, column=[x[0] for x in COT].index("trang_thai") + 1).fill = PatternFill("solid", fgColor=MAU[r["trang_thai"]])
    ws.freeze_panes = "E3"
    ws.auto_filter.ref = f"A2:{ws.cell(row=2, column=len(COT)).column_letter}{ws.max_row}"
    # trang link đầy đủ (mỗi link một dòng, bấm được)
    wl = wb.create_sheet("Link day du")
    wl.append(["Mã", "Loại", "Đường dẫn"])
    for r in d["dong"]:
        for k in ("anh", "tai_lieu"):
            for p in r.get(k) or []:
                wl.append([r["id"], "ảnh" if k == "anh" else "tài liệu", p])
                c = wl.cell(row=wl.max_row, column=3)
                c.hyperlink = os.path.relpath(ROOT / p, goc).replace("\\", "/")
                c.font = Font(color="0563C1", underline="single")
    wl.column_dimensions["C"].width = 110
    # hiện trạng dữ liệu theo từng loại lỗi (MIN / MAX gộp Hydro + LineVue) — từ khảo sát toàn bộ
    ks = ROOT / "docs/records/references/ALN-REF-018/khao_sat_toan_bo.json"
    if ks.exists():
        import json
        K = json.loads(ks.read_text(encoding="utf-8"))
        wh = wb.create_sheet("Hien trang theo loi", 1)
        wh.append([f"HIỆN TRẠNG DỮ LIỆU THEO LOẠI LỖI — gộp TOÀN BỘ nhãn LineVue (pilot · E2 · E3 · Q4 · L01) + Hydro (3 cáp) · "
                   f"nguồn {ks.relative_to(ROOT).as_posix()} · sinh bằng khao_sat_toan_bo.py"])
        wh["A1"].font = Font(bold=True)
        tieu = ["Loại lỗi", "Thông số", "Đơn vị", "Bộ", "Số box", "MIN", "p10", "Trung vị", "p90", "MAX", "MIN từ ảnh", "MAX từ ảnh"]
        wh.append(tieu)
        for i, w in enumerate((16, 26, 8, 10, 8, 8, 8, 9, 8, 8, 30, 30), start=1):
            c = wh.cell(row=2, column=i)
            c.font = Font(bold=True, color="FFFFFF")
            c.fill = PatternFill("solid", fgColor="1F4E78")
            wh.column_dimensions[c.column_letter].width = w
        TS = [("canh_ngan_soi", "Bề ngang (mảnh ↔ to)", "sợi", "ngan"), ("canh_ngan_px", "Bề ngang", "px", "ngan"),
              ("canh_dai_soi", "Chiều dài", "sợi", "dai"), ("canh_dai_px", "Chiều dài", "px", "dai"),
              ("dai_tren_rong", "Dài / rộng (thuôn)", "lần", "ti_le"), ("dien_tich_soi2", "Diện tích", "sợi²", None)]
        bo = [("Hai bộ", K["HAI_BO"]), ("LineVue", K["linevue"]["TONG"]), ("Hydro", K["hydro"]["TONG"])]
        mau_bo = {"Hai bộ": "DDEBF7", "LineVue": "FFFFFF", "Hydro": "F2F2F2"}
        for lop in sorted(K["HAI_BO"]["theo_lop"]):
            for key, ten, dv, mm in TS:
                for tb, T in bo:
                    x = T["theo_lop"].get(lop)
                    if not x:
                        wh.append([lop, ten, dv, tb, 0])
                        continue
                    p = x[key]
                    tu = x.get("min_max_tu", {}).get(mm, {}) if mm else {}
                    wh.append([lop, ten, dv, tb, x["so_box"], p["min"], p["p10"], p["trung_vi"], p["p90"], p["max"], tu.get("min", ""), tu.get("max", "")])
                    for j in range(1, 13):
                        wh.cell(row=wh.max_row, column=j).fill = PatternFill("solid", fgColor=mau_bo[tb])
        wh.freeze_panes = "E3"
        wh.auto_filter.ref = f"A2:L{wh.max_row}"
    # đặc tính kỹ thuật mọi lớp (hình học + ánh sáng + pixel) — từ dac_tinh_tat_ca.json
    dt = ROOT / "docs/records/references/ALN-REF-018/dac_tinh_tat_ca.json"
    if dt.exists():
        import json
        D = json.loads(dt.read_text(encoding="utf-8"))
        wd = wb.create_sheet("Dac tinh theo loi", 1)
        wd.append([f"ĐẶC TÍNH KỸ THUẬT TỪNG LOẠI LỖI — {D['ghi_chu']} · nguồn {dt.relative_to(ROOT).as_posix()}"])
        wd["A1"].font = Font(bold=True)
        tieu = ["Loại lỗi", "Nhóm", "Đặc tính", "Đơn vị", "Bộ", "Số box", "MIN", "p10", "Trung vị", "p90", "MAX", "Độ tách so lớp khác", "Chiều", "Dùng cho"]
        wd.append(tieu)
        for i, w in enumerate((15, 10, 34, 11, 9, 7, 8, 8, 9, 8, 8, 10, 9, 44), start=1):
            c = wd.cell(row=2, column=i)
            c.font = Font(bold=True, color="FFFFFF")
            c.fill = PatternFill("solid", fgColor="1F4E78")
            wd.column_dimensions[c.column_letter].width = w
        for lop in sorted(D["hai_bo"]):
            for k, m in D["dac_tinh"].items():
                for tb, T in (("Hai bộ", D["hai_bo"].get(lop)), ("LineVue", D["linevue"].get(lop)), ("Hydro", D["hydro"].get(lop))):
                    if not T:
                        continue
                    p = T[k]
                    tach = p.get("do_tach_so_lop_khac", "")
                    wd.append([lop, m["nhom"], m["ten"], m["don_vi"], tb, T["so_box"], p.get("min"), p.get("p10"), p.get("trung_vi"),
                               p.get("p90"), p.get("max"), tach, p.get("chieu", ""), DUNG_CHO_DT[m["nhom"]]])
                    if isinstance(tach, float) and tach >= 0.75:
                        wd.cell(row=wd.max_row, column=12).fill = PatternFill("solid", fgColor="C6EFCE")
        wd.freeze_panes = "F3"
        wd.auto_filter.ref = f"A2:N{wd.max_row}"
    # tóm tắt trạng thái
    wt = wb.create_sheet("Tom tat")
    wt.append(["Tầng", "CO", "TAM", "CHUA", "Tổng"])
    tang = {}
    for r in d["dong"]:
        tang.setdefault(r["tang"], {"CO": 0, "TAM": 0, "CHUA": 0})[r["trang_thai"]] += 1
    for t, v in tang.items():
        wt.append([t, v["CO"], v["TAM"], v["CHUA"], sum(v.values())])
    OUT.parent.mkdir(parents=True, exist_ok=True)
    wb.save(OUT)
    return tang


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--kiem", action="store_true")
    a = ap.parse_args(argv)
    d = yaml.safe_load(NGUON.read_text(encoding="utf-8"))
    loi = kiem(d)
    for x in loi:
        print("LỖI:", x)
    if a.kiem or loi:
        print(f"tieu_chuan: {len(d['dong'])} dòng · {len(loi)} lỗi")
        return 1 if loi else 0
    tang = sinh(d)
    print(f"tieu_chuan: {len(d['dong'])} dòng → {OUT.relative_to(ROOT)} · {tang}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
