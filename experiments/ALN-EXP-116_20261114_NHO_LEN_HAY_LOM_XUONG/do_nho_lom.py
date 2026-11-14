"""ALN-EXP-116 — nhô lên hay lõm xuống: chỉ số S (bóng theo hướng đèn) + B2 (bóng hai biên, Andy Tin #1517). README §2 — khoá trước.

  python experiments/ALN-EXP-116_20261114_NHO_LEN_HAY_LOM_XUONG/do_nho_lom.py

Nhô (kỳ vọng): deposit (bám phủ) · 6 ô Andy: nhô 9 · 20 · 29 · 36. Lõm: long scratch (rãnh) · crushed (lõm) · ô 28 · 35.
S  = cos góc (tâm vùng SÁNG − tâm vùng TỐI, hướng đèn L) — L = gradient sáng trung bình 6 cửa sổ nền cùng ảnh → S > 0 nhô, S < 0 lõm.
B2 = z trung bình của biên SÁNG HƠN trong 2 biên vuông góc vạch sáng lớn nhất → < 0 (cả 2 biên tối = bóng hai bên) = nhô.
Ra: runs/ALN-EXP-116/ket_qua.json · figs/S_B2_theo_lop.png. CPU, 0 USD.
"""
import ast
import csv
import json
import sys
from collections import defaultdict
from pathlib import Path

import cv2
import numpy as np
from scipy import ndimage as ndi

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
E67 = ROOT / "experiments/ALN-EXP-067_20261110_DAC_TINH_VET_TRONG_BOX_CHUYEN_GIA"
E65 = ROOT / "experiments/ALN-EXP-065_20261109_KHAO_SAT_TINH_HUONG_BE_MAT"
E72 = ROOT / "experiments/ALN-EXP-072_20261110_VUNG_SCRATCH_DAY_DAC"
E114 = ROOT / "experiments/ALN-EXP-114_20261114_VUNG_LI_TI_VACH_MANH"
for p in (E67, E65, E114, ROOT / "src"):
    sys.path.insert(0, str(p))
import do_vet_box as D  # noqa: E402
import quet_nau_do as Q  # noqa: E402
import do_vach_manh as M114  # noqa: E402
from autoline import be_rong_soi as BR  # noqa: E402

OUT = ROOT / "runs/ALN-EXP-116"
FIG = HERE / "figs"
SEED = 20261114
Z = 2.0                       # ngưỡng lệch nền (sáng / tối)
BIEN_SOI = 0.12               # bề rộng dải biên (sợi)
CAM_VIDEO = ("inspection_09", "inspection_14")     # video nghiệm thu (QĐ 153 / 295)
NHO_ANDY, LOM_ANDY = {9, 20, 29, 36}, {28, 35}


def huong_den(gz, nen, sig):
    b = cv2.GaussianBlur(gz, (0, 0), sig)
    gx = cv2.Sobel(b, cv2.CV_64F, 1, 0, ksize=3)
    gy = cv2.Sobel(b, cv2.CV_64F, 0, 1, ksize=3)
    v = []
    for bx in nen:
        sx, sy = M114.cat(gx, bx), M114.cat(gy, bx)
        if sx.size:
            v.append((sx.mean(), sy.mean()))
    v = np.array(v)
    if not len(v):
        return None, None
    m = v.mean(0)
    goc = np.degrees(np.arctan2(v[:, 1], v[:, 0]))
    lech = np.abs(((goc - np.degrees(np.arctan2(m[1], m[0])) + 180) % 360) - 180)
    return m / (np.linalg.norm(m) + 1e-9), float(np.median(lech))


