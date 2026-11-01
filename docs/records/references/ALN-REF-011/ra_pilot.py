#!/usr/bin/env python3
"""Rà pilot luật vẽ LineVue (ALN-044 · ALN-FID-007 v1.1 §3.7 · bước 2 / J01).

Đầu vào: bản "Xuất kết quả" của ve.html (vòng 1) và ve_vong2.html (vòng 2) do Andy dán, lưu thành tệp JSON.
Làm: (1) kiểm từng box bằng src/autoline/classes.py (box chắc · bất định lớp · bất định mức · chưa xong · lỗi);
(2) đếm ô vướng, cờ ảnh, giây; (3) đếm ca B3 (2 box gần trùng trên cùng ảnh); (4) so vòng 1 ↔ vòng 2 trên ảnh vòng 2:
ghép box theo IoU, liệt kê CHỖ KHÁC; cột nguyên nhân để trống — người phân loại (taxonomy · định nghĩa mức · hình học box
· ảnh thiếu thông tin · quy trình), không phải máy đoán. Đo nhất quán của MỘT người vẽ, không phải đồng thuận 2 người.
Không đọc tên thư mục khách (anomaly / good) — không phải đáp án.

  python docs/records/references/ALN-REF-011/ra_pilot.py --v1 <v1.json> [--v2 <v2.json>] [--ra runs/ALN-044/ra]
"""
import argparse
import json
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT / "src"))
from autoline import classes as C  # noqa: E402

KC = "không chắc"
IOU_GHEP = 0.5          # ghép box vòng 1 ↔ vòng 2 (FID-000 dùng 0,50 cho ghép box)
IOU_B3 = 0.8            # 2 box gần trùng trên cùng ảnh = ca B3 (FID-007 §3.2 B3: không vẽ 2 box gần trùng)
CO = ("khong_loi", "ngoai_7_lop", "mo")


def doc(path):
    """Bản xuất đầy đủ {trang, xuat_luc, con_thieu, ket_qua} hoặc chỉ ket_qua."""
    d = json.loads(Path(path).read_text(encoding="utf-8"))
    return d["ket_qua"] if "ket_qua" in d else d


def kiem_box(b, tax):
    lop, muc = b.get("lop") or "", b.get("muc") or ""
    if lop == KC:
        return "bat_dinh_lop"
    if not lop or not muc:
        return "chua_xong"
    if muc == KC:
        try:
            C.class_id(lop, tax)
        except C.TaxonomyError as ex:
            return f"loi: {ex}"
        return "bat_dinh_muc"
    try:
        return C.validate_annotation({"lop": lop, "muc": muc}, tax)
    except C.TaxonomyError as ex:
        return f"loi: {ex}"


def tong_hop(S, tax):
    loai, vuong, co, giay = Counter(), Counter(), Counter(), 0
    for a in S["anh"].values():
        for b in a["box"]:
            k = kiem_box(b, tax)
            loai["loi" if k.startswith("loi") else k] += 1
        vuong.update(a.get("vuong", []))
        co.update(k for k in CO if a.get(k))
        giay += a.get("giay", 0)
    return {"so_anh": len(S["anh"]), "loai": dict(loai), "vuong": dict(vuong), "co": dict(co), "giay": giay}


def iou(a, b):
    x1, y1 = max(a["x"], b["x"]), max(a["y"], b["y"])
    x2, y2 = min(a["x"] + a["w"], b["x"] + b["w"]), min(a["y"] + a["h"], b["y"] + b["h"])
    inter = max(0, x2 - x1) * max(0, y2 - y1)
    uni = a["w"] * a["h"] + b["w"] * b["h"] - inter
    return inter / uni if uni > 0 else 0.0


def dem_b3(S):
    """[(ảnh, box i, box j)] — đánh số box từ 1 như trang vẽ."""
    out = []
    for ma, a in sorted(S["anh"].items()):
        bs = a["box"]
        out += [(ma, i + 1, j + 1) for i in range(len(bs)) for j in range(i + 1, len(bs)) if iou(bs[i], bs[j]) >= IOU_B3]
    return out


def _ten(b):
    return f"{b.get('lop') or '?'} / {b.get('muc') or '?'} @({b['x']},{b['y']},{b['w']},{b['h']})"


