#!/usr/bin/env python3
"""Thử thêm 4 cờ spec (A2 · DĐ · NL · XN) làm ĐẦU VÀO PHỤ cho bộ gọi tên 17 chỉ tiêu (Andy Tin #2825 / #2826 "đồng ý").
CHỈ LINEVUE · 0 USD. So 2 bộ trên CÙNG dữ liệu, cùng cách chia:
  A = 17 chỉ tiêu (EXP-138 C2_BOX)          B = A + 4 cờ (box chạm ô cờ = 1, không = 0)
Đo 2 chỗ:
  (1) 343 box Andy xếp lớp, bỏ-1-video (như EXP-138): macro-F1 + F1 từng lớp
  (2) 34 vết Andy (xước + deposit) có box GPT + RF trên 25 ảnh anomaly (như goi_ten_box_gpt_rf.py): đúng từng lớp
Cờ: `cvat_spec_xuoc.vung` (DĐ · NL · XN, ô 1,5 × 4 sợi, ngưỡng defect_spec) + `mep_bong` (A2). Ảnh không có mask dải cáp → mask cả ảnh (ghi rõ).

    python scripts/goi_ten_them_co.py → runs/STAGE1/gpt_rf_spec/goi_ten_them_co.json
"""
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

import cv2
import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import goi_ten_box_gpt_rf as GT  # noqa: E402
from goi_ten_box_gpt_rf import GK, HG, RAW, OUT, DOI, vid  # noqa: E402
from ap_spec_xuoc import nguong  # noqa: E402
from cvat_spec_xuoc import vung  # noqa: E402
from hinh_mai_mon_10_mau import mep_bong, spec_a  # noqa: E402

CACHE_CO = OUT / "train_co_exp138.json"
CO = ("A2", "DĐ", "NL", "XN")


def co_box(path, mk, boxes_xywh, n, qa):
    """4 cờ nhị phân cho từng box (xywh)."""
    sh = cv2.imdecode(np.fromfile(str(path), np.uint8), cv2.IMREAD_GRAYSCALE).shape
    m = mk if (mk is not None and mk.shape == sh and mk.sum() > 1000) else np.ones(sh, bool)   # mask hỏng / thiếu → cả ảnh
    try:
        _r, sp = vung({"path": str(path), "cap": "A"}, n, m)
    except (IndexError, ValueError):
        sp = {"SPEC_DAY_DAC": [], "SPEC_NOI_LOM": [], "SPEC_XUOC_NANG": []}
    a2 = [[x, y, x + w, y + h] for x, y, w, h in mep_bong(Path(path), qa)]
    o = {"A2": a2, "DĐ": [c for c, _ in sp["SPEC_DAY_DAC"]], "NL": [c for c, _ in sp["SPEC_NOI_LOM"]], "XN": [c for c, _ in sp["SPEC_XUOC_NANG"]]}
    return [[float(any(HG.cham_nhau(b, c) for c in o[k])) for k in CO] for b in boxes_xywh]


def co_hoc(n, qa):
    if CACHE_CO.exists():
        return json.loads(CACHE_CO.read_text(encoding="utf-8"))
    import quet_nau_do as Q
    ds, nhan, _loai = GK.tai_registry()
    ten = defaultdict(list)
    for p in RAW.rglob("*.jpg"):
        ten[p.name].append(p)
    cat = defaultdict(list)
    for f in ("tam_cham_dep_abr_may.json", "tam_cham_vong2_may.json", "tam_cham_vong3_may.json"):
        j = json.loads((ROOT / "runs/ALN-EXP-118" / f).read_text(encoding="utf-8"))
        for u in (j if isinstance(j, list) else next(v for v in j.values() if isinstance(v, list))):
            if isinstance(u, dict) and "anh_cat" in u:
                cat[u["anh_goc"]].append(Path(u["anh_cat"]))
    out, khong_mask = {}, 0
    for anh, v in sorted(nhan.items()):
        p = next((q for q in ([RAW / anh] if (RAW / anh).exists() else ten.get(Path(anh).name, [])) + cat.get(anh, [])
                  if GK._sha(q) == ds[anh]["sha256"]), None)
        if p is None:
            continue
        rel = str(p.relative_to(RAW)).replace("\\", "/") if RAW in p.parents else None
        mk = Q.mask_sam(rel if rel else str(p))
        khong_mask += mk is None
        for b, c in zip(v["box"], co_box(p, mk, [b["bbox"] for b in v["box"]], n, qa)):
            out[b["id"]] = c
    out["_khong_mask_anh"] = khong_mask
    CACHE_CO.write_text(json.dumps(out, ensure_ascii=False), encoding="utf-8")
    return out


