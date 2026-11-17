"""G7 (TASK §6b0, QĐ 370) — gói verify toàn ảnh lô Gold `G14V1` (TG-LV-v1, 130 ảnh `_14`): máy đề xuất (nháp B đóng băng) → Andy verify.

Như dung_goi_v2 (lô 2) nhưng cờ theo **spec v0.2 TẠM (QĐ 369, annotation_spec v0.8)** — ngưỡng chấp nhận theo lớp:
  LONG_SCRATCH vượt khi rộng p90 vết ≥ 0,33 sợi · ABRASION khi rộng p90 > 0,43 hoặc tổng diện tích > 4 sợi² · DEPOSIT khi diện tích vết lớn nhất > 0,57 sợi²
Box vượt ngưỡng = "VƯỢT NGƯỠNG" (xếp đầu); box dưới ngưỡng vẫn hiện (người quyết: theo spec = không vẽ). Không xoá đề xuất nào. 0 USD.
KHÔNG train / không chỉnh gì theo `_14` (QĐ 370). Ra: runs/ALN-EXP-113/gold_g14v1/duyet.html
    python experiments/ALN-EXP-113_…/dung_goi_gold14.py
"""
import hashlib
import json
import os
import sys
from pathlib import Path

import cv2
import numpy as np
import yaml

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path[:0] = [str(HERE), str(ROOT / "scripts"), str(ROOT / "src"), str(ROOT / "experiments/ALN-EXP-138_20261115_GOI_LOP_KHOI_PIXEL_LV"),
                str(ROOT / "experiments/ALN-EXP-140_20261116_NGUONG_VET_THEO_GOOD_ANOMALY")]
LO = ROOT / "runs/STAGE1/lo_G14V1"
RAW = ROOT / "data/raw/linevue"
OUT = ROOT / "runs/ALN-EXP-113/gold_g14v1"
NGUONG = {"LONG_SCRATCH": {"rong_p90": 0.33}, "ABRASION": {"rong_p90": 0.43, "dt_tong": 4.0}, "DEPOSIT": {"dt_max": 0.57}}


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def vuot(lop, r90, dt, dtm):
    n = NGUONG.get(lop)
    if not n:
        return True                                   # lớp khác: chưa có ngưỡng → coi là lỗi, người xem
    return (r90 >= n.get("rong_p90", 9e9) if lop == "LONG_SCRATCH" else r90 > n.get("rong_p90", 9e9)) or dt > n.get("dt_tong", 9e9) \
        or dtm > n.get("dt_max", 9e9)


