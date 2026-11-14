"""ALN-EXP-117 — độ sâu hõm (README §3, QĐ 305): tách khoét / ngấn (lỗi) ↔ vết nhỏ chưa gọi lỗi, tập A = 40 ô EXP-072.

  python experiments/ALN-EXP-117_20261114_DO_SAU_HOM/do_sau_hom.py
Ra: runs/ALN-EXP-117/ket_qua.json · figs/chi_so_hom.png
"""
import csv
import json
import sys
from pathlib import Path

import cv2
import numpy as np
from scipy import ndimage as ndi

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
E72 = ROOT / "experiments/ALN-EXP-072_20261110_VUNG_SCRATCH_DAY_DAC"
for p in (ROOT / "experiments/ALN-EXP-116_20261114_NHO_LEN_HAY_LOM_XUONG", ROOT / "experiments/ALN-EXP-114_20261114_VUNG_LI_TI_VACH_MANH", ROOT / "src"):
    sys.path.insert(0, str(p))
import do_nho_lom as E116  # noqa: E402
import do_vach_manh as M114  # noqa: E402
from autoline import be_rong_soi as BR  # noqa: E402

T = 35.0          # px / sợi — thang người (QĐ 300)
SEED = 20261114
DUONG = {3, 14, 37, 38, 10, 24}              # khoét / ngấn + ngấn nhẹ (3 = 23 = 31)
AM = {2, 4, 7, 8, 11, 12, 13, 18, 19, 21, 30}  # nhỏ chưa gọi lỗi
CHI = ["D_sau", "W_rong_day", "G_doc", "E_vien", "A_bat_doi_xung", "H_sau_x_doc"]


def do(r, soi, Q):
    im = cv2.imread(str(ROOT / "data/raw/linevue" / r["anh"]))
    g = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY).astype(np.float64)
    box = json.loads(r["box"])
    mk = Q.mask_sam(r["anh"])
    nen = M114.cua_so_nen(box, g.shape, mk) or M114.cua_so_nen(box, g.shape, None)
    px = np.concatenate([M114.cat(g, b).ravel() for b in nen])
    med, mad = np.median(px), 1.4826 * np.median(np.abs(px - np.median(px))) + 1e-6
    gz = (g - med) / mad
    L, _ = E116.huong_den(gz, nen, 0.3 * soi)
    s = T / soi
    x, y, w, h = box
    m = soi                                   # lề 1 sợi
    X0, Y0 = int(max(0, x - m)), int(max(0, y - m))
    X1, Y1 = int(min(g.shape[1], x + w + m)), int(min(g.shape[0], y + h + m))
    c = cv2.resize(gz[Y0:Y1, X0:X1], None, fx=s, fy=s, interpolation=cv2.INTER_AREA)
    bx0, by0 = (x - X0) * s, (y - Y0) * s
    bw, bh = w * s, h * s
    trong = np.zeros_like(c, bool)
    trong[int(by0):int(by0 + bh) + 1, int(bx0):int(bx0 + bw) + 1] = True
    loi = trong & (c <= -2.0)
    lab, n = ndi.label(loi)
    if n == 0:
        k = np.unravel_index(np.argmin(np.where(trong, c, np.inf)), c.shape)
        ys, xs = np.array([k[0]]), np.array([k[1]])
        truc = np.array([0.0, 1.0])
    else:
        kk = 1 + int(np.argmax(np.bincount(lab.ravel())[1:]))
        ys, xs = np.nonzero(lab == kk)
        if len(xs) >= 3:
            w_, v_ = np.linalg.eigh(np.cov(np.vstack([xs, ys])))
            truc = v_[:, -1]
        else:
            truc = np.array([0.0, 1.0])
    nrm = np.array([-truc[1], truc[0]])
    proj = (xs - xs.mean()) * truc[0] + (ys - ys.mean()) * truc[1]
    lo, hi = (proj.min(), proj.max()) if len(proj) > 1 else (0.0, 0.0)
    vals = {k: [] for k in CHI}
    tt = np.linspace(-T / 2, T / 2, int(T) + 1)        # lát dài 1 sợi
    for f in (0.25, 0.5, 0.75):
        t0 = lo + f * (hi - lo)
        cx, cy = xs.mean() + t0 * truc[0], ys.mean() + t0 * truc[1]
        px_ = cx + tt * nrm[0]
        py_ = cy + tt * nrm[1]
        z = ndi.map_coordinates(c, [py_, px_], order=1, mode="nearest")
        i0 = int(np.argmin(z))
        D = -z[i0]
        day = z <= -D / 2 if D > 0 else np.zeros_like(z, bool)
        lab1, _ = ndi.label(day)
        seg = lab1 == lab1[i0] if day[i0] else np.zeros_like(day)
        idx = np.nonzero(seg)[0]
        a_, b_ = (idx.min(), idx.max()) if len(idx) else (i0, i0)
        W = (b_ - a_ + 1) / T
        gr = np.abs(np.gradient(z)) * T
        G = max(gr[max(0, a_ - 2):a_ + 3].max(initial=0), gr[max(0, b_ - 2):b_ + 3].max(initial=0))
        r15 = int(round(0.15 * T))
        canh = np.r_[z[max(0, a_ - r15):a_], z[b_ + 1:b_ + 1 + r15]]
        E = float(canh.max()) if canh.size else np.nan
        A = np.nan
        if L is not None:
            huong = 1 if (nrm @ L) >= 0 else -1           # phía đèn theo trục lát
            ben_den = z[b_ + 1:b_ + 1 + r15] if huong > 0 else z[max(0, a_ - r15):a_]
            ben_xa = z[max(0, a_ - r15):a_] if huong > 0 else z[b_ + 1:b_ + 1 + r15]
            if ben_den.size and ben_xa.size:
                A = float(ben_den.mean() - ben_xa.mean())
        for k_, v in zip(CHI, (D, W, G, E, A, D * G)):
            vals[k_].append(v)
    return {k: float(np.nanmedian(v)) if np.isfinite(v).any() else np.nan for k, v in vals.items()}


