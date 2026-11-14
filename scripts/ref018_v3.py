"""ALN-301 (RPT-046 v1.4 V2): dựng REF-018 V3 — 3 phần từ nguồn sẵn có, KHÔNG xoá số V2.

  python scripts/ref018_v3.py            # sinh configs/ref018_v3/{machine,defect,annotation}_spec.yaml (chỉ khi chưa có) + Excel
  python scripts/ref018_v3.py --excel    # chỉ sinh lại Excel từ YAML (YAML là nguồn sau lần chuyển đầu)

Machine Spec: 61 dòng BANG_CHINH (ALN-REF-018_TIEU_CHUAN_KY_THUAT_V2.xlsx) → feature_id = <NODE>.<Mã>; giữ nguyên mọi cột V2
trong `v2`; thêm vùng đo (suy từ chữ, `vung_do_suy: true` = Claude suy, cần kiểm) · trạng thái 7 bậc (máy suy, tối đa MEASURED)
· quyền dùng (tối đa theo trạng thái). Defect Spec: node lỗi / OTHER của cây lớp v1.0 + mô tả / ảnh từ tieu_chuan_ky_thuat.yaml T2.
Annotation Spec: khung theo lớp, trỏ REF-016 / REF-017; nội dung chuẩn = V4 (EXP-A, chờ README duyệt).
"""
import argparse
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


def ghi_excel(m, d, a):
    from openpyxl import Workbook
    from openpyxl.styles import Font, PatternFill
    wb = Workbook()
    ws = wb.active
    ws.title = "C_machine_spec"
    cot = ["feature_id", "node", "ten", "don_vi", "chieu", "trang_thai", "quyen_dung", "HY vung_do", "HY n", "HY auc",
           "HY nguong", "LV vung_do", "LV n", "LV auc", "LV nguong", "CHUNG nguong_z", "CHUNG hanh_dong",
           "cong_thuc_version", "so_video", "transfer_status", "V2 tang", "V2 trang_thai", "nguon_phep_do", "canh_bao"]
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
                   " · ".join(cb)])
        if f["trang_thai"] == "MEASURED":
            ws.cell(ws.max_row, 6).fill = PatternFill("solid", fgColor="D9EAD3")
        if hy["vung_do_suy"] or lv["vung_do_suy"]:
            ws.cell(ws.max_row, 8).fill = vang
            ws.cell(ws.max_row, 12).fill = vang
    for ten, blk, keys in (("A_defect_spec", d["lop"], ["node", "duong", "dinh_nghia", "chuan_nguon", "muc_do", "dau_hieu_duong", "khong_nham_voi", "dinh_nghia_am", "train", "anh_duong", "anh_am", "nguon_am"]),
                           ("B_annotation_spec", a["lop"], ["node", "hinh_hoc", "luat_ve", "vet_dut_doan", "tai_lieu"])):
        w = wb.create_sheet(ten)
        w.append(keys)
        for r in blk:
            w.append([", ".join((x.get("anh_goc") or x.get("danh_sach_anh_goc")) + (f" box {x['box_xywh']}" if x.get("box_xywh") else "") if isinstance(x, dict) else str(x) for x in (r.get(k) or [])) if isinstance(r.get(k), list) else (str(r.get(k)) if r.get(k) is not None else "") for k in keys])
    for w in wb.worksheets:
        for c in w[1]:
            c.font = Font(bold=True)
        w.freeze_panes = "A2"
    OUT_XLSX.parent.mkdir(parents=True, exist_ok=True)
    wb.save(OUT_XLSX)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--excel", action="store_true")
    a = ap.parse_args()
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
    ghi_excel(m, d, an)
    print(f"ghi {OUT_XLSX.relative_to(ROOT)} · {v3.tom_tat()}")
    k = v3.kiem()
    print(f"cảnh báo: {len(k)} / {len(m['features'])} dòng")


if __name__ == "__main__":
    main()
