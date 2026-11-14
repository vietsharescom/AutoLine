"""ALN-EXP-114 — vùng li ti: vạch mảnh sáng / tối · tản hướng · giao cắt trên 40 ô EXP-072 (nhãn Andy). README §3 — tham số KHOÁ TRƯỚC.

  python experiments/ALN-EXP-114_20261114_VUNG_LI_TI_VACH_MANH/do_vach_manh.py

Ra: runs/ALN-EXP-114/ket_qua.json · figs/khung_xuong_40_o.png · figs/phan_bo.png. CPU, 0 USD.
"""
import csv
import json
import sys
from pathlib import Path

import cv2
import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
E72 = ROOT / "experiments/ALN-EXP-072_20261110_VUNG_SCRATCH_DAY_DAC"
E65 = ROOT / "experiments/ALN-EXP-065_20261109_KHAO_SAT_TINH_HUONG_BE_MAT"
RAW = ROOT / "data/raw/linevue"
OUT = ROOT / "runs/ALN-EXP-114"
FIG = HERE / "figs"
SEED = 20261114
SIGMA_SOI = (0.05, 0.08, 0.12)      # σ × bề rộng sợi (vạch < 1/3 sợi)
P_NEN = 95                          # ngưỡng đáp ứng = p95 nền
DAI_MIN_SOI = 0.3                   # bỏ đoạn < 0,3 sợi
LECH_DO = 10.0                      # đoạn lệch trục sợi > 10°
N_NEN = 6
TRUNG = {23: 3, 31: 3}              # Andy Tin #1498: 3 = 23 = 31


# ------------------------------------------------------------------ hình học
def hessian_ridge(g, sig):
    """→ (đáp ứng sáng, đáp ứng tối) chuẩn σ² — λ2 = trị riêng lớn |.|; sáng: λ2 < 0, tối: λ2 > 0."""
    b = cv2.GaussianBlur(g, (0, 0), sig)
    hxx = cv2.Sobel(b, cv2.CV_64F, 2, 0, ksize=3)
    hyy = cv2.Sobel(b, cv2.CV_64F, 0, 2, ksize=3)
    hxy = cv2.Sobel(b, cv2.CV_64F, 1, 1, ksize=3)
    tr, det = hxx + hyy, hxx * hyy - hxy ** 2
    d = np.sqrt(np.maximum(tr ** 2 / 4 - det, 0))
    l1, l2 = tr / 2 + d, tr / 2 - d
    big = np.where(np.abs(l1) > np.abs(l2), l1, l2)
    small = np.where(np.abs(l1) > np.abs(l2), l2, l1)
    r = (np.abs(big) - np.abs(small)) * sig ** 2
    return np.where(big < 0, r, 0.0), np.where(big > 0, r, 0.0)


def zhang_suen(m):
    m = m.astype(np.uint8).copy()
    m = np.pad(m, 1)
    while True:
        doi = False
        for buoc in (0, 1):
            p = [np.roll(np.roll(m, -dy, 0), -dx, 1) for dy, dx in
                 ((-1, 0), (-1, 1), (0, 1), (1, 1), (1, 0), (1, -1), (0, -1), (-1, -1))]
            B = sum(p)
            A = sum(((p[i] == 0) & (p[(i + 1) % 8] == 1)).astype(int) for i in range(8))
            if buoc == 0:
                c = (p[0] * p[2] * p[4] == 0) & (p[2] * p[4] * p[6] == 0)
            else:
                c = (p[0] * p[2] * p[6] == 0) & (p[0] * p[4] * p[6] == 0)
            xoa = (m == 1) & (B >= 2) & (B <= 6) & (A == 1) & c
            if xoa.any():
                m[xoa] = 0
                doi = True
        if not doi:
            break
    return m[1:-1, 1:-1].astype(bool)


def truc_soi(g):
    """Hướng trục sợi (độ, 0 = ngang ảnh) từ structure tensor nền: sợi ⊥ hướng gradient trội."""
    gx = cv2.Sobel(g, cv2.CV_64F, 1, 0, ksize=3)
    gy = cv2.Sobel(g, cv2.CV_64F, 0, 1, ksize=3)
    j11, j22, j12 = (gx * gx).sum(), (gy * gy).sum(), (gx * gy).sum()
    goc_grad = 0.5 * np.degrees(np.arctan2(2 * j12, j11 - j22))
    return (goc_grad + 90) % 180


