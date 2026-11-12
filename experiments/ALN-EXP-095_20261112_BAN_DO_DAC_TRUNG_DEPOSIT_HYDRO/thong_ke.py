"""ALN-EXP-095 — thống kê từ runs/ALN-EXP-095/do.json theo README §3.5 / §4 (khoá trước).
Dạng TƯƠNG ĐỐI: z = (giá trị − trung vị nền cùng video) ÷ MAD nền cùng video (video < 10 cửa sổ nền → cả nguồn).
Đơn vị = VẾT (trung vị các khung). AUC vết ↔ nền (KTC 95 % bootstrap theo vết, 500 lần) · nhất quán · chéo nguồn (ngưỡng Youden
nguồn A → độ chính xác cân bằng nguồn B) · AUC Hydro ↔ LineVue · lớp ↔ lớp · light ↔ important. → thong_ke.json + figs/*.png"""
import json
from collections import defaultdict
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent; ROOT = HERE.parents[1]
D = json.loads((ROOT / "runs/ALN-EXP-095/do.json").read_text(encoding="utf-8"))
rng = np.random.default_rng(20261112)
TEN = {"L_tb": "L* trung bình", "L_p10": "L* p10 (chỗ tối nhất)", "L_p90": "L* p90 (chỗ sáng nhất)", "ti_toi": "tỉ lệ pixel tối",
       "ti_sang": "tỉ lệ pixel sáng", "a": "a* (đỏ)", "b": "b* (vàng)", "C": "C* độ màu", "C_p90": "C* p90", "dai_toi": "dải tối dọc sợi",
       "rong_dai": "bề rộng dải tối (sợi)", "nham": "độ nhám |Laplace|", "cham": "chấm tối nhỏ / sợi²", "coh": "coh đồng hướng vân",
       "canh": "năng lượng cạnh", "lech_huong": "lệch hướng so sợi (°)", "vien": "lệch viền cáp (sợi, + = lõm)"}
HINH = {"rong_box": "rộng box (sợi)", "dai_box": "dài box (sợi)", "dai_rong_box": "dài / rộng box"}
M = list(TEN)


def auc(p, n):
    p, n = np.asarray(p, float), np.asarray(n, float)
    if not len(p) or not len(n):
        return np.nan
    return float((p[:, None] > n[None]).mean() + 0.5 * (p[:, None] == n[None]).mean())


# ---------------- chuẩn hoá theo video (từ cửa sổ nền)
nen_v = defaultdict(lambda: defaultdict(list))
for r in D["vet"]:
    for z in r["nen"]:
        for m in M:
            if z.get(m) is not None:
                nen_v[(r["bo"], r["video"])][m].append(z[m]); nen_v[(r["bo"], "*")][m].append(z[m])
CHUAN = {}
for key, dd in nen_v.items():
    # thang = MAD; MAD ≈ 0 (chỉ tiêu thưa như chấm) → 0,5 × độ lệch chuẩn (tránh z bùng nổ)
    CHUAN[key] = {m: (float(np.median(v)), max(float(np.median(np.abs(np.asarray(v) - np.median(v)))), 0.5 * float(np.std(v)), 1e-6)) for m, v in dd.items()}


def zf(bo, video, m, x):
    if x is None:
        return None
    c = CHUAN.get((bo, video)) if len(nen_v[(bo, video)][m]) >= 10 else None
    c = (c or CHUAN[(bo, "*")]).get(m)
    return (x - c[0]) / c[1] if c else None


# ---------------- gộp theo vết
V = defaultdict(lambda: {"vung": defaultdict(list), "nen": defaultdict(list), "seg": defaultdict(list), "hinh": defaultdict(list), "muc": []})
for r in D["vet"]:
    k = (r["bo"], r["lop"], r["vet"]); v = V[k]; v["muc"].append(r.get("muc"))
    for m in M:
        z = zf(r["bo"], r["video"], m, r["vung"].get(m))
        if z is not None:
            v["vung"][m].append(z)
        for w in r["nen"]:
            z = zf(r["bo"], r["video"], m, w.get(m))
            if z is not None:
                v["nen"][m].append(z)
        if r.get("seg"):
            z = zf(r["bo"], r["video"], m, r["seg"].get(m))
            if z is not None:
                v["seg"][m].append(z)
    for h in HINH:
        v["hinh"][h].append(r["vung"][h])
    if r.get("seg"):
        v["hinh"]["dien_tich"].append(r["seg"]["dien_tich"])
