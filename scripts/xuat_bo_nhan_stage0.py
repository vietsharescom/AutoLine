"""Andy Tin #2105 (QĐ 336 — bộ nhãn phải có ở DATASET_TABLE sheet 9): xuất nhãn Andy verify Stage 0 lô 1 / lô 2
(`runs/ALN-EXP-113/verify_v{1,2}/verify_ket_qua.json`) → tệp nhãn khoá dạng registry `{"anh": {ma: {"box": [...]}}}`.
Giữ box Andy GIỮ (qd = giu); box = box Andy sửa nếu có, không thì box máy; lớp = lớp Andy đổi nếu có, không thì lớp máy.
Không đổi nhãn, chỉ đổi dạng. Box bỏ / chưa xét ghi riêng `bo` / `chua_xet` (đếm, không vào `box`).
    python scripts/xuat_bo_nhan_stage0.py
"""
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LO = {"verify_v1": ("X113V1", "Stage 0 lô 1 — chuẩn vết (Andy v1, QĐ 361 / 362)"),
      "verify_v2": ("X113V2", "Stage 0 lô 2 — chuẩn thư mục khách good / anomaly (Andy Tin #2059, QĐ 366)")}


def main():
    for vd, (lo, ten) in LO.items():
        src = ROOT / "runs/ALN-EXP-113" / vd / "verify_ket_qua.json"
        vf = json.loads(src.read_text(encoding="utf-8"))["roi"]
        anh = {}
        for ma, v in vf.items():
            giu, bo, chua = [], [], []
            for d in v["de_xuat"]:
                b = {"id": d["id"], "bbox": [round(x, 1) for x in (d["box"] or d["box_may"])], "lop": d.get("lop") or d["lop_may"],
                     "nguon": "may_de_xuat", "andy_sua_box": bool(d.get("box")), "andy_doi_lop": bool(d.get("lop")) and d["lop"] != d["lop_may"]}
                (giu if d.get("qd") == "giu" else bo if d.get("qd") == "bo" else chua).append(b)
            for t in v.get("them") or []:
                giu.append({**t, "nguon": "nguoi_them"})
            anh[ma] = {"box": giu, "bo": bo, "chua_xet": chua, "giay": v.get("active_seconds")}
        out = ROOT / "runs/ALN-EXP-113" / vd / f"stage0_{lo}_khoa_20261117.json"
        out.write_text(json.dumps({"nguon": str(src.relative_to(ROOT)).replace("\\", "/"), "nguon_sha256": hashlib.sha256(src.read_bytes()).hexdigest(),
                                   "ten": ten, "anh": anh}, ensure_ascii=False, indent=1), encoding="utf-8")
        n = sum(len(v["box"]) for v in anh.values())
        print(lo, out.relative_to(ROOT), "ảnh", len(anh), "box giữ", n, "sha", hashlib.sha256(out.read_bytes()).hexdigest())


if __name__ == "__main__":
    main()
