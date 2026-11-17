"""Stage 0 lô 2 (QĐ 366, Andy Tin #2049) — gói duyệt nhanh 20 ảnh mới + cờ "NGHI NẶNG" (ngưỡng EXP-140 v0.4) để XẾP HẠNG.

Nguồn: `stage1_lo.py chon / nhap --lo X113V2` (nháp B QĐ 311) · lớp gợi ý = bộ gọi lớp DINOv2 (`dung_goi_v1.bo_goi_lop`) ·
vết = mask SAM 3 crop_zoom P1 trong box ∩ dải cáp (như EXP-140 v0.4) → đo (`do_vet_v4.do_vet`).
Cờ (EXP-140 v0.4, AUC 0,79 / 0,80 — chỉ xếp hạng, không lọc / xoá):
  box  `nghi_nang` = vết lớn nhất trong box rộng p90 ≥ 0,35 sợi
  ảnh  `anh_nghi_nang` = tổng diện tích vết trong ảnh ≥ 3,6 sợi² hoặc có box nghi nặng
Ảnh nghi nặng xếp đầu; trong ảnh, box nghi nặng xếp đầu. Không bẫy (QĐ 363). 0 USD.
    python experiments/ALN-EXP-113_…/dung_goi_v2.py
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
LO = ROOT / "runs/STAGE1/lo_X113V2"
RAW = ROOT / "data/raw/linevue"
OUT = ROOT / "runs/ALN-EXP-113/verify_v2"
RONG_P90 = 0.35          # EXP-140 v0.4 ngưỡng Youden bề rộng vết dày nhất (sợi)
DT_TONG = 3.6            # EXP-140 v0.4 ngưỡng Youden tổng diện tích vết (sợi²)


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def main():
    from PIL import Image
    from autoline import mask_obb as M
    import dung_goi_v1 as G1
    import do_vet_v4 as D4
    ds = json.loads((LO / "danh_sach.json").read_text(encoding="utf-8"))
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
            raise SystemExit(f"[lô 2] sha ảnh lệch {a['path']}")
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
            tong = 0.0
            for i, (bx, lop) in enumerate(zip(boxes, lops)):
                mk = masks[str(i)].astype(bool) & cap
                vet = [v for v in D4.do_vet(mk, soi, Lm, cap) if v["dt"] >= 0.02]
                r90 = max([v["rong_p90"] for v in vet], default=0.0)
                dt = sum(v["dt"] for v in vet)
                tong += dt
                dx.append({"id": f"{a['ma']}-p{i}", "box": bx, "lop": str(lop), "nghi_nang": bool(r90 >= RONG_P90),
                           "so_do": {"rong_p90_soi": round(r90, 3), "dt_soi2": round(dt, 3)}})
        else:
            tong = 0.0
        anh_nn = bool(tong >= DT_TONG or any(d["nghi_nang"] for d in dx))
        dx.sort(key=lambda d: (not d["nghi_nang"], -d["so_do"]["dt_soi2"]))
        roi.append({"ma": a["ma"], "anh": Path(os.path.relpath(p, OUT)).as_posix(), "w": W, "h": H, "de_xuat": dx,
                    "anh_nghi_nang": anh_nn, "tong_dt_soi2": round(tong, 3)})
        print(f"  {a['ma']} box {len(dx)} · nghi nặng {sum(d['nghi_nang'] for d in dx)} · tổng {tong:.2f} sợi² · ảnh nghi nặng {anh_nn}", flush=True)
    roi.sort(key=lambda r: (not r["anh_nghi_nang"], -r["tong_dt_soi2"]))
    spec = yaml.safe_load((ROOT / "configs/ref018_v3/defect_spec.yaml").read_text(encoding="utf-8"))
    dn = {l["node"]: {k: l.get(k) for k in ("dinh_nghia", "dau_hieu_duong", "khong_nham_voi", "pixel_bang_chung")} for l in spec["lop"]}
    goi = {"ten": "Stage0 V2 (QĐ 366, xếp hạng nghi nặng)", "dinh_nghia": dn, "roi": roi}
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "goi_verify.json").write_text(json.dumps(goi, ensure_ascii=False, indent=1), encoding="utf-8")
    (OUT / "bay.json").write_text(json.dumps({"seed": None, "ti_le": 0.0, "bay": []}), encoding="utf-8")
    import trang_duyet_nhanh as T
    T.sinh(OUT)
    khoa = {"danh_sach_sha256": sha(LO / "danh_sach.json"), "nhap_sha256": sha(LO / "nhap.json"), "goi_sha256": sha(OUT / "goi_verify.json"),
            "dung_goi_sha256": sha(__file__), "nguong": {"rong_p90_soi": RONG_P90, "dt_tong_soi2": DT_TONG, "nguon": "EXP-140 v0.4 (QĐ 365 / 366)"},
            "bo_goi_lop": info, "n_anh": len(roi), "n_de_xuat": sum(len(r["de_xuat"]) for r in roi),
            "n_box_nghi_nang": sum(d["nghi_nang"] for r in roi for d in r["de_xuat"]), "n_anh_nghi_nang": sum(r["anh_nghi_nang"] for r in roi)}
    (OUT / "khoa.json").write_text(json.dumps(khoa, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps({k: v for k, v in khoa.items() if not k.endswith("sha256")}, ensure_ascii=False))
    print("→", OUT / "duyet.html")


if __name__ == "__main__":
    main()