VET = {}
for k, v in V.items():
    VET[k] = {"vung": {m: float(np.median(x)) for m, x in v["vung"].items() if x},
              "nen": {m: float(np.median(x)) for m, x in v["nen"].items() if x},
              "seg": {m: float(np.median(x)) for m, x in v["seg"].items() if x},
              "hinh": {m: float(np.median(x)) for m, x in v["hinh"].items() if x},
              "muc": max(set(v["muc"]), key=v["muc"].count)}
NGUON = sorted({k[0] for k in VET}); LOP = sorted({k[1] for k in VET})


def nhom(bo, lop):
    return {k: v for k, v in VET.items() if k[0] == bo and k[1] == lop}


def vet_nen(bo, lop, m, vung="vung"):
    G = nhom(bo, lop); P, N, K = [], [], []
    for k, v in G.items():
        if m in v[vung] and m in v["nen"]:
            P.append(v[vung][m]); N.append(v["nen"][m]); K.append(k)
    return np.array(P), np.array(N)


def chi_tieu_vet_nen(bo, lop, vung="vung"):
    out = []
    for m in M:
        P, N = vet_nen(bo, lop, m, vung)
        if len(P) < 3:
            continue
        a = auc(P, N); chieu = ">" if a >= 0.5 else "<"; a2 = max(a, 1 - a)
        bs = []
        for _ in range(500):
            i = rng.integers(0, len(P), len(P)); x = auc(P[i], N[i]); bs.append(x if chieu == ">" else 1 - x)
        nq = float(np.mean(P > N) if chieu == ">" else np.mean(P < N))
        out.append({"ma": m, "ten": TEN[m], "chieu": chieu, "auc": round(a2, 3), "ktc": [round(float(np.percentile(bs, 2.5)), 3), round(float(np.percentile(bs, 97.5)), 3)],
                    "nhat_quan": round(nq, 3), "n": int(len(P)), "vet_p10_50_90": [round(float(np.percentile(P, q)), 2) for q in (10, 50, 90)],
                    "nen_p10_50_90": [round(float(np.percentile(N, q)), 2) for q in (10, 50, 90)],
                    "dac_trung": bool(a2 >= 0.70 and nq >= 0.70)})
    return sorted(out, key=lambda r: -r["auc"])


def youden(P, N, chieu):
    best, t_best = -1, None
    for t in np.unique(np.r_[P, N]):
        tp = np.mean(P > t) if chieu == ">" else np.mean(P < t); tn = np.mean(N <= t) if chieu == ">" else np.mean(N >= t)
        if tp + tn > best:
            best, t_best = tp + tn, t
    return float(t_best)


def ba(P, N, t, chieu):
    tp = np.mean(P > t) if chieu == ">" else np.mean(P < t); tn = np.mean(N <= t) if chieu == ">" else np.mean(N >= t)
    return float((tp + tn) / 2)