def bang(y, p, lop=("LONG_SCRATCH", "DEPOSIT", "ABRASION")):
    o = {}
    for L in lop:
        tp = sum(a == L and b == L for a, b in zip(y, p)); nn = sum(a == L for a in y); pp = sum(b == L for b in p)
        r = tp / nn if nn else 0.0; pr = tp / pp if pp else 0.0
        o[L] = round(2 * pr * r / (pr + r), 3) if pr + r else 0.0
    o["macro_f1"] = round(float(np.mean([o[L] for L in lop])), 3)
    return o


def main() -> int:
    from sklearn.linear_model import LogisticRegression
    from sklearn.pipeline import make_pipeline
    from sklearn.preprocessing import StandardScaler
    mk_model = lambda: make_pipeline(StandardScaler(), LogisticRegression(class_weight="balanced", C=1.0, max_iter=5000, random_state=GK.SEED))  # noqa: E731
    n, qa = nguong(), spec_a()["vet_mep_soi_bong"]
    hoc = GT.tap_hoc()
    co = co_hoc(n, qa)
    hoc = [r for r in hoc if r["id"] in co]
    FA = np.array([r["f"] for r in hoc], float)
    FB = np.hstack([FA, np.array([co[r["id"]] for r in hoc], float)])
    y = np.array([r["lop"] for r in hoc]); v = np.array([r["video"] for r in hoc]); ok = np.array([r["hoc_duoc"] for r in hoc])
    ty_le_co = {k: {L: round(float(np.mean([co[r["id"]][i] for r in hoc if r["lop"] == L])), 2) for L in set(y)} for i, k in enumerate(CO)}

    # (1) bỏ-1-video trên 343 box
    kq1 = {}
    for ten, F in (("A_17_chi_tieu", FA), ("B_17_cong_4_co", FB)):
        p = np.empty(len(y), dtype=object)
        for vv in sorted(set(v)):
            hoc_ = ok & (v != vv); thu = v == vv
            p[thu] = mk_model().fit(F[hoc_], y[hoc_]).predict(F[thu])
        kq1[ten] = bang(list(y), list(p))

    # (2) 34 vết Andy trên box GPT + RF
    anh = GT.box_thu()
    kq2 = {"A_17_chi_tieu": Counter(), "B_17_cong_4_co": Counter(), "tong": Counter()}
    for x in anh:
        vv = vid(x["a"]["video"])
        sel = ok & (v != vv)
        MA, MB = mk_model().fit(FA[sel], y[sel]), mk_model().fit(FB[sel], y[sel])
        p = RAW / x["a"]["path"]
        im = cv2.imdecode(np.fromfile(str(p), np.uint8), cv2.IMREAD_COLOR)
        bx = [{"id": f"b{i}", "bbox": b["box"]} for i, b in enumerate(x["c3"])]
        f = {r["id"]: r for r in GK.mot_anh(x["a"]["path"], bx, x["mk"], im, GK.soi_px(x["a"]["video"]), path=None)}
        cb = co_box(p, x["mk"], [b["box"] for b in x["c3"]], n, qa)
        for i, b in enumerate(x["c3"]):
            r = f.get(f"b{i}")
            if r and "keys" in r:
                b["A"] = str(MA.predict(np.array([r["f_box"]], float))[0])
                b["B"] = str(MB.predict(np.array([r["f_box"] + cb[i]], float))[0])
        for r in x["refs"]:
            dich = DOI.get(r["lop"])
            m = max(x["c3"], key=lambda b: HG.iou(b["box"], r["box"]), default=None)
            if dich is None or m is None or HG.iou(m["box"], r["box"]) < HG.IOU_CHAM or "A" not in m:
                continue
            kq2["tong"][dich] += 1
            kq2["A_17_chi_tieu"][dich] += m["A"] == dich
            kq2["B_17_cong_4_co"][dich] += m["B"] == dich
    tom = {"tap_343_bo_1_video": kq1,
           "vet_andy_tren_box_gpt_rf": {k: {L: f"{kq2[k][L]} / {kq2['tong'][L]}" for L in kq2["tong"]} for k in ("A_17_chi_tieu", "B_17_cong_4_co")},
           "ti_le_box_co_co_theo_lop_343": ty_le_co, "anh_hoc_khong_mask_dai_cap": co.get("_khong_mask_anh"),
           "ghi_chu": "0 USD · chỉ LineVue · EXPLORATORY · cờ = box chạm ô cờ (nhị phân)"}
    (OUT / "goi_ten_them_co.json").write_text(json.dumps(tom, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(tom, ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
