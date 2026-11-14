"""EXP-118 hướng 2 — Andy chấm 50 box nháp RF (Tin #1544) → (1) độ đúng ứng viên máy · (2) gộp mẫu mới, chạy lại cổng lớp bỏ-1-video
(chỉ embedding DINOv2, C1 / C2 — đặc tính px không áp được cho ảnh cắt). So trước ↔ sau trên CÙNG cách chia.

  python experiments/ALN-EXP-118_20261114_CONG_LOP_3_LOP/hoc_lai.py
Ra: runs/ALN-EXP-118/hoc_lai.json · figs/tam_dep_abr_ket_qua.csv
"""
import csv
import json
import sys
from collections import Counter
from pathlib import Path

import numpy as np
import openpyxl

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
import cong_lop as C  # noqa: E402


def ma(s, ghi):
    s = (s or "").strip().lower()
    g = (ghi or "").lower()
    if s.startswith("crush"):
        return "crushed"
    if s == "a" and ("khg lỗi" in g or "không phải lỗi" in g):
        return "khong_loi"
    return {"s": "scratch", "d": "deposit", "a": "abrasion", "k": "khac"}.get(s, "khac")


def oof(X, E, ks):
    from sklearn.linear_model import LogisticRegression
    from sklearn.metrics import f1_score, recall_score
    from sklearn.preprocessing import StandardScaler
    y = np.array([x["lop"] for x in X])
    vid = np.array([x["video"] for x in X])
    En = E / np.linalg.norm(E, axis=1, keepdims=True)
    out = {}
    for k in ks:
        p = np.empty(len(X), dtype=object)
        for v in sorted(set(vid)):
            te, tr = vid == v, vid != v
            if len(set(y[tr])) < 3:
                continue
            if k == "C1_kNN":
                s = En[te] @ En[tr].T
                p[te] = [Counter(y[tr][np.argsort(-row)[:5]]).most_common(1)[0][0] for row in s]
            else:
                sc = StandardScaler().fit(E[tr])
                lr = LogisticRegression(C=1.0, class_weight="balanced", max_iter=3000).fit(sc.transform(E[tr]), y[tr])
                p[te] = lr.predict(sc.transform(E[te]))
        ok = np.array([q is not None for q in p])
        yy, pp = y[ok], p[ok].astype(str)
        out[k] = {"n": int(ok.sum()), "macro_f1": round(float(f1_score(yy, pp, labels=list(C.LOP), average="macro", zero_division=0)), 3),
                  "recall": {c: round(float(recall_score(yy, pp, labels=[c], average="macro", zero_division=0)), 3) for c in C.LOP}}
    return out


def main():
    M = {u["o"]: u for u in json.loads((ROOT / "runs/ALN-EXP-118/tam_cham_dep_abr_may.json").read_text(encoding="utf-8"))}
    ws = openpyxl.load_workbook(HERE / "figs/tam_cham_dep_abr_ANDY.xlsx")["Chấm"]
    rows = []
    for r in ws.iter_rows(min_row=3, values_only=True):
        if r[0]:
            u = M[int(r[0])]
            rows.append(u | {"andy_ma": r[3], "andy_ghi_chu": r[4], "lop_andy": ma(r[3], r[4])})
    with open(HERE / "figs/tam_dep_abr_ket_qua.csv", "w", newline="", encoding="utf-8-sig") as fh:
        w = csv.writer(fh)
        w.writerow(["o", "video", "anh_goc", "may", "andy_ma", "lop_andy", "andy_ghi_chu"])
        for u in rows:
            w.writerow([u["o"], u["video"], u["anh_goc"], u["may"], u["andy_ma"], u["lop_andy"], u["andy_ghi_chu"]])
    ung = {k: dict(Counter(u["lop_andy"] for u in rows if u["may"] == k)) for k in ("nghi_deposit", "nghi_abrasion", "khong_chac")}
    print("ứng viên máy → Andy:", json.dumps(ung, ensure_ascii=False), flush=True)
    X = C.tap()
    moi = [{"id": f"RF{u['o']:02d}", "anh": u["anh_goc"], "path": u["anh_cat"], "video": u["video"], "box": u["box"], "lop": u["lop_andy"],
            "soi": u["soi"], "nguon_nhan": "andy_1544"} for u in rows if u["lop_andy"] in C.LOP]
    E0 = C.nhung(X)
    E1 = C.nhung(moi)
    truoc = oof(X, E0, ("C1_kNN", "C2_logistic"))
    sau = oof(X + moi, np.vstack([E0, E1]), ("C1_kNN", "C2_logistic"))
    ket = {"ung_vien_may_x_andy": ung, "andy": dict(Counter(u["lop_andy"] for u in rows)), "them_vao_tap": dict(Counter(m["lop"] for m in moi)),
           "truoc": truoc, "sau": sau}
    (ROOT / "runs/ALN-EXP-118/hoc_lai.json").write_text(json.dumps(ket, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(ket, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
