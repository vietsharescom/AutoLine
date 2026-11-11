"""EXP-070 §4b — cặp BENT ↔ BROKEN (chưa tách ở §4–5) — đặc trưng thêm G9–G11 (Andy phiên 34: "không phải chờ").

Dùng lại (QĐ 227): danh sách khung / vết + R + G1–G8 + chuẩn khung (θ0, kc0, w0) từ cache runs/ALN-EXP-070/khung/*.json; chỉ dò lại
khe cả khung (hinh_hoc_khe.do_khe — cần điểm khe NGOÀI box cho đối chứng + đầu mút đường khe; cache chỉ giữ điểm trong R).
Đặc trưng mới (vùng R = box nới 1 sợi, cùng cửa sổ đối chứng 3 / box như EXP-070):
  G9  đầu khe (lần / sợi dài)  = số ĐẦU MÚT đường khe (điểm đầu / cuối theo hàng của mỗi nhãn đường) nằm TRONG R (cách mép trên / dưới
                                 R > 2 px và trong mask) ÷ (chiều dài R theo sợi) — sợi đứt → đường khe kết thúc đột ngột / hội tụ.
  G9b hội tụ (0–1)             = tỉ lệ hàng trong R có 2 khe liền nhau cách < 0,4 × kc0 (hai khe chập vào nhau).
  G10 lòi mép (sợi)            = max lệch của biên trái / phải mask dải cáp (theo hàng) so với biên làm mượt (trung vị trượt 3 sợi)
                                 trên các hàng của R — sợi bung / lòi ra ngoài mặt cáp. Mask Hydro theo màu (do_vet_box.mask_hydro, chuyển vị).
  G11 gãy khúc (sợi)           = trung vị trên các đường khe (≥ 1 sợi hàng trong R) của RMS phần dư khớp BẬC 2 x = f(y) ÷ sợi
                                 (bent: cong mượt → khớp bậc 2 tốt; broken: gãy → dư lớn).
  G11b bước nhảy (sợi)         = max |Δx| giữa 2 hàng liền nhau của cùng đường khe (sau trừ xu hướng bậc 1) ÷ sợi.
Thống kê theo VẾT, khoá (vết, lớp) — như EXP-070 sau sửa QC. AUC bent ↔ broken G1–G8 (cache) + G9–G11, bootstrap theo vết 2.000;
tiêu chí EXP-070: TÁCH CẶP ⇔ AUC (chiều mạnh) ≥ 0,75 và cận dưới > 0,65. Tham số Claude đặt (V0). CPU ≤ 2 tiến trình, 0 USD, không train.
Ra: runs/ALN-EXP-070/bent_broken.json · runs/ALN-EXP-070/bent_broken_khung/<key>.json · figs/bent_broken.png
"""
import ast
import json
import sys
import zlib
from collections import defaultdict
from pathlib import Path

import numpy as np
from scipy import ndimage as ndi

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
import hinh_hoc_khe as HK  # noqa: E402

OUT = ROOT / "runs/ALN-EXP-070"
LUU = OUT / "bent_broken_khung"
LOP2 = ("bent strand", "broken strand")
GS_CU = ["G1", "G1_p90", "G2", "G3", "G4", "G5", "G6", "G7", "G7b", "G8"]
GS_MOI = ["G9", "G9b", "G10", "G11", "G11b"]
SEED = HK.SEED


def _d(v):
    return v if isinstance(v, (dict, list)) else ast.literal_eval(v)


# ---------------------------------------------------------------- đặc trưng mới
def dau_mut(diem, mk):
    """Đầu / cuối theo hàng của mỗi nhãn đường khe → mảng (y, x)."""
    out = []
    for i in np.unique(diem[:, 2]):
        p = diem[diem[:, 2] == i]
        if len(p) < 3:
            continue
        p = p[np.argsort(p[:, 0])]
        for q in (p[0], p[-1]):
            out.append((int(q[0]), int(q[1])))
    return np.array(out, np.int64).reshape(-1, 2)


