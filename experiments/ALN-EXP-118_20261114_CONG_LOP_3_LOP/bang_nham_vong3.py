"""EXP-118 — bảng nhầm lẫn cổng lớp (logistic, bỏ-1-video) trên 345 box (gốc + vòng 1–3): accuracy · P / R / F1 từng lớp · riêng box ngắn < 1,5 sợi (Andy Tin #1567).

  python experiments/ALN-EXP-118_20261114_CONG_LOP_3_LOP/bang_nham_vong3.py
Ra: runs/ALN-EXP-118/bang_nham_vong3.json
"""
import json
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
import cong_lop as C  # noqa: E402
import hoc_lai as HL  # noqa: E402
import hoc_lai_vong2 as H2  # noqa: E402


def du_doan(X, E):
    from sklearn.linear_model import LogisticRegression
    from sklearn.preprocessing import StandardScaler
    y = np.array([x["lop"] for x in X]); vid = np.array([x["video"] for x in X])
    p = np.empty(len(X), dtype=object)
    for v in sorted(set(vid)):
        te, tr = vid == v, vid != v
        if len(set(y[tr])) < 3:
            continue
        sc = StandardScaler().fit(E[tr])
        lr = LogisticRegression(C=1.0, class_weight="balanced", max_iter=3000).fit(sc.transform(E[tr]), y[tr])
        p[te] = lr.predict(sc.transform(E[te]))
    return y, p


def bang(y, p):
    from sklearn.metrics import confusion_matrix, precision_recall_fscore_support
    ok = np.array([q is not None for q in p]); y, p = y[ok], p[ok].astype(str)
    L = list(C.LOP)
    P, R, F, N = precision_recall_fscore_support(y, p, labels=L, zero_division=0)
    return {"n": int(len(y)), "accuracy": round(float((y == p).mean()), 3), "macro_f1": round(float(F.mean()), 3),
            "lop": {c: {"n": int(N[i]), "P": round(float(P[i]), 3), "R": round(float(R[i]), 3), "F1": round(float(F[i]), 3)} for i, c in enumerate(L)},
            "nham": {"hang_andy_cot_may": L, "ma_tran": confusion_matrix(y, p, labels=L).tolist()}}


def dai_soi(x):
    b = x["box"]; w, h = abs(b[2] - b[0]), abs(b[3] - b[1])
    return max(w, h) / x["soi"] if x.get("soi") else None


def main():
    r1 = H2.doc("tam_cham_dep_abr_ANDY.xlsx", "tam_cham_dep_abr_may.json", HL.ma)
    r2 = H2.doc("tam_cham_vong2_ANDY.xlsx", "tam_cham_vong2_may.json", H2.ma)
    r3 = H2.doc("tam_cham_vong3_ANDY.xlsx", "tam_cham_vong3_may.json", H2.ma)
    X = C.tap() + H2.sang_mau(r1, "RF") + H2.sang_mau(r2, "V2_") + H2.sang_mau(r3, "V3_")
    E = C.nhung(X)
    y, p = du_doan(X, E)
    d = np.array([dai_soi(x) for x in X], dtype=object)
    ngan = np.array([v is not None and v < 1.5 for v in d])
    ket = {"tat_ca": bang(y, p), "box_ngan_duoi_1_5_soi": bang(y[ngan], p[ngan]) if ngan.any() else None,
           "ghi_chu": "dài box = cạnh dài box / bề rộng sợi (soi) — box, không phải dài vết"}
    (ROOT / "runs/ALN-EXP-118/bang_nham_vong3.json").write_text(json.dumps(ket, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(ket, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
