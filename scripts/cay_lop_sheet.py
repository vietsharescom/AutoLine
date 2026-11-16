"""ALN-300: sinh sheet cây lớp + ánh xạ (CANONICAL_TAXONOMY_v0.1.xlsx) + thống kê phủ nhãn LineVue nhóm Andy v3.

python scripts/cay_lop_sheet.py [--out <thư mục>]
"""
import argparse
import collections
import csv
import glob
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from autoline import canonical_taxonomy as ct  # noqa: E402

OUT = ROOT / "docs/records/reports/ALN-RPT-046_20261113_KE_HOACH_TRIEN_KHAI_SAU_TU_VAN_CONS066/V1_CAY_LOP"


# Ca mơ hồ Andy xem + căn cứ (nguồn: tệp QĐ docs/records/source/ + EXP-065 README; số box / ảnh / video đếm từ nhom_andy_v3)
CA_MO_HO = [
    ("M1", "gouge-nick (Andy 87 box) → LONG_SCRATCH", "QĐ 213 / 214: số đo gouge ↔ scratch không tách (sâu AUC 0,53–0,57 · mất vật liệu 0,52–0,54 · rộng 0,70; EXP-065 §8.2)",
     "87 box / 19 ảnh / 8 video; box GPT (RPT-030 v3), Andy đặt tên", "Đồng ý gộp — v0.1 lần đầu Claude để GOUGE_NICK riêng là sai", "Andy: gộp long scratch (QĐ 278)"),
    ("M2", "abrasion = lớp LineVue (Hydro không có) → ABRASION (L2 dưới MATERIAL_REMOVAL từ QĐ 289)", "QĐ 212 (định nghĩa Andy: ma sát cạ, càng to càng sáng càng nặng) + QĐ 215 (sáng nổi + phá vân + bóng mịn); EXP-065 §8.9: tách scratch AUC 0,82 · deposit 0,78–0,81; KHÔNG tách crushed Hydro",
     "48 box / 22 ảnh / 10 video; box GPT lỏng (RPT-030 v3 40 + EXP-045 8), 1 người xếp; GPT gọi abrasion 120 lần, Andy đồng ý 18 (15 %)", "Giữ, ghi PILOT; đo lại trên box chặt (V4) + người 2 (D9) trước khi FINAL", "Andy: tách abrasion (QĐ 278)"),
    ("M3", "welded_doc / welded strand cột lop_andy → WELDED_STRAND", "QĐ 220: welded = kim loại chảy; 32 / 36 ảnh welded cũ → deposit", "nhom_andy v4: welded 0 (4 box v3 → deposit, QĐ 283)", "Giữ; không chảy → DEPOSIT", "Andy: welded theo Hydro (chảy, kể cả đứt); LineVue 1 mẫu chảy; overheat dộp = deposit (QĐ 279)"),
    ("M4", "thư mục Andy1011 'space strand' → SPACED_STRAND", "định nghĩa Hydro S1 (thấy / không thấy lớp dưới); LineVue chưa có mẫu xác nhận (REF-018 dòng 7)", "Andy1011/space strand (ngoài git)", "Andy xác nhận hở thật, không phải khe bụi N03", "Andy: hở sợi, theo Hydro (QĐ 281)"),
    ("M5", "oxy hoá / rỗ · khác (corrosion / bóc lớp) → UNCERTAIN", "REF-017 'C tạm', chưa QĐ", "khác 5 box / 2 khung / 1 video (EXP-065 §8)", "Giữ chưa chắc tới khi đủ mẫu", "Andy: gom vào lớp OTHER cùng bụi mốc / đổi màu / bóng / corrosion (QĐ 280)"),
    ("M7", "deposit dạng D-d 'chảy TRÀN mặt cáp' (QĐ 258) → WELDED_STRAND?", "QĐ 258 (Claude diễn giải: chảy tràn chưa đứt = deposit nặng) ↔ QĐ 279 (welded theo Hydro = kim loại chảy)", "MC 7 khung 76 · MC 20 khung 1", "Theo QĐ 279: chảy = welded", "Andy: deposit (QĐ 283 mục 4)"),
    ("M6", "lop_crush_scratch · chuỗi khong_vet + abrasion_nhe → CONFLICT_REVIEW", "RPT-046 §3.2: mâu thuẫn → người phân xử, không bỏ phiếu", "9 box (cột lop_andy) — tấm V1_CAY_LOP/M6_9_box.png", "Giữ — người phân xử từng box", "Andy xét từng box (QĐ 284): F073 / F137 không lỗi · F118 / F126 / F144 / F145 abrasion ghi nhận, không lỗi · F117 / F147 abrasion · F066 scratch nặng"),
]