def do_box(g, mk, box, soi):
    nen = M114.cua_so_nen(box, g.shape, mk) or M114.cua_so_nen(box, g.shape, None)
    if not nen:
        return None
    px = np.concatenate([M114.cat(g, b).ravel() for b in nen])
    med, mad = np.median(px), 1.4826 * np.median(np.abs(px - np.median(px))) + 1e-6
    gz = (g - med) / mad
    L, lech = huong_den(gz, nen, 0.3 * soi)
    x, y, w, h = [int(round(v)) for v in box]
    x, y = max(0, x), max(0, y)
    c = gz[y:y + h, x:x + w]
    if c.size == 0:
        return None
    sang, toi = c >= Z, c <= -Z
    kq = {"lech_huong_den_do": lech, "n_sang": int(sang.sum()), "n_toi": int(toi.sum()), "S": np.nan, "B2": np.nan}
    if L is not None and sang.sum() >= 3 and toi.sum() >= 3:
        ys, xs = np.nonzero(sang)
        yt, xt = np.nonzero(toi)
        d = np.array([xs.mean() - xt.mean(), ys.mean() - yt.mean()])
        if np.linalg.norm(d) > 0:
            kq["S"] = float(d @ L / np.linalg.norm(d))
    lab, n = ndi.label(sang)
    if n:
        k = 1 + int(np.argmax(np.bincount(lab.ravel())[1:]))
        ys, xs = np.nonzero(lab == k)
        if len(xs) >= 5:
            cv = np.cov(np.vstack([xs, ys]))
            w_, v_ = np.linalg.eigh(cv)
            nrm = v_[:, 0]                                  # vuông góc trục vạch
            r = max(2, int(round(BIEN_SOI * soi)))
            comp = lab == k
            z2 = []
            for s in (1, -1):
                vals = []
                for t in range(1, r + 1):
                    xx = np.clip(np.round(xs + s * t * nrm[0]).astype(int), 0, c.shape[1] - 1)
                    yy = np.clip(np.round(ys + s * t * nrm[1]).astype(int), 0, c.shape[0] - 1)
                    ok = ~comp[yy, xx]
                    vals.append(c[yy[ok], xx[ok]])
                vals = np.concatenate(vals) if vals else np.array([])
                z2.append(float(vals.mean()) if vals.size else np.nan)
            kq["B2"] = float(np.nanmax(z2)) if np.isfinite(z2).any() else np.nan
            kq["bien_2_ben"] = z2
    return kq


def hydro_mau(rng):
    out = []
    for lop, nhan in (("long scratch", "lom"), ("crushed", "lom"), ("deposit", "nho")):
        for k in D.hydro(lop, rng):
            r = D.chuan_bi(k, None)
            if r is None:
                continue
            im, mk, soi, boxes, _ = r
            g = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY).astype(np.float64)
            for b in boxes:
                if b["lop"] != lop or b["vet"] != k["vet"]:
                    continue
                kq = do_box(g, mk, b["box"], soi)
                if kq:
                    out.append({"bo": "Hydro", "lop": lop, "nhan": nhan, "vet": k["vet"], "video": f"C{k['cap']}:{Path(k['tep']).parent.name}", **kq})
    return out


def linevue_mau():
    bang = json.loads((ROOT / "experiments/ALN-EXP-044_20261107_BE_RONG_SOI_LUAT_GOP_VET_DAI/soi_px.json").read_text(encoding="utf-8"))["video"]
    e3, q4 = Q.tap_cam()
    kho = __import__("nhom_andy")._kho()
    out = []
    for r in csv.DictReader(open(E65 / "nhom_andy_v5_20261113.csv", encoding="utf-8-sig")):
        lop = r["nhom_andy"]
        if lop not in ("long_scratch", "deposit", "Crushed") or r["anh_goc"] in e3 or r["anh_goc"] in q4:
            continue
        vid = BR.khoa_video(r["anh_goc"])
        if vid in CAM_VIDEO:
            continue
        p = (ROOT / "data/raw/linevue" / r["anh_goc"]) if r["nguon"].startswith("EXP-045") else (kho / r["anh_goc"])
        im = cv2.imread(str(p))
        if im is None:
            continue
        g = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY).astype(np.float64)
        soi = (bang.get(vid) or {}).get("soi_px", 69.3)
        kq = do_box(g, Q.mask_sam(r["anh_goc"]), [float(v) for v in ast.literal_eval(r["box"])], soi)
        if kq:
            out.append({"bo": "LineVue", "lop": lop, "nhan": "nho" if lop == "deposit" else "lom", "vet": r["id"], "video": vid, **kq})
    return out


def andy_mau():
    bang = json.loads((ROOT / "experiments/ALN-EXP-044_20261107_BE_RONG_SOI_LUAT_GOP_VET_DAI/soi_px.json").read_text(encoding="utf-8"))["video"]
    out = []
    for r in csv.DictReader(open(E72 / "figs/andy_cham_vung_roi.csv", encoding="utf-8")):
        o = int(r["o"])
        if o not in NHO_ANDY | LOM_ANDY:
            continue
        im = cv2.imread(str(ROOT / "data/raw/linevue" / r["anh"]))
        g = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY).astype(np.float64)
        soi = (bang.get(BR.khoa_video(r["anh"])) or {}).get("soi_px", 69.3)
        kq = do_box(g, Q.mask_sam(r["anh"]), json.loads(r["box"]), soi)
        out.append({"o": o, "id": r["id"], "nhan_andy": "nho" if o in NHO_ANDY else "lom", **(kq or {})})
    return out