KQ = {"n_ban_ghi": len(D["vet"]), "n_vet": {f"{b}|{l}": len(nhom(b, l)) for b in NGUON for l in LOP if nhom(b, l)}, "lop": {}}
for lop in LOP:
    R = {"nguon": {}}
    for bo in NGUON:
        if len(nhom(bo, lop)) >= 3:
            R["nguon"][bo] = {"n_vet": len(nhom(bo, lop)), "chi_tieu": chi_tieu_vet_nen(bo, lop)}
            if bo == "Hydro":
                R["nguon"][bo]["seg"] = chi_tieu_vet_nen(bo, lop, "seg")[:6]
                G = nhom(bo, lop); li = [k for k, v in G.items() if v["muc"] == "light"]; im = [k for k, v in G.items() if v["muc"] == "important"]
                if len(li) >= 3 and len(im) >= 3:
                    mm = []
                    for m in M + list(HINH):
                        src = "hinh" if m in HINH else "vung"
                        a = auc([G[k][src][m] for k in im if m in G[k][src]], [G[k][src][m] for k in li if m in G[k][src]])
                        mm.append({"ma": m, "auc_important_vs_light": round(max(a, 1 - a), 3), "chieu_important": ">" if a >= 0.5 else "<"})
                    R["nguon"][bo]["muc"] = {"n_light": len(li), "n_important": len(im), "chi_tieu": sorted(mm, key=lambda r: -r["auc_important_vs_light"])[:6]}
    # chéo nguồn
    if all(len(nhom(b, lop)) >= 10 for b in ("Hydro", "LineVue")):
        cheo = []
        for m in M:
            Ph, Nh = vet_nen("Hydro", lop, m); Pl, Nl = vet_nen("LineVue", lop, m)
            if len(Ph) < 5 or len(Pl) < 5:
                continue
            ah, al = auc(Ph, Nh), auc(Pl, Nl); ch, cl = (">" if ah >= 0.5 else "<"), (">" if al >= 0.5 else "<")
            th, tl = youden(Ph, Nh, ch), youden(Pl, Nl, cl)
            cheo.append({"ma": m, "ten": TEN[m], "cung_chieu": ch == cl, "auc_hy": round(max(ah, 1 - ah), 3), "auc_lv": round(max(al, 1 - al), 3),
                         "nguong_hy_z": round(th, 2), "nguong_lv_z": round(tl, 2),
                         "ba_hy_sang_lv": round(ba(Pl, Nl, th, ch), 3), "ba_lv_sang_hy": round(ba(Ph, Nh, tl, cl), 3),
                         "auc_vet_hy_vs_lv": round(abs(auc(Ph, Pl) - 0.5) + 0.5, 3)})
        R["cheo"] = sorted(cheo, key=lambda r: -min(r["ba_hy_sang_lv"], r["ba_lv_sang_hy"]))
    # kết luận §4
    def dat(bo):
        c = R["nguon"].get(bo, {}).get("chi_tieu", [])
        return [r["ma"] for r in c if r["auc"] >= 0.80 and r["ktc"][0] > 0.70]
    dh, dl = dat("Hydro"), dat("LineVue")
    tq = [r["ma"] for r in R.get("cheo", []) if r["cung_chieu"] and r["ma"] in dh and r["ma"] in dl and r["ba_hy_sang_lv"] >= 0.75 and r["ba_lv_sang_hy"] >= 0.75]
    nmax = max((len(nhom(b, lop)) for b in NGUON), default=0)
    if tq:
        kl = "TỔNG QUÁT"
    elif dh or dl:
        kl = "RIÊNG NGUỒN"
    else:
        kl = "CHƯA"
    if nmax < 10:
        kl = "CHƯA"
    R["ket_luan"] = {"ket_luan": kl, "tong_quat": tq, "dat_hydro": dh, "dat_linevue": dl}
    KQ["lop"][lop] = R

# lớp ↔ lớp (trong từng nguồn, dạng tương đối + hình box)
cap_lop = {}
for bo in NGUON:
    ls = [l for l in LOP if len(nhom(bo, l)) >= 5]
    for i, a_ in enumerate(ls):
        for b_ in ls[i + 1:]:
            A, B = nhom(bo, a_), nhom(bo, b_); rr = []
            for m in M + list(HINH):
                src = "hinh" if m in HINH else "vung"
                x = [v[src][m] for v in A.values() if m in v[src]]; y = [v[src][m] for v in B.values() if m in v[src]]
                if len(x) >= 3 and len(y) >= 3:
                    a = auc(x, y); rr.append({"ma": m, "auc": round(max(a, 1 - a), 3), "chieu": f"{a_} {'>' if a >= 0.5 else '<'} {b_}"})
            cap_lop[f"{bo}|{a_}|{b_}"] = sorted(rr, key=lambda r: -r["auc"])[:4]
KQ["lop_vs_lop"] = cap_lop

# đặc tính cáp
cap = defaultdict(list)
for c in D["cap"]:
    cap[(c["bo"], c["video"])].append(c)
KQ["dac_tinh_cap"] = []
for (bo, vd), L in sorted(cap.items()):
    so = [c["soi_px"] for c in L if c["soi_px"]]
    KQ["dac_tinh_cap"].append({"bo": bo, "video": vd, "n_khung": len(L), "soi_px": round(float(np.median(so)), 1) if so else None, "soi_do_duoc": round(len(so) / len(L), 2),
                              "rong_cap_px": round(float(np.median([c["rong_cap_px"] for c in L if c["rong_cap_px"]])), 0),
                              "so_soi_ngang": round(float(np.median([c["rong_cap_px"] for c in L if c["rong_cap_px"]])) / float(np.median(so)), 1) if so else None,
                              **{k: round(float(np.median([c[k] for c in L])), 2) for k in ("L_med", "C_med", "nham_med", "coh_toan")}})
(HERE / "thong_ke.json").write_text(json.dumps(KQ, ensure_ascii=False, indent=1), encoding="utf-8")

