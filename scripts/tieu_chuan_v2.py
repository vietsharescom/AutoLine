#!/usr/bin/env python3
"""Bảng tiêu chuẩn kỹ thuật v2 (Andy Tin #1068, phiên 39): sinh workbook THEO CHỦ ĐỀ từ configs/tieu_chuan_ky_thuat.yaml (nguồn duy nhất).
  python scripts/tieu_chuan_v2.py  → docs/records/references/ALN-REF-018/ALN-REF-018_TIEU_CHUAN_KY_THUAT_V2.xlsx
Sheet: 0 Hướng dẫn · 1 Ma trận lớp · 2 Đặc tính lỗi (dải + ngưỡng phát hiện) · 3 Thang mức · 4 Không lỗi & sát ngưỡng · 5 Quy ước box
· 6 Chuẩn ảnh · 7 Chỉ tiêu đo · 8 Tên lớp · 9 Hồ sơ dữ liệu · 10 Tất cả dòng (truy vết). Không sửa tay Excel — sửa YAML rồi chạy lại."""
import sys
from pathlib import Path

import yaml
from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side

ROOT = Path(__file__).resolve().parents[1]
YAML = ROOT / "configs" / "tieu_chuan_ky_thuat.yaml"
OUT = ROOT / "docs/records/references/ALN-REF-018/ALN-REF-018_TIEU_CHUAN_KY_THUAT_V2.xlsx"
NHOM = ["1 Độ sáng", "2 Kết cấu", "3 Màu", "4 Hình học", "5 Hình dạng sợi", "6 Tổng quát (z)"]  # 6: EXP-095 (QĐ 259 / 260)
VT = {"chinh": "✅ chính", "phu": "➕ phụ", "tong_quat": "🌐 tổng quát"}
TT = {"CO": "CÓ", "TAM": "TẠM", "CHUA": "CHƯA", "REVIEW": "CHỜ ANDY REVIEW"}
FILL_H = PatternFill("solid", fgColor="1F4E78")
FILL_TT = {"CÓ": PatternFill("solid", fgColor="C6EFCE"), "TẠM": PatternFill("solid", fgColor="FFEB9C"), "CHƯA": PatternFill("solid", fgColor="F4CCCC"), "CHỜ ANDY REVIEW": PatternFill("solid", fgColor="D9E1F2")}
FILL_LOP = PatternFill("solid", fgColor="DDEBF7")
BD = Border(*(Side(style="thin", color="BFBFBF"),) * 4)
QUY_UOC_REF016 = [  # REF-016 v1.4 (QĐ 133 / 164 / 171 / 174 / 176 / 177) — quy ước vẽ box (không có trong `dong`)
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


def _ws(wb, ten, cot, rong, first=False):
    ws = wb.active if first else wb.create_sheet(ten)
    ws.title = ten
    ws.append(cot)
    for i, w in enumerate(rong, 1):
        ws.column_dimensions[ws.cell(1, i).column_letter].width = w
        c = ws.cell(1, i)
        c.font, c.fill, c.alignment = Font(bold=True, color="FFFFFF"), FILL_H, Alignment(wrap_text=True, vertical="center")
    ws.freeze_panes = "B2"
    return ws


def _xong(ws, cot_tt=None):
    for row in ws.iter_rows(min_row=2):
        for c in row:
            c.alignment = Alignment(wrap_text=True, vertical="top")
            c.border = BD
        if cot_tt:
            c = row[cot_tt - 1]
            if c.value in FILL_TT:
                c.fill = FILL_TT[c.value]
    ws.auto_filter.ref = ws.dimensions


def sinh(d):
    R = {r["id"]: r for r in d["dong"]}
    CT = {c["ma"]: c for c in d["chi_tieu"]}
    wb = Workbook()
    # 0 Hướng dẫn
    ws = _ws(wb, "0 Huong dan", ["Mục", "Nội dung"], [26, 120], first=True)
    for r in [
        ("Mục đích", "Mỗi lớp lỗi có tính chất riêng → được nhận bằng một nhóm CHỈ TIÊU đo pixel, mỗi chỉ tiêu có DẢI THÔNG SỐ đo trên mẫu thật và NGƯỠNG PHÁT HIỆN."),
        ("Quy trình detect 6 bước", "1 Cắt dải cáp (SAM 3) + đo bề rộng sợi + chuẩn hoá bóng → 2 Tìm vết THẤY RÕ (tương phản ≥ 0,30) → 3 Loại KHÔNG LỖI (sheet 4: bóng mép, chấm mốc, sát ngưỡng, loá) → "
                                     "4 Quyết LỚP theo chỉ tiêu chính (sheet 1–2) → 5 Gộp / tách box theo QUY ƯỚC (sheet 5) → 6 Gán MỨC (sheet 3)"),
        ("Đơn vị", "Không dùng độ sáng 0–255 trực tiếp: tỉ lệ so NỀN cùng sợi (tương phản, coh, cạnh) · lần độ nhám nền (sáng nổi, z) · bề rộng sợi (dài, rộng, sợi²) · CIELAB (màu). Định nghĩa: sheet 7."),
        ("Cách đọc dải", "trung vị [p10–p90] đo theo KHỐI VẾT (EXP-067 khối v3), LineVue và Hydro ghi riêng (camera / cách vẽ khác). Ngưỡng chỉ có nghĩa khi đo CÙNG cách."),
        ("Trạng thái", "CÓ = đã dùng được · TẠM = ngưỡng chọn trên mẫu nhỏ / chưa kiểm độc lập (chỉ cờ, không tự xoá box — QĐ 173) · CHƯA = chưa có số"),
        ("Nguồn", f"configs/tieu_chuan_ky_thuat.yaml (phiên bản {d.get('phien_ban')}) — sửa YAML rồi chạy `python scripts/tieu_chuan_v2.py`; KHÔNG sửa tay Excel. Cột 'Mã nguồn' = mã dòng gốc (sheet 10)."),
        ("Giới hạn hiện tại", "Ngưỡng đa số TẠM; thang mức là ĐỀ XUẤT (Tin #1055 / #1057 / #1060) chưa kiểm; chưa đo vết SÁNG (ALN-228); crushed cần hình dạng sợi (ALN-225); deposit ↔ mốc chưa khép (EXP-073)."),
    ]:
        ws.append(r)
    _xong(ws)
    # 1 Ma trận lớp
    ws = _ws(wb, "1 Ma tran lop", ["Lớp", "Bản chất"] + NHOM + ["Trạng thái mức"], [22, 34] + [34] * len(NHOM) + [22])
    for L in d["bang_loi"]:
        o = {n: [] for n in NHOM}
        for c in L["chi_tieu"]:
            o[CT[c["ma"]]["nhom"]].append(f"{VT[c['vai_tro']]} {CT[c['ma']]['ten']}: {c['nguong']}")
        ws.append([L["ten"], L["ban_chat"]] + ["\n".join(o[n]) or "—" for n in NHOM] + [L["muc"]["trang_thai"]])
    for r in [("Mốc / chấm đen (KHÔNG lỗi)", "Bụi bẩn bám", R["T2-D1"]["nguong"] + " — " + R["T2-D1"]["mo_ta"], "—", "C* ≥ 10 → mốc / bụi (T2-S16)", "< 0,014 sợi² (T2-S16)", "—", "TẠM"),
              ("Loá / bóng mép (KHÔNG lỗi)", "Phản sáng mặt trụ", "sáng", "coh ≥ 0,99 vân nguyên (T2-S1)", "—", "sát mép < 0,25 sợi, dài ≥ 0,5, dài / rộng ≥ 4 (T2-S15)", "—", "TẠM")]:
        ws.append(list(r))
    _xong(ws)
    for row in ws.iter_rows(min_row=2, max_col=1):
        row[0].fill, row[0].font = FILL_LOP, Font(bold=True)
    # 2 Đặc tính lỗi
    ws = _ws(wb, "2 Dac tinh loi", ["Lớp", "Nhìn thấy", "Cách detect (thứ tự)", "Nhóm", "Chỉ tiêu", "Đơn vị", "Vai trò", "NGƯỠNG PHÁT HIỆN",
                                     "Dải LineVue", "Dải Hydro", "Mã nguồn", "Trạng thái"], [20, 30, 36, 14, 20, 12, 10, 34, 30, 26, 10, 10])
    for L in d["bang_loi"]:
        for i, c in enumerate(L["chi_tieu"]):
            ct = CT[c["ma"]]
            ws.append([L["ten"] if i == 0 else "", L["nhin_thay"] if i == 0 else "", L["detect"] if i == 0 else "", ct["nhom"], ct["ten"],
                       ct["don_vi"], VT[c["vai_tro"]], c["nguong"], c["dai_lv"], c["dai_hy"], c["nguon"], TT[c["trang_thai"]]])
    _xong(ws, 12)
    # 3 Thang mức
    ws = _ws(wb, "3 Thang muc", ["Lớp", "KHÔNG LỖI", "NHẸ", "RÕ", "NẶNG", "Trạng thái", "Phân biệt với lớp dễ nhầm"], [22, 34, 30, 30, 30, 30, 50])
    for L in d["bang_loi"]:
        m = L["muc"]
        ws.append([L["ten"], m["khong_loi"], m["nhe"], m["ro"], m["nang"], m["trang_thai"], L["phan_biet"]])
    _xong(ws)
    # 4–9 từ `dong`
    cot = ["Mã", "Tên", "Ngưỡng / quy ước", "Thông số đo được", "Mô tả", "Trạng thái", "Việc kế"]
    rr = [10, 34, 44, 44, 40, 10, 34]
    def ghi(ten, chon):
        w = _ws(wb, ten, cot, rr)
        for r in d["dong"]:
            if chon(r):
                w.append([str(x) if isinstance(x, (dict, list)) else x for x in (r["id"], r.get("ten", ""), r.get("nguong", ""), r.get("thong_so", ""), r.get("mo_ta", ""), TT.get(r.get("trang_thai"), r.get("trang_thai")), r.get("viec", ""))])
        return w
    w = ghi("4 Khong loi & sat nguong", lambda r: r["id"][:4] in ("T2-D", "T2-C", "T2-B") or r["id"] in ("T2-S15", "T2-S3"))
    _xong(w, 6)
    w = ghi("5 Quy uoc box", lambda r: r["id"].startswith("T2-G") or r["id"] in ("T2-12", "T2-13"))
    w.append([])
    w.append(["REF-016", "QUY ƯỚC VẼ BOX (protocol LineVue v1.4)", "", "", "", "", ""])
    for m, nd, ng in QUY_UOC_REF016:
        w.append([m, nd, "", "", ng, "CÓ", ""])
    _xong(w, 6)
    _xong(ghi("6 Chuan anh", lambda r: r["tang"].startswith("1")), 6)
    w = _ws(wb, "7 Chi tieu do", ["Mã", "Nhóm", "Chỉ tiêu", "Đơn vị", "Cách tính", "Ý nghĩa / dùng cho", "Mã nguồn"], [12, 14, 24, 14, 60, 44, 10])
    for c in d["chi_tieu"]:
        w.append([c["ma"], c["nhom"], c["ten"], c["don_vi"], c["cach_tinh"], c["y_nghia"], c["nguon"]])
    _xong(w)
    _xong(ghi("8 Ten lop", lambda r: r["id"].startswith("T2-N")), 6)
    _xong(ghi("9 Ho so du lieu", lambda r: r["tang"].startswith("3")), 6)
    k = sorted({kk for r in d["dong"] for kk in r})
    w = _ws(wb, "10 Tat ca dong", k, [14] * len(k))
    for r in d["dong"]:
        w.append([", ".join(map(str, v)) if isinstance(v, list) else (str(v) if isinstance(v, dict) else v) for v in (r.get(kk, "") for kk in k)])
    _xong(w)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    _giu_bang_chinh(wb)
    wb.save(OUT)
    return OUT


def _giu_bang_chinh(wb):
    """QĐ 262: BANG_CHINH + LICH_SU là phần Andy sửa trong Excel → sinh lại phụ lục từ yaml KHÔNG được xoá 2 sheet này."""
    if not OUT.exists():
        return
    from openpyxl import load_workbook
    cu = load_workbook(OUT)
    if "BANG_CHINH" not in cu.sheetnames:
        return
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import bang_chinh as BC
    rows = [list(r) for r in cu["BANG_CHINH"].iter_rows(min_row=2, values_only=True) if any(v not in (None, "") for v in r)]
    ls = [list(r) for r in cu["LICH_SU"].iter_rows(min_row=2, values_only=True)] if "LICH_SU" in cu.sheetnames else []
    BC.ghi(wb, rows, ls)


def kiem(d):
    ids = {r["id"] for r in d["dong"]}
    ma = {c["ma"] for c in d.get("chi_tieu", [])}
    loi = [f"{c['ma']}: nguồn {c['nguon']} không có" for c in d.get("chi_tieu", []) if c["nguon"] not in ids]
    for L in d.get("bang_loi", []):
        for c in L["chi_tieu"]:
            if c["ma"] not in ma:
                loi.append(f"{L['lop']}: chỉ tiêu {c['ma']} chưa định nghĩa")
            if c["nguon"] not in ids:
                loi.append(f"{L['lop']}: nguồn {c['nguon']} không có")
            if c["trang_thai"] not in TT:
                loi.append(f"{L['lop']}: trạng thái {c['trang_thai']}")
        for m in ("khong_loi", "nhe", "ro", "nang", "trang_thai"):
            if m not in L["muc"]:
                loi.append(f"{L['lop']}: thiếu mức {m}")
    return loi


def main(argv=None):
    d = yaml.safe_load(YAML.read_text(encoding="utf-8"))
    loi = kiem(d)
    if loi:
        print("LỖI:", *loi, sep="\n  ")
        return 1
    print("tieu_chuan_v2:", len(d["bang_loi"]), "lớp ·", len(d["chi_tieu"]), "chỉ tiêu →", sinh(d).relative_to(ROOT))
    return 0


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main(sys.argv[1:]))
