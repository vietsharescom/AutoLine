"""Kiểm kê tự động phần A Input + B Process cho một chủ đề (QĐ 388 · AIMS §16 — IPO × 5M, Andy Tin #2537).
Quét mọi nguồn liên quan từ khoá để Claude / Andy không bỏ sót (phiên 65: khảo sát xước dùng ~8 / 200+ nguồn).

    python scripts/kiem_ke.py "scratch|xước" --lop LONG_SCRATCH [--json runs/kiem_ke/xuoc.json]

Bảng ra (mỗi mục một DataFrame, dùng được trong notebook qua kiem_ke.kiem_ke(...)):
  material  — tập dữ liệu registry (mã tập, vai trò, Gold?) + số box của lớp trong kho nhãn người / vẽ mù
  method    — thí nghiệm (EXP) + báo cáo (RPT) nhắc chủ đề: Status, dòng kết luận
  rule      — QĐ nguyên văn nhắc chủ đề (tiêu đề)
  machine   — tệp cấu hình / đặc tả nhắc chủ đề + model trong models/
  process   — pipeline đang làm (pipeline_map dang_lam) · vòng đời (lifecycle) · ngưỡng đang chạy
Chỉ ĐỌC, 0 USD.
"""
from __future__ import annotations

import argparse
import json
import re
from collections import Counter
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]


def _doc(p: Path) -> str:
    try:
        return p.read_text(encoding="utf-8", errors="ignore")
    except OSError:
        return ""


def _dong_status(t: str) -> str:
    m = re.search(r"Status:\s*([^|\n]+)", t)
    return m.group(1).strip()[:90] if m else ""


def _ket_luan(t: str, rx) -> str:
    for line in t.splitlines():
        if rx.search(line) and len(line.strip()) > 20:
            return re.sub(r"\s+", " ", line.strip())[:160]
    return ""


def tu_khoa_mo_rong(lop: str, phu: list[str] | None = None) -> dict:
    """Andy Tin #2538 — từ khoá KHÔNG đoán tay. Từ khoá CHÍNH = mọi tên của lớp trong hệ thống:
    nhãn nguồn quy về lớp (configs/taxonomy/source_class_mapping_v0.1.yaml: Hydro · LineVue · GPT …) + mã lớp + tên Việt
    trong defect_spec (`dinh_nghia`, `ten_v2`). Từ khoá PHỤ = chỉ tiêu đo của lớp (machine_spec `<LOP>.*` → tên)
    + từ khoá phụ Andy / Claude thêm (`phu`, vd chủ đề request: "ngưỡng", "good", "anomaly")."""
    mp = yaml.safe_load(_doc(ROOT / "configs/taxonomy/source_class_mapping_v0.1.yaml")) or {}
    chinh = {lop, lop.replace("_", " ").lower(), lop.lower()}
    nguon = {}
    for ten_nguon, v in (mp.get("nguon") or {}).items():
        for n in (v or {}).get("nhan", []) if isinstance(v, dict) else []:
            if isinstance(n, dict) and n.get("dich") == lop and n.get("nhan"):
                ds_nhan = n["nhan"] if isinstance(n["nhan"], list) else [n["nhan"]]       # gpt_tu_khoa: danh sách gốc từ
                for x in ds_nhan:
                    chinh.add(str(x).lower())
                    nguon.setdefault(ten_nguon, []).append(x)
    ds = yaml.safe_load(_doc(ROOT / "configs/ref018_v3/defect_spec.yaml")) or {}
    for l in ds.get("lop") or []:
        if isinstance(l, dict) and l.get("node") == lop:
            for k in ("dinh_nghia",):
                if l.get(k):
                    chinh.add(str(l[k]).split("(")[0].strip().lower())
    for v in json.dumps(ds.get("quy_doi_ten_gpt", {}), ensure_ascii=False).split('"'):
        if "Scratch —" in v or "vết xước" in v:
            chinh.add("xước")
    ms = yaml.safe_load(_doc(ROOT / "configs/ref018_v3/machine_spec.yaml")) or {}
    phu_ct = sorted({f.get("ten") for f in ms.get("features", []) if str(f.get("feature_id", "")).startswith(lop + ".") and f.get("ten")})
    chinh = sorted(x for x in chinh if len(x) >= 3)
    # gốc từ ngắn (≤ 5 ký tự: nick, scor, goug …) chỉ khớp ĐẦU từ, tránh trúng chữ khác
    rx = "|".join((r"\b" + re.escape(x)) if len(x) <= 5 else re.escape(x) for x in sorted(chinh, key=len, reverse=True))
    return {"lop": lop, "chinh": chinh, "theo_nguon": nguon, "phu_chi_tieu": phu_ct, "phu_them": phu or [], "regex_chinh": rx}


