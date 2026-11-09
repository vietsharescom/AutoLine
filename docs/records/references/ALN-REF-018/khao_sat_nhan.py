"""ALN-REF-018 — khảo sát nhãn LineVue thật theo ĐƠN VỊ SỢI → ngưỡng TẠM cho chuẩn chung (tầng 2 / 3).
Nguồn nhãn (khoá QĐ 138): pilot T11 (trừ P17 / P19) + lô L01 (tập học) + Q4 (thước phụ — chỉ thống kê mô tả).
KHÔNG đọc gold E3 / _09 / _14. Bề rộng sợi: bảng video EXP-044 (khoá sha, QĐ 164); video không có trong bảng → bỏ qua (ghi số).

    python docs/records/references/ALN-REF-018/khao_sat_nhan.py
"""
import hashlib
import json
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np
import yaml

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT / "src"))
from autoline import be_rong_soi as BR  # noqa: E402

NGUON = [("pilot", "runs/ALN-176/cvat/pilot_t11_khoa_20261105_qd138.json", "runs/ALN-044/pilot/danh_sach.json", "anh"),
         ("L01", "runs/ALN-176/cvat/stage1_L01_khoa_20261105_qd138.json", "runs/STAGE1/lo_L01/danh_sach.json", "anh"),
         ("Q4", "runs/ALN-176/cvat/q4_exp032_khoa_20261105_qd138.json", "runs/ALN-EXP-032/lo_quyet_dinh.json", "anh")]
LOAI = {"P17", "P19"}


def _r(p):
    return json.loads((ROOT / p).read_text(encoding="utf-8"))


def _pct(v):
    v = np.asarray(v, float)
    return {"n": int(len(v)), "p10": round(float(np.percentile(v, 10)), 2), "trung_vi": round(float(np.median(v)), 2),
            "p90": round(float(np.percentile(v, 90)), 2)} if len(v) else {"n": 0}


def main():
    cf = yaml.safe_load((ROOT / "configs/stage1_nhap.yaml").read_text(encoding="utf-8"))["gop_vet_dai"]
    f = ROOT / cf["bang_soi"]
    assert hashlib.sha256(f.read_bytes()).hexdigest() == cf["bang_soi_sha256"], "bảng sợi lệch sha"
    soi = {k: v["soi_px"] for k, v in json.loads(f.read_text(encoding="utf-8"))["video"].items()}
    co = defaultdict(lambda: defaultdict(list))          # lop → chỉ số → giá trị
    khe_cung_lop, vet_anh, bo_qua, anh_trong = [], [], 0, 0
    for ten, f_nhan, f_ds, k in NGUON:
        path = {a["ma"]: a["path"] for a in _r(f_ds)[k]}
        for ma, v in _r(f_nhan)["anh"].items():
            if ma in LOAI:
                continue
            s = soi.get(BR.khoa_video(path[ma]))
            if not s:
                bo_qua += len(v["box"])
                continue
            bs = v["box"]
            vet_anh.append(len(bs))
            anh_trong += int(not bs)
            for b in bs:
                x, y, w, h = b["bbox"]
                lop = b["lop"]
                co[lop]["ngan_soi"].append(min(w, h) / s)
                co[lop]["dai_soi"].append(max(w, h) / s)
                co[lop]["dai_rong"].append(max(w, h) / max(1e-6, min(w, h)))
                co[lop]["ngan_px"].append(min(w, h))
                co[lop]["bo"].append(ten)
            # khe gần nhất giữa 2 box CÙNG lớp trong ảnh (theo sợi; 0 = chạm / chồng)
            for i, a in enumerate(bs):
                best = None
                for j, c in enumerate(bs):
                    if i == j or a["lop"] != c["lop"]:
                        continue
                    (x1, y1, w1, h1), (x2, y2, w2, h2) = a["bbox"], c["bbox"]
                    dx = max(0.0, max(x1, x2) - min(x1 + w1, x2 + w2))
                    dy = max(0.0, max(y1, y2) - min(y1 + h1, y2 + h2))
                    d = max(dx, dy) / s
                    best = d if best is None else min(best, d)
                if best is not None:
                    khe_cung_lop.append(best)
    out = {"nguon": [n for n, *_ in NGUON], "box_bo_qua_khong_co_soi": bo_qua,
           "vet_moi_anh": _pct(vet_anh), "anh_trong": anh_trong,
           "theo_lop": {l: {"so_box": len(d["ngan_soi"]), "theo_bo": {b: d["bo"].count(b) for b in set(d["bo"])},
                            "canh_ngan_soi": _pct(d["ngan_soi"]), "canh_dai_soi": _pct(d["dai_soi"]),
                            "dai_tren_rong": _pct(d["dai_rong"]), "canh_ngan_px": _pct(d["ngan_px"])} for l, d in co.items()},
           "khe_gan_nhat_cung_lop_soi": _pct(khe_cung_lop),
           "ti_le_khe_le_0_5_soi": round(float(np.mean(np.asarray(khe_cung_lop) <= 0.5)), 3) if khe_cung_lop else None,
           "ti_le_khe_le_1_soi": round(float(np.mean(np.asarray(khe_cung_lop) <= 1.0)), 3) if khe_cung_lop else None}
    (Path(__file__).parent / "khao_sat_nhan.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(out, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
