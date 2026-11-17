"""ALN-301 (RPT-046 v1.4 V2): dựng REF-018 V3 — 3 phần từ nguồn sẵn có, KHÔNG xoá số V2.

  python scripts/ref018_v3.py            # sinh configs/ref018_v3/{machine,defect,annotation}_spec.yaml (chỉ khi chưa có) + Excel
  python scripts/ref018_v3.py --excel    # chỉ sinh lại Excel từ YAML (YAML là nguồn sau lần chuyển đầu)

Machine Spec: 61 dòng BANG_CHINH (ALN-REF-018_TIEU_CHUAN_KY_THUAT_V2.xlsx) → feature_id = <NODE>.<Mã>; giữ nguyên mọi cột V2
trong `v2`; thêm vùng đo (suy từ chữ, `vung_do_suy: true` = Claude suy, cần kiểm) · trạng thái 7 bậc (máy suy, tối đa MEASURED)
· quyền dùng (tối đa theo trạng thái). Defect Spec: node lỗi / OTHER của cây lớp v1.0 + mô tả / ảnh từ tieu_chuan_ky_thuat.yaml T2.
Annotation Spec: khung theo lớp, trỏ REF-016 / REF-017; nội dung chuẩn = V4 (EXP-A, chờ README duyệt).
"""
import argparse
import json
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from autoline import canonical_taxonomy as ct  # noqa: E402
from autoline import ref018_v3 as v3  # noqa: E402
from autoline import tieu_chuan  # noqa: E402

OUT_XLSX = ROOT / "docs/records/references/ALN-REF-018/ALN-REF-018_V3_SO_DAC_TINH.xlsx"
NGUONG_LV = ROOT / "configs/chuan_v02_khoa.yaml"   # ngưỡng "là lỗi" LineVue đang dùng (QĐ 372) — Sổ sheet DT15
LOP_NODE = {"scratch": "LONG_SCRATCH", "deposit": "DEPOSIT", "welded strand": "WELDED_STRAND", "abrasion": "ABRASION",
            "crushed": "CRUSHED", "spaced strand": "SPACED_STRAND", "bent strand": "BENT_STRAND",
            "broken strand": "BROKEN_STRAND", "corrosion": "CORROSION"}
T2_NODE = {"T2-01": "LONG_SCRATCH", "T2-02": "CRUSHED", "T2-03": "DEPOSIT", "T2-04": "WELDED_STRAND",
           "T2-05": "BROKEN_STRAND", "T2-06": "BENT_STRAND", "T2-07": "SPACED_STRAND", "T2-08": "ABRASION"}
TT_V2 = {"REVIEW": "chờ duyệt", "TAM": "tạm", "CHỜ ANDY REVIEW": "chờ Andy", "CHUA": "chưa có"}


def _s(v):
    return None if v in (None, "") else (v if isinstance(v, (int, float)) else str(v).strip())


def _vung_do(*chu):
    """Suy vùng đo từ chữ V2 (Claude suy — cờ vung_do_suy). Không chắc → None."""
    t = " ".join(str(c or "") for c in chu).lower()
    if "mask pixel" in t or "pixel" in t:
        return "pixel_lech_nen"
    if "mask" in t:
        return "mask_nguoi"
    if "box" in t:
        return "box"
    return None


def _nguon_phep_do(s):
    if not s:
        return None
    return [p.strip() for p in re.split(r"\s·\s|\s\(", str(s)) if "/" in p and "." in p.split("/")[-1]] or [str(s)]


def chuyen_machine():
    rows = tieu_chuan.doc_bang_chinh()
    out = []
    for r in rows:
        node = LOP_NODE[r["Lớp"]]
        hy = {"nguong": _s(r["HYDRO ngưỡng"]), "dai": _s(r["HYDRO dải / μ ± σ"]), "auc": _s(r["HYDRO AUC"]),
              "n": _s(r["HYDRO n"])}
        lv = {"nguong": _s(r["LINEVUE ngưỡng"]), "dai": _s(r["LINEVUE dải"]), "auc": _s(r["LINEVUE AUC"]),
              "n": _s(r["LINEVUE n"])}
        for s, ten in ((hy, "HYDRO"), (lv, "LINEVUE")):
            s["vung_do"] = _vung_do(r[f"{ten} ngưỡng"], r.get(f"{ten} dải / μ ± σ") or r.get(f"{ten} dải"))
            s["vung_do_suy"] = s["vung_do"] is not None
        f = {"feature_id": f"{node}.{r['Mã']}", "node": node, "ten": _s(r["Chỉ tiêu"]), "don_vi": _s(r["Đơn vị"]),
             "chieu": _s(r["Chiều"]), "cong_thuc_version": None, "nguon_phep_do": _nguon_phep_do(r["Nguồn"]),
             "so_video": None, "so_cap": None, "theo_nguon": {"hydro": hy, "linevue": lv},
             "chung": {"nguong_z": _s(r["CHUNG ngưỡng z (máy đọc)"]), "hanh_dong": _s(r["CHUNG hành động"])},
             "transfer_status": "CHUA_KIEM", "ghi_chu": _s(r["Ghi chú"]),
             "v2": {"lop": r["Lớp"], "tang": str(r["Tầng"]), "ma": r["Mã"], "trang_thai": r["Trạng thái"],
                    "cap_nhat": _s(r["Cập nhật"])}}
        f["trang_thai"] = v3.trang_thai_toi_da(f)
        f["quyen_dung"] = v3.QUYEN_TOI_DA[f["trang_thai"]]
        out.append(f)
    return {"ref": "ALN-REF-018 V3 — Phần C Machine Specification", "phien_ban": "0.1", "ngay": "2026-11-13",
            "trang_thai_tai_lieu": "DRAFT", "nguon_chuyen": str(tieu_chuan.FILE_CHINH.relative_to(ROOT)) + " sheet BANG_CHINH (61 dòng, không xoá số)",
            "luat": "QĐ 277 D10: ngừng thêm ngưỡng vào V2 · trạng thái 7 bậc + CANDIDATE · quyền dùng tối đa theo trạng thái · cảnh báo, không chặn (QĐ 275)",
            "features": out}


