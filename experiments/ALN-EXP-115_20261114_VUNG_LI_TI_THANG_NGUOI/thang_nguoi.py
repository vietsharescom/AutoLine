"""ALN-EXP-115 v1.0 (QĐ 305, sửa v0.2) — vùng li ti ở THANG NGƯỜI: đưa ảnh về T px / sợi, bỏ mép / khe sợi, gom ở thang người
→ N số đám · B bề rộng đám vuông góc trục (sợi) · H tản hướng; luật V ⇔ N ≥ k và (B ≥ b hoặc H ≥ h), chọn trên tập A, bỏ-1-video.

  python experiments/ALN-EXP-115_20261114_VUNG_LI_TI_THANG_NGUOI/thang_nguoi.py
Ra: runs/ALN-EXP-115/ket_qua.json · figs/do_nhay_T.png · figs/thang_nguoi_tap_A.png
"""
import csv
import json
import sys
from itertools import product
from pathlib import Path

import cv2
import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
E72 = ROOT / "experiments/ALN-EXP-072_20261110_VUNG_SCRATCH_DAY_DAC"
for p in (ROOT / "experiments/ALN-EXP-114_20261114_VUNG_LI_TI_VACH_MANH", ROOT / "experiments/ALN-EXP-065_20261109_KHAO_SAT_TINH_HUONG_BE_MAT", ROOT / "src"):
    sys.path.insert(0, str(p))
import do_vach_manh as M  # noqa: E402
import quet_nau_do as Q  # noqa: E402
from autoline import be_rong_soi as BR  # noqa: E402

T_LIST = (20, 25, 35, 50, 70)
T0 = 35
SIGMA_PX = (1.0, 1.5)
SEED = 20261114
XUOC_DOC = {6, 17, 33, 34}         # QĐ 300 nhóm xước dọc còn trong tập A (12 → nhóm 4 · 25 trùng ảnh)


def tap_A():
    bang = json.loads((ROOT / "experiments/ALN-EXP-044_20261107_BE_RONG_SOI_LUAT_GOP_VET_DAI/soi_px.json").read_text(encoding="utf-8"))["video"]
    soi = lambda a: (bang.get(BR.khoa_video(a)) or {}).get("soi_px", 69.3)
    g = {int(r["o"]): int(r["nhom_andy_1522"]) for r in csv.DictReader(open(E72 / "figs/andy_nhom_scratch_20261114.csv", encoding="utf-8"))}
    X = []
    for r in csv.DictReader(open(E72 / "figs/andy_cham_vung_roi.csv", encoding="utf-8")):
        o = int(r["o"])
        n = g.get(o)
        if o in (23, 31) or n not in (1, 2, 3, 6):
            continue
        X.append({"nguon": "EXP-072", "o": o, "id": r["id"], "path": str(ROOT / "data/raw/linevue" / r["anh"]), "anh": r["anh"], "video": r["video"],
                  "box": json.loads(r["box"]), "soi": soi(r["anh"]), "nhan": "V" if n == 1 else "R"})
    may = {u["o"]: u for u in json.loads((ROOT / "runs/ALN-EXP-072/tam_cham_mo_rong_may.json").read_text(encoding="utf-8"))}
    for r in csv.DictReader(open(E72 / "figs/tam_mo_rong_ket_qua.csv", encoding="utf-8-sig")):
        if r["andy"] not in ("V", "R", "R_gop"):
            continue
        u = may[int(r["o"])]
        X.append({"nguon": "tam_mo_rong", "o": int(r["o"]), "id": u["id"], "path": u["path"], "anh": u["anh"], "video": u["video"], "box": u["box"],
                  "soi": soi(u["anh"]), "nhan": "V" if r["andy"] == "V" else "R"})
    giu = []
    for x in X:                                  # lọc trùng: cùng ảnh, box chồng → giữ 1
        if not any(y["anh"] == x["anh"] and M.iou(y["box"], x["box"]) > 0 for y in giu):
            giu.append(x)
    return giu


