"""Andy Tin #2283: BẢNG TỔNG Technical Specification — một chỗ, đủ, dễ tra, dễ kiểm.

Sinh sheet `DT00b_BAN_DO` trong Sổ đặc tính V3 (gọi từ scripts/ref018_v3.py --excel) gồm 3 phần:
  A. NGUỒN      — mọi tệp chứa đặc tả / ngưỡng: trạng thái (HIỆN HÀNH / ĐÓNG BĂNG / THAY) · sheet Sổ · code nào đang đọc (grep máy)
  B. NGƯỠNG     — mọi số "là lỗi / lớp / vùng" đang dùng: giá trị trong YAML ↔ giá trị VIẾT CỨNG trong code (máy tìm dòng) → KHỚP / LỆCH / ẨN / CŨ
  C. ĐẶC TÍNH   — 70 feature_id: lớp · tên · đơn vị · trạng thái · việc (Decision) · F-id (Feature Dictionary) · có trong 17 chỉ tiêu chuỗi đang chạy?
Chạy riêng: `python scripts/ban_do_dac_ta.py` in tóm tắt · `--check` in mọi dòng LỆCH / ẨN / CŨ (mã thoát 1 nếu có).
Thêm nguồn / chỗ viết cứng mới → sửa NGUON / VIET_CUNG dưới (một chỗ). 0 USD.
"""
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
V3 = ROOT / "configs/ref018_v3"
KHOA = ROOT / "configs/chuan_v02_khoa.yaml"
E140 = "experiments/ALN-EXP-140_20261116_NGUONG_VET_THEO_GOOD_ANOMALY"
E113 = "experiments/ALN-EXP-113_20261113_EXP_A_QUY_CHUAN_VE_BOX"

# A. Nguồn: (đường dẫn, trạng thái, sheet Sổ, nội dung, QĐ)
NGUON = [
    ("configs/ref018_v3/defect_spec.yaml", "HIỆN HÀNH", "DT21 · DT03 · DT13", "Phần A — định nghĩa lớp, dinh_nghia_linevue, pham_vi_gd1", "QĐ 292 · 376"),
    ("configs/ref018_v3/annotation_spec.yaml", "HIỆN HÀNH (mục spec_v0_2_qd369 = THAY bởi QĐ 372)", "DT25 · DT10 · DT11", "Phần B — quy ước vẽ box", "QĐ 292 · 369 → 372"),
    ("configs/ref018_v3/machine_spec.yaml", "HIỆN HÀNH", "DT20", "Phần C — 70 đặc tính feature_id + trạng thái 7 bậc", "QĐ 292 · 277 D10"),
    ("configs/ref018_v3/decision_spec.yaml", "HIỆN HÀNH — KHUNG (chưa có số)", "DT09 · DT09b", "Phần D — đặc tính dùng vào việc gì", "QĐ 297"),
    ("configs/ref018_v3/feature_dictionary.yaml", "HIỆN HÀNH", "DT06 · DT06b", "Phần E — công thức, F-id", "QĐ 292"),
    ("configs/ref018_v3/ma_tran_chuan.yaml", "HIỆN HÀNH", "DT05", "17 chỉ tiêu × lớp × nguồn (AUC vết ↔ nền, z)", "QĐ 260"),
    ("configs/ref018_v3/nguong_la_loi_bang_chung.yaml", "HIỆN HÀNH (máy sinh)", "DT15 (phần dưới)", "bằng chứng ngưỡng: khác nền / lớp / là lỗi / theo cáp", "QĐ 372"),
    ("configs/ref018_v3/ma_sheet.yaml", "HIỆN HÀNH", "DT00", "mã sheet ↔ ô lưu đồ", "QĐ 343"),
    ("configs/chuan_v02_khoa.yaml", "HIỆN HÀNH — KHOÁ TẠM", "DT15", "ngưỡng 'là lỗi' LineVue đang dùng", "QĐ 372"),
    ("configs/stage1_nhap.yaml", "HIỆN HÀNH", "DT01 (loai_cap)", "nháp B + loại cáp A / B / C → px / sợi", "QĐ 311"),
    ("configs/taxonomy/canonical_classes_v0.1.yaml", "HIỆN HÀNH", "DT03b", "cây lớp 8 + OTHER", "QĐ 285"),
    ("configs/taxonomy/source_class_mapping_v0.1.yaml", "HIỆN HÀNH", "DT04", "nhãn nguồn → lớp", "—"),
    ("docs/records/references/ALN-REF-018/spec_pack.json", "HIỆN HÀNH (máy sinh)", "DT07", "gói đặc tả cho model / GPT", "QĐ 340"),
    ("configs/tieu_chuan_ky_thuat.yaml", "ĐÓNG BĂNG — lịch sử (V2), không thêm ngưỡng", "— (không trong Sổ V3)", "bảng V2 cũ — đầu tệp vẫn ghi 'nguồn duy nhất' (dễ nhầm)", "QĐ 292"),
]

