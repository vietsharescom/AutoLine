"""ALN-EXP-071 (APPROVED QĐ 229) — cặp spaced strand ↔ bent strand (Hydro), dùng lại số đo EXP-070 (QĐ 227).

Đầu vào: runs/ALN-EXP-070/khung/*.json (G1–G8 từng box + 3 cửa sổ đối chứng, θ0 / kc0 của khung).
Đo THÊM (chỉ trong vùng R của box, dò khe lại trên crop R nới 1 sợi vì `diem_khe_R` không giữ nhãn đường khe):
  H1 hướng lệch   = trung vị theo đường khe |θ_đường − θ0| (độ) — θ_đường = góc đường thẳng khớp điểm khe cùng nhãn trong R.
  H2 tương quan   = trung vị theo bộ 3 khe liền (a, b, c) có ≥ 10 hàng chung của corr(Δg_ab, Δg_bc), g = khoảng cách khe
                    trên cùng hàng, Δ = sai phân theo hàng (dọc sợi). Bent: sợi dịch ngang → một bên hẹp khi bên kia rộng → âm.
  H3 dài biến dạng = số hàng (÷ sợi px) có ≥ 1 khe lệch khỏi đường thẳng của nó > 0,15 sợi HOẶC khoảng khe ∉ [0,7; 1,3] × kc0.
Gộp theo VẾT (trung vị khung). AUC spaced ↔ bent mỗi đặc trưng, KTC bootstrap theo vết 2.000 lần · logistic 2–3 đặc trưng
mạnh nhất leave-one-vết-out → điểm tổng hợp · ca chồng lấn (điểm ∈ [0,35; 0,65] hoặc xếp ngược) → tấm kiểm. Kiểm thêm: AUC
trên khung CHỈ một lớp (nghi ngờ AUC 1,00 của bent ở EXP-070). Không sửa nhãn chuyên gia. CPU, 0 USD.
    python experiments/ALN-EXP-071_20261110_CAP_SPACED_BENT/cap_spaced_bent.py [--tien_trinh 2]
"""
import argparse
import json
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
E70 = ROOT / "experiments/ALN-EXP-070_20261110_LOP_HINH_DANG"
E67 = ROOT / "experiments/ALN-EXP-067_20261110_DAC_TINH_VET_TRONG_BOX_CHUYEN_GIA"
E65 = ROOT / "experiments/ALN-EXP-065_20261109_KHAO_SAT_TINH_HUONG_BE_MAT"
for p in (E70, E67, E65, ROOT / "src", ROOT / "docs/records/references/ALN-REF-018"):
    sys.path.insert(0, str(p))

IN = ROOT / "runs/ALN-EXP-070/khung"
OUT = ROOT / "runs/ALN-EXP-071"
FIG = HERE / "figs"
HY = ROOT / "data/raw/cableinspect_ad"
SEED = 20261110
LOP = ("spaced strand", "bent strand")
GS = ["G1", "G1_p90", "G2", "G3", "G4", "G5", "G6", "G7", "G7b", "G8"]
HS = ["H1", "H2", "H3"]


# ---------------------------------------------------------------- đặc trưng mới (hàm thuần, có test)
def tuong_quan_trai_phai(diem, min_hang=10):
    """diem: N×3 (y, x, nhãn khe). → trung vị corr(Δg_ab, Δg_bc) theo bộ 3 khe liền; None nếu không đủ."""
    theo = defaultdict(dict)                       # (a, b, c) → {y: (g_ab, g_bc)}
    for y in np.unique(diem[:, 0]):
        r = diem[diem[:, 0] == y]
        r = r[np.argsort(r[:, 1])]
        for j in range(len(r) - 2):
            a, b, c = r[j], r[j + 1], r[j + 2]
            theo[(int(a[2]), int(b[2]), int(c[2]))][int(y)] = (float(b[1] - a[1]), float(c[1] - b[1]))
    cs = []
    for d in theo.values():
        if len(d) < min_hang:
            continue
        ys = sorted(d)
        g = np.array([d[y] for y in ys])
        dg = np.diff(g, axis=0)
        if dg[:, 0].std() < 1e-6 or dg[:, 1].std() < 1e-6:
            continue
        cs.append(float(np.corrcoef(dg[:, 0], dg[:, 1])[0, 1]))
    return float(np.median(cs)) if cs else None


