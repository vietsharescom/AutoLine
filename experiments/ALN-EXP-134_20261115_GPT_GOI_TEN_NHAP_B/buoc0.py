"""ALN-EXP-134 Bước 0 (README v1.0 §2 / §7, QĐ 335) — dựng tập hỏi: nháp B (cấu hình "B" EXP-119: không gate · top-7 · không gộp)
trên pilot (OOF seed 0) + Q4 (seed đầu) → ghép 1–1 Hungarian IoU ≥ 0,3 với vết Andy → MATCHED / UNMATCHED_PROPOSAL / UNMATCHED_GT.
0 USD · không GPT · không chạy model (dự đoán RF đã lưu). Ra: bo_hoi.json (git) · in số theo lớp / tập.

    python experiments/ALN-EXP-134_20261115_GPT_GOI_TEN_NHAP_B/buoc0.py
"""
import hashlib
import json
import sys
from collections import Counter
from pathlib import Path

import numpy as np
from scipy.optimize import linear_sum_assignment

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(next((ROOT / "experiments").glob("ALN-EXP-104_*"))))
import tv104 as T  # noqa: E402

IOU_GHEP = 0.3
HYDRO_V11 = {"long scratch": "LONG_SCRATCH", "crushed": "CRUSHED", "bent strand": "BENT_STRAND", "broken strand": "BROKEN_STRAND",
             "spaced strand": "SPACED_STRAND", "welded strand": "WELDED_STRAND", "deposit": "DEPOSIT"}


def iou_xywh(a, b):
    ax1, ay1, bx1, by1 = a[0] + a[2], a[1] + a[3], b[0] + b[2], b[1] + b[3]
    iw, ih = max(0.0, min(ax1, bx1) - max(a[0], b[0])), max(0.0, min(ay1, by1) - max(a[1], b[1]))
    i = iw * ih
    u = a[2] * a[3] + b[2] * b[3] - i
    return i / u if u > 0 else 0.0


def ghep_1_1(prop, gt):
    """Hungarian trên IoU, chỉ nhận cặp IoU ≥ IOU_GHEP. Trả [(i_prop, j_gt, iou)]."""
    if not prop or not gt:
        return []
    M = np.array([[iou_xywh(p, g) for g in gt] for p in prop])
    r, c = linear_sum_assignment(-M)
    return [(int(i), int(j), float(M[i, j])) for i, j in zip(r, c) if M[i, j] >= IOU_GHEP]


REGISTRY = {"pilot": "pilot_t11", "q4": "q4_exp032"}     # configs/data_sources.yaml `bo_nhan` = nguồn DATASET_TABLE.xlsx sheet 9


def lop_ref(Tp, tap):
    """[sửa 15/11, Andy Tin #1742] vết Andy có lớp đọc TỪ REGISTRY (data_sources.yaml bo_nhan, kiểm sha — bản khoá QĐ 138),
    KHÔNG qua loader EXP cũ (trỏ nhãn trước QĐ 138). → {ma: [{id, box xywh, lop_hydro, lop_v11}]} + vùng bất định."""
    import yaml
    reg = {d["id"]: d for d in yaml.safe_load((ROOT / "configs/data_sources.yaml").read_text(encoding="utf-8"))["bo_nhan"]}[REGISTRY[tap]]
    p = ROOT / reg["nhan"]
    if hashlib.sha256(p.read_bytes()).hexdigest() != reg["nhan_sha256"]:
        raise SystemExit(f"DỪNG: {reg['nhan']} lệch sha registry")
    nhan = json.loads(p.read_text(encoding="utf-8"))
    nhan = nhan.get("anh", nhan)
    out, bd = {}, {}
    for ma, v in nhan.items():
        out[ma] = [{"id": f"{ma}:b{i}", "box": list(x["bbox"]), "lop_hydro": x["lop"], "lop_v11": HYDRO_V11.get(x["lop"])}
                   for i, x in enumerate(v["box"])]
        bd[ma] = [list(x["bbox"]) if isinstance(x, dict) else list(x) for x in v.get("bat_dinh", [])]
    return out, bd


