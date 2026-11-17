"""Andy Tin #2130: bảng ngưỡng phân loại CUỐI (gộp v0.5 917 ảnh + mốc Andy) + ÁP THỬ chuẩn đánh giá lỗi:
 A) 917 ảnh X140F theo thư mục khách (mức ảnh) · B) Andy verify Stage 0 lô 1 / lô 2 (mức box: giữ ↔ bỏ).
Luật (vết → là LỖI khi):  SCRATCH rộng p90 ≥ 0,33 sợi (biến thể S2: hoặc tối p10 ≥ 30 L*) · ABRASION rộng p90 > 0,43 hoặc tổng diện tích box > 4 ·
DEPOSIT diện tích vết > 0,57 sợi². Box = gộp vết trong box (max rộng / max diện tích / tổng diện tích / max tối). 0 USD, chỉ đọc số đã đo.
    python experiments/ALN-EXP-140_…/ap_chuan_v02.py
"""
import json
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "runs/ALN-EXP-140"


def box_so(rows):
    B = defaultdict(lambda: {"r90": 0.0, "dtm": 0.0, "dt": 0.0, "toi": 0.0, "lop": None, "ma": None, "thu_muc": None})
    for r in rows:
        b = B[r["box"]]
        b["r90"] = max(b["r90"], r["rong_p90"]); b["dtm"] = max(b["dtm"], r["dt"]); b["dt"] += r["dt"]
        b["toi"] = max(b["toi"], -(r.get("d_L_p10") or 0.0)); b["lop"] = r["lop"]; b["ma"] = r["ma"]; b["thu_muc"] = r["thu_muc"]
    return B


def loi(lop, b, s2=False):
    if lop == "LONG_SCRATCH":
        return b["r90"] >= 0.33 or (s2 and b["toi"] >= 30)
    if lop == "ABRASION":
        return b["r90"] > 0.43 or b["dt"] > 4.0
    if lop == "DEPOSIT":
        return b["dtm"] > 0.57
    return False


def main():
    kq = {}
    d = json.loads((OUT / "vet_full.json").read_text(encoding="utf-8"))
    B = box_so(d["vet"])
    for s2 in (False, True):
        anh = defaultdict(set)
        for bid, b in B.items():
            if loi(b["lop"], b, s2):
                anh[b["ma"]].add(b["lop"])
        A = [a for a in d["anh"] if a["thu_muc"] == "anomaly"]; G = [a for a in d["anh"] if a["thu_muc"] == "good"]
        tl = {f: {"anh": len(X), "anh_co_loi": sum(a["ma"] in anh for a in X),
                  "theo_lop": dict(Counter(l for a in X for l in anh.get(a["ma"], ())))} for f, X in (("anomaly", A), ("good", G))}
        kq["A_917" + ("_S2" if s2 else "")] = tl
    # B) Stage 0 lô 1 / 2: box Andy giữ ↔ bỏ
    for lo, vd in (("X113V1", "verify_v1"), ("X113V2", "verify_v2")):
        vet = json.loads((OUT / f"vet_{lo}.json").read_text(encoding="utf-8"))["vet"]
        Bx = box_so(vet)
        nh = json.loads((ROOT / "runs/STAGE1" / f"lo_{lo}" / "nhap.json").read_text(encoding="utf-8"))
        theo = defaultdict(list)
        for b in nh["box"]:
            theo[b["frame"]].append(b)
        vf = json.loads((ROOT / "runs/ALN-EXP-113" / vd / "verify_ket_qua.json").read_text(encoding="utf-8"))["roi"]
        for s2 in (False, True):
            c = Counter(); theo_lop = defaultdict(Counter)
            for ma, v in vf.items():
                for dx in v["de_xuat"]:
                    if not dx.get("qd"):
                        continue
                    x, y, w, h = dx["box_may"]
                    i = next((k for k, b in enumerate(theo.get(ma, [])) if abs(b["points"][0] - x) < 1 and abs(b["points"][1] - y) < 1), None)
                    b = Bx.get(f"{ma}#{i}") if i is not None else None
                    lop = dx.get("lop") or dx["lop_may"]
                    du = "loi" if (b and loi(lop, b, s2)) else "duoi"
                    c[(dx["qd"], du)] += 1; theo_lop[lop][(dx["qd"], du)] += 1
            tong = sum(c.values()); dung = c[("giu", "loi")] + c[("bo", "duoi")]
            kq[f"B_{lo}" + ("_S2" if s2 else "")] = {
                "box": tong, "andy_giu_chuan_loi": c[("giu", "loi")], "andy_giu_chuan_duoi": c[("giu", "duoi")],
                "andy_bo_chuan_loi": c[("bo", "loi")], "andy_bo_chuan_duoi": c[("bo", "duoi")], "khop": f"{dung}/{tong}",
                "theo_lop": {L: {f"{q}|{u}": n for (q, u), n in cc.items()} for L, cc in theo_lop.items()}}
    (OUT / "ap_chuan_v02.json").write_text(json.dumps(kq, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(kq, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