def huong_lech(diem, th0):
    """Trung vị theo đường khe |góc đường − θ0| (độ)."""
    out = []
    for i in np.unique(diem[:, 2]):
        q = diem[diem[:, 2] == i]
        if len(q) < 5 or np.ptp(q[:, 0]) < 5:
            continue
        a = np.polyfit(q[:, 0], q[:, 1], 1)[0]
        out.append(abs(float(np.degrees(np.arctan(a))) - th0))
    return float(np.median(out)) if out else None


def dai_bien_dang(diem, kc0, soi):
    """Số hàng có khe lệch đường thẳng > 0,15 sợi hoặc khoảng khe ngoài [0,7; 1,3] × kc0, đổi ra sợi."""
    lech = set()
    for i in np.unique(diem[:, 2]):
        q = diem[diem[:, 2] == i]
        if len(q) < 5 or np.ptp(q[:, 0]) < 5:
            continue
        a, b = np.polyfit(q[:, 0], q[:, 1], 1)
        r = np.abs(q[:, 1] - (a * q[:, 0] + b))
        lech |= set(int(y) for y in q[r > 0.15 * soi, 0])
    for y in np.unique(diem[:, 0]):
        xs = np.sort(diem[diem[:, 0] == y][:, 1])
        g = np.diff(xs)
        if len(g) and ((g < 0.7 * kc0) | (g > 1.3 * kc0)).any():
            lech.add(int(y))
    return len(lech) / soi


# ---------------------------------------------------------------- một khung
def mot(fj):
    import cv2
    import hinh_hoc_khe as H
    import do_vet_box as D
    r = json.loads(Path(fj).read_text(encoding="utf-8"))
    if r.get("loi") or r.get("lop") not in LOP:
        return None
    im = cv2.imread(str(HY / r["tep"]))
    mk = D.mask_hydro(im)
    im, mk = np.ascontiguousarray(im.transpose(1, 0, 2)), np.ascontiguousarray(mk.T)
    G = im.astype(np.float32).mean(2)
    soi, ch = r["soi"], r["chuan"]
    out = []
    for b in r["box"]:
        x0, y0, w, h = [int(round(v)) for v in b["R"]]
        p = int(soi)
        X0, Y0 = max(0, x0 - p), max(0, y0 - p)
        X1, Y1 = min(G.shape[1], x0 + w + p), min(G.shape[0], y0 + h + p)
        kh = H.do_khe(G[Y0:Y1, X0:X1], mk[Y0:Y1, X0:X1], soi) if (X1 - X0) > 2 * soi and (Y1 - Y0) > 2 * soi else None
        f = dict(b["f"] or {})
        if kh is not None:
            d = kh["diem"]
            d = d[(d[:, 0] >= y0 - Y0) & (d[:, 0] <= y0 - Y0 + h) & (d[:, 1] >= x0 - X0) & (d[:, 1] <= x0 - X0 + w)]
            if len(d) >= 10:
                f["H1"] = huong_lech(d, ch["th0"])
                f["H2"] = tuong_quan_trai_phai(d)
                f["H3"] = dai_bien_dang(d, ch["kc0"], soi)
        out.append({"tep": r["tep"], "vet": r["vet"], "lop": r["lop"], "muc": b["muc"], "box": b["box"], "R": b["R"],
                    "so_box_moi_lop": r["so_box_moi_lop"], "f": f,
                    "mot_lop": set(r["so_box_moi_lop"]) == {r["lop"]},
                    "doi_chung": b.get("doi_chung", [])})
    return out