def main():
    X82 = T._nap(next((ROOT / "experiments").glob("ALN-EXP-082_*/gop_moi.py")), "x082")
    G6 = X82._mod("ALN-EXP-046_*/g.py", "g046")
    cf, cf_sha = G6._cau_hinh()
    assert cf["rf"]["nms"] == "iou" and cf["gpt"]["bat"] is False
    Tp, _ = G6._tp()
    ket = {"readme": "ALN-EXP-134 v1.0", "nguon_nhan": "configs/data_sources.yaml bo_nhan (pilot_t11 · q4_exp032, khoá QĐ 138)", "cau_hinh_nhap_sha": cf_sha, "nhap_b": {"gate": None, "top_k": 7, "gop_dai": False},
           "iou_ghep": IOU_GHEP, "tap": {}}
    for tap in ("pilot", "q4"):                       # pilot TRƯỚC Q4 (G6.nap_tap)
        anh, _refs, _bd, _G, raw, mdir, seeds, _no = G6.nap_tap(tap)
        refc, bdc = lop_ref(Tp, tap)
        s = seeds[0]
        R = raw(s)
        rows = []
        for a in anh:
            m = a["ma"]
            mk = G6._mask_gian(mdir / f"{m}.png", cf["loc_dai_cap_k_px"])
            rf0 = [{"id": f"R{i}", "box": list(b["box"]), "score": b["score"]} for i, b in enumerate(R.get(m, []))]
            t = G6.truy_vet_anh([], rf0, {"gate": None, "iom": cf["rf"]["iom"], "top_k": 7}, mask=mk, khe_px=None, nms="iou", u2="iou")
            prop = [list(f["final_xywh"]) for f in t["final"]]
            gt = refc[m]
            cap = ghep_1_1(prop, [g["box"] for g in gt])
            ip = {i: (j, u) for i, j, u in cap}
            jg = {j for _, j, _ in cap}
            boxes = []
            for i, p in enumerate(prop):
                bid = f"{m}:n{i + 1}"
                if i in ip:
                    j, u = ip[i]
                    boxes.append({"box_id": bid, "so": i + 1, "box": p, "nhom": "MATCHED", "vet_andy_id": gt[j]["id"], "iou": round(u, 3),
                                  "lop_andy_hydro": gt[j]["lop_hydro"], "lop_andy": gt[j]["lop_v11"]})
                else:
                    trong_bd = any(iou_xywh(p, b) >= IOU_GHEP for b in bdc[m])
                    boxes.append({"box_id": bid, "so": i + 1, "box": p, "nhom": "VUNG_BAT_DINH" if trong_bd else "UNMATCHED_PROPOSAL"})
            sot = [{"vet_andy_id": g["id"], "lop_andy": g["lop_v11"]} for j, g in enumerate(gt) if j not in jg]
            rows.append({"ma": m, "path": a["path"], "video": a["video"], "seed": s, "boxes": boxes, "unmatched_gt": sot})
        dem = Counter(b["nhom"] for r in rows for b in r["boxes"])
        lop = Counter(b["lop_andy"] for r in rows for b in r["boxes"] if b["nhom"] == "MATCHED")
        ket["tap"][tap] = {"n_anh": len(rows), "seed": s, "so_box": sum(dem.values()), "nhom": dict(dem),
                           "unmatched_gt": sum(len(r["unmatched_gt"]) for r in rows), "matched_theo_lop": dict(lop), "anh": rows}
        print(tap, "ảnh", len(rows), "box", sum(dem.values()), dict(dem), "| sót GT", ket["tap"][tap]["unmatched_gt"], "| MATCHED theo lớp", dict(lop))
    b = json.dumps(ket, ensure_ascii=False, indent=1)
    (HERE / "bo_hoi.json").write_text(b, encoding="utf-8")
    print("bo_hoi.json sha256", hashlib.sha256(b.encode()).hexdigest()[:16])


if __name__ == "__main__":
    main()
