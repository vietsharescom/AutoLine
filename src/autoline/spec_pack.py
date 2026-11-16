"""Spec Pack — bảng TỔNG HỢP đặc tính kỹ thuật + ngưỡng dùng cho model / GPT (QĐ 340 luật 4 tầng; Andy Tin #1782 "sheet tổng hợp").
Đọc Sổ đặc tính V3 (configs/ref018_v3/*.yaml) — không tự viết số. Một nguồn, hai dạng:
  - JSON máy đọc (gửi GPT, khoá sha):   docs/records/references/ALN-REF-018/spec_pack.json
  - sheet người đọc (đứng đầu Sổ V3):   0_TONG_HOP_MODEL · 0_THE_LOP   (scripts/ref018_v3.py --excel)

Tầng (QĐ 340): 1 = LineVue AUC ≥ 0,70 · 2 = Hydro AUC ≥ 0,75 (LineVue chưa đo) · 3 = xếp mức (muc_*) · 4 = ngưỡng tạm chưa AUC
Loại: ghi NGƯỢC chiều · LineVue AUC < 0,65 · chỉ Hydro AUC < 0,65 · không ngưỡng, không AUC.
"""
import hashlib
import json
import re
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]
DIR = ROOT / "configs/ref018_v3"
OUT = ROOT / "docs/records/references/ALN-REF-018/spec_pack.json"
NHAN = {1: "bằng chứng LineVue", 2: "Hydro tách lớp, chưa kiểm LineVue", 3: "chỉ xếp mức nặng nhẹ", 4: "ngưỡng tạm, chưa kiểm"}


def _f(x):
    try:
        return float(str(x).replace(",", "."))
    except (TypeError, ValueError):
        return None


def _gon(t):
    t = re.sub(r"chỉ một nguồn — chưa kiểm chéo\s*", "", str(t or "")).strip()
    return t[:160]


def _bang_ten():
    from autoline.ten_lop import bang          # nguồn duy nhất: source_class_mapping gpt_tu_khoa (Andy Tin #1799)
    return bang()


def tang(f):
    hy, lv = f["theo_nguon"].get("hydro") or {}, f["theo_nguon"].get("linevue") or {}
    a_hy, a_lv = _f(hy.get("auc")), _f(lv.get("auc"))
    chu = " ".join(str(x or "") for x in (lv.get("nguong"), lv.get("dai"), hy.get("nguong"), f.get("ghi_chu")))
    if "NGƯỢC" in chu.upper():
        return 0, "ngược chiều giữa nguồn / so định nghĩa"
    if ".muc_" in f["feature_id"]:
        return (3, "") if (a_hy or 0) >= 0.79 else (0, "mức: AUC < 0,79")
    if a_lv is not None:
        if a_lv >= 0.70 and a_hy is not None and a_hy < 0.65:
            return 1, f"chỉ đúng LineVue (Hydro AUC {a_hy:.2f}) — không chuyển sang nguồn khác"
        return (1, "") if a_lv >= 0.70 else ((0, f"LineVue AUC {a_lv:.2f} < 0,65") if a_lv < 0.65 else (4, f"LineVue AUC {a_lv:.2f} (yếu)"))
    if a_hy is not None:
        return (2, "") if a_hy >= 0.75 else ((0, f"Hydro AUC {a_hy:.2f} < 0,65") if a_hy < 0.65 else (4, f"Hydro AUC {a_hy:.2f} (yếu)"))
    ng = _gon(hy.get("nguong") or lv.get("nguong"))
    return (4, "") if ng and ng != "—" else (0, "không ngưỡng, không AUC")


def build():
    m = yaml.safe_load((DIR / "machine_spec.yaml").read_text(encoding="utf-8"))
    d = yaml.safe_load((DIR / "defect_spec.yaml").read_text(encoding="utf-8"))
    tm = {r["node"]: r for r in d.get("thang_muc") or []}
    lop = []
    for L in d["lop"]:
        t = tm.get(L["node"], {})
        lop.append({"node": L["node"], "dinh_nghia": L.get("dinh_nghia"), "dau_hieu": L.get("dau_hieu_duong"), "khong_nham_voi": L.get("khong_nham_voi"),
                    "dinh_nghia_am": L.get("dinh_nghia_am"), "thang_muc": {k: t.get(k) for k in ("khong_loi", "nhe", "ro", "nang")} if t else None})
    dac, loai = [], []
    for f in m["features"]:
        tg, ly = tang(f)
        hy, lv = f["theo_nguon"].get("hydro") or {}, f["theo_nguon"].get("linevue") or {}
        r = {"node": f["node"], "tang": tg, "feature_id": f["feature_id"], "ten": f["ten"], "don_vi": f.get("don_vi"), "chieu": f.get("chieu"),
             "nguong": _gon(lv.get("nguong") if tg == 1 and lv.get("nguong") else hy.get("nguong") or lv.get("nguong")),
             "nguong_z": (f.get("chung") or {}).get("nguong_z"),
             "auc_linevue": _f(lv.get("auc")), "n_linevue": lv.get("n"), "auc_hydro": _f(hy.get("auc")), "n_hydro": hy.get("n"),
             "trang_thai": f["trang_thai"], "quyen": f["quyen_dung"], "dung_cho_gpt": NHAN.get(tg, "KHÔNG đưa GPT"),
             "nhan_luc_do": lv.get("nhan_luc_do"), "ly_do": ly}
        (dac if tg else loai).append(r)
    dac.sort(key=lambda r: (r["node"], r["tang"], -(r["auc_linevue"] or r["auc_hydro"] or 0)))
    pack = {"ten": "AutoLine Spec Pack", "nguon": "Sổ đặc tính V3 (configs/ref018_v3) — QĐ 340 luật 4 tầng", "quyen_chung":
            "0 đặc tính đạt THRESHOLD_VALIDATED → mọi số chỉ là gợi ý; GPT phải nêu feature_id đã dựa vào (QĐ 337)",
            "lop": lop, "dac_tinh": dac, "quy_doi_ten_gpt": [{"node": n, "tu_khoa": list(k)} for n, k in _bang_ten()]}
    body = json.dumps(pack, ensure_ascii=False, sort_keys=True)
    pack["sha256"] = hashlib.sha256(body.encode("utf-8")).hexdigest()
    return pack, loai


def view(ten=None):
    """6 bảng view (Andy Tin #1787, scripts/bang_view.py): None → tên các view; ten → danh sách dòng {muc, noi_dung, so, nguon, trang_thai, code}."""
    p = DIR / "bang_view.yaml"
    d = yaml.safe_load(p.read_text(encoding="utf-8"))["view"] if p.exists() else {}
    return list(d) if ten is None else d[ten]["dong"]


def ghi():
    pack, loai = build()
    OUT.write_text(json.dumps(pack, ensure_ascii=False, indent=1), encoding="utf-8")
    return pack, loai


if __name__ == "__main__":
    p, l = ghi()
    from collections import Counter
    print("spec_pack:", OUT.relative_to(ROOT), "sha", p["sha256"][:12], "· đưa GPT", len(p["dac_tinh"]), Counter(r["tang"] for r in p["dac_tinh"]), "· loại", len(l))