def do(x, T, Qm):
    im = cv2.imread(x["path"])
    g = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY).astype(np.float64)
    s = T / x["soi"]
    g = cv2.resize(g, None, fx=s, fy=s, interpolation=cv2.INTER_AREA)
    mk = Qm.mask_sam(x["anh"]) if x["path"].endswith(x["anh"].split("/")[-1]) else None
    if mk is not None:
        mk = cv2.resize(mk.astype(np.uint8), (g.shape[1], g.shape[0]), interpolation=cv2.INTER_NEAREST) > 0
    box = [v * s for v in x["box"]]
    nen = M.cua_so_nen(box, g.shape, mk) or M.cua_so_nen(box, g.shape, None)
    px = np.concatenate([M.cat(g, b).ravel() for b in nen])
    med, mad = np.median(px), 1.4826 * np.median(np.abs(px - np.median(px))) + 1e-6
    gz = (g - med) / mad
    rs, rt = np.zeros_like(gz), np.zeros_like(gz)
    for sg in SIGMA_PX:
        a, b = M.hessian_ridge(gz, sg)
        rs, rt = np.maximum(rs, a), np.maximum(rt, b)
    truc = float(np.median([M.truc_soi(M.cat(gz, b)) for b in nen]))
    sk = np.zeros(M.cat(gz, box).shape, bool)
    for r_ in (rs, rt):
        ng = np.percentile(np.concatenate([M.cat(r_, b).ravel() for b in nen]), 95)
        sk |= M.zhang_suen(M.cat(r_, box) > max(ng, 1e-9))
    # bỏ mép / khe sợi: đoạn song song trục (±10°) và dài ≥ 1,5 sợi
    n, lab = cv2.connectedComponents(sk.astype(np.uint8), connectivity=8)
    keep = np.zeros_like(sk)
    goc = []
    for i in range(1, n):
        ys, xs = np.nonzero(lab == i)
        if len(xs) < 0.3 * T:
            continue
        w_, v_ = np.linalg.eigh(np.cov(np.vstack([xs, ys]))) if len(xs) > 2 else (None, np.eye(2))
        a_ = float(np.degrees(np.arctan2(v_[1, -1], v_[0, -1])) % 180)
        dai = np.ptp(xs * v_[0, -1] + ys * v_[1, -1]) / T
        if M.lech(a_, truc) <= 10 and dai >= 1.5:
            continue
        keep[ys, xs] = True
        goc.append(a_)
    gom = cv2.dilate(keep.astype(np.uint8), np.ones((5, 5), np.uint8))       # nối mảnh cách < 2 px
    N = cv2.connectedComponents(gom, connectivity=8)[0] - 1
    ys, xs = np.nonzero(keep)
    if len(xs) >= 3:
        w_, v_ = np.linalg.eigh(np.cov(np.vstack([xs, ys])))
        nrm = v_[:, 0]
        pr = xs * nrm[0] + ys * nrm[1]
        B = float((np.percentile(pr, 95) - np.percentile(pr, 5)) / T)
    else:
        B = 0.0
    z = np.exp(2j * np.radians(goc)) if goc else np.array([])
    H = float(1 - abs(z.mean())) if len(goc) >= 2 else 0.0
    return {"N": int(N), "B": round(B, 3), "H": round(H, 3), "so_doan": len(goc)}


def chon_luat(tr):
    best = None
    for k, b, h in product((1, 2, 3, 4, 5), (0.1, 0.2, 0.3, 0.4, 0.5, 0.7), (0.2, 0.4, 0.6, 0.8, 1.01)):
        p = np.array([(x["N"] >= k) and (x["B"] >= b or x["H"] >= h) for x in tr])
        y = np.array([x["nhan"] == "V" for x in tr])
        if y.sum() == 0 or (~y).sum() == 0:
            continue
        ba = 0.5 * (p[y].mean() + (~p[~y]).mean())
        if best is None or ba > best[0]:
            best = (ba, k, b, h)
    return best