def bien_mask(mk, soi):
    """Biên trái / phải mask theo hàng + bản làm mượt (trung vị trượt 3 sợi)."""
    H = mk.shape[0]
    L = np.full(H, np.nan, np.float32)
    Rr = np.full(H, np.nan, np.float32)
    for y in range(H):
        xs = np.nonzero(mk[y])[0]
        if len(xs):
            L[y], Rr[y] = xs[0], xs[-1]
    w = max(3, int(3 * soi)) | 1

    def muot(a):
        ok = np.isfinite(a)
        if not ok.any():
            return a
        b = np.where(ok, a, np.nanmedian(a))
        return ndi.median_filter(b, size=w, mode="nearest")
    return L, Rr, muot(L), muot(Rr)


def dac_trung_moi(diem, dm, bien, R, ch, soi, mk):
    x0, y0, w, h = R
    m = (diem[:, 0] >= y0) & (diem[:, 0] <= y0 + h) & (diem[:, 1] >= x0) & (diem[:, 1] <= x0 + w)
    dR = diem[m]
    if len(np.unique(dR[:, 0])) < 3:
        return None
    f = {}
    # G9 đầu mút trong R (không sát mép trên / dưới R)
    if len(dm):
        em = (dm[:, 0] > y0 + 2) & (dm[:, 0] < y0 + h - 2) & (dm[:, 1] >= x0) & (dm[:, 1] <= x0 + w)
        em &= mk[np.clip(dm[:, 0], 0, mk.shape[0] - 1), np.clip(dm[:, 1], 0, mk.shape[1] - 1)]
        f["G9"] = float(em.sum() / max(1.0, h / soi))
    else:
        f["G9"] = 0.0
    # G9b hội tụ
    kh = HK.khoang_hang(diem, R)
    if kh:
        f["G9b"] = float(np.mean([(v < 0.4 * ch["kc0"]).any() for v in kh.values()]))
    else:
        f["G9b"] = np.nan
    # G10 lòi mép
    L, Rr, Lm, Rm = bien
    ys = np.arange(max(0, int(y0)), min(len(L), int(y0 + h) + 1))
    if len(ys):
        dev = np.concatenate([np.abs(L[ys] - Lm[ys]), np.abs(Rr[ys] - Rm[ys])])
        dev = dev[np.isfinite(dev)]
        f["G10"] = float(dev.max() / soi) if len(dev) else np.nan
    else:
        f["G10"] = np.nan
    # G11 / G11b gãy khúc
    rms, nhay = [], []
    for i in np.unique(dR[:, 2]):
        q = dR[dR[:, 2] == i]
        q = q[np.argsort(q[:, 0])]
        if np.ptp(q[:, 0]) < soi or len(q) < 6:
            continue
        c2 = np.polyfit(q[:, 0], q[:, 1], 2)
        rms.append(float(np.sqrt(np.mean((q[:, 1] - np.polyval(c2, q[:, 0])) ** 2))))
        c1 = np.polyfit(q[:, 0], q[:, 1], 1)
        r1 = q[:, 1] - np.polyval(c1, q[:, 0])
        dy = np.diff(q[:, 0])
        dx = np.abs(np.diff(r1))
        dx = dx[dy <= 2]
        if len(dx):
            nhay.append(float(dx.max()))
    f["G11"] = float(np.median(rms) / soi) if rms else np.nan
    f["G11b"] = float(np.max(nhay) / soi) if nhay else np.nan
    return f