# B. Chỗ VIẾT CỨNG số trong code: (tệp, regex có 1 nhóm số, khoá YAML trong chuan_v02_khoa hoặc None, ý nghĩa)
VIET_CUNG = [
    (f"{E140}/vung_abrasion.py", r"\)\s*<\s*(\d+(?:\.\d+)?)\s*:", "buoc_2_la_loi.nguong", "là lỗi: cạnh − vành ≥ ngưỡng"),
    (f"{E140}/vung_abrasion.py", r"else \((\d+(?:\.\d+)?),", "buoc_4_abrasion_vung.mat_do_min", "ABRASION vùng: mật độ sáng tối thiểu"),
    (f"{E140}/vung_abrasion.py", r"else \([\d.]+, [\d.]+, (\d+(?:\.\d+)?)\)", "buoc_4_abrasion_vung.dien_tich_vung_min_soi2", "ABRASION vùng: diện tích ≥ (sợi²)"),
    (f"{E140}/vung_abrasion.py", r"kw = int\((\d+) \* SOI\)", "buoc_4_abrasion_vung.cua_so_soi", "ABRASION vùng: cửa sổ n × n sợi"),
    (f"{E140}/vung_abrasion.py", r"if dL <= (\d+(?:\.\d+)?)", "buoc_4_abrasion_vung.bo_vung_sang_chung_dL", "bỏ vùng sáng chung > +x L*"),
    (f"{E140}/vung_abrasion.py", r"canh > (\d+(?:\.\d+)?)", "buoc_4_abrasion_vung.bo_sat_mep_soi", "bỏ vùng sát mép ≤ x sợi"),
    (f"{E140}/vung_abrasion.py", r"med \+ (\d+(?:\.\d+)?) \* mad", "~buoc_4_abrasion_vung.pixel_sang", "pixel sáng: L* > trung vị + k·MAD (YAML ghi chữ '2 MAD')"),
    (f"{E140}/vung_abrasion.py", r"L <= (-?\d+(?:\.\d+)?) else", "~buoc_3_lop.chan_abrasion.khong_sang_toi", "chặn ABRASION: ΔL* ≤ x → DEPOSIT (YAML ghi chữ)"),
    (f"{E140}/vung_abrasion.py", r"s >= (\d+(?:\.\d+)?) or L", "~buoc_3_lop.chan_abrasion.phai_sang", "chặn ABRASION: phải sáng — tỉ lệ sáng ≥ x (YAML ghi chữ)"),
    (f"{E140}/vung_abrasion.py", r"^SOI = (\d+(?:\.\d+)?)", "tham_so_an.soi_px_code_cu", "px / sợi CỐ ĐỊNH (cáp A) cho mọi ảnh — YAML đúng Sổ = soi_px_theo_cap (B0a, QĐ 378)"),
    (f"{E140}/vung_abrasion.py", r"else \([\d.]+, (\d+(?:\.\d+)?),", "tham_so_an.coh_max", "coh_max = ngưỡng coh phá vân (1,0 = KHÔNG lọc theo vân)"),
    (f"{E140}/vung_abrasion.py", r"np\.ones\(\((\d+), \d+\), np\.uint8\)\) > 0", "tham_so_an.co_mask_px", "co mask dải cáp (px) trước khi tìm vùng"),
    (f"{E140}/hydro_kien_truc_moi.py", r"T_CANH = [\d.]+, [\d.]+, (\d+)", "buoc_2_la_loi.nguong", "là lỗi (bản Hydro, giai đoạn 2)"),
    (f"{E113}/dung_goi_v2.py", r"RONG_P90 = (\d+(?:\.\d+)?)", None, "CŨ v0.4 (lô 2): cờ 'nghi nặng' bề rộng ≥ x sợi — không còn trong YAML"),
    (f"{E113}/dung_goi_v2.py", r"DT_TONG = (\d+(?:\.\d+)?)", None, "CŨ v0.4 (lô 2): tổng diện tích ≥ x sợi² — không còn trong YAML"),
    (f"{E113}/dung_goi_gold14.py", r'"LONG_SCRATCH": \{"rong_p90": (\d+(?:\.\d+)?)', None, "CŨ QĐ 369 (trang G7 _14) — đã THAY bởi QĐ 372"),
]
# Code đọc bảng V2 đóng băng (lệch L2) — ghi tay vì đọc qua importlib
DOC_V2 = [(f"{E113}/danh_co_v1.py", "cờ EXP-081 'không thấy vết' / 'mốc bụi' (Stage 0 lô 1: sai 19 / 22) đọc ngưỡng từ configs/tieu_chuan_ky_thuat.yaml (V2)")]