def chuyen_defect(cay):
    t2 = {r["id"]: r for r in yaml.safe_load(open(ROOT / "configs/tieu_chuan_ky_thuat.yaml", encoding="utf-8"))["dong"]}
    by_node = {v: t2[k] for k, v in T2_NODE.items() if k in t2}
    lop = []
    for n in cay["nodes"].values():
        if n.get("vai_tro") not in ("lop_loi",) and n["id"] != "OTHER":
            continue
        r = by_node.get(n["id"], {})
        lop.append({"node": n["id"], "duong": " > ".join(ct.to_tien(cay, n["id"])),
                    "dinh_nghia": n.get("ten_vi"), "chuan_nguon": "Hydro S1 (hydro7_manifest.yaml)" if n.get("hydro_class_id") else "LineVue (QĐ)",
                    "muc_do": cay["meta"]["muc_do"].get(n["id"]), "dau_hieu_duong": r.get("mo_ta"),
                    "khong_nham_voi": None, "anh_duong": r.get("anh", []), "anh_am": [],
                    "tc_hydro": r.get("tc_hydro"), "tc_linevue": r.get("tc_linevue"), "tai_lieu": r.get("tai_lieu", []),
                    "train": "vung_am" if n["id"] == "OTHER" else "lop"})
    return {"ref": "ALN-REF-018 V3 — Phần A Defect Specification", "phien_ban": "0.1", "ngay": "2026-11-13",
            "trang_thai_tai_lieu": "DRAFT", "cay_lop": f"configs/taxonomy/canonical_classes_v0.1.yaml (taxonomy {cay['meta']['taxonomy_version']})",
            "lop": lop}


def chuyen_annotation(cay):
    lop = [{"node": n["id"], "hinh_hoc": ["defect_instance", "tight_box", "review_roi"],
            "luat_ve": None, "vet_dut_doan": "fragment_ids, không tự gộp (RPT-046 §3.3)",
            "tai_lieu": ["docs/records/references/ALN-REF-016_20261107_PROTOCOL_VE_BOX_LINEVUE_V1.md",
                         "docs/records/references/ALN-REF-017_20261108_CLASS_CARD_LINEVUE_V0.md"]}
           for n in cay["nodes"].values() if n.get("vai_tro") == "lop_loi"]
    return {"ref": "ALN-REF-018 V3 — Phần B Annotation Specification", "phien_ban": "0.1", "ngay": "2026-11-13",
            "trang_thai_tai_lieu": "KHUNG — nội dung chuẩn vẽ = V4 EXP-A (ALN-303, chờ README Andy duyệt)",
            "chung": {"hinh_hoc": {"tight_box": "ôm sát vùng pixel người xác nhận (lề 0) — đo đặc tính, định vị",
                                   "review_roi": "lề 1–2 sợi để xem ngữ cảnh — KHÔNG dùng làm GT hình học",
                                   "defect_instance": "một lỗi vật lý / đơn vị lỗi"},
                      "vung_do": list(v3.VUNG_DO), "other": "không box — vùng âm (QĐ 286)"},
            "lop": lop}


GOI_LOP_SUY = {"LONG_SCRATCH.goc_truc": "AUC so scratch ↔ bent + spaced (lớp ↔ lớp)",
               "LONG_SCRATCH.dai_rong_mask": "% scratch ↔ crushed / broken / deposit / welded ≥ 6 (lớp ↔ lớp, EXP-096)",
               "BENT_STRAND.goc": "góc ≈ 3° bent ↔ 13° broken (lớp ↔ lớp)",
               "BROKEN_STRAND.goc": "góc broken ↔ bent (lớp ↔ lớp)",
               "SPACED_STRAND.goc": "góc spaced ↔ scratch (lớp ↔ lớp)"}