def auc_ci(p, n, vid_p, vid_n, rng):
    p, n = np.asarray(p, float), np.asarray(n, float)
    a = M114.auc(p, n)
    if a is None:
        return None
    vids = sorted(set(vid_p) | set(vid_n))
    gp, gn = defaultdict(list), defaultdict(list)
    for v, x in zip(vid_p, p):
        gp[v].append(x)
    for v, x in zip(vid_n, n):
        gn[v].append(x)
    bs = []
    for _ in range(2000):
        s = rng.choice(vids, size=len(vids))
        b_ = M114.auc([x for v in s for x in gp[v]], [x for v in s for x in gn[v]])
        if b_ is not None:
            bs.append(b_)
    return {"auc": round(a, 3), "ktc95": [round(float(np.percentile(bs, 2.5)), 3), round(float(np.percentile(bs, 97.5)), 3)],
            "n_nho": int(np.isfinite(p).sum()), "n_lom": int(np.isfinite(n).sum())}


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    rng = np.random.default_rng(SEED)
    H = hydro_mau(np.random.default_rng(SEED))
    print("Hydro", len(H), flush=True)
    L = linevue_mau()
    print("LineVue", len(L), flush=True)
    A = andy_mau()
    ket = {}
    for bo, X in (("Hydro", H), ("LineVue", L)):
        on = np.array([x["lech_huong_den_do"] for x in X if x["lech_huong_den_do"] is not None], float)
        ket[bo] = {"n": {lop: sum(x["lop"] == lop for x in X) for lop in sorted({x["lop"] for x in X})},
                   "huong_den_on_dinh_%": round(float((on < 30).mean() * 100), 1) if len(on) else None}
        for chi, dau in (("S", 1), ("B2", -1)):          # nhô: S cao · B2 thấp → dùng −B2
            p = [dau * x[chi] for x in X if x["nhan"] == "nho"]
            n = [dau * x[chi] for x in X if x["nhan"] == "lom"]
            ket[bo][chi] = auc_ci(p, n, [x["video"] for x in X if x["nhan"] == "nho"], [x["video"] for x in X if x["nhan"] == "lom"], rng)
            for lop in ket[bo]["n"]:
                v = np.array([x[chi] for x in X if x["lop"] == lop], float)
                ket[bo].setdefault("trung_vi", {}).setdefault(chi, {})[lop] = round(float(np.nanmedian(v)), 3) if np.isfinite(v).any() else None
    ket["andy_6_o"] = [{k: (round(v, 3) if isinstance(v, float) else v) for k, v in a.items() if k in ("o", "id", "nhan_andy", "S", "B2", "bien_2_ben", "lech_huong_den_do")} for a in A]
    (OUT / "ket_qua.json").write_text(json.dumps({"ket": ket, "Hydro": H, "LineVue": L}, ensure_ascii=False, indent=1, default=lambda x: None), encoding="utf-8")
    print(json.dumps(ket, ensure_ascii=False, indent=1, default=lambda x: None))
    ve(H, L, A)


def ve(H, L, A):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    f, ax = plt.subplots(1, 2, figsize=(13, 4.5))
    for a, chi in zip(ax, ("S", "B2")):
        nhom = [(f"{bo}\n{lop}", [x[chi] for x in X if x["lop"] == lop], "tab:red" if any(x["nhan"] == "nho" for x in X if x["lop"] == lop) else "tab:blue")
                for bo, X in (("Hydro", H), ("LineVue", L)) for lop in sorted({x["lop"] for x in X})]
        for i, (ten, v, c) in enumerate(nhom):
            v = [t for t in v if t is not None and np.isfinite(t)]
            a.scatter(np.full(len(v), i) + np.random.default_rng(i).uniform(-0.15, 0.15, len(v)), v, s=8, c=c, alpha=0.4)
            if v:
                a.plot([i - 0.25, i + 0.25], [np.median(v)] * 2, c="k")
        j = len(nhom)
        for x in A:
            if x.get(chi) is not None and np.isfinite(x[chi]):
                a.scatter(j, x[chi], c="tab:red" if x["nhan_andy"] == "nho" else "tab:blue", s=40, marker="*")
                a.annotate(str(x["o"]), (j + 0.08, x[chi]), fontsize=8)
        a.set_xticks(range(j + 1)); a.set_xticklabels([n[0] for n in nhom] + ["6 ô Andy"], fontsize=7)
        a.axhline(0, c="gray", ls=":")
        a.set_title(f"{chi} — {'> 0 = nhô' if chi == 'S' else '< 0 = nhô (2 biên có bóng)'} · đỏ = kỳ vọng nhô, xanh = lõm", fontsize=9)
    f.tight_layout()
    f.savefig(FIG / "S_B2_theo_lop.png", dpi=90)


if __name__ == "__main__":
    FIG.mkdir(exist_ok=True)
    main()