def _lay(d, khoa):
    for k in khoa.split("."):
        if not isinstance(d, dict) or k not in d:
            return None
        d = d[k]
    return d


_PY = None


def _cac_py():
    global _PY
    if _PY is None:
        _PY = [p for g in ("src/**/*.py", "scripts/*.py", "experiments/ALN-EXP-1[3-9]*/*.py") for p in ROOT.glob(g)]
    return _PY


def ai_doc(duong):
    """Code nào nhắc tên tệp (stem) — grep máy, bỏ chính script này."""
    stem = Path(duong).stem
    ra = []
    for p in _cac_py():
        if p.name == Path(__file__).name:
            continue
        try:
            if stem in p.read_text(encoding="utf-8", errors="ignore"):
                ra.append(p.relative_to(ROOT).as_posix())
        except OSError:
            pass
    return ra


def phan_a():
    rows = []
    for duong, tt, sheet, nd, qd in NGUON:
        co = (ROOT / duong).exists()
        doc = ai_doc(duong)
        rows.append([duong if co else f"{duong} (THIẾU TỆP)", tt, sheet, nd, qd, len(doc), " · ".join(doc)])
    return rows


def phan_b():
    k = yaml.safe_load(open(KHOA, encoding="utf-8")) if KHOA.exists() else {}
    rows = []
    for tep, rx, khoa, y in VIET_CUNG:
        p = ROOT / tep
        so, dong = None, None
        if p.exists():
            for i, ln in enumerate(p.read_text(encoding="utf-8").splitlines(), 1):
                m = re.search(rx, ln)
                if m:
                    so, dong = m.group(1), i
                    break
        if khoa is None:
            gy, kq = "—", ("CŨ" if y.startswith("CŨ") else "ẨN — không có trong Sổ / YAML")
        else:
            chu = khoa.startswith("~")
            gy = _lay(k, khoa.lstrip("~"))
            if so is None:
                kq = "KHÔNG TÌM THẤY dòng trong code — kiểm lại"
            elif chu:
                kq = "KHỚP (YAML ghi chữ)" if gy is not None and str(float(so)).rstrip("0").rstrip(".").replace("-", "") in str(gy).replace(",", ".").replace("−", "") else "LỆCH (YAML ghi chữ)"
            else:
                kq = "KHỚP" if gy is not None and float(gy) == float(so) else "LỆCH"
            kq += " · code viết cứng, KHÔNG đọc YAML (L1)"
        rows.append([y, (khoa or "—").lstrip("~"), str(gy), so if so is not None else "?", f"{tep}:{dong or '?'}", kq])
    for tep, y in DOC_V2:
        rows.append([y, "configs/tieu_chuan_ky_thuat.yaml", "(V2)", "—", tep, "ĐỌC BẢNG ĐÓNG BĂNG (L2)"])
    # EXP-141 B0a (QĐ 378): công thức chuỗi = công thức Sổ — commit ghi trong Sổ (họ vet_tru_vanh) ↔ commit hiện tại của code đo
    import subprocess
    ms = yaml.safe_load(open(V3 / "machine_spec.yaml", encoding="utf-8"))
    for f in ms["features"]:
        if f.get("ho_cong_thuc") != "vet_tru_vanh":
            continue
        cv = str(f.get("cong_thuc_version") or "")
        m = re.search(r"(\S+\.py)@(\w+)", cv)
        tep = f"{E140}/do_vet_v4.py"
        try:
            hien = subprocess.run(["git", "log", "-1", "--format=%h", "--", tep], cwd=ROOT, capture_output=True, text=True).stdout.strip()
        except OSError:
            hien = ""
        so = m.group(2) if m else "?"
        kq = "KHỚP (công thức Sổ = code chuỗi)" if m and hien and hien.startswith(so[:7]) else "LỆCH (L5: Sổ ghi commit khác code đang chạy)"
        rows.append([f"công thức {f['feature_id']}", "machine_spec.cong_thuc_version", so, hien or "?", tep, kq])
    return rows