# ---------------------------------------------------------------- thống kê
def auc(p, n):
    p, n = np.asarray(p, float), np.asarray(n, float)
    p, n = p[np.isfinite(p)], n[np.isfinite(n)]
    if len(p) < 3 or len(n) < 3:
        return None
    return float((p[:, None] > n[None, :]).mean() + 0.5 * (p[:, None] == n[None, :]).mean())


def theo_vet(rows, khoa="f"):
    V = defaultdict(lambda: {"lop": None, "muc": [], "f": defaultdict(list), "mot_lop": []})
    for r in rows:
        v = V[f"{r['vet']}|{r['lop'].split()[0]}"]   # cùng anomaly_id có thể mang 2 lớp (C1:032_00 bent + spaced) → khoá (vết, lớp)
        v["lop"] = r["lop"]
        v["muc"].append(r["muc"])
        v["mot_lop"].append(r["mot_lop"])
        for g, x in (r[khoa] or {}).items():
            if x is not None and np.isfinite(x):
                v["f"][g].append(x)
    return {k: {"lop": v["lop"], "muc": max(set(v["muc"]), key=v["muc"].count), "mot_lop": all(v["mot_lop"]),
                "f": {g: float(np.median(x)) for g, x in v["f"].items()}} for k, v in V.items()}


def auc_cap(V, ds, rng, loc=None):
    S = [v for v in V.values() if v["lop"] == LOP[0] and (loc is None or loc(v))]
    B = [v for v in V.values() if v["lop"] == LOP[1] and (loc is None or loc(v))]
    out = {}
    for g in ds:
        s = [v["f"][g] for v in S if g in v["f"]]
        b = [v["f"][g] for v in B if g in v["f"]]
        a = auc(b, s)                                   # > 0,5: bent cao hơn spaced
        if a is None:
            continue
        bs = []
        for _ in range(2000):
            x = auc(rng.choice(b, len(b)), rng.choice(s, len(s)))
            if x is not None:
                bs.append(x)
        lo, hi = np.percentile(bs, [2.5, 97.5])
        m = max(a, 1 - a)
        cd = lo if a >= 0.5 else 1 - hi
        out[g] = {"auc": round(a, 3), "ktc95": [round(float(lo), 3), round(float(hi), 3)], "manh": round(m, 3),
                  "can_duoi_manh": round(float(cd), 3), "n": [len(b), len(s)], "chieu": "bent > spaced" if a >= 0.5 else "bent < spaced"}
    return out


