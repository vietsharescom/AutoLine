"""QĐ 337 (rà Tin #1749 D3): xuất bộ nhãn Andy của ALN-EXP-118 (cổng lớp scratch / deposit / abrasion — gốc + vòng 1–3)
thành JSON khoá theo định dạng registry `configs/data_sources.yaml` `bo_nhan` (danh_sach + nhan) → DATASET_TABLE sheet 9.
Không đổi nhãn, chỉ đổi định dạng; nguồn = đúng loader EXP-118 (`cong_lop.tap` + `hoc_lai_vong2.sang_mau`).

    python scripts/xuat_bo_nhan_exp118.py
"""
import hashlib
import json
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
E118 = next((ROOT / "experiments").glob("ALN-EXP-118_*"))
sys.path.insert(0, str(E118))
sys.path.insert(0, str(ROOT / "src"))
import cong_lop as C  # noqa: E402
import hoc_lai as HL  # noqa: E402
import hoc_lai_vong2 as H2  # noqa: E402

OUT = ROOT / "runs/ALN-EXP-118/cvat"
LOP = {"scratch": "long scratch", "deposit": "deposit", "abrasion": "abrasion"}


def main():
    r1 = H2.doc("tam_cham_dep_abr_ANDY.xlsx", "tam_cham_dep_abr_may.json", HL.ma)
    r2 = H2.doc("tam_cham_vong2_ANDY.xlsx", "tam_cham_vong2_may.json", H2.ma)
    r3 = H2.doc("tam_cham_vong3_ANDY.xlsx", "tam_cham_vong3_may.json", H2.ma)
    X = [(x, "goc") for x in C.tap()] + [(x, "vong1") for x in H2.sang_mau(r1, "RF")] + \
        [(x, "vong2") for x in H2.sang_mau(r2, "V2_")] + [(x, "vong3") for x in H2.sang_mau(r3, "V3_")]
    ds, nhan = {}, {}
    for x, vong in X:
        a = x["anh"]
        ds.setdefault(a, {"ma": f"X{len(ds) + 1:03d}", "path": a, "video": x["video"], "sha256": hashlib.sha256(Path(x["path"]).read_bytes()).hexdigest()})
        nhan.setdefault(a, {"box": []})["box"].append({"id": x["id"], "lop": LOP[x["lop"]], "bbox": [float(v) for v in x["box"]], "vong": vong})
    OUT.mkdir(parents=True, exist_ok=True)
    pd, pn = OUT / "exp118_danh_sach_20261115.json", OUT / "exp118_cong_lop_khoa_20261115.json"
    pd.write_text(json.dumps({"nguon": "ALN-EXP-118 (QĐ 303–306) — xuất QĐ 337", "anh": list(ds.values())}, ensure_ascii=False, indent=1), encoding="utf-8")
    pn.write_text(json.dumps({"nguon": "ALN-EXP-118 nhãn Andy 3 lớp (cây lớp v1.1: long scratch = LONG_SCRATCH)", "anh": nhan}, ensure_ascii=False, indent=1), encoding="utf-8")
    sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
    print(f"ảnh {len(ds)} · box {len(X)} · lớp {dict(Counter(LOP[x['lop']] for x, _ in X))} · vòng {dict(Counter(v for _, v in X))}")
    print(f"danh_sach: {pd.relative_to(ROOT).as_posix()} {sha(pd)}")
    print(f"nhan: {pn.relative_to(ROOT).as_posix()} {sha(pn)}")


if __name__ == "__main__":
    main()
