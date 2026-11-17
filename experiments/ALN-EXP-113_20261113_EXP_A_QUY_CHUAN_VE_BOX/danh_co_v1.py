"""Andy Tin #2024–#2026 ("xem lại ngưỡng khi detect scratch — scratch nhỏ xem như không lỗi vẫn xuất hiện" → "làm lại"):
áp 2 cờ đã đo của EXP-081 (QĐ 239) lên đề xuất gói verify V1 — `khong_thay_vet` (T2-S15: không có vùng lệch nền ≥ 0,30 dài ≥ 0,15 sợi,
ngưỡng "thấy rõ" ALN-223 / QĐ 219) · `moc_bui` (T2-S16). Pilot EXP-081: 17 / 17 và 13 / 14 box bị cờ là rác. Việc ALN-254.
KHÔNG xoá box: ghi `co_may` vào đề xuất → trang duyệt nhanh đặt sẵn "✗ Sai (máy gợi ý)" + xếp cuối; Andy bấm Đúng nếu là vết thật.
Dùng lại nguyên hàm `dac_trung` / `goi_y` / `kiem_bang` của EXP-081 (đọc ngưỡng từ configs/tieu_chuan_ky_thuat.yaml, lệch → dừng). 0 USD.
    python scripts/run_exp.py ALN-EXP-113 --parent-run-id <goi> -- python experiments/ALN-EXP-113_…/danh_co_v1.py
"""
import hashlib
import importlib.util
import json
import sys
from collections import Counter
from pathlib import Path

import cv2
import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path[:0] = [str(ROOT / "scripts"), str(ROOT / "src"), str(ROOT / "experiments/ALN-EXP-138_20261115_GOI_LOP_KHOI_PIXEL_LV")]
OUT = ROOT / "runs/ALN-EXP-113/verify_v1"
LO = ROOT / "runs/STAGE1/lo_X113V1"
CO_SAI = {"khong_thay_vet", "moc_bui"}


def _e081():
    p = next((ROOT / "experiments").glob("ALN-EXP-081_*/ap_tieu_chuan.py"))
    sp = importlib.util.spec_from_file_location("ap_tieu_chuan", p)
    m = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)
    return m, p


def main():
    A, p081 = _e081()
    L = A.kiem_bang()
    import goi_lop_khoi as K
    goi = json.loads((OUT / "goi_verify.json").read_text(encoding="utf-8"))
    ds = {a["ma"]: a for a in json.loads((LO / "danh_sach.json").read_text(encoding="utf-8"))["anh"]}
    dem, theo_lop = Counter(), Counter()
    for r in goi["roi"]:
        img = cv2.imread(str((OUT / r["anh"]).resolve()))
        g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY).astype(np.float32)
        q = LO / "dai_cap" / "mask" / f"{r['ma']}.png"
        mk = (cv2.imread(str(q), cv2.IMREAD_GRAYSCALE) > 0) if q.exists() else None
        so = K.soi_px(ds[r["ma"]]["run"])
        for d in r["de_xuat"]:
            f = A.dac_trung(img, g, mk, tuple(d["box"]), so, cv2, L)
            _, co, ma = A.goi_y(f, L)
            d["co_may"] = sorted(set(co) & CO_SAI)
            for c in d["co_may"]:
                dem[c] += 1
                theo_lop[(d["lop"], c)] += 1
    (OUT / "goi_verify.json").write_text(json.dumps(goi, ensure_ascii=False, indent=1), encoding="utf-8")
    import trang_duyet_nhanh as D
    D.sinh(OUT)
    n = sum(len(r["de_xuat"]) for r in goi["roi"])
    bi = sum(bool(d["co_may"]) for r in goi["roi"] for d in r["de_xuat"])
    kq = {"n_de_xuat": n, "n_bi_co": bi, "theo_co": dict(dem), "theo_lop_co": {f"{a}|{b}": v for (a, b), v in theo_lop.items()},
          "e081_sha256": hashlib.sha256(p081.read_bytes()).hexdigest(), "goi_sha256": hashlib.sha256((OUT / "goi_verify.json").read_bytes()).hexdigest()}
    (OUT / "co_may.json").write_text(json.dumps(kq, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(kq, ensure_ascii=False))


if __name__ == "__main__":
    main()