def logistic_lovo(V, ds):
    from sklearn.linear_model import LogisticRegression
    ks = [k for k, v in V.items() if all(g in v["f"] for g in ds)]
    X = np.array([[V[k]["f"][g] for g in ds] for k in ks])
    y = np.array([1 if V[k]["lop"] == LOP[1] else 0 for k in ks])
    mu, sd = X.mean(0), X.std(0) + 1e-9
    Xz = (X - mu) / sd
    p = np.zeros(len(ks))
    for i in range(len(ks)):
        m = np.ones(len(ks), bool)
        m[i] = False
        clf = LogisticRegression(class_weight="balanced", max_iter=1000).fit(Xz[m], y[m])
        p[i] = clf.predict_proba(Xz[i:i + 1])[0, 1]
    return ks, y, p


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tien_trinh", type=int, default=2)
    a = ap.parse_args()
    OUT.mkdir(parents=True, exist_ok=True)
    fs = sorted(IN.glob("*.json"))
    fs = [f for f in fs if json.loads(f.read_text(encoding="utf-8")).get("lop") in LOP]
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(max_workers=a.tien_trinh) as ex:
        rows = [x for L in ex.map(mot, [str(f) for f in fs], chunksize=4) if L for x in L]
    # EDA
    V = theo_vet(rows)
    eda = {l: {"vet": sum(1 for v in V.values() if v["lop"] == l), "box": sum(1 for r in rows if r["lop"] == l),
               "vet_chi_khung_mot_lop": sum(1 for v in V.values() if v["lop"] == l and v["mot_lop"]),
               "box_khung_mot_lop": sum(1 for r in rows if r["lop"] == l and r["mot_lop"])} for l in LOP}
    eda["khung"] = len(fs)
    hai = defaultdict(set)
    for r in rows:
        hai[r["vet"]].add(r["lop"])
    eda["anomaly_id_ca_spaced_va_bent"] = sorted(k for k, v in hai.items() if len(v) == 2)   # chuyên gia gán CẢ 2 lớp cho cùng vết
    rng = np.random.default_rng(SEED)
    ds = GS + HS
    cap = auc_cap(V, ds, rng)
    cap_mot = auc_cap(V, ds, rng, loc=lambda v: v["mot_lop"])
    # kiểm nghi ngờ EXP-070: bent ↔ sợi lành chỉ trên khung một lớp (G3 / G5 / G1_p90)
    lanh = {}
    for l in LOP:
        for loc_ten, loc in (("tat_ca", lambda r: True), ("mot_lop", lambda r: r["mot_lop"])):
            R = [r for r in rows if r["lop"] == l and loc(r)]
            Vl = theo_vet(R)
            Dc = defaultdict(lambda: defaultdict(list))
            for r in R:
                for w in r["doi_chung"]:
                    for g, x in w.items():
                        if x is not None and np.isfinite(x):
                            Dc[f"{r['vet']}|{r['lop'].split()[0]}"][g].append(x)
            for g in ("G3", "G5", "G1_p90", "G4", "G6"):
                p = [v["f"][g] for v in Vl.values() if g in v["f"]]
                n = [float(np.median(Dc[k][g])) for k in Vl if Dc[k][g]]
                x = auc(p, n)
                lanh.setdefault(l, {}).setdefault(loc_ten, {})[g] = None if x is None else {"auc": round(x, 3), "n": [len(p), len(n)]}
    # logistic 2–3 đặc trưng mạnh nhất (theo AUC mạnh, mỗi họ 1 đặc trưng tránh trùng G1 / G1_p90)
    xep = sorted(cap.items(), key=lambda t: -t[1]["manh"])
    chon = []
    for g, _ in xep:
        if g.startswith("G1") and any(c.startswith("G1") for c in chon):
            continue
        chon.append(g)
        if len(chon) == 3:
            break
    ks, y, p = logistic_lovo(V, chon)
    a_tong = auc(p[y == 1], p[y == 0])
    chong = []
    for k, yy, pp in zip(ks, y, p):
        nguoc = (yy == 1 and pp < 0.5) or (yy == 0 and pp > 0.5)
        if 0.35 <= pp <= 0.65 or nguoc:
            chong.append({"vet": k, "lop": V[k]["lop"], "muc": V[k]["muc"], "diem_bent": round(float(pp), 3), "xep_nguoc": bool(nguoc),
                          "f": {g: round(V[k]["f"][g], 3) for g in chon}})
    tot = max(cap.items(), key=lambda t: t[1]["manh"])
    if tot[1]["manh"] >= 0.80 and tot[1]["can_duoi_manh"] > 0.70:
        kl = "TÁCH ĐƯỢC"
    elif tot[1]["manh"] >= 0.65:
        kl = "TÁCH MỘT PHẦN"
    else:
        kl = "KHÔNG TÁCH"
    ket = {"eda": eda, "auc_spaced_bent": cap, "auc_spaced_bent_khung_mot_lop": cap_mot, "kiem_lanh": lanh,
           "logistic": {"dac_trung": chon, "auc_lovo": round(a_tong, 3), "n": [int(y.sum()), int((1 - y).sum())]},
           "chong_lan": sorted(chong, key=lambda c: abs(c["diem_bent"] - 0.5)), "ty_le_chong_lan": round(len(chong) / len(ks), 3),
           "dac_trung_tot_nhat": tot[0], "ket_luan": kl}
    (OUT / "ket_qua.json").write_text(json.dumps(ket, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps({k: v for k, v in ket.items() if k != "chong_lan"}, ensure_ascii=False, indent=1))
    print("chồng lấn:", len(chong), "/", len(ks))
    ve(ket, rows, V)


def ve(ket, rows, V):
    import cv2
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import do_vet_box as D
    FIG.mkdir(parents=True, exist_ok=True)
    # AUC cặp: tất cả vết vs khung một lớp
    ds = list(ket["auc_spaced_bent"])
    f, ax = plt.subplots(figsize=(11, 4.2))
    x = np.arange(len(ds))
    ax.bar(x - 0.2, [ket["auc_spaced_bent"][g]["auc"] for g in ds], 0.4, label="mọi vết", color="tab:blue")
    ax.bar(x + 0.2, [ket["auc_spaced_bent_khung_mot_lop"].get(g, {}).get("auc", np.nan) for g in ds], 0.4, label="chỉ khung một lớp", color="tab:orange")
    ax.axhline(0.5, color="k", lw=0.8)
    for t in (0.2, 0.8):
        ax.axhline(t, color="gray", ls=":", lw=0.8)
    ax.set_xticks(x)
    ax.set_xticklabels(ds)
    ax.set_ylim(0, 1)
    ax.set_ylabel("AUC (> 0,5: bent cao hơn spaced)")
    ax.set_title(f"EXP-071 spaced ↔ bent — AUC từng đặc trưng (vạch chấm 0,2 / 0,8 = mức TÁCH ĐƯỢC) · logistic {ket['logistic']['dac_trung']} "
                 f"LOVO AUC {ket['logistic']['auc_lovo']}", fontsize=9)
    ax.legend(fontsize=8)
    f.tight_layout()
    f.savefig(FIG / "auc_cap.png", dpi=90)
    plt.close(f)
    # tấm kiểm chồng lấn
    C = ket["chong_lan"][:20]
    if not C:
        return
    theo = defaultdict(list)
    for r in rows:
        theo[f"{r['vet']}|{r['lop'].split()[0]}"].append(r)
    n = len(C)
    cols = 5
    f, ax = plt.subplots((n + cols - 1) // cols, cols, figsize=(17, 4.3 * ((n + cols - 1) // cols)), squeeze=False)
    import hinh_hoc_khe as H
    for a, c in zip(ax.ravel(), C):
        r = theo[c["vet"]][0]
        im = cv2.imread(str(HY / r["tep"]))
        mk = D.mask_hydro(im)
        im, mk = np.ascontiguousarray(im.transpose(1, 0, 2)), np.ascontiguousarray(mk.T)
        G = im.astype(np.float32).mean(2)
        soi = 33.0
        x0, y0, w, h = [int(round(v)) for v in r["R"]]
        p = int(soi)
        X0, Y0 = max(0, x0 - p), max(0, y0 - p)
        X1, Y1 = min(G.shape[1], x0 + w + p), min(G.shape[0], y0 + h + p)
        a.imshow(cv2.cvtColor(im[Y0:Y1, X0:X1], cv2.COLOR_BGR2RGB))
        kh = H.do_khe(G[Y0:Y1, X0:X1], mk[Y0:Y1, X0:X1], soi)
        if kh is not None:
            a.scatter(kh["diem"][:, 1], kh["diem"][:, 0], s=0.4, c="red")
        bx, by, bw, bh = r["box"]
        a.add_patch(plt.Rectangle((bx - X0, by - Y0), bw, bh, fill=False, ec="deepskyblue", lw=1.2))
        a.set_title(f"{c['vet']} {c['lop'].split()[0]} {c['muc']}\nđiểm bent {c['diem_bent']}{' · XẾP NGƯỢC' if c['xep_nguoc'] else ''}", fontsize=8)
        a.set_xticks([])
        a.set_yticks([])
    for a in ax.ravel()[n:]:
        a.axis("off")
    f.suptitle("EXP-071 — ca CHỒNG LẤN spaced ↔ bent (xanh = box chuyên gia · đỏ = điểm khe máy dò). Chỉ mô tả — KHÔNG sửa nhãn chuyên gia.", fontsize=11)
    f.tight_layout()
    f.savefig(FIG / "tam_kiem_chong_lan.png", dpi=70)
    plt.close(f)


if __name__ == "__main__":
    main()