def kiem_ke(tu_khoa: str, lop: str | None = None, phu: list[str] | None = None) -> dict:
    import pandas as pd
    rx = re.compile(tu_khoa, re.I)
    rx_phu = re.compile("|".join(re.escape(x) for x in phu), re.I) if phu else None

    def diem_phu(t):                                 # số từ khoá phụ KHÁC NHAU có mặt → xếp nguồn nên đọc trước
        return len({m.group(0).lower() for m in rx_phu.finditer(t)}) if rx_phu else 0

    # ---- Material: registry + số box của lớp trong kho nhãn người
    reg = yaml.safe_load(_doc(ROOT / "configs/data_sources.yaml"))
    gold = yaml.safe_load(_doc(ROOT / "configs/gold_registry.yaml")) or {}
    gold_ma = set(json.dumps(gold.get("gold_videos", ""), ensure_ascii=False).split('"'))
    mat = []
    for nhom in ("datasets", "bo_nhan"):
        for s in reg.get(nhom) or []:
            txt = json.dumps(s, ensure_ascii=False)
            mat.append({"nhom": nhom, "id": s.get("id"), "ma_tap": s.get("ma_tap"), "vai_tro": s.get("vai_tro"),
                        "nhac_chu_de": bool(rx.search(txt)), "gold": s.get("ma_tap", "").startswith("TG") or s.get("id") in gold_ma,
                        "ten": (s.get("ten") or "")[:80]})
    so_box = []
    # ALN-372 P4 (Andy Tin #2609): chuẩn chấm của kho lấy từ registry (`chuan_cham`) — "lỗi" ở các kho KHÁC nghĩa, không gộp mù
    chuan_kho = {}
    for s in reg.get("bo_nhan") or []:
        m = re.search(r"lo_([^/\\]+)[/\\]danh_sach", str(s.get("danh_sach") or ""))
        if m:
            chuan_kho[m.group(1)] = {"id": s.get("id"), "chuan_cham": s.get("chuan_cham")}
    for p in sorted((ROOT / "runs/STAGE1/nhan_tich_luy").glob("*.json")):
        if p.name.startswith(("coco", "tong")):
            continue
        L = json.loads(_doc(p) or "{}")
        c = Counter((n.get("lop"), n.get("muc"), n.get("nguon")) for a in L.get("anh", []) for n in a.get("nhan", []))
        # ALN-372 P3: box Andy BỎ nằm ở `am` (lớp = lop_may) — trước không đếm → phía âm bị giấu (X113V2 hiện 21, thật 72)
        c.update((m.get("lop_may"), "bo", m.get("nguon") or "RF_DETR") for a in L.get("anh", []) for m in a.get("am", []))
        ck = chuan_kho.get(p.stem, {})
        for (l, muc, nguon), k in c.items():
            if lop is None or l == lop:
                so_box.append({"kho": p.stem, "lop": l, "muc": muc, "nguon": nguon, "so_box": k,
                               "nguoi_xac_nhan": L.get("nguoi_xac_nhan"), "duoc_train": L.get("duoc_train"),
                               "id_registry": ck.get("id"), "chuan_cham": ck.get("chuan_cham") or "CHƯA GHI (registry)"})

    # ---- Method: EXP + RPT
    met = []
    for p in sorted((ROOT / "experiments").glob("*/README.md")):
        t = _doc(p)
        if rx.search(t):
            met.append({"loai": "EXP", "ma": p.parent.name[:60], "tep": str(p.relative_to(ROOT)).replace("\\", "/"), "status": _dong_status(t),
                        "so_lan_nhac": len(rx.findall(t)), "diem_phu": diem_phu(t), "dong_lien_quan": _ket_luan(t, rx)})
    for p in sorted((ROOT / "docs/records/reports").glob("*/README.md")):
        t = _doc(p)
        if rx.search(t):
            met.append({"loai": "RPT", "ma": p.parent.name[:60], "tep": str(p.relative_to(ROOT)).replace("\\", "/"), "status": _dong_status(t),
                        "so_lan_nhac": len(rx.findall(t)), "diem_phu": diem_phu(t), "dong_lien_quan": _ket_luan(t, rx)})
    met = sorted(met, key=lambda r: (-r["diem_phu"], -r["so_lan_nhac"]))

    # ---- Rule: QĐ nguyên văn
    rule = []
    for p in sorted((ROOT / "docs/records/source").glob("*.md")):
        t = _doc(p)
        if rx.search(t):
            tieu_de = next((l.lstrip("# ").strip() for l in t.splitlines() if l.startswith("#")), p.stem)
            rule.append({"tep": p.name, "duong_dan": str(p.relative_to(ROOT)).replace("\\", "/"), "tieu_de": tieu_de[:110],
                         "so_lan_nhac": len(rx.findall(t))})

    # ---- Machine: cấu hình / đặc tả + model
    mac = []
    for p in sorted((ROOT / "configs").rglob("*.yaml")):
        t = _doc(p)
        if rx.search(t) or (lop and lop in t):
            mac.append({"tep": str(p.relative_to(ROOT)).replace("\\", "/"), "so_lan_nhac": len(rx.findall(t)) + (t.count(lop) if lop else 0)})
    models = [{"model": str(p.relative_to(ROOT)).replace("\\", "/"), "MB": round(p.stat().st_size / 1e6, 1)}
              for p in sorted((ROOT / "models").rglob("*")) if p.is_file() and p.suffix in (".pth", ".pt", ".ckpt", ".safetensors", ".joblib", ".onnx")]

    # ---- Process: đang làm + vòng đời + ngưỡng đang chạy
    pm = yaml.safe_load(_doc(ROOT / "configs/pipeline_map.yaml")) or {}
    lc = yaml.safe_load(_doc(ROOT / "configs/lifecycle.yaml")) or {}
    ck = yaml.safe_load(_doc(ROOT / "configs/chuan_v02_khoa.yaml")) or {}
    proc = [{"muc": "Bước đang làm (pipeline_map)", "gia_tri": json.dumps(pm.get("dang_lam", {}), ensure_ascii=False)[:300]},
            {"muc": "Vòng đời (lifecycle.yaml)", "gia_tri": json.dumps({k: v for k, v in lc.items() if not isinstance(v, (list, dict))}, ensure_ascii=False)[:300]},
            {"muc": "Luật 3 vùng đang chạy (chuan_v02_khoa)", "gia_tri": json.dumps(ck.get("buoc_2_ba_vung_tam", {}), ensure_ascii=False)[:300]},
            {"muc": "Gold đã đăng ký (gold_registry)", "gia_tri": json.dumps(gold.get("gold_videos", {}), ensure_ascii=False)[:300]}]

    return {"tu_khoa": tu_khoa, "lop": lop,
            "material": pd.DataFrame(mat), "material_so_box": pd.DataFrame(so_box), "method": pd.DataFrame(met),
            "rule": pd.DataFrame(rule), "machine": pd.DataFrame(mac), "models": pd.DataFrame(models), "process": pd.DataFrame(proc)}