def so_sanh(S1, S2, ma_list):
    """Chỉ liệt kê chỗ khác. Ghép tham lam theo IoU giảm dần, ngưỡng IOU_GHEP."""
    rows = []
    for ma in ma_list:
        a1, a2 = S1["anh"].get(ma), S2["anh"].get(ma)
        if a1 is None or a2 is None:
            rows.append({"ma": ma, "loai": "thiếu ảnh", "chi_tiet": f"vòng 1 {'có' if a1 else 'không'} · vòng 2 {'có' if a2 else 'không'}", "nguyen_nhan": ""})
            continue
        c1, c2 = [k for k in CO if a1.get(k)], [k for k in CO if a2.get(k)]
        if c1 != c2:
            rows.append({"ma": ma, "loai": "cờ ảnh khác", "chi_tiet": f"vòng 1 {c1} · vòng 2 {c2}", "nguyen_nhan": ""})
        cap = sorted(((iou(b1, b2), i, j) for i, b1 in enumerate(a1["box"]) for j, b2 in enumerate(a2["box"])), reverse=True)
        d1, d2 = set(), set()
        for v, i, j in cap:
            if v < IOU_GHEP or i in d1 or j in d2:
                continue
            d1.add(i)
            d2.add(j)
            b1, b2 = a1["box"][i], a2["box"][j]
            if b1.get("lop") != b2.get("lop"):
                rows.append({"ma": ma, "loai": "khác lớp", "chi_tiet": f"{_ten(b1)} ↔ {_ten(b2)} · IoU {v:.2f}", "nguyen_nhan": ""})
            elif b1.get("muc") != b2.get("muc"):
                rows.append({"ma": ma, "loai": "khác mức", "chi_tiet": f"{_ten(b1)} ↔ {_ten(b2)} · IoU {v:.2f}", "nguyen_nhan": ""})
        rows += [{"ma": ma, "loai": "chỉ vòng 1", "chi_tiet": _ten(b), "nguyen_nhan": ""} for i, b in enumerate(a1["box"]) if i not in d1]
        rows += [{"ma": ma, "loai": "chỉ vòng 2", "chi_tiet": _ten(b), "nguyen_nhan": ""} for j, b in enumerate(a2["box"]) if j not in d2]
    return rows


def bao_cao(S1, S2, ma2, tax):
    t1 = tong_hop(S1, tax)
    out = ["# Rà pilot luật vẽ LineVue (ALN-044, FID-007 §3.7) — sinh bởi ra_pilot.py", "",
           f"**Vòng 1:** {t1['so_anh']} ảnh · {t1['giay'] // 60} phút · box: {t1['loai']} · cờ ảnh: {t1['co']}", "",
           "**Ô vướng (vòng 1):** " + (" · ".join(f"{k} {v}" for k, v in sorted(t1["vuong"].items(), key=lambda x: -x[1])) or "không"), "",
           f"**Ca B3 (2 box IoU ≥ {IOU_B3} cùng ảnh):** " + (" · ".join(f"{m} box {i}–{j}" for m, i, j in dem_b3(S1)) or "không"), ""]
    loi = [(m, i + 1, kiem_box(b, tax)) for m, a in sorted(S1["anh"].items()) for i, b in enumerate(a["box"])
           if kiem_box(b, tax).startswith("loi") or kiem_box(b, tax) == "chua_xong"]
    out += ["**Box lỗi / chưa xong:** " + (" · ".join(f"{m} box {i}: {k}" for m, i, k in loi) or "không"), ""]
    if S2 is not None:
        rows = so_sanh(S1, S2, ma2)
        out += [f"## Vòng 1 ↔ vòng 2 ({len(ma2)} ảnh) — {len(rows)} chỗ khác", "",
                "| Ảnh | Loại | Chi tiết | Nguyên nhân (người điền: taxonomy · định nghĩa mức · hình học box · ảnh thiếu thông tin · quy trình) |",
                "|---|---|---|---|"]
        out += [f"| {r['ma']} | {r['loai']} | {r['chi_tiet']} | |" for r in rows]
    out += ["", "Hạn chế: một người vẽ — đo nhất quán nội tại, không phải đồng thuận hai người; không phải đánh giá chuyên gia độc lập."]
    return "\n".join(out) + "\n"


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--v1", required=True)
    ap.add_argument("--v2")
    ap.add_argument("--danh-sach", default=str(ROOT / "runs" / "ALN-044" / "pilot" / "danh_sach.json"))
    ap.add_argument("--ra", default=str(ROOT / "runs" / "ALN-044" / "ra"))
    a = ap.parse_args(argv)
    tax = C.load()
    S1 = doc(a.v1)
    S2 = doc(a.v2) if a.v2 else None
    ma2 = json.loads(Path(a.danh_sach).read_text(encoding="utf-8"))["vong2"] if S2 is not None else []
    out = Path(a.ra)
    out.mkdir(parents=True, exist_ok=True)
    (out / "ra_pilot.md").write_text(bao_cao(S1, S2, ma2, tax), encoding="utf-8")
    print(f"[ra_pilot] {out / 'ra_pilot.md'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
