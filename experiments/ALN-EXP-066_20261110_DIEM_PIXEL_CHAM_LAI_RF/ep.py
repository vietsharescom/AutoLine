"""ALN-EXP-066 (QĐ 216) — thử nhỏ: điểm đo pixel v3 trong box RF có tách box trúng vết / rác tốt hơn điểm RF không.
Pilot T11 25 ảnh · RF p23 OOF 2 seed · mask dải cáp EXP-019 · không E3 / Q4 · CPU, 0 USD.
Chạy: python experiments/ALN-EXP-066_20261110_DIEM_PIXEL_CHAM_LAI_RF/ep.py → runs/ALN-EXP-066/ket_qua.json
"""
from __future__ import annotations

import importlib.util
import json
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np
from PIL import Image
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "experiments/ALN-EXP-065_20261109_KHAO_SAT_TINH_HUONG_BE_MAT"))
RUNS = ROOT / "runs/ALN-EXP-066"
DIEM_MIN = 0.05
B = 2000


def _mod(glob, ten):
    p = next((ROOT / "experiments").glob(glob))
    s = importlib.util.spec_from_file_location(ten, p)
    m = importlib.util.module_from_spec(s)
    sys.modules[ten] = m
    s.loader.exec_module(m)
    return m


def iou(a, b):
    ax2, ay2, bx2, by2 = a[0] + a[2], a[1] + a[3], b[0] + b[2], b[1] + b[3]
    iw, ih = max(0, min(ax2, bx2) - max(a[0], b[0])), max(0, min(ay2, by2) - max(a[1], b[1]))
    i = iw * ih
    return i / max(1e-9, a[2] * a[3] + b[2] * b[3] - i)


def trong(pt, b):
    return b[0] <= pt[0] <= b[0] + b[2] and b[1] <= pt[1] <= b[1] + b[3]


def diem_pixel(box, vet):
    """P1 = tỉ lệ tương phản lớn nhất · P2 = |z| lớn nhất · P3 = số vết — vết có tâm trong box."""
    vv = [v for v in vet if trong(v["tam_xy"], box)]
    if not vv:
        return 0.0, 0.0, 0
    return max(v["ti_le_tuong_phan"] for v in vv), max(abs(v["z_tb"]) for v in vv), len(vv)


def auc(y, s):
    y = np.asarray(y)
    return float(roc_auc_score(y, s)) if 0 < y.sum() < len(y) else float("nan")