# ---------------------------------------------------------------- một việc
def mot(arg):
    k, lop, cache = arg
    import do_vet_box as D
    key = cache["key"]
    fj = LUU / f"{key}.json"
    if fj.exists():
        return json.loads(fj.read_text(encoding="utf-8"))
    r = D.chuan_bi(k, OUT)
    if r is None:
        return {"key": key, "loi": "khong_mask"}
    im, mk, soi, boxes, _ = r
    G = im.astype(np.float32).mean(2)
    kh = HK.do_khe(G, mk, soi)
    if kh is None:
        return {"key": key, "loi": "khong_khe"}
    ch = _d(cache["chuan"])
    diem = kh["diem"]
    dm = dau_mut(diem, mk)
    bien = bien_mask(mk, soi)
    xs = np.nonzero(mk.any(0))[0]
    X0, X1 = int(xs.min()), int(xs.max())
    Hh = G.shape[0]
    bx = [b["box"] for b in boxes]
    p = 0.5 * soi
    nb = [[q[0] - p, q[1] - p, q[2] + 2 * p, q[3] + 2 * p] for q in bx]
    rng = np.random.default_rng(SEED + 1 + zlib.crc32(key.encode()))
    res = {"key": key, "tep": cache["tep"], "vet": cache["vet"], "lop": lop, "soi": soi, "box": []}
    for ob in _d(cache["box"]):
        R = ob["R"]
        f = dac_trung_moi(diem, dm, bien, R, ch, soi, mk)
        dc = []
        for _ in range(80):
            if len(dc) >= HK.N_DC:
                break
            ww, hh = min(R[2], X1 - X0), R[3]
            W2 = [rng.uniform(X0, max(X0 + 1, X1 - ww)), rng.uniform(0, max(1, Hh - hh)), ww, hh]
            if any(not (W2[0] + W2[2] < B[0] or B[0] + B[2] < W2[0] or W2[1] + W2[3] < B[1] or B[1] + B[3] < W2[1]) for B in nb):
                continue
            g = dac_trung_moi(diem, dm, bien, W2, ch, soi, mk)
            if g:
                dc.append(g)
        res["box"].append({"box": ob["box"], "R": R, "muc": ob.get("muc"), "f_cu": ob.get("f"), "f": f, "doi_chung": dc,
                           "dau_mut_R": [[int(y), int(x)] for y, x in dm if HK.trong(y, x, R)][:200]})
    LUU.mkdir(parents=True, exist_ok=True)
    fj.write_text(json.dumps(res, ensure_ascii=False), encoding="utf-8")
    print(lop[:6], cache["tep"][-30:], "ok", flush=True)
    return res


# ---------------------------------------------------------------- tổng hợp
def auc(p, n):
    p, n = np.asarray(p, float), np.asarray(n, float)
    p, n = p[np.isfinite(p)], n[np.isfinite(n)]
    if len(p) < 3 or len(n) < 3:
        return None
    return float((p[:, None] > n[None, :]).mean() + 0.5 * (p[:, None] == n[None, :]).mean())


def theo_vet(res):
    V = defaultdict(lambda: {"f": defaultdict(list), "n": defaultdict(list), "lop": None})
    for r in res:
        if r.get("loi"):
            continue
        for b in r["box"]:
            v = V[(r["vet"], r["lop"])]
            v["lop"] = r["lop"]
            for src, keys in ((b.get("f_cu") or {}, GS_CU), (b.get("f") or {}, GS_MOI)):
                for g in keys:
                    x = src.get(g)
                    if x is not None and np.isfinite(x):
                        v["f"][g].append(x)
            for w in b["doi_chung"]:
                for g in GS_MOI:
                    if w.get(g) is not None and np.isfinite(w[g]):
                        v["n"][g].append(w[g])
    return {f"{a}|{l}": {"lop": v["lop"], "f": {g: float(np.median(x)) for g, x in v["f"].items()},
                         "n": {g: float(np.median(x)) for g, x in v["n"].items()}} for (a, l), v in V.items()}


def thong_ke(V, rng):
    B = [v for v in V.values() if v["lop"] == "bent strand"]
    K = [v for v in V.values() if v["lop"] == "broken strand"]
    cap, lanh = {}, {}
    for g in GS_CU + GS_MOI:
        p = [v["f"][g] for v in B if g in v["f"]]
        n = [v["f"][g] for v in K if g in v["f"]]
        a = auc(p, n)
        if a is None:
            continue
        bs = []
        for _ in range(2000):
            pp = rng.choice(p, len(p))
            nn = rng.choice(n, len(n))
            b = auc(pp, nn)
            if b is not None:
                bs.append(b)
        lo, hi = float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5))
        ch, m, cd = (1, a, lo) if a >= 0.5 else (-1, 1 - a, 1 - hi)
        cap[g] = {"auc": round(a, 3), "ktc95": [round(lo, 3), round(hi, 3)], "n": [len(p), len(n)],
                  "chieu": "bent > broken" if ch > 0 else "bent < broken", "tach": bool(m >= 0.75 and cd > 0.65)}
    for lop, L in (("bent strand", B), ("broken strand", K)):
        lanh[lop] = {}
        for g in GS_MOI:
            P = [(v["f"][g], v["n"][g]) for v in L if g in v["f"] and g in v["n"]]
            a = auc([x for x, _ in P], [y for _, y in P]) if len(P) >= 3 else None
            if a is not None:
                lanh[lop][g] = {"auc": round(a, 3), "n": len(P)}
    tach = [g for g, a in cap.items() if a["tach"]]
    return {"n_vet": {"bent": len(B), "broken": len(K)}, "cap_bent_broken": cap, "vs_lanh": lanh,
            "ket_luan": "TÁCH CẶP" if tach else "CHƯA TÁCH", "dac_trung_tach": tach}


