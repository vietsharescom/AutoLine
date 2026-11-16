"""ALN-EXP-139 v0.3 Bước 0 (H) — chọn mẫu Hydro seed 139 + bề rộng sợi theo video + manifest (QĐ 356 / 359).

Đọc dữ liệu QUA REGISTRY (configs/data_sources.yaml ALN-DS-002 = TR-HY, kiểm sha từng tệp nhãn với manifest — CA-052).
Mask chuyên gia = LG-HY (legacy) → mẫu thành ứng viên RP-HY-v1 sau khi Andy verify (Bước 1H).
Quota (§2): LONG_SCRATCH · SPACED_STRAND 12 vết · CRUSHED · DEPOSIT · BROKEN_STRAND · WELDED_STRAND 15 · BENT_STRAND toàn bộ;
trải 3 cáp (xoay vòng cáp); mỗi vết 1 khung ngẫu nhiên (seed 139) trong các khung có mask. Bề rộng sợi = trung vị w_px theo
video của EXP-016 m1_khung.csv (dùng lại số đo, QĐ 227). Không chạy model.
    python scripts/run_exp.py ALN-EXP-139 -- python experiments/ALN-EXP-139_20261116_DO_BAM_PIXEL_THEO_LOP/chon_mau.py
"""
import ast
import csv
import hashlib
import json
import statistics
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np
import yaml

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
OUT = ROOT / "runs/ALN-EXP-139"
SEED = 139
LOP = {"long scratch": "LONG_SCRATCH", "spaced strand": "SPACED_STRAND", "bent strand": "BENT_STRAND",
       "broken strand": "BROKEN_STRAND", "welded strand": "WELDED_STRAND", "crushed": "CRUSHED", "deposit": "DEPOSIT"}
QUOTA = {"LONG_SCRATCH": 12, "SPACED_STRAND": 12, "CRUSHED": 15, "DEPOSIT": 15, "BROKEN_STRAND": 15, "WELDED_STRAND": 15,
         "BENT_STRAND": None}            # None = lấy hết
M1 = ROOT / "experiments/ALN-EXP-016_20261101_HYDRO_DATA_CHUAN_LOP/results/m1_khung.csv"


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def doc_registry():
    src = yaml.safe_load((ROOT / "configs/data_sources.yaml").read_text(encoding="utf-8"))
    ds = next(d for d in src["datasets"] if d["id"] == "ALN-DS-002")
    assert ds.get("ma_tap") == "TR-HY", "ALN-DS-002 phải mang mã TR-HY (QĐ 353)"
    base = ROOT / ds["path"]
    man = {t["path"]: t["sha256"] for t in json.loads((ROOT / ds["manifest"]).read_text(encoding="utf-8"))["tep"]}
    return base, man


def kiem(base, man, ten):
    p = base / ten
    if man.get(ten) != sha(p):
        raise SystemExit(f"[EXP-139] sai / thiếu sha tệp nhãn {ten} so manifest ALN-DS-002")
    return p


def doc_vet(base, man):
    """(lop, vet) -> [{khung, box, rle, cap}] — chỉ annotation có cả box + mask chuyên gia."""
    from pycocotools import mask as MU
    theo = defaultdict(list)
    for cap in (1, 2, 3):
        d = json.loads(kiem(base, man, f"cable_{cap}.json").read_text(encoding="utf-8"))
        s = json.loads(kiem(base, man, f"cable_{cap}_seg.json").read_text(encoding="utf-8"))
        cat = {c["id"]: c["name"] for c in d["categories"]}
        im = {i["id"]: i["file_name"] for i in d["images"]}
        at = lambda a: a["attributes"] if isinstance(a["attributes"], dict) else ast.literal_eval(a["attributes"])  # noqa: E731
        box = {(im[a["image_id"]], at(a).get("anomaly_id"), cat[a["category_id"]]): [float(v) for v in a["bbox"]] for a in d["annotations"]}
        ims = {str(i["id"]): i["file_name"] for i in s["images"]}
        for a in s["annotations"]:
            lop, an, f = cat[int(a["category_id"])], at(a).get("anomaly_id"), ims[str(a["image_id"])]
            if (f, an, lop) not in box or lop not in LOP:
                continue
            sg = a["segmentation"] if isinstance(a["segmentation"], dict) else ast.literal_eval(a["segmentation"])
            r = MU.frPyObjects(sg, *sg["size"]) if isinstance(sg["counts"], list) else sg
            if isinstance(r.get("counts"), bytes):
                r = {**r, "counts": r["counts"].decode("ascii")}
            theo[(LOP[lop], f"C{cap}_{an}")].append({"khung": f, "box": box[(f, an, lop)], "rle": r, "cap": cap})
    return theo