def chuyen_decision(m):
    """P7 (Tin #1481, QĐ 297): ghi tay 'việc' cho từng đặc tính — Claude suy (viec_suy) trừ chỗ V2 / Tin #1418 đã ghi rõ."""
    dong = []
    for f in m["features"]:
        tang = (f.get("v2") or {}).get("tang")
        if f.get("vai_tro") == "muc_do":
            r = ("cham_muc", False, "dòng mức chuyên gia Hydro (Tin #1418 / QĐ 290)")
        elif tang == "LOẠI":
            r = ("cho_theo_cap", False, "QĐ 298: V2 LOẠI theo AUC gộp — tách được theo cáp / nguồn nhưng đổi chiều")
        elif tang == "QUYẾT":
            r = ("tong_hop", False, "luật gộp nhiều đặc tính (tự nhận / báo người / bỏ) — EXP-096 / 097 KHÔNG ĐẠT")
        elif f["feature_id"] in GOI_LOP_SUY:
            r = ("goi_lop", True, GOI_LOP_SUY[f["feature_id"]])
        else:
            r = ("tim_vet", True, "dấu hiệu vết ↔ nền của lớp (AUC trong V2 so vết với nền, không so giữa lớp)")
        dong.append({"feature_id": f["feature_id"], "viec": r[0], "viec_suy": r[1], "ly_do": r[2]})
    return {"ref": "ALN-REF-018 V3 — Phần D Decision Specification (đặc tính nào được dùng vào việc gì)",
            "phien_ban": "0.1", "ngay": "2026-11-14",
            "trang_thai_tai_lieu": "KHUNG — QĐ 297 (Andy Tin #1481 'ĐỒNG Ý GHI NGAY VÀO CHI TIẾT'); cột 'viec' viec_suy=true = Claude suy, Andy kiểm",
            "muc_dich": ("Máy đo được nhiều số trên mỗi box. Bảng này ghi rõ với từng số đo máy được làm gì với box và cần bằng chứng gì "
                         "— để máy không tự xoá vết thật bằng số chưa kiểm (bài học EXP-102 mất vết do top-7 + cổng · "
                         "EXP-104 / 106 / 108 / 109 hậu xử lý chỉ đổi R ↔ công). Mục tiêu dự án = bớt công người (QĐ 107): "
                         "loại đúng box sai thì bớt xoá, loại nhầm box đúng thì mất vết → quyền loại box đi sau bằng chứng."),
            "viec": {"tim_vet": "xác nhận box có vết thật (vết ↔ nền)", "goi_lop": "tách lớp này với lớp khác (lớp ↔ lớp)",
                     "cham_muc": "chấm mức trong lớp", "loai_tru": "nhận ra cái không phải lỗi (bụi · khe sợi · phản xạ) — hiện 0 dòng",
                     "tong_hop": "luật gộp nhiều đặc tính", "cho_theo_cap": "chưa dùng chung — tách được theo cáp / nguồn nhưng đổi chiều; chờ hồ sơ cáp (QĐ 298)", "khong_dung": "không dùng — chỉ khi đo ở mọi cáp / nguồn đều không tách"},
            "hanh_dong": {k: {"trang_thai_toi_thieu": v[0], "nghia": v[1]} for k, v in v3.HANH_DONG.items()},
            "luat": ["quyền · phạm vi · bằng chứng · điều kiện TÍNH từ machine_spec (src/autoline/ref018_v3.py quyet_dinh_dong) — không ghi tay",
                     "chỉ làm trong phạm vi nguồn có đủ n + vùng đo; nguồn khác = chưa được (EXP-095: 8 / 8 đặc tính riêng nguồn)",
                     "loại box chỉ khi OPERATIONAL_VALIDATED — hiện 0 dòng được loại",
                     "cảnh báo, không chặn (QĐ 275)"],
            "dong": dong}