def phan_c():
    m = yaml.safe_load(open(V3 / "machine_spec.yaml", encoding="utf-8"))
    dec = {r["feature_id"]: r for r in yaml.safe_load(open(V3 / "decision_spec.yaml", encoding="utf-8"))["dong"]}
    fd = {}
    for t in yaml.safe_load(open(V3 / "feature_dictionary.yaml", encoding="utf-8"))["tu_dien"]:
        for fid in t.get("dong") or []:
            fd[fid] = t["f_id"]
    mt = yaml.safe_load(open(V3 / "ma_tran_chuan.yaml", encoding="utf-8"))
    chuoi = {c["ma"] for n in mt["nhom"] for c in n["chi_tieu"]}
    rows = []
    for f in m["features"]:
        fid = f["feature_id"]
        lop, ma = fid.split(".", 1) if "." in fid else ("", fid)
        d = dec.get(fid, {})
        rows.append([fid, lop, f.get("ten"), f.get("don_vi"), f.get("transfer_status") or "", d.get("viec", ""),
                     fd.get(fid, ""), "CÓ" if ma in chuoi else "—", f.get("ghi_chu") or ""])
    return rows, len(chuoi)


def ghi_sheet(wb, ten="BAN_DO_tam"):
    from openpyxl.styles import Font, PatternFill
    w = wb.create_sheet(ten)
    dam = Font(bold=True)
    do = PatternFill("solid", fgColor="F8D7DA")
    vang = PatternFill("solid", fgColor="FFF3CD")
    xanh = PatternFill("solid", fgColor="D4EDDA")
    w.append(["BẢNG TỔNG TECHNICAL SPECIFICATION (Andy Tin #2283) — máy sinh bởi scripts/ban_do_dac_ta.py mỗi lần `ref018_v3.py --excel`. "
              "Đọc: A nguồn nào hiện hành + code nào đọc · B số đang chạy thật trong code ↔ YAML (KHỚP / LỆCH / ẨN / CŨ) · C 70 đặc tính. "
              "Giải thích + lịch sử: ALN-RPT-053."])
    w.cell(1, 1).font = dam
    w.append([]); w.append(["A. NGUỒN ĐẶC TẢ — trạng thái + code đang đọc (grep máy)"]); w.cell(w.max_row, 1).font = dam
    w.append(["Tệp", "Trạng thái", "Sheet Sổ", "Nội dung", "QĐ", "Số code đọc", "Code đọc"])
    for r in phan_a():
        w.append(r)
        if "ĐÓNG BĂNG" in r[1] and r[5]:
            for c in range(1, 8):
                w.cell(w.max_row, c).fill = vang
    w.append([]); w.append(["B. NGƯỠNG / THAM SỐ ĐANG CHẠY — YAML ↔ code viết cứng (máy đối chiếu từng dòng)"]); w.cell(w.max_row, 1).font = dam
    w.append(["Ý nghĩa", "Khoá YAML (chuan_v02_khoa)", "Giá trị YAML", "Giá trị trong code", "Tệp:dòng", "Kết quả"])
    for r in phan_b():
        w.append(r)
        f = xanh if r[5].startswith("KHỚP") else (do if ("LỆCH" in r[5] or "ẨN" in r[5] or "KHÔNG" in r[5]) else vang)
        for c in range(1, 7):
            w.cell(w.max_row, c).fill = f
    rc, n = phan_c()
    w.append([]); w.append([f"C. ĐẶC TÍNH — {len(rc)} feature_id (Phần C) · việc (Phần D) · F-id (Phần E) · 'chuỗi' = có trong {n} chỉ tiêu ma trận chuẩn (DT05) mà chuỗi Stage 0 đo"]); w.cell(w.max_row, 1).font = dam
    w.append(["feature_id", "Lớp", "Tên", "Đơn vị", "Trạng thái", "Việc (D)", "F-id (E)", "Trong chuỗi?", "Ghi chú"])
    for r in rc:
        w.append([str(x) if x is not None else "" for x in r])
    for col, wd in zip("ABCDEFGHI", (48, 34, 26, 22, 60, 40, 10, 12, 60)):
        w.column_dimensions[col].width = wd
    w.freeze_panes = "A2"
    return w