def main():
    sys.path.insert(0, str(ROOT / "experiments/ALN-EXP-065_20261109_KHAO_SAT_TINH_HUONG_BE_MAT"))
    import quet_nau_do as Q
    bang = json.loads((ROOT / "experiments/ALN-EXP-044_20261107_BE_RONG_SOI_LUAT_GOP_VET_DAI/soi_px.json").read_text(encoding="utf-8"))["video"]
    rows = {int(r["o"]): r for r in csv.DictReader(open(E72 / "figs/andy_cham_vung_roi.csv", encoding="utf-8"))}
    M = []
    for o in sorted(DUONG | AM):
        r = rows[o]
        soi = (bang.get(BR.khoa_video(r["anh"])) or {}).get("soi_px", 69.3)
        k = do(r, soi, Q)
        M.append({"o": o, "id": r["id"], "video": r["video"], "nhan": "khoet" if o in DUONG else "nho", **k})
        print(o, M[-1]["nhan"], {c: round(k[c], 2) for c in CHI}, flush=True)
    rng = np.random.default_rng(SEED)
    vids = sorted({m["video"] for m in M})
    ket = {"n": {"khoet": len(DUONG), "nho": len(AM)}, "chi_so": {}}
    for c in CHI:
        p = [m[c] for m in M if m["nhan"] == "khoet"]
        n = [m[c] for m in M if m["nhan"] == "nho"]
        a = M114.auc(p, n)
        if a is None:
            continue
        bs = []
        for _ in range(2000):
            s = rng.choice(vids, size=len(vids))
            sel = [m for v in s for m in M if m["video"] == v]
            b = M114.auc([m[c] for m in sel if m["nhan"] == "khoet"], [m[c] for m in sel if m["nhan"] == "nho"])
            if b is not None:
                bs.append(b)
        lo_, hi_ = float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5))
        am = max(a, 1 - a)
        ket["chi_so"][c] = {"auc": round(a, 3), "ktc95": [round(lo_, 3), round(hi_, 3)], "chieu": "khoét cao hơn" if a >= 0.5 else "khoét thấp hơn",
                            "dat": bool(am >= 0.80 and (lo_ > 0.5 if a >= 0.5 else hi_ < 0.5)),
                            "khoet": [round(m[c], 2) for m in M if m["nhan"] == "khoet"], "nho": [round(m[c], 2) for m in M if m["nhan"] == "nho"]}
    ket["ket_luan"] = "ĐẠT (tập A)" if any(v["dat"] for v in ket["chi_so"].values()) else "KHÔNG ĐẠT (tập A)"
    out = ROOT / "runs/ALN-EXP-117"
    out.mkdir(parents=True, exist_ok=True)
    (out / "ket_qua.json").write_text(json.dumps({"ket": ket, "o": M}, ensure_ascii=False, indent=1, default=str), encoding="utf-8")
    print(json.dumps(ket, ensure_ascii=False, indent=1))
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    f, ax = plt.subplots(1, len(CHI), figsize=(3.0 * len(CHI), 3.8))
    for a_, c in zip(ax, CHI):
        for nh, col, x0 in (("nho", "tab:blue", 0), ("khoet", "tab:red", 1)):
            ys = [m[c] for m in M if m["nhan"] == nh and np.isfinite(m[c])]
            a_.scatter(np.full(len(ys), x0) + np.random.default_rng(1).uniform(-0.12, 0.12, len(ys)), ys, c=col, s=22)
            for m in M:
                if m["nhan"] == nh and np.isfinite(m[c]):
                    a_.annotate(str(m["o"]), (x0 + 0.15, m[c]), fontsize=6)
        k = ket["chi_so"].get(c, {})
        a_.set_xticks([0, 1]); a_.set_xticklabels(["nhỏ chưa lỗi", "khoét / ngấn"], fontsize=8)
        a_.set_title(f"{c}\nAUC {k.get('auc')} {k.get('ktc95')}", fontsize=8)
    f.suptitle(f"EXP-117 — chỉ số hõm ở thang người (35 px / sợi) · {ket['ket_luan']}", fontsize=10)
    f.tight_layout()
    (HERE / "figs").mkdir(exist_ok=True)
    f.savefig(HERE / "figs/chi_so_hom.png", dpi=90)


if __name__ == "__main__":
    main()