def ghi_excel(m, d, a):
    from openpyxl import Workbook
    from openpyxl.styles import Alignment, Font, PatternFill
    wb = Workbook()
    ws = wb.active
    ws.title = "C_machine_spec"
    cot = ["feature_id", "node", "ten", "don_vi", "chieu", "trang_thai", "quyen_dung", "HY vung_do", "HY n", "HY auc",
           "HY nguong", "LV vung_do", "LV n", "LV auc", "LV nguong", "CHUNG nguong_z", "CHUNG hanh_dong",
           "cong_thuc_version", "so_video", "transfer_status", "V2 tang", "V2 trang_thai", "nguon_phep_do", "canh_bao",
           "f_id", "ho_cong_thuc", "HY p10", "HY p50", "HY p90", "LV p10", "LV p50", "LV p90", "ly_do_chua_version"]
    ws.append(cot)
    nodes = ct.load_cay()["nodes"]
    vang = PatternFill("solid", fgColor="FFF2CC")
    for f in m["features"]:
        hy, lv = f["theo_nguon"]["hydro"], f["theo_nguon"]["linevue"]
        cb = v3.canh_bao_dong(f, nodes)
        ws.append([f["feature_id"], f["node"], f["ten"], f["don_vi"], f["chieu"], f["trang_thai"], f["quyen_dung"],
                   hy["vung_do"], hy["n"], hy["auc"], hy["nguong"], lv["vung_do"], lv["n"], lv["auc"], lv["nguong"],
                   f["chung"]["nguong_z"], f["chung"]["hanh_dong"], f["cong_thuc_version"], f["so_video"],
                   f["transfer_status"], (f.get("v2") or {}).get("tang", "mức (Tin #1418)"), (f.get("v2") or {}).get("trang_thai", ""), " · ".join(f["nguon_phep_do"] or []),
                   " · ".join(cb), f.get("f_id"), f.get("ho_cong_thuc"),
                   *[(s.get("bat_dinh") or {}).get(q) for s in (hy, lv) for q in ("p10", "p50", "p90")], f.get("ly_do_chua_version")])
        if f["trang_thai"] == "MEASURED":
            ws.cell(ws.max_row, 6).fill = PatternFill("solid", fgColor="D9EAD3")
        if hy["vung_do_suy"] or lv["vung_do_suy"]:
            ws.cell(ws.max_row, 8).fill = vang
            ws.cell(ws.max_row, 12).fill = vang
    for ten, blk, keys in (("A_defect_spec", d["lop"], ["node", "duong", "pham_vi_gd1", "dinh_nghia_linevue", "dinh_nghia", "chuan_nguon", "muc_do", "dau_hieu_duong", "khong_nham_voi", "dinh_nghia_am", "pixel_bang_chung", "pixel_ngu_canh", "pixel_chong_lan", "train", "anh_duong", "anh_am", "nguon_am"]),
                           ("B_annotation_spec", a["lop"], ["node", "hinh_hoc", "luat_ve", "vet_dut_doan", "tai_lieu"])):
        w = wb.create_sheet(ten)
        w.append(keys)
        for r in blk:
            w.append([", ".join((x.get("anh_goc") or x.get("danh_sach_anh_goc")) + (f" box {x['box_xywh']}" if x.get("box_xywh") else "") if isinstance(x, dict) else str(x) for x in (r.get(k) or [])) if isinstance(r.get(k), list) else (str(r.get(k)) if r.get(k) is not None else "") for k in keys])
    # Từ điển đặc tính (P2, Tin #1494)
    td = v3.DIR / "feature_dictionary.yaml"
    if td.exists():
        tdd = yaml.safe_load(open(td, encoding="utf-8"))
        w = wb.create_sheet("E_feature_dictionary")
        w.append(["f_id", "khai_niem", "ten", "so_ho_cong_thuc", "ho_cong_thuc → don_vi · version", "dong", "canh_bao"])
        do = PatternFill("solid", fgColor="F4CCCC")
        for e in tdd["tu_dien"]:
            w.append([e["f_id"], e["khai_niem"], e["ten"], len(e["bien_the"]),
                      " | ".join(f"{h}: {', '.join(b['don_vi'])} · {', '.join(b['cong_thuc_version'])}" for h, b in e["bien_the"].items()),
                      ", ".join(e["dong"]), e["canh_bao"] or ""])
            if e["canh_bao"]:
                w.cell(w.max_row, 4).fill = do
        w2 = wb.create_sheet("E_ho_cong_thuc")
        w2.append(["ho", "ten", "cong_thuc", "script"])
        for k, v in tdd["ho_cong_thuc"].items():
            w2.append([k, v["ten"], v["cong_thuc"], " · ".join(v["script"])])
    # QĐ 341: 5 phần chuyển từ V2 (scripts/chuyen_v2_v3.py) — quy đổi tên GPT · thang mức · không lỗi / sát ngưỡng · quy ước box · chuẩn ảnh
    def _bang(ten, rows, keys):
        if not rows:
            return
        w = wb.create_sheet(ten)
        w.append(keys)
        for r in rows:
            w.append([" · ".join(map(str, r.get(k))) if isinstance(r.get(k), list) else ("" if r.get(k) is None else str(r.get(k))) for k in keys])
    qd = d.get("quy_doi_ten_gpt") or {}
    _bang("A2_quy_doi_ten_gpt", qd.get("bang"), ["node", "tu_khoa"])
    _bang("A2_ten_gpt_dong_v2", qd.get("dong_v2"), ["id", "ten", "nguong", "thong_so", "trang_thai", "viec", "nguon_v2"])
    _bang("A3_thang_muc", d.get("thang_muc"), ["node", "khong_loi", "nhe", "ro", "nang", "trang_thai", "phan_biet"])
    _bang("A4_khong_loi_sat_nguong", d.get("khong_loi_sat_nguong"), ["id", "ten", "nguong", "thong_so", "mo_ta", "trang_thai", "viec"])
    _bang("B2_quy_uoc_box", (a.get("quy_uoc_box") or []) + [{"id": r["id"], "ten": r["quy_uoc"], "nguon": r["nguon"]} for r in a.get("quy_uoc_ve_ref016") or []],
          ["id", "ten", "nguong", "thong_so", "mo_ta", "trang_thai", "nguon"])
    if td.exists():
        _bang("E_chuan_anh", tdd.get("chuan_anh"), ["id", "ten", "don_vi", "nguong", "thong_so", "mo_ta", "trang_thai", "viec"])
    # QĐ 337 / AIMS D7: kết quả EXP đo đặc tính → sổ (bằng chứng, kể cả KHÔNG ĐẠT)
    if m.get("ket_qua_exp"):
        wf = wb.create_sheet("F_ket_qua_exp")
        wf.append(["exp", "ngay", "ket_qua", "dac_tinh_do", "feature_lien_quan", "anh_huong_trang_thai", "nguon"])
        for r in m["ket_qua_exp"]:
            wf.append([r["exp"], r["ngay"], r["ket_qua"], r["dac_tinh_do"], " · ".join(r.get("feature_lien_quan") or []),
                       r["anh_huong_trang_thai"], r["nguon"]])
    # Phần D — Decision Spec (P7, QĐ 297)
    if v3.DECISION.exists():
        dk, rows = v3.load_decision()
        w = wb.create_sheet("D_decision_spec", 0)
        cot_d = ["feature_id", "node", "viec", "viec_suy (Claude suy)", "trang_thai", "duoc_lam_ngay", "chua_duoc", "pham_vi",
                 "loai_box", "bang_chung", "dieu_kien_len_quyen", "ly_do"]
        w.append(cot_d)
        xanh = PatternFill("solid", fgColor="D9EAD3")
        for r in rows:
            w.append([r["feature_id"], r["node"], r["viec"], "có" if r["viec_suy"] else "", r["trang_thai"],
                      ", ".join(r["duoc_lam_ngay"]) or "—", ", ".join(r["chua_duoc"]), ", ".join(r["pham_vi"]) or "—",
                      "CÓ" if r["loai_box"] else "không", " | ".join(r["bang_chung"]), " | ".join(r["dieu_kien_len_quyen"]),
                      r["ly_do"] or ""])
            if r["duoc_lam_ngay"]:
                w.cell(w.max_row, 6).fill = xanh
            if r["viec_suy"]:
                w.cell(w.max_row, 3).fill = vang
        k = wb.create_sheet("D_khung_muc_dich", 0)
        k.append(["MỤC ĐÍCH"])
        k.append([dk["muc_dich"]])
        k.append([])
        k.append(["hành động", "trạng thái tối thiểu", "nghĩa"])
        for h, v in dk["hanh_dong"].items():
            k.append([h, v["trang_thai_toi_thieu"], v["nghia"]])
        k.append([])
        k.append(["việc", "nghĩa", "số dòng"])
        for vi, nghia in dk["viec"].items():
            k.append([vi, nghia, sum(r["viec"] == vi for r in rows)])
        k.append([])
        k.append(["luật"])
        for lu in dk["luat"]:
            k.append([lu])
        k.column_dimensions["A"].width = 30
        k.column_dimensions["C"].width = 90
    # Andy Tin #1782: sheet TỔNG HỢP cho model = Spec Pack (src/autoline/spec_pack.py) — đứng ĐẦU tệp
    from autoline import spec_pack as sp
    pack, loai = sp.ghi()
    w = wb.create_sheet("0_TONG_HOP_MODEL", 0)
    cot = ["node", "tang", "dung_cho_gpt", "feature_id", "ten", "don_vi", "chieu", "nguong", "nguong_z", "auc_linevue", "n_linevue",
           "auc_hydro", "n_hydro", "trang_thai", "quyen", "nhan_luc_do", "ly_do"]
    w.append([f"SPEC PACK — tổng hợp đặc tính + ngưỡng dùng cho model / GPT · sha {pack['sha256'][:12]} · {pack['quyen_chung']} · "
              f"tầng 1 LineVue AUC ≥ 0,70 · 2 Hydro AUC ≥ 0,75 · 3 xếp mức · 4 ngưỡng tạm · {len(loai)} dòng loại ở cuối"])
    w.append(cot)
    for r in pack["dac_tinh"] + loai:
        w.append(["" if r.get(k) is None else r.get(k) for k in cot])
    # Andy Tin #1784: ma trận chuẩn đồng nhất — cùng chỉ tiêu cho mọi lớp (scripts/ma_tran_chuan.py → ma_tran_chuan.yaml)
    mt = v3.DIR / "ma_tran_chuan.yaml"
    if mt.exists():
        md = yaml.safe_load(open(mt, encoding="utf-8"))
        w3 = wb.create_sheet("0_MA_TRAN_CHUAN", 0)
        w3.append([f"MA TRẬN CHUẨN — cùng {sum(len(g['chi_tieu']) for g in md['nhom'])} chỉ tiêu cho mọi lớp · {md['don_vi']} · {md['nhan_luc_do']} · {md['doc']} · nguồn {md['nguon']}"])
        w3.append(["Nhóm", "Chỉ tiêu", "Tên"] + [f"{c['node']} · {c['nguon']} (n {c['n_vet']})" for c in md["cot"]])
        xanh3 = PatternFill("solid", fgColor="D9EAD3")
        for g in md["nhom"]:
            for chi in g["chi_tieu"]:
                row = [g["ten"], chi["ma"], chi["ten"]]
                for c in md["cot"]:
                    o = c["o"].get(chi["ma"])
                    if not o or o.get("auc") is None:
                        row.append("—")
                        continue
                    p = o.get("vet_p10_50_90") or [None] * 3
                    row.append(f"AUC {o['auc']:.2f} ({o.get('chieu') or ''}) · z {p[1]} [{p[0]}…{p[2]}]")
                w3.append(row)
                for j, c in enumerate(md["cot"]):
                    o = c["o"].get(chi["ma"]) or {}
                    if o.get("tach_nen"):
                        w3.cell(w3.max_row, 4 + j).fill = xanh3
        w3.column_dimensions["A"].width = 22
        w3.column_dimensions["C"].width = 26
        for j in range(len(md["cot"])):
            w3.column_dimensions[chr(ord("D") + j)].width = 24
        w3.freeze_panes = "D3"
    w2 = wb.create_sheet("0_THE_LOP", 2 if mt.exists() else 1)
    c2 = ["node", "dinh_nghia", "dau_hieu", "khong_nham_voi", "dinh_nghia_am", "khong_loi", "nhe", "ro", "nang"]
    w2.append(c2)
    for L in pack["lop"]:
        t = L.get("thang_muc") or {}
        w2.append([str(L.get(k) or "") for k in c2[:5]] + [str(t.get(k) or "") for k in c2[5:]])
    # Andy Tin #1787: 6 bảng view (scripts/bang_view.py → bang_view.yaml) — đứng ĐẦU tệp, theo thứ tự V1 … V6
    bv = v3.DIR / "bang_view.yaml"
    if bv.exists():
        vd = yaml.safe_load(open(bv, encoding="utf-8"))["view"]
        for i, (k, v) in enumerate(vd.items()):
            wv = wb.create_sheet(k[:31], i)
            wv.append(["Mục", "Nội dung", "Số / kết quả", "Nguồn (SC / EXP)", "Trạng thái", "Khoá code"])
            for r in v["dong"]:
                wv.append([str(r.get(x) or "") for x in ("muc", "noi_dung", "so", "nguon", "trang_thai", "code")])
            for col, wd in zip("ABCDEF", (34, 44, 80, 44, 16, 34)):
                wv.column_dimensions[col].width = wd
            for row in wv.iter_rows(min_row=2):
                for c in row:
                    c.alignment = Alignment(wrap_text=True, vertical="top")
    for w in wb.worksheets:
        for c in w[1]:
            c.font = Font(bold=True)
        w.freeze_panes = "A2"
    w = wb["0_TONG_HOP_MODEL"]
    for c in w[2]:
        c.font = Font(bold=True)
    w.freeze_panes = "A3"
    for col, wd in zip("ABCDEFGHIJKLMNOPQ", (14, 5, 24, 30, 30, 10, 6, 46, 8, 9, 8, 9, 8, 12, 12, 30, 34)):
        w.column_dimensions[col].width = wd
    if "0_MA_TRAN_CHUAN" in wb.sheetnames:
        w3 = wb["0_MA_TRAN_CHUAN"]
        for c in w3[2]:
            c.font = Font(bold=True)
        w3.freeze_panes = "D3"
    # Andy Tin #1799: cây lớp (canonical classes) + ánh xạ nhãn nguồn (source_class_mapping) — xem trong Sổ V3, nguồn giữ ở configs/taxonomy/
    tx = ROOT / "configs/taxonomy"
    if (tx / "canonical_classes_v0.1.yaml").exists():
        cc = yaml.safe_load(open(tx / "canonical_classes_v0.1.yaml", encoding="utf-8"))
        wc = wb.create_sheet("CAY_LOP_tam")
        wc.append([f"Cây lớp {cc['taxonomy_id']} v{cc['taxonomy_version']} · {cc['trang_thai']} · nguồn configs/taxonomy/canonical_classes_v0.1.yaml"])
        wc.append(["node", "tầng", "cha", "tên VI", "mức độ"])
        for k, v in (cc.get("tang") or {}).items():
            wc.append([f"TẦNG {k}", "", "", v, ""])
        for n in cc["nodes"]:
            wc.append([n["id"], n["tang"], n.get("cha") or "", n.get("ten_vi") or "", str((cc.get("muc_do") or {}).get(n["id"]) or "")])
        wc.append([])
        wc.append(["THUỘC TÍNH (mô tả vết — KHÔNG phải lớp; Andy Tin #1800)", "giá trị", "", "ghi chú", ""])
        for k, v in (cc.get("thuoc_tinh") or {}).items():
            wc.append([k, " · ".join(map(str, v.get("gia_tri") or [])), "", v.get("ghi_chu") or "", ""])
        wc.append([])
        wc.append(["TRẠNG THÁI NHÃN (lỗi / không lỗi / chưa chắc)", "→ node", "", "", ""])
        for k, v in (cc.get("trang_thai_nhan") or {}).items():
            wc.append([k, str(v or "—"), "", "", ""])
        wc.append(["TRẠNG THÁI QUYẾT ĐỊNH (máy)", " · ".join(cc.get("trang_thai_quyet_dinh") or []), "", "", ""])
    if (tx / "source_class_mapping_v0.1.yaml").exists():
        sm = yaml.safe_load(open(tx / "source_class_mapping_v0.1.yaml", encoding="utf-8"))
        wm = wb.create_sheet("ANH_XA_tam")
        wm.append(["BẢNG QUY ĐỔI TÊN → LỚP CHUẨN (source_class_mapping). Mỗi nguồn gọi lỗi bằng chữ riêng (Hydro tiếng Anh · Andy đặt tên nhóm / thư mục · "
                   "GPT tự đặt tên lộn xộn). Bảng này nói: chữ X của nguồn Y = lớp chuẩn Z trong cây lớp AutoLine. Máy dùng để gom mọi nhãn / tên về MỘT bộ lớp. "
                   f"Nguồn máy: configs/taxonomy/source_class_mapping_v0.1.yaml v{sm['mapping_version']} {sm['trang_thai']} · tên GPT: code autoline.ten_lop (khớp chữ con)"])
        wm.append(["nguồn (ai đặt tên)", "chữ / tên gốc của nguồn", "→ lớp chuẩn (node)", "lớp chuẩn (tiếng Việt)", "độ tin", "ghi chú"])
        NGUON_VI = {"hydro": "Hydro — nhãn chuyên gia (7 lớp)", "linevue_nhom_andy": "LineVue — nhóm Andy xếp (CSV nhom_andy)",
                    "linevue_lop_andy": "LineVue — lớp Andy đánh dấu (CSV lop_andy)", "linevue_thu_muc_andy": "LineVue — thư mục ảnh Andy tự xếp",
                    "linevue_dang_deposit": "LineVue — 6 dạng deposit Andy mô tả (D-a…D-f)", "gpt_tu_khoa": "GPT — từ khoá trong tên GPT tự đặt (chứa chữ nào → lớp đó)"}
        vi = {n["id"]: n.get("ten_vi") or "" for n in (cc["nodes"] if (tx / "canonical_classes_v0.1.yaml").exists() else [])}
        for ng, v in sm["nguon"].items():
            for r in v.get("nhan") or []:
                nh = r["nhan"] if isinstance(r["nhan"], str) else " · ".join(r["nhan"])
                wm.append([NGUON_VI.get(ng, ng), nh, r.get("dich"), vi.get(r.get("dich"), "")[:60], r.get("do_tin"), r.get("ghi_chu") or ""])
        for col, wd in zip("ABCDEF", (44, 46, 20, 40, 8, 50)):
            wm.column_dimensions[col].width = wd
    # DT14 Feature Card (Andy Tin #1807): MẪU 40 box từ experiments/ALN-EXP-134_…/feature_card_v1.json (scripts/feature_card.py)
    fc = ROOT / "experiments/ALN-EXP-134_20261115_GPT_GOI_TEN_NHAP_B/feature_card_v2_lovo.json"
    if fc.exists():
        fd = json.loads(fc.read_text(encoding="utf-8"))
        wf = wb.create_sheet("FC_tam")
        wf.append([f"FEATURE CARD (số đo TỪNG BOX + khớp chữ ký lớp) — mẫu 40 / {fd['so_box']} box · sha {fd['sha256'][:12]} · nguồn {fd['nguon_so_do']} · "
                   f"luật khớp: {fd['luat_khop']} · khác CLASS CARD (DT03, chung mọi box)"])
        wf.append(["box", "video", "dòng gửi GPT (biến thể B)"])
        for bid, t in list(fd["the"].items())[:40]:
            wf.append([bid, t["video"], t["dong_gpt"]])
        wf.column_dimensions["C"].width = 160
    # Andy Tin #2229 (QĐ 372 / 374): ngưỡng "là lỗi" LineVue đang dùng phải nằm trong Sổ — đọc thẳng configs/chuan_v02_khoa.yaml (một nguồn)
    nk = NGUONG_LV
    if nk.exists():
        ck = yaml.safe_load(open(nk, encoding="utf-8"))
        wn = wb.create_sheet("NGUONG_LV_tam")
        wn.append([f"NGƯỠNG 'LÀ LỖI' LINEVUE ĐANG DÙNG — QĐ {ck.get('qd')} · phiên bản {ck.get('phien_ban')} · nguồn máy đọc: "
                   f"{nk.relative_to(ROOT).as_posix()} · hình bằng chứng: {ck.get('nguon_hinh')} · mọi lô / ảnh mới vào hệ thống so theo bảng này"])
        wn.append(["Bước", "Mục", "Giá trị"])

        def _phang(tien, x):
            if isinstance(x, dict):
                for k2, v2 in x.items():
                    yield from _phang(f"{tien}.{k2}" if tien else k2, v2)
            elif isinstance(x, list):
                yield tien, " · ".join(str(i) for i in x)
            else:
                yield tien, x
        for k1, v1 in ck.items():
            if k1 in ("phien_ban", "qd", "nguon_hinh"):
                continue
            for duong, gt in _phang("", v1):
                wn.append([k1, duong or "—", str(gt)])
        bc_p = v3.DIR / "nguong_la_loi_bang_chung.yaml"      # Andy Tin #2231 / #2232: bằng chứng đủ, sinh bởi scripts/bang_chung_nguong_lv.py
        if bc_p.exists():
            bc = yaml.safe_load(open(bc_p, encoding="utf-8"))
            dam = Font(bold=True)
            wn.append([]); wn.append(["BẰNG CHỨNG — vì sao luật như trên (số đã có, 0 USD) · nguồn: " + bc["nguon"]]); wn.cell(wn.max_row, 1).font = dam
            wn.append([]); wn.append(["BƯỚC 1 · VẾT KHÁC NỀN — 4 chỉ tiêu tách tốt nhất mỗi lớp LineVue", bc["buoc_1_khac_nen"]["nguon"]]); wn.cell(wn.max_row, 1).font = dam
            wn.append(["Lớp (n vết)", "Chỉ tiêu", "AUC vết ↔ nền · chiều · dùng tách nền"])
            for lop, x in bc["buoc_1_khac_nen"]["theo_lop"].items():
                for t in x["top"]:
                    wn.append([f"{lop} ({x['n_vet']})", t["chi_tieu"], f"{t['auc_vet_nen']} · {t['chieu']} · {'CÓ' if t['dung_tach_nen'] else '—'}"])
            b2 = bc["buoc_2_lop_gi"]
            wn.append([]); wn.append(["BƯỚC 2 · LỚP GÌ — bộ gọi lớp v0.5", b2["nguon"]]); wn.cell(wn.max_row, 1).font = dam
            for k in ("n_box_hoc", "lop", "n_dac_trung", "gom", "cau_hinh", "do_dung"):
                wn.append(["", k, str(b2[k])])
            b3 = bc["buoc_3_la_loi"]
            wn.append([]); wn.append(["BƯỚC 3 · LÀ LỖI — vì sao chọn cạnh", b3["chon"]]); wn.cell(wn.max_row, 1).font = dam
            wn.append(["", "nhãn box", f"lô 2: {b3['nhan_box']['lo2']} · lô 1: {b3['nhan_box']['lo1']}"])
            wn.append(["Mức BOX (Andy giữ ↔ bỏ)", "Chỉ tiêu", "AUC lô 2 · AUC lô 1"])
            for r in b3["muc_box"]:
                wn.append(["", r["chi_tieu"], f"{r['auc_box_lo2']} · {r['auc_box_lo1']}"])
            wn.append(["", "ghi chú", b3.get("muc_box_ghi_chu", "")])
            wn.append(["Mức ẢNH (thư mục khách, 917 ảnh)", "Lớp", "AUC từng chỉ tiêu"])
            for lop, d_ in b3["muc_anh_thu_muc_khach"].items():
                wn.append(["", lop, " · ".join(f"{k} {v}" for k, v in d_.items())])
            wn.append(["Chưa dùng", "", ""])
            for k, v in b3["khong_dung"].items():
                wn.append(["", k, v])
            tc = bc["theo_cap_linevue"]
            wn.append([]); wn.append(["THEO LOẠI CÁP LINEVUE (A ~69 · B ~56 · C ~44 px / sợi)", tc["ghi_chu"]]); wn.cell(wn.max_row, 1).font = dam
            for k, v in tc["cap"].items():
                wn.append(["", f"cáp {k}", f"{v['video']} video · ảnh good {v['anh_good']} · anomaly {v['anh_anomaly']}"])
        for col, wd in zip("ABC", (30, 46, 120)):
            wn.column_dimensions[col].width = wd
    # Andy Tin #2283: BẢNG TỔNG (nguồn · ngưỡng YAML ↔ code viết cứng · 70 đặc tính) — scripts/ban_do_dac_ta.py, sheet DT00b
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import ban_do_dac_ta
    ban_do_dac_ta.ghi_sheet(wb, "BAN_DO_tam")
    print(ban_do_dac_ta.ghi_rpt())                      # Andy Tin #2284: RPT-053 §0b mọi link luôn mới cùng lượt
    # Andy Tin #1795: đổi tên sheet theo mã DTnn (configs/ref018_v3/ma_sheet.yaml — cùng mã ghi trên ô lưu đồ) + mục lục DT00
    ms = v3.DIR / "ma_sheet.yaml"
    if ms.exists():
        bang = yaml.safe_load(open(ms, encoding="utf-8"))["sheet"]
        thu_tu = []
        for s in bang:
            moi = f"{s['ma']}_{s['ten']}"[:31]
            if s["cu"] and s["cu"] in wb.sheetnames:
                wb[s["cu"]].title = moi
            if moi in wb.sheetnames:
                thu_tu.append(moi)
        ml = wb.create_sheet("DT00_MUC_LUC", 0)
        ml.append(["Mã", "Sheet", "Ô lưu đồ (KIEN_TRUC_DICH_QD319)", "Dùng", "Nội dung", "Tệp nguồn sinh ra sheet (sửa ở đây, không sửa Excel — Andy Tin #2286)"])
        for s in bang[1:]:
            moi = f"{s['ma']}_{s['ten']}"[:31]
            ml.append([s["ma"], moi if moi in wb.sheetnames else f"{moi} (chưa sinh)", " · ".join(s["o"]), s["dung"], s["mo_ta"], s.get("nguon", "")])
            if moi in wb.sheetnames:
                ml.cell(ml.max_row, 2).hyperlink = f"#'{moi}'!A1"
        ml["A1"].font = Font(bold=True)
        for col, wd in zip("ABCDEF", (8, 30, 34, 20, 70, 70)):
            ml.column_dimensions[col].width = wd
        con = [n for n in wb.sheetnames if n not in thu_tu and n != "DT00_MUC_LUC"]
        wb._sheets = [wb["DT00_MUC_LUC"]] + [wb[n] for n in thu_tu] + [wb[n] for n in con]
    OUT_XLSX.parent.mkdir(parents=True, exist_ok=True)
    wb.save(OUT_XLSX)