def main():
    X = tap_A()
    print("tập A:", sum(x["nhan"] == "V" for x in X), "V ·", sum(x["nhan"] == "R" for x in X), "R ·", len({x["video"] for x in X}), "video", flush=True)
    ket = {"n": {"V": sum(x["nhan"] == "V" for x in X), "R": sum(x["nhan"] == "R" for x in X)}, "theo_T": {}}
    rng = np.random.default_rng(SEED)
    for T in T_LIST:
        D = [x | do(x, T, Q) for x in X]
        r = {}
        for c in ("N", "B", "H"):
            a = M.auc([d[c] for d in D if d["nhan"] == "V"], [d[c] for d in D if d["nhan"] == "R"])
            r[f"auc_{c}"] = None if a is None else round(a, 3)
        oof = []
        for v in sorted({d["video"] for d in D}):
            tr = [d for d in D if d["video"] != v]
            bl = chon_luat(tr)
            if bl is None:
                continue
            for d in D:
                if d["video"] == v:
                    oof.append((d, (d["N"] >= bl[1]) and (d["B"] >= bl[2] or d["H"] >= bl[3])))
        y = np.array([d["nhan"] == "V" for d, _ in oof])
        p = np.array([q for _, q in oof])
        tp, fp, fn = int((p & y).sum()), int((p & ~y).sum()), int((~p & y).sum())
        r["oof"] = {"TP": tp, "FP": fp, "FN": fn, "P_V": round(tp / max(tp + fp, 1), 3), "R_V": round(tp / max(tp + fn, 1), 3),
                    "can_bang": round(0.5 * (p[y].mean() + (~p[~y]).mean()), 3) if y.any() and (~y).any() else None,
                    "xuoc_doc_ra_R": f"{sum(1 for d, q in oof if d['nguon'] == 'EXP-072' and d['o'] in XUOC_DOC and not q)} / {sum(1 for d, q in oof if d['nguon'] == 'EXP-072' and d['o'] in XUOC_DOC)}"}
        bl = chon_luat(D)
        r["luat_toan_tap"] = {"k": bl[1], "b": bl[2], "h": bl[3], "can_bang": round(bl[0], 3)}
        r["mau"] = [{k: d[k] for k in ("nguon", "o", "id", "video", "nhan", "N", "B", "H", "so_doan")} for d in D]
        ket["theo_T"][T] = r
        print(T, {k: v for k, v in r.items() if k != "mau"}, flush=True)
    t0 = ket["theo_T"][T0]["oof"]
    ket["ket_luan_tap_A"] = ("ĐẠT phần A" if t0["P_V"] >= 0.70 and t0["R_V"] >= 0.80 and int(t0["xuoc_doc_ra_R"].split(" / ")[0]) >= 3 else "KHÔNG ĐẠT phần A")
    out = ROOT / "runs/ALN-EXP-115"
    out.mkdir(parents=True, exist_ok=True)
    (out / "ket_qua.json").write_text(json.dumps(ket, ensure_ascii=False, indent=1, default=str), encoding="utf-8")
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    f, ax = plt.subplots(1, 2, figsize=(12, 4))
    for c in ("auc_N", "auc_B", "auc_H"):
        ax[0].plot(T_LIST, [ket["theo_T"][t][c] for t in T_LIST], "o-", label=c)
    ax[0].axvline(T0, ls=":", c="k"); ax[0].axhline(0.5, ls=":", c="gray"); ax[0].set_xlabel("T (px / sợi)"); ax[0].set_ylabel("AUC V ↔ R"); ax[0].legend()
    for c in ("P_V", "R_V", "can_bang"):
        ax[1].plot(T_LIST, [ket["theo_T"][t]["oof"][c] for t in T_LIST], "o-", label=c)
    ax[1].axvline(T0, ls=":", c="k"); ax[1].set_xlabel("T (px / sợi)"); ax[1].set_ylabel("bỏ-1-video"); ax[1].legend()
    f.suptitle(f"EXP-115 — vùng li ti ở thang người · tập A V {ket['n']['V']} · R {ket['n']['R']} · {ket['ket_luan_tap_A']}", fontsize=10)
    f.tight_layout()
    (HERE / "figs").mkdir(exist_ok=True)
    f.savefig(HERE / "figs/do_nhay_T.png", dpi=90)
    print(ket["ket_luan_tap_A"])


if __name__ == "__main__":
    main()