def doan(sk, soi):
    """Các đoạn khung xương (8-liên thông) ≥ DAI_MIN_SOI sợi → [(số px, góc độ 0–180)] + số điểm giao cắt."""
    n, lab = cv2.connectedComponents(sk.astype(np.uint8), connectivity=8)
    out = []
    for i in range(1, n):
        ys, xs = np.nonzero(lab == i)
        if len(xs) < DAI_MIN_SOI * soi:
            continue
        c = np.cov(np.vstack([xs, ys])) if len(xs) > 2 else np.eye(2)
        w, v = np.linalg.eigh(c)
        vx, vy = v[:, -1]
        out.append((len(xs), float(np.degrees(np.arctan2(vy, vx)) % 180)))
    k = cv2.filter2D(sk.astype(np.uint8), -1, np.ones((3, 3), np.float32), borderType=cv2.BORDER_CONSTANT) - sk.astype(np.uint8)
    jx = sk & (k >= 3)
    nj = cv2.connectedComponents(jx.astype(np.uint8), connectivity=8)[0] - 1 if jx.any() else 0
    return out, nj


def lech(a, b):
    d = abs(a - b) % 180
    return min(d, 180 - d)


def cua_so_nen(box, shape, mk):
    x, y, w, h = box
    ung = []
    for dy in range(-4, 5):
        for dx in range(-4, 5):
            if dx == 0 and dy == 0:
                continue
            X, Y = x + dx * w * 1.1, y + dy * h * 1.1
            if X < 0 or Y < 0 or X + w > shape[1] or Y + h > shape[0]:
                continue
            if mk is not None and mk[int(Y):int(Y + h), int(X):int(X + w)].mean() < 0.8:
                continue
            ung.append((abs(dx) + abs(dy), [X, Y, w, h]))
    ung.sort(key=lambda t: t[0])
    return [b for _, b in ung[:N_NEN]]


def cat(g, b):
    x, y, w, h = [int(round(v)) for v in b]
    return g[max(0, y):y + h, max(0, x):x + w]


def do_o(r, soi, Q):
    im = cv2.imread(str(RAW / r["anh"]))
    g = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY).astype(np.float64)
    box = json.loads(r["box"])
    mk = Q.mask_sam(r["anh"])
    nen = cua_so_nen(box, g.shape, mk)
    if not nen:
        nen = cua_so_nen(box, g.shape, None)
    px_nen = np.concatenate([cat(g, b).ravel() for b in nen])
    med, mad = np.median(px_nen), 1.4826 * np.median(np.abs(px_nen - np.median(px_nen))) + 1e-6
    gz = (g - med) / mad
    sigmas = [s * soi for s in SIGMA_SOI]
    resp = {"sang": np.zeros_like(gz), "toi": np.zeros_like(gz)}
    for s in sigmas:
        rs, rt = hessian_ridge(gz, s)
        resp["sang"] = np.maximum(resp["sang"], rs)
        resp["toi"] = np.maximum(resp["toi"], rt)
    truc = float(np.median([truc_soi(cat(gz, b)) for b in nen]))
    dt_soi2 = box[2] * box[3] / soi ** 2
    kq = {"truc_soi_do": round(truc, 1), "so_cua_so_nen": len(nen), "dien_tich_soi2": round(dt_soi2, 2)}
    sk_all = {}
    for nh in ("sang", "toi"):
        nguong = np.percentile(np.concatenate([cat(resp[nh], b).ravel() for b in nen]), P_NEN)
        m = cat(resp[nh], box) > max(nguong, 1e-9)
        sk = zhang_suen(m)
        sk_all[nh] = sk
        ds, nj = doan(sk, soi)
        goc = np.array([a for _, a in ds])
        le = [a for a in goc if lech(a, truc) > LECH_DO]
        z = np.exp(2j * np.radians(goc)) if len(goc) else np.array([])
        kq[nh] = {"so_doan": len(ds), "so_doan_lech": len(le), "giao_cat": int(nj),
                  "M1_mat_do": len(ds) / dt_soi2, "M1b_mat_do_lech": len(le) / dt_soi2,
                  "M2_tan_huong": float(1 - abs(z.mean())) if len(goc) >= 2 else np.nan,
                  "M2b_ti_le_lech": len(le) / len(ds) if ds else np.nan,
                  "M3_giao_cat": nj / dt_soi2, "nguong_nen": float(nguong)}
    # gộp sáng + tối
    s, t = kq["sang"], kq["toi"]
    sk = sk_all["sang"] | sk_all["toi"]
    ds, nj = doan(sk, soi)
    goc = np.array([a for _, a in ds])
    le = [a for a in goc if lech(a, truc) > LECH_DO]
    z = np.exp(2j * np.radians(goc)) if len(goc) else np.array([])
    kq["gop"] = {"so_doan": s["so_doan"] + t["so_doan"], "so_doan_lech": s["so_doan_lech"] + t["so_doan_lech"],
                 "M1_mat_do": (s["so_doan"] + t["so_doan"]) / dt_soi2, "M1b_mat_do_lech": (s["so_doan_lech"] + t["so_doan_lech"]) / dt_soi2,
                 "M2_tan_huong": float(1 - abs(z.mean())) if len(goc) >= 2 else np.nan,
                 "M2b_ti_le_lech": len(le) / len(ds) if ds else np.nan, "M3_giao_cat": nj / dt_soi2}
    return kq, (cv2.cvtColor(cat(im, [box[0], box[1], box[2], box[3]]), cv2.COLOR_BGR2RGB), sk_all), box


