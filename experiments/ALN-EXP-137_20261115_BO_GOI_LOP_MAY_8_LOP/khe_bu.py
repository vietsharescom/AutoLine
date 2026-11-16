"""ALN-EXP-137 v1.2 §11.4 bước 1 (QĐ 348) — đo bù G1–G8 (hình dạng khe) cho 3 lớp EXP-070 chưa đo: deposit · long scratch · welded strand.
Dùng ĐÚNG hàm EXP-070 (`hinh_hoc_khe.mot_viec` / `theo_vet`, cùng tham số, cùng cách chọn khung EXP-067 ≤ 3 khung / vết, seed 20261110).
Lệch nhỏ so README §11.4 ("cùng khung EXP-095"): giữ cách chọn khung EXP-070 để 236 vết cùng một cách đo G (156 vết cũ đo theo EXP-070).
Cache từng khung: runs/ALN-EXP-070/khung/<key>.json (thêm tệp mới, không ghi đè) · tổng hợp: runs/ALN-EXP-137/khe_bu.json (không đụng ket_qua.json EXP-070).
    python experiments/ALN-EXP-137_…/khe_bu.py [--tien_trinh 4]
"""
import argparse
import json
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
E70 = ROOT / "experiments/ALN-EXP-070_20261110_LOP_HINH_DANG"
sys.path.insert(0, str(E70))
import hinh_hoc_khe as H  # noqa: E402

LOP_BU = ["deposit", "long scratch", "welded strand"]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tien_trinh", type=int, default=4)
    a = ap.parse_args()
    import do_vet_box as D
    ds = []
    for lop in LOP_BU:
        ds += [(k, lop) for k in D.hydro(lop, np.random.default_rng(H.SEED))]
    viec = [(i, k, lop) for i, (k, lop) in enumerate(ds)]
    print(f"việc: {len(viec)} (khung × vết) · lớp {LOP_BU}", flush=True)
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(max_workers=a.tien_trinh) as ex:
        res = list(ex.map(H.mot_viec, viec, chunksize=1))
    V = H.theo_vet(res)
    loi = {e: sum(1 for r in res if r.get("loi") == e) for e in {r.get("loi") for r in res} if e}
    out = {"nguon": "EXP-070 hinh_hoc_khe.py (đo bù EXP-137 §11, QĐ 348)", "lop": LOP_BU, "so_viec": len(viec), "loi": loi, "vet": V}
    (ROOT / "runs/ALN-EXP-137").mkdir(parents=True, exist_ok=True)
    (ROOT / "runs/ALN-EXP-137/khe_bu.json").write_text(json.dumps(out, ensure_ascii=False, indent=1, default=str), encoding="utf-8")
    print(f"XONG · vết {len(V)} · lỗi {loi}", flush=True)


if __name__ == "__main__":
    main()