def thong_ke(cay, ax):
    f = glob.glob(str(ROOT / "experiments/ALN-EXP-065_*/nhom_andy_v5_20261113.csv"))
    rows = list(csv.DictReader(open(f[0], encoding="utf-8-sig")))
    node = collections.Counter()
    tt = collections.Counter()
    for r in rows:
        k = ct.tra("linevue_nhom_andy", r["nhom_andy"], ax, cay)
        node[(k["dich"] or "(chưa ánh xạ)", k["do_tin"])] += 1
        c = ct.tra_chuoi_the("linevue_lop_andy", r["lop_andy"], ax, cay)
        tt[c["trang_thai"] or "rõ"] += 1
    gpt = collections.Counter()
    for r in rows:
        g = ct.tra("gpt_tu_khoa", r["ten_gpt"], ax, cay)
        gpt[g.get("trang_thai") or g["dich"]] += 1
    return len(rows), node, tt, gpt


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=str(OUT))
    ap.add_argument("--ten", default="CANONICAL_TAXONOMY_v1.0.xlsx", help="tên tệp (tệp cũ đang mở trong Excel → đặt tên khác)")
    a = ap.parse_args()
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    cay = ct.load_cay()
    ax = ct.load_anh_xa(cay=cay)
    c_rows, a_rows = ct.dong_phang(cay, ax)
    n, node, tt, gpt = thong_ke(cay, ax)

    from openpyxl import Workbook
    from openpyxl.styles import Font, PatternFill
    # Tin #1420: mỗi lớp link về bảng đặc tính kỹ thuật REF-018 V3 (sheet DT20_C_MACHINE_SPEC, mã DTnn — configs/ref018_v3/ma_sheet.yaml) — số đặc tính · MEASURED · mức (QĐ 288)
    from autoline import ref018_v3 as v3
    feats = v3.load_machine()["features"]
    v3_rel = "../../../references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx"
    dt = {}
    for i, f in enumerate(feats):
        x = dt.setdefault(f["node"], {"dong": i + 2, "n": 0, "meas": 0, "muc": []})
        x["n"] += 1
        x["meas"] += f["trang_thai"] == "MEASURED"
        if f.get("vai_tro") == "muc_do":
            h = f["theo_nguon"]["hydro"]
            x["muc"].append(f"{f['ten'].split(':')[0].replace('Mức ', '')}: {f['ten'].split(': ')[1]} {h['nguong']} (AUC {h['auc']} {h.get('ktc_video')})")
    wb = Workbook()
    for ten, rows in (("cay_lop", c_rows), ("anh_xa", a_rows)):
        ws = wb.active if ten == "cay_lop" else wb.create_sheet(ten)
        ws.title = ten
        khoa = "id" if ten == "cay_lop" else "dich"
        ws.append(list(rows[0]) + ["dac_tinh_ky_thuat (REF-018 V3)", "muc_do_so (QĐ 288)"])
        for r in rows:
            x = dt.get(r[khoa])
            ws.append([str(v) for v in r.values()] + ([f"{x['n']} dòng · MEASURED {x['meas']}", " | ".join(x["muc"])] if x else ["", ""]))
            if x:
                c = ws.cell(ws.max_row, len(rows[0]) + 1)
                c.hyperlink = f"{v3_rel}#'DT20_C_MACHINE_SPEC'!A{x['dong']}"
                c.font = Font(color="0563C1", underline="single")
        for c in ws[1]:
            c.font = Font(bold=True)
        if ten == "anh_xa":
            vang = PatternFill("solid", fgColor="FFF2CC")
            i_mh = list(rows[0]).index("mo_ho")
            for row in ws.iter_rows(min_row=2):
                if row[i_mh].value:
                    for c in row:
                        c.fill = vang
        ws.freeze_panes = "A2"
    ws = wb.create_sheet("phu_nhan_linevue")
    ws.append(["node (nhom_andy v5)", "do_tin (độ tin ánh xạ nhãn — exact · high: QĐ Andy · medium: Claude suy · low: gợi ý · none)", "số box"])
    for (k, d), v in sorted(node.items(), key=lambda x: -x[1]):
        ws.append([k, d, v])
    ws.append([])
    ws.append(["trạng thái chuỗi lop_andy", "", "số box"])
    for k, v in tt.most_common():
        ws.append([k, "", v])
    ws.append([])
    ws.append(["tên GPT → node", "", "số box"])
    for k, v in gpt.most_common():
        ws.append([k, "", v])
    ws = wb.create_sheet("ca_mo_ho", 0)
    ws.append(["mã", "ca", "căn cứ (QĐ / số đo)", "dữ liệu đếm được", "Claude khuyên", "Andy"])
    for r in CA_MO_HO:
        ws.append(list(r) + [""] * (6 - len(r)))
    for c in ws[1]:
        c.font = Font(bold=True)
    for col, w in zip("ABCDEF", (6, 42, 70, 48, 40, 16)):
        ws.column_dimensions[col].width = w
    p = out / a.ten
    wb.save(p)
    print(f"ghi {p.relative_to(ROOT)} · nodes {len(c_rows)} · dòng ánh xạ {len(a_rows)} (mơ hồ {sum(1 for r in a_rows if r['mo_ho'])}) · box CSV {n}")
    print("node:", dict(node))
    print("lop_andy:", dict(tt))
    print("gpt:", dict(gpt))


if __name__ == "__main__":
    main()