def auc(p, n):
    p, n = np.asarray(p, float), np.asarray(n, float)
    p, n = p[np.isfinite(p)], n[np.isfinite(n)]
    if len(p) < 3 or len(n) < 3:
        return None
    return float((p[:, None] > n[None, :]).mean() + 0.5 * (p[:, None] == n[None, :]).mean())


def iou(a, b):
    ax1, ay1, ax2, ay2 = a[0], a[1], a[0] + a[2], a[1] + a[3]
    bx1, by1, bx2, by2 = b[0], b[1], b[0] + b[2], b[1] + b[3]
    iw, ih = max(0, min(ax2, bx2) - max(ax1, bx1)), max(0, min(ay2, by2) - max(ay1, by1))
    i = iw * ih
    return i / (a[2] * a[3] + b[2] * b[3] - i)


def main():
    sys.path.insert(0, str(E65))
    sys.path.insert(0, str(ROOT / "src"))
    import quet_nau_do as Q
    from autoline import be_rong_soi as BR
    bang = json.loads((ROOT / "experiments/ALN-EXP-044_20261107_BE_RONG_SOI_LUAT_GOP_VET_DAI/soi_px.json").read_text(encoding="utf-8"))["video"]
    rows = list(csv.DictReader(open(E72 / "figs/andy_cham_vung_roi.csv", encoding="utf-8")))
    OUT.mkdir(parents=True, exist_ok=True)
    FIG.mkdir(parents=True, exist_ok=True)
    mau, hinh = [], {}
    for r in rows:
        o = int(r["o"])
        soi = (bang.get(BR.khoa_video(r["anh"])) or {}).get("soi_px", 69.3)
        kq, h, box = do_o(r, soi, Q)
        hinh[o] = h
        mau.append({"o": o, "id": r["id"], "video": r["video"], "anh": r["anh"], "box": box, "nhan": r["andy_V_R"].strip().upper(), "soi_px": soi, **kq})
        print(o, r["andy_V_R"], {k: (kq[k]["so_doan"], kq[k].get("giao_cat")) for k in ("sang", "toi")}, flush=True)
    # lọc trùng: 3 = 23 = 31; ô cùng ảnh chồng box → 1 mẫu
    bo = set(TRUNG)
    for a in mau:
        for b in mau:
            if a["o"] < b["o"] and b["o"] not in bo and a["anh"] == b["anh"] and iou(a["box"], b["box"]) > 0:
                bo.add(b["o"])
    dung = [m for m in mau if m["o"] not in bo]
    vids = sorted({m["video"] for m in dung})
    rng = np.random.default_rng(SEED)
    ket = {"n": {"V": sum(m["nhan"] == "V" for m in dung), "R": sum(m["nhan"] == "R" for m in dung), "video": len(vids), "bo_trung": sorted(bo)}, "so_do": {}}
    for nh in ("sang", "toi", "gop"):
        for d in ("M1_mat_do", "M1b_mat_do_lech", "M2_tan_huong", "M2b_ti_le_lech", "M3_giao_cat"):
            if d not in dung[0][nh]:
                continue
            pv = [m[nh][d] for m in dung if m["nhan"] == "V"]
            pr = [m[nh][d] for m in dung if m["nhan"] == "R"]
            a = auc(pv, pr)
            if a is None:
                continue
            bs = []
            for _ in range(2000):
                s = rng.choice(vids, size=len(vids))
                sel = [m for v in s for m in dung if m["video"] == v]
                b_ = auc([m[nh][d] for m in sel if m["nhan"] == "V"], [m[nh][d] for m in sel if m["nhan"] == "R"])
                if b_ is not None:
                    bs.append(b_)
            lo, hi = float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5))
            allv = sorted({x for x in pv + pr if np.isfinite(x)})
            best = (None, -1)
            for t in allv:
                j = np.mean([x >= t for x in pv if np.isfinite(x)]) - np.mean([x >= t for x in pr if np.isfinite(x)])
                if j > best[1]:
                    best = (t, j)
            sai = [m["o"] for m in dung if np.isfinite(m[nh][d]) and ((m[nh][d] >= best[0]) != (m["nhan"] == "V"))] if best[0] is not None else []
            ket["so_do"][f"{nh}.{d}"] = {"auc": round(a, 3), "ktc95": [round(lo, 3), round(hi, 3)], "nguong_youden": None if best[0] is None else round(float(best[0]), 3),
                                         "J": round(float(best[1]), 3), "o_sai_o_nguong": sai,
                                         "V": {m["o"]: (round(m[nh][d], 3) if np.isfinite(m[nh][d]) else None) for m in dung if m["nhan"] == "V"},
                                         "R_p10_p50_p90": [round(float(x), 3) for x in np.nanpercentile(np.asarray(pr, float), [10, 50, 90])] if np.isfinite(np.asarray(pr, float)).any() else None,
                                         "dat": bool(a >= 0.80 and lo > 0.5)}
    ket["thay_vach_o_1_22_24"] = {o: {"sang": next(m for m in mau if m["o"] == o)["sang"]["so_doan"], "toi": next(m for m in mau if m["o"] == o)["toi"]["so_doan"]} for o in (1, 22, 24)}
    (OUT / "ket_qua.json").write_text(json.dumps({"tham_so": {"sigma_soi": SIGMA_SOI, "p_nen": P_NEN, "dai_min_soi": DAI_MIN_SOI, "lech_do": LECH_DO, "n_nen": N_NEN},
                                                  "ket": ket, "mau": mau}, ensure_ascii=False, indent=1, default=lambda x: None if isinstance(x, float) and not np.isfinite(x) else str(x)), encoding="utf-8")
    ve(mau, hinh, ket)
    for k, v in sorted(ket["so_do"].items(), key=lambda kv: -abs(kv[1]["auc"] - 0.5)):
        print(f"{k:24s} AUC {v['auc']:.3f} [{v['ktc95'][0]:.3f}–{v['ktc95'][1]:.3f}] {'ĐẠT' if v['dat'] else ''} V {v['V']} R {v['R_p10_p50_p90']} sai {v['o_sai_o_nguong']}")
    print("n", ket["n"], "thấy vạch", ket["thay_vach_o_1_22_24"])