RPT = ROOT / "docs/records/reports/ALN-RPT-053_20261117_TONG_HOP_TECHNICAL_SPECIFICATION/README.md"
SO = ROOT / "docs/records/references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx"
MO, DONG = "<!-- BAN_DO_LINK_BAT_DAU (máy sinh scripts/ban_do_dac_ta.py — không sửa tay) -->", "<!-- BAN_DO_LINK_KET_THUC -->"
# Báo cáo / thử nghiệm / QĐ liên quan đặc tả (thêm khi có mới)
TAI_LIEU = [
    ("Kế hoạch / kiến trúc", ["docs/records/reports/ALN-RPT-046_20261113_KE_HOACH_TRIEN_KHAI_SAU_TU_VAN_CONS066/KE_HOACH_CHI_TIET_TASK_v0.2.md",
                              "docs/iso/SOFTWARE_ARCHITECTURE.md", "docs/records/Andy_Note/KIEN_TRUC_DICH_QD319_final.png"]),
    ("Báo cáo", ["docs/records/reports/ALN-RPT-049_20261117_KIEM_TRA_GOOD_ANOMALY_LINEVUE/README.md",
                 "docs/records/reports/ALN-RPT-050_20261117_BAO_CAO_THU_NGHIEM_PHIEN58_KHA_THI_2_NGUON/README.md"]),
    ("Thử nghiệm", ["experiments/ALN-EXP-134_20261115_GPT_GOI_TEN_NHAP_B/README.md",
                    "experiments/ALN-EXP-138_20261115_GOI_LOP_KHOI_PIXEL_LV/README.md",
                    "experiments/ALN-EXP-140_20261116_NGUONG_VET_THEO_GOOD_ANOMALY/README.md",
                    "experiments/ALN-EXP-141_20261117_STAGE0_LUOT3_CHUAN_QD372/README.md"]),
    ("Tư vấn", ["docs/records/consultations/ALN-CONS-077_20261117_CONSULTATION_REQUEST_DANH_GIA_DAC_TINH_STAGE0_LINEVUE.md"]),
    ("QĐ", ["docs/records/source/20261117_andy_aln_qd372_khoa_chuan_v02.md", "docs/records/source/20261117_andy_aln_qd376_danh_sach_lop_linevue_v1.md"]),
]


def _l(duong, ten=None, dong=None):
    """Link markdown tương đối từ RPT-053 (bấm được trong VS Code)."""
    rel = "../../../../" + duong
    return f"[{ten or Path(duong).name}]({rel}{f'#L{dong}' if dong else ''})"