# ---------------- in tóm tắt
for lop, R in KQ["lop"].items():
    print(f"\n=== {lop} → {R['ket_luan']}")
    for bo, X in R["nguon"].items():
        print(f"  {bo} n={X['n_vet']}: " + " · ".join(f"{r['ma']} {r['chieu']}{r['auc']} [{r['ktc'][0]}] nq{r['nhat_quan']}" for r in X["chi_tieu"][:5]))
    for r in R.get("cheo", [])[:4]:
        print(f"  chéo {r['ma']}: HY {r['auc_hy']} LV {r['auc_lv']} cùng chiều {r['cung_chieu']} · BA HY→LV {r['ba_hy_sang_lv']} LV→HY {r['ba_lv_sang_hy']} · vết HY↔LV {r['auc_vet_hy_vs_lv']}")
for r in KQ["dac_tinh_cap"]:
    print(r)

# ---------------- hình
VT_ = {"Hydro": "HY", "LineVue": "LV"}
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
(HERE / "figs").mkdir(exist_ok=True)
cot = [(bo, l) for l in LOP for bo in NGUON if bo in KQ["lop"][l]["nguon"]]
H = np.full((len(M), len(cot)), np.nan); S = np.full_like(H, np.nan)
for j, (bo, l) in enumerate(cot):
    for r in KQ["lop"][l]["nguon"][bo]["chi_tieu"]:
        H[M.index(r["ma"]), j] = r["auc"]; S[M.index(r["ma"]), j] = 1 if r["chieu"] == ">" else -1
fig, ax = plt.subplots(figsize=(1.0 * len(cot) + 4, 8))
im = ax.imshow(H, cmap="viridis", vmin=0.5, vmax=1.0, aspect="auto")
for i in range(len(M)):
    for j in range(len(cot)):
        if not np.isnan(H[i, j]):
            ax.text(j, i, f"{'+' if S[i, j] > 0 else '−'}{H[i, j]:.2f}", ha="center", va="center", fontsize=7, color="white" if H[i, j] < 0.8 else "black")
ax.set_xticks(range(len(cot)), [f"{l}\n{bo} ({KQ['lop'][l]['nguon'][bo]['n_vet']})" for bo, l in cot], rotation=60, ha="right", fontsize=8)
ax.set_yticks(range(len(M)), [TEN[m] for m in M], fontsize=8)
ax.set_title("ALN-EXP-095 — AUC vết ↔ nền cùng video (dạng tương đối z), mỗi lớp × nguồn\n(+ = vết cao hơn nền, − = thấp hơn; ≥ 0,80 chữ đen)", fontsize=10)
fig.colorbar(im, ax=ax, fraction=0.03); fig.tight_layout(); fig.savefig(HERE / "figs/ban_do_auc_8_lop.png", dpi=110); plt.close(fig)

for lop, R in KQ["lop"].items():
    top = []
    for bo in R["nguon"]:
        top += [r["ma"] for r in R["nguon"][bo]["chi_tieu"][:4]]
    top = list(dict.fromkeys(top))[:8]
    fig, axs = plt.subplots(2, 4, figsize=(16, 7))
    for a_, m in zip(axs.ravel(), top):
        dl, nh = [], []
        for bo in R["nguon"]:
            P, N = vet_nen(bo, lop, m); dl += [P, N]; nh += [f"{VT_[bo]} vết", f"{VT_[bo]} nền"]
        bp = a_.boxplot(dl, showfliers=False, patch_artist=True)
        for k, pt in enumerate(bp["boxes"]):
            pt.set_facecolor(("#d62728", "#9e9e9e", "#1f77b4", "#c7c7c7")[k % 4]); pt.set_alpha(0.6)
        a_.set_xticks(range(1, len(nh) + 1), nh, fontsize=8)
        tt = " · ".join(f"{VT_[bo]} {next((r['auc'] for r in R['nguon'][bo]['chi_tieu'] if r['ma'] == m), '-')}" for bo in R["nguon"])
        a_.set_title(f"{TEN[m]} (z)\nAUC {tt}", fontsize=9); a_.axhline(0, color="k", lw=0.5)
    for a_ in axs.ravel()[len(top):]:
        a_.axis("off")
    fig.suptitle(f"ALN-EXP-095 — {lop}: {R['ket_luan']['ket_luan']} · " + " · ".join(f"{bo} {R['nguon'][bo]['n_vet']} vết" for bo in R["nguon"]), fontsize=11)
    fig.tight_layout(); fig.savefig(HERE / f"figs/lop_{lop.replace(' ', '_')}.png", dpi=100); plt.close(fig)
print("đã ghi thong_ke.json + figs")