def soi_theo_video():
    g = defaultdict(list)
    for r in csv.DictReader(open(M1, encoding="utf-8")):
        if r["w_px"] and not r["ly_do"]:
            g[r["video"]].append(float(r["w_px"]))
    return {v: statistics.median(x) for v, x in g.items()}


def video_cua(khung):
    return "_".join(Path(khung).stem.split("_")[:2])          # C01_A01_frame_000006 -> C01_A01


def main():
    base, man = doc_registry()
    theo = doc_vet(base, man)
    soi = soi_theo_video()
    rng = np.random.default_rng(SEED)
    mau, dem = [], {}
    for lop in sorted(QUOTA):
        vets = sorted(v for (l, v) in theo if l == lop)
        theo_cap = defaultdict(list)
        for v in vets:
            theo_cap[v.split("_")[0]].append(v)
        for c in theo_cap:
            theo_cap[c] = [theo_cap[c][i] for i in rng.permutation(len(theo_cap[c]))]
        n = QUOTA[lop] if QUOTA[lop] is not None else len(vets)
        chon, caps = [], sorted(theo_cap)
        while len(chon) < min(n, len(vets)):                    # xoay vòng cáp để trải đều
            for c in caps:
                if theo_cap[c] and len(chon) < n:
                    chon.append(theo_cap[c].pop(0))
        for v in chon:
            ks = theo[(lop, v)]
            k = ks[int(rng.integers(len(ks)))]
            vid = video_cua(k["khung"])
            mau.append({"ma": f"H139-{len(mau) + 1:03d}", "lop": lop, "vet": v, "cap": k["cap"], "video": vid, "khung": k["khung"],
                        "box_xywh": k["box"], "mask_chuyen_gia_rle": k["rle"], "so_khung_cua_vet": len(ks),
                        "soi_px": soi.get(vid), "nguon_soi": "EXP-016 m1_khung.csv trung vị theo video" if vid in soi else "THIẾU",
                        "reference_method": None, "trang_thai_reference": "legacy_reference (chờ Andy verify Bước 1H)"})
        dem[lop] = {"co_trong_hydro": len(vets), "chon": len(chon), "theo_cap": dict(sorted(
            ((c, sum(1 for m in mau if m["lop"] == lop and f"C{m['cap']}" == c)) for c in caps)))}
    thieu_soi = [m["ma"] for m in mau if m["soi_px"] is None]
    OUT.mkdir(parents=True, exist_ok=True)
    doc = {"exp": "ALN-EXP-139 v0.3", "buoc": "0 (H) chọn mẫu", "seed": SEED, "ma_tap_nguon": "TR-HY (ALN-DS-002) · mask LG-HY",
           "ma_tap_dich": "RP-HY-v1 (sau Bước 1H)", "quota": QUOTA, "dem": dem, "abrasion": "NOT_AVAILABLE (Hydro không có lớp)",
           "thieu_soi_px": thieu_soi, "m1_sha256": sha(M1), "mau": mau}
    p = OUT / "mau_hydro_v1.json"
    p.write_text(json.dumps(doc, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"ghi {p} · sha {sha(p)}")
    for lop, x in dem.items():
        print(f"  {lop:15s} có {x['co_trong_hydro']:3d} vết · chọn {x['chon']:2d} · {x['theo_cap']}")
    print(f"  tổng {len(mau)} vết · thiếu bề rộng sợi: {len(thieu_soi)}")
    if thieu_soi:
        sys.exit(2)


if __name__ == "__main__":
    main()