def main():
    import nen_theo_soi_v3 as V3
    import yaml
    from autoline import be_rong_soi as BR
    G6 = _mod("ALN-EXP-046_*/g.py", "g046")
    anh, refs, bd, _G, raw, mdir, seeds, no = G6.nap_tap("pilot")
    from autoline import tim_vung as tv
    cf = yaml.safe_load((ROOT / "configs/stage1_nhap.yaml").read_text(encoding="utf-8"))["gop_vet_dai"]
    bang = json.loads((ROOT / cf["bang_soi"]).read_text(encoding="utf-8"))["video"]
    # 1. đo pixel v3 mỗi ảnh một lần (vùng = cả mask dải cáp)
    vet, tt_anh = {}, {}
    (RUNS / "pixel").mkdir(parents=True, exist_ok=True)
    for a in anh:
        m, p = a["ma"], a["path"]
        fj = RUNS / "pixel" / f"{m}.json"
        if fj.exists():
            k = json.loads(fj.read_text(encoding="utf-8"))
        else:
            mk = np.asarray(Image.open(mdir / f"{m}.png")) > 0
            soi = (bang.get(BR.khoa_video(p)) or {}).get("soi_px")
            if soi is None:
                print(m, "không có bề rộng sợi trong bảng → bỏ ảnh")
                tt_anh[m] = "khong_soi"
                vet[m] = None
                continue
            k = V3.do(m, {"path": p, "box": None, "soi": soi}, mask=mk, out=RUNS / "pixel", ve_hinh=False)
        if not k:
            tt_anh[m] = "khong_do_duoc"
            vet[m] = None
            continue
        vet[m] = k["vet"]
        tt_anh[m] = {"so_vet_toi": k["so_vet_toi"], "so_vet_sang": k["so_vet_sang"], "do_nham": k["do_nham"]}
        print(m, tt_anh[m], flush=True)
    vid = {a["ma"]: a["video"] for a in anh}
    ket = {"anh": tt_anh, "seed": {}}
    for s in seeds:
        R = raw(s)
        rows = []
        for a in anh:
            m = a["ma"]
            if vet[m] is None:
                continue
            for b in R.get(m, []):
                if b["score"] < DIEM_MIN:
                    continue
                bx = list(b["box"])
                tr = any(tv.tam_trong(tuple(bx), tuple(r["box"]), *no) or iou(bx, r["box"]) >= 0.3 for r in refs[m])
                if not tr and any(tv.tam_trong(tuple(bx), tuple(q), *no) for q in bd.get(m, [])):
                    continue          # chỉ trong vùng bat_dinh → bỏ
                p1, p2, p3 = diem_pixel(bx, vet[m])
                rows.append({"ma": m, "video": vid[m], "rf": float(b["score"]), "p1": p1, "p2": p2, "p3": p3, "y": int(tr)})
        y = np.array([r["y"] for r in rows])
        X = np.array([[r["rf"], r["p1"]] for r in rows])
        vids = np.array([r["video"] for r in rows])
        # gộp RF + P1: logistic, out-of-fold theo video (bỏ 1 video)
        comb = np.full(len(rows), np.nan)
        for v in np.unique(vids):
            tr_, te = vids != v, vids == v
            if len(set(y[tr_])) < 2:
                comb[te] = X[te, 0]
                continue
            md = LogisticRegression(C=1.0, max_iter=1000).fit(X[tr_], y[tr_])
            comb[te] = md.predict_proba(X[te])[:, 1]
        a_rf, a_p1, a_c = auc(y, X[:, 0]), auc(y, X[:, 1]), auc(y, comb)
        a_p2 = auc(y, [r["p2"] for r in rows])
        # KTC 95 % bootstrap theo video cho Δ = AUC(gộp) − AUC(RF)
        rng = np.random.default_rng(20261110 + s)
        uv = np.unique(vids)
        idx_v = {v: np.nonzero(vids == v)[0] for v in uv}
        ds = []
        for _ in range(B):
            ii = np.concatenate([idx_v[v] for v in rng.choice(uv, len(uv), replace=True)])
            if 0 < y[ii].sum() < len(ii):
                ds.append(auc(y[ii], comb[ii]) - auc(y[ii], X[ii, 0]))
        lo, hi = np.percentile(ds, [2.5, 97.5])
        rf = X[:, 0]
        phu = {"duoi_gate_trung": int(((rf < 0.3) & (y == 1)).sum()),
               "duoi_gate_trung_p1_ge_0_4": int(((rf < 0.3) & (y == 1) & (X[:, 1] >= 0.4)).sum()),
               "duoi_gate_rac": int(((rf < 0.3) & (y == 0)).sum()),
               "duoi_gate_rac_p1_ge_0_4": int(((rf < 0.3) & (y == 0) & (X[:, 1] >= 0.4)).sum()),
               "tren_gate_rac": int(((rf >= 0.3) & (y == 0)).sum()),
               "tren_gate_rac_p1_0": int(((rf >= 0.3) & (y == 0) & (X[:, 1] == 0)).sum()),
               "tren_gate_trung": int(((rf >= 0.3) & (y == 1)).sum()),
               "tren_gate_trung_p1_0": int(((rf >= 0.3) & (y == 1) & (X[:, 1] == 0)).sum())}
        md_all = LogisticRegression(C=1.0, max_iter=1000).fit(X, y)
        delta = a_c - a_rf
        ket["seed"][s] = {"so_box": len(rows), "so_trung": int(y.sum()), "so_video": int(len(uv)),
                          "auc_rf": round(a_rf, 4), "auc_p1": round(a_p1, 4), "auc_p2": round(a_p2, 4), "auc_gop": round(a_c, 4),
                          "delta": round(delta, 4), "ktc95_video": [round(float(lo), 4), round(float(hi), 4)],
                          "he_so_gop_toan_bo": {"rf": round(float(md_all.coef_[0][0]), 3), "p1": round(float(md_all.coef_[0][1]), 3)},
                          "ti_le_box_co_vet": {"trung": round(float((X[y == 1, 1] > 0).mean()), 3), "rac": round(float((X[y == 0, 1] > 0).mean()), 3)},
                          "bang_phu": phu}
        (RUNS / f"box_s{s}.json").write_text(json.dumps(rows, ensure_ascii=False), encoding="utf-8")
        print("seed", s, json.dumps(ket["seed"][s], ensure_ascii=False), flush=True)
    # kết luận theo tiêu chí khoá §4
    S = list(ket["seed"].values())
    if all(r["delta"] > 0 and r["ktc95_video"][0] > 0 for r in S):
        kl = "CO_TIN_HIEU"
    elif any(r["delta"] <= 0 for r in S) or any(r["auc_p1"] <= 0.55 for r in S):
        kl = "KHONG"
    else:
        kl = "CHUA_RO"
    ket["ket_luan"] = kl
    (RUNS / "ket_qua.json").write_text(json.dumps(ket, ensure_ascii=False, indent=1), encoding="utf-8")
    print("KET LUAN:", kl)


if __name__ == "__main__":
    main()