def ve(mau, hinh, ket):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    f, ax = plt.subplots(5, 8, figsize=(21, 16))
    for a, m in zip(ax.flat, mau):
        rgb, sk = hinh[m["o"]]
        im = rgb.copy()
        im[sk["sang"][:im.shape[0], :im.shape[1]]] = (255, 0, 0)
        im[sk["toi"][:im.shape[0], :im.shape[1]]] = (0, 120, 255)
        a.imshow(np.hstack([rgb, np.full((rgb.shape[0], 3, 3), 255, np.uint8), im]))
        a.set_title(f"{m['o']} · {m['id']} · {m['nhan']}\nsáng {m['sang']['so_doan']} · tối {m['toi']['so_doan']} · giao {m['sang']['giao_cat'] + m['toi']['giao_cat']}",
                    fontsize=9, color="red" if m["nhan"] == "V" else "black", fontweight="bold" if m["nhan"] == "V" else None)
        a.axis("off")
    f.suptitle("EXP-114 — trong box: ảnh gốc | vạch máy bắt (đỏ = sáng, xanh = tối). Tiêu đề đỏ = Andy chấm V", fontsize=13)
    f.tight_layout(rect=(0, 0, 1, 0.97))
    f.savefig(FIG / "khung_xuong_40_o.png", dpi=70)
    plt.close(f)
    top = sorted(ket["so_do"].items(), key=lambda kv: -abs(kv[1]["auc"] - 0.5))[:6]
    f, ax = plt.subplots(1, len(top), figsize=(3.2 * len(top), 3.8))
    for a, (k, v) in zip(np.atleast_1d(ax), top):
        nh, d = k.split(".")
        for n, c, x0 in (("R", "tab:blue", 0), ("V", "tab:red", 1)):
            ys = [m[nh][d] for m in mau if m["nhan"] == n and m["o"] not in ket["n"]["bo_trung"] and np.isfinite(m[nh][d])]
            a.scatter(np.full(len(ys), x0) + np.random.default_rng(1).uniform(-0.12, 0.12, len(ys)), ys, s=18, c=c, alpha=0.7)
        for m in mau:
            if m["nhan"] == "V" and m["o"] not in ket["n"]["bo_trung"] and np.isfinite(m[nh][d]):
                a.annotate(str(m["o"]), (1.15, m[nh][d]), fontsize=7)
        a.set_xticks([0, 1]); a.set_xticklabels([f"R ({ket['n']['R']})", f"V ({ket['n']['V']})"])
        a.set_title(f"{k}\nAUC {v['auc']} [{v['ktc95'][0]}–{v['ktc95'][1]}]", fontsize=8)
    f.suptitle("EXP-114 — 6 số đo tách V ↔ R mạnh nhất (số = ô Andy chấm V)", fontsize=10)
    f.tight_layout()
    f.savefig(FIG / "phan_bo.png", dpi=90)
    plt.close(f)


if __name__ == "__main__":
    main()