def ve(res):
    import cv2
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import do_vet_box as D
    ds = {k["tep"] + "|" + k["vet"]: k for lop in LOP2 for k in D.hydro(lop, np.random.default_rng(SEED))}
    chon = []
    for lop in LOP2:
        L = [r for r in res if r["lop"] == lop and not r.get("loi") and r["box"] and r["box"][0]["f"]]
        L = [L[i] for i in np.linspace(0, len(L) - 1, min(6, len(L))).astype(int)] if L else []
        chon += L
    f, ax = plt.subplots(2, 6, figsize=(20, 9))
    for a, r in zip(ax.ravel(), chon):
        k = ds.get(r["tep"] + "|" + r["vet"])
        if not k:
            a.axis("off"); continue
        im, mk, soi, _, _ = D.chuan_bi(k, OUT)
        b = r["box"][0]
        x0, y0, w, h = [int(v) for v in b["R"]]
        a.imshow(cv2.cvtColor(im, cv2.COLOR_BGR2RGB)[max(0, y0):y0 + h, max(0, x0):x0 + w])
        bx, by, bw, bh = b["box"]
        a.add_patch(plt.Rectangle((bx - x0, by - y0), bw, bh, fill=False, ec="deepskyblue", lw=1.2))
        for yy, xx in b["dau_mut_R"]:
            a.plot(xx - x0, yy - y0, "o", ms=5, mfc="none", mec="yellow", mew=1.5)
        ff = b["f"]
        a.set_title(f"{r['lop'][:6]} {r['vet']}\nG9 {ff['G9']:.2f} · G10 {ff['G10']:.2f} · G11 {ff['G11']:.3f} · G11b {ff['G11b']:.2f}", fontsize=8)
        a.set_xticks([]); a.set_yticks([])
    for a in ax.ravel()[len(chon):]:
        a.axis("off")
    f.suptitle("EXP-070 §4b bent (hàng trên) ↔ broken (hàng dưới) — xanh = box chuyên gia · vòng vàng = ĐẦU MÚT đường khe máy dò trong vùng", fontsize=11)
    f.tight_layout()
    f.savefig(HERE / "figs/bent_broken.png", dpi=75)
    plt.close(f)


def main():
    import do_vet_box as D
    import glob
    cache = {}
    for fn in glob.glob(str(OUT / "khung/*.json")):
        c = json.loads(Path(fn).read_text(encoding="utf-8"))
        if c.get("lop") in LOP2 and not c.get("loi"):
            cache[(c["tep"], c["vet"], c["lop"])] = c
    viec = []
    for lop in LOP2:
        for k in D.hydro(lop, np.random.default_rng(SEED)):
            c = cache.get((k["tep"], k["vet"], lop))
            if c:
                viec.append((k, lop, c))
    eda = {"viec": len(viec), "vet": {lop: len({c["vet"] for k, l, c in viec if l == lop}) for lop in LOP2}}
    print("EDA", eda, flush=True)
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(max_workers=2) as ex:
        res = list(ex.map(mot, viec, chunksize=1))
    V = theo_vet(res)
    ket = thong_ke(V, np.random.default_rng(SEED))
    ket = {"eda": eda, "loi": sum(1 for r in res if r.get("loi"))} | ket
    (OUT / "bent_broken.json").write_text(json.dumps(ket | {"vet": V}, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(ket, ensure_ascii=False, indent=1))
    ve(res)


if __name__ == "__main__":
    main()