def tom_tat(kk: dict) -> dict:
    m, sb = kk["material"], kk["material_so_box"]
    return {"tap_du_lieu_nhac_chu_de": int(m["nhac_chu_de"].sum()) if len(m) else 0, "tap_du_lieu_tong": len(m),
            "box_lop_trong_kho_nhan": int(sb["so_box"].sum()) if len(sb) else 0,
            "kho_nhan_co_lop": sb["kho"].nunique() if len(sb) else 0,
            "EXP": int((kk["method"]["loai"] == "EXP").sum()) if len(kk["method"]) else 0,
            "RPT": int((kk["method"]["loai"] == "RPT").sum()) if len(kk["method"]) else 0,
            "QĐ": len(kk["rule"]), "cau_hinh": len(kk["machine"]), "model": len(kk["models"])}


def main():
    import sys
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser()
    ap.add_argument("tu_khoa", nargs="?", default="", help="regex; bỏ trống + --lop → tự mở rộng từ cây lớp")
    ap.add_argument("--lop")
    ap.add_argument("--phu", nargs="*", default=[], help="từ khoá phụ (chủ đề request)")
    ap.add_argument("--json")
    a = ap.parse_args()
    tk = a.tu_khoa
    if a.lop:
        mr = tu_khoa_mo_rong(a.lop, a.phu)
        print("Từ khoá CHÍNH (tự mở rộng từ cây lớp):", " · ".join(mr["chinh"]))
        print("  theo nguồn:", json.dumps(mr["theo_nguon"], ensure_ascii=False))
        print("Từ khoá PHỤ — chỉ tiêu đo của lớp:", " · ".join(mr["phu_chi_tieu"]) or "—")
        print("Từ khoá PHỤ — thêm:", " · ".join(a.phu) or "—")
        tk = "|".join(x for x in (tk, mr["regex_chinh"]) if x)
    kk = kiem_ke(tk, a.lop, a.phu)
    print(json.dumps(tom_tat(kk), ensure_ascii=False, indent=1))
    for k in ("material_so_box", "process"):
        print(f"\n== {k}\n" + kk[k].to_string(index=False, max_colwidth=90))
    if a.json:
        out = Path(a.json)
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(json.dumps({k: (v.to_dict("records") if hasattr(v, "to_dict") else v) for k, v in kk.items()},
                                  ensure_ascii=False, indent=1, default=str), encoding="utf-8")
        print("ghi", out)


if __name__ == "__main__":
    main()