def khoi_link():
    ms = yaml.safe_load(open(V3 / "ma_sheet.yaml", encoding="utf-8"))["sheet"]
    o = [MO, "", "## 0b. MỌI LINK — máy sinh, luôn mới (Andy Tin #2284)",
         f"**Sổ đặc tính V3 (Excel, bảng review duy nhất):** {_l(SO.relative_to(ROOT).as_posix(), 'ALN-REF-018_V3_SO_DAC_TINH.xlsx')} — "
         "**sheet `DT00b_BAN_DO` = BẢNG TỔNG** (nguồn · ngưỡng YAML ↔ code · 70 đặc tính). Sinh lại: `python scripts/ref018_v3.py --excel` · "
         f"kiểm lệch: `python scripts/ban_do_dac_ta.py --check` · máy sinh: {_l('scripts/ban_do_dac_ta.py')} · test: {_l('tests/test_ban_do_dac_ta.py')}", "",
         "**Sheet Excel ↔ tệp nguồn (Andy Tin #2286 — Excel chỉ là bản xem; muốn sửa thì sửa tệp nguồn rồi sinh lại):**", "",
         "| Sheet | Nội dung | Tệp nguồn |", "|---|---|---|"]
    for s in ms:
        ng = s.get("nguon", "")
        tep = ng.split(" ")[0] if ng else ""
        o.append(f"| `{s['ma']}_{s['ten']}` | {s['mo_ta'][:90]} | {_l(tep) + ng[len(tep):] if tep and (ROOT / tep).exists() else ng} |")
    o += ["",
         "**A. Nguồn đặc tả → code đang đọc**", "", "| Tệp | Trạng thái | Sheet | Code đọc |", "|---|---|---|---|"]
    for duong, tt, sheet, _nd, _qd in NGUON:
        doc = ai_doc(duong)
        o.append(f"| {_l(duong)} | {tt} | {sheet} | {' · '.join(_l(d) for d in doc) or '—'} |")
    o += ["", "**B. Ngưỡng / tham số đang chạy — YAML ↔ số viết cứng trong code**", "", "| Ý nghĩa | YAML | Code | Chỗ | Kết quả |", "|---|---|---|---|---|"]
    for r in phan_b():
        tep, _, dong = r[4].partition(":")
        o.append(f"| {r[0]} | {r[2]} | {r[3]} | {_l(tep, Path(tep).name + (':' + dong if dong else ''), dong if dong.isdigit() else None)} | {r[5]} |")
    o += ["", "**Tài liệu liên quan**", ""]
    for nhom, ds in TAI_LIEU:
        o.append(f"- {nhom}: " + " · ".join(_l(d, Path(d).parent.name if Path(d).name == 'README.md' else None) + ("" if (ROOT / d).exists() else " (THIẾU)") for d in ds))
    o += ["", DONG]
    return "\n".join(o)


def ghi_rpt():
    """Thay khối giữa 2 mốc trong RPT-053 (chưa có mốc → chèn trước '## 1.')."""
    if not RPT.exists():
        return "không có RPT-053"
    t = RPT.read_text(encoding="utf-8")
    moi = khoi_link()
    if MO in t and DONG in t:
        a, b = t.index(MO), t.index(DONG) + len(DONG)
        t2 = t[:a] + moi + t[b:]
    else:
        i = t.find("\n## 1.")
        t2 = t[:i] + "\n" + moi + "\n" + t[i:] if i >= 0 else t + "\n" + moi + "\n"
    if t2 != t:
        RPT.write_text(t2, encoding="utf-8")
        return "đã cập nhật khối link RPT-053"
    return "khối link RPT-053 đã mới"


def rpt_cu():
    t = RPT.read_text(encoding="utf-8") if RPT.exists() else ""
    return not (MO in t and khoi_link() in t)


def check():
    lech = [r for r in phan_b() if not r[5].startswith("KHỚP")]
    return lech


def main(argv):
    if "--check" in argv:
        l = check()
        for r in l:
            print(f"  {r[5]} — {r[0]} · YAML {r[2]} · code {r[3]} · {r[4]}")
        print(f"bản đồ đặc tả: {len(l)} chỗ LỆCH / ẨN / CŨ / đọc V2 (ALN-RPT-053 L1 · L2)"
              + (" · ⚠️ khối link RPT-053 CŨ → python scripts/ban_do_dac_ta.py" if rpt_cu() else " · link RPT-053 mới"))
        return 1 if l else 0
    print(ghi_rpt())
    a, b, (c, n) = phan_a(), phan_b(), phan_c()
    print(f"A {len(a)} nguồn · B {len(b)} ngưỡng / tham số ({sum(r[5].startswith('KHỚP') for r in b)} khớp) · C {len(c)} đặc tính ({sum(r[7] == 'CÓ' for r in c)} trong chuỗi)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