def so_cu():
    """QĐ 336 / AIMS §13.2 D7: sổ đặc tính cũ hơn nguồn (YAML ref018_v3 · cây lớp · script) → danh sách tệp mới hơn sổ."""
    if not OUT_XLSX.exists():
        return ["(chưa có sổ)"]
    t0 = OUT_XLSX.stat().st_mtime + 1
    nguon = list(v3.DIR.glob("*.yaml")) + [ROOT / "configs/taxonomy/canonical_classes_v0.1.yaml", Path(__file__), ROOT / "src/autoline/ref018_v3.py", ROOT / "src/autoline/spec_pack.py", ROOT / "scripts/bang_view.py", ROOT / "scripts/ma_tran_chuan.py", ROOT / "configs/taxonomy/source_class_mapping_v0.1.yaml", NGUONG_LV, ROOT / "experiments/ALN-EXP-134_20261115_GPT_GOI_TEN_NHAP_B/feature_card_v2_lovo.json",
             ROOT / "scripts/ban_do_dac_ta.py"]
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import ban_do_dac_ta
    nguon += [ROOT / t for t in {r[0] for r in ban_do_dac_ta.VIET_CUNG}]
    return [str(p.relative_to(ROOT)) for p in nguon if p.exists() and p.stat().st_mtime > t0]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--excel", action="store_true")
    ap.add_argument("--check", action="store_true", help="QĐ 336: báo sổ đặc tính cũ (start 5c / end 4c)")
    a = ap.parse_args()
    if a.check:
        c = so_cu()
        print(f"sổ đặc tính: {'CŨ — nguồn mới hơn: ' + ' · '.join(c) + ' → python scripts/ref018_v3.py --excel' if c else 'mới (khớp YAML)'}")
        return 1 if c else 0
    v3.DIR.mkdir(parents=True, exist_ok=True)
    cay = ct.load_cay()
    if not a.excel:
        for p, fn in ((v3.MACHINE, chuyen_machine), (v3.DEFECT, lambda: chuyen_defect(cay)), (v3.ANNOT, lambda: chuyen_annotation(cay))):
            if p.exists():
                print(f"giữ {p.relative_to(ROOT)} (đã có — YAML là nguồn)")
                continue
            p.write_text(yaml.safe_dump(fn(), allow_unicode=True, sort_keys=False, width=200), encoding="utf-8")
            print(f"ghi {p.relative_to(ROOT)}")
    m, d, an = (yaml.safe_load(open(p, encoding="utf-8")) for p in (v3.MACHINE, v3.DEFECT, v3.ANNOT))
    if not v3.DECISION.exists():
        v3.DECISION.write_text(yaml.safe_dump(chuyen_decision(m), allow_unicode=True, sort_keys=False, width=200), encoding="utf-8")
        print(f"ghi {v3.DECISION.relative_to(ROOT)}")
    ghi_excel(m, d, an)
    print(f"cảnh báo Decision Spec: {v3.kiem_decision() or 'không'}")
    print(f"ghi {OUT_XLSX.relative_to(ROOT)} · {v3.tom_tat()}")
    k = v3.kiem()
    print(f"cảnh báo: {len(k)} / {len(m['features'])} dòng")


if __name__ == "__main__":
    sys.exit(main())