def main():
    from PIL import Image
    from autoline import mask_obb as M
    import dung_goi_v1 as G1
    import do_vet_v4 as D4
    ds = json.loads((LO / "danh_sach.json").read_text(encoding="utf-8"))
    assert ds.get("vai_tro") == "GOLD_TG" and ds.get("khong_train") is True
    nh = json.loads((LO / "nhap.json").read_text(encoding="utf-8"))
    theo = {}
    for b in nh["box"]:
        theo.setdefault(b["frame"], []).append(b)
    m, K, info = G1.bo_goi_lop()
    seg = M.Sam3Seg(ROOT / "models" / "sam3")
    roi = []
    for a in sorted(ds["anh"], key=lambda x: x["ma"]):
        p = RAW / a["path"]
        if sha(p) != a["sha256"]:
            raise SystemExit(f"[G14V1] sha ảnh lệch {a['path']}")
        im = Image.open(p).convert("RGB")
        W, H = im.size
        soi = K.soi_px(a["run"])
        q = LO / "dai_cap" / "mask" / f"{a['ma']}.png"
        cap = (cv2.imread(str(q), cv2.IMREAD_GRAYSCALE) > 0) if q.exists() else np.ones((H, W), bool)
        Lm = cv2.cvtColor(np.asarray(im)[:, :, ::-1], cv2.COLOR_BGR2LAB)[:, :, 0].astype(np.float32) * 100 / 255
        dx = []
        bs = theo.get(a["ma"], [])
        if bs:
            dd = [{"id": str(i), "xyxy": tuple(b["points"])} for i, b in enumerate(bs)]
            _, masks = M.xu_ly(np.asarray(im), dd, "crop_zoom", "P1", {"s_min": 256, "k_le": 1.2}, seg)
            boxes = [[round(x1, 1), round(y1, 1), round(x2 - x1, 1), round(y2 - y1, 1)] for x1, y1, x2, y2 in (b["points"] for b in bs)]
            lops = m.predict(K.nhung([(str(p), bx, soi) for bx in boxes]))
            for i, (bx, lop) in enumerate(zip(boxes, lops)):
                mk = masks[str(i)].astype(bool) & cap
                vet = [v for v in D4.do_vet(mk, soi, Lm, cap) if v["dt"] >= 0.02]
                r90 = max([v["rong_p90"] for v in vet], default=0.0)
                dtm = max([v["dt"] for v in vet], default=0.0)
                dt = sum(v["dt"] for v in vet)
                v_ = vuot(str(lop), r90, dt, dtm) and bool(vet)
                dx.append({"id": f"{a['ma']}-p{i}", "box": bx, "lop": str(lop), "nghi_nang": v_, "nhan_co": "VƯỢT NGƯỠNG spec v0.2" if v_ else None,
                           "so_do": {"rong_p90_soi": round(r90, 3), "dt_soi2": round(dt, 3), "dt_max_soi2": round(dtm, 3)}})
        dx.sort(key=lambda d: (not d["nghi_nang"], -d["so_do"]["dt_soi2"]))
        roi.append({"ma": a["ma"], "anh": Path(os.path.relpath(p, OUT)).as_posix(), "w": W, "h": H, "de_xuat": dx,
                    "anh_nghi_nang": any(d["nghi_nang"] for d in dx), "thu_muc": a["thu_muc"]})
        print(f"  {a['ma']} {a['thu_muc']:7s} box {len(dx)} · vượt ngưỡng {sum(d['nghi_nang'] for d in dx)}", flush=True)
    spec = yaml.safe_load((ROOT / "configs/ref018_v3/defect_spec.yaml").read_text(encoding="utf-8"))
    dn = {l["node"]: {k: l.get(k) for k in ("dinh_nghia", "dau_hieu_duong", "khong_nham_voi", "pixel_bang_chung")} for l in spec["lop"]}
    goi = {"ten": "Gold TG-LV-v1 G14V1 (QĐ 370 · spec v0.2 tạm QĐ 369)", "dinh_nghia": dn, "roi": roi}
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "goi_verify.json").write_text(json.dumps(goi, ensure_ascii=False, indent=1), encoding="utf-8")
    (OUT / "bay.json").write_text(json.dumps({"seed": None, "ti_le": 0.0, "bay": []}), encoding="utf-8")
    import trang_duyet_nhanh as T
    T.sinh(OUT)
    khoa = {"ma_tap": "TG-LV-v1", "danh_sach_sha256": sha(LO / "danh_sach.json"), "nhap_sha256": sha(LO / "nhap.json"),
            "goi_sha256": sha(OUT / "goi_verify.json"), "dung_goi_sha256": sha(__file__), "nguong_spec_v02": NGUONG,
            "spec_sha256": sha(ROOT / "configs/ref018_v3/annotation_spec.yaml"), "bo_goi_lop": info, "n_anh": len(roi),
            "n_de_xuat": sum(len(r["de_xuat"]) for r in roi), "n_vuot_nguong": sum(d["nghi_nang"] for r in roi for d in r["de_xuat"])}
    (OUT / "khoa.json").write_text(json.dumps(khoa, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps({k: v for k, v in khoa.items() if not k.endswith("sha256")}, ensure_ascii=False))
    print("→", OUT / "duyet.html")


if __name__ == "__main__":
    main()
