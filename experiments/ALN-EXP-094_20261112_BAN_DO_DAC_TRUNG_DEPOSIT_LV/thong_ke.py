"""ALN-EXP-094 — thống kê từ runs/ALN-EXP-094/ket_qua.json: dải p10 / trung vị / p90 theo nhóm (mảng · chấm · mờ · đối chứng) ·
AUC deposit ↔ đối chứng (tất cả · riêng chấm) từng chỉ tiêu, trên TẬP KIỂM, KTC 95 % bootstrap theo video (1.000) ·
ngưỡng Youden chọn trên TẬP CHỌN → áp tập kiểm (TPR / FPR) · kết luận theo §4 · hình."""
import json
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent; ROOT = HERE.parents[1]
import os
SUB = "v03" if os.environ.get("EXP094_BAN") == "v03" else ""; HAU = "_v03" if SUB else ""
K = json.loads((ROOT / "runs/ALN-EXP-094" / SUB / "ket_qua.json").read_text(encoding="utf-8"))
DT = ["dien_tich_toi_soi2", "rong_soi", "dai_soi", "tl_tb", "dL", "C_vet", "coh", "canh", "bong_min", "do_sang_noi", "do_toi_lom", "do_nham", "da", "db"]
TEN = {"dien_tich_toi_soi2": "diện tích tối (sợi²)", "rong_soi": "rộng (sợi)", "dai_soi": "dài (sợi)", "tl_tb": "tương phản TB", "dL": "ΔL* (âm = tối)",
       "C_vet": "C* độ màu", "coh": "phá vân coh", "canh": "cạnh", "bong_min": "bóng mịn", "do_sang_noi": "sáng nổi", "do_toi_lom": "lõm tối",
       "do_nham": "nhám", "da": "Δa*", "db": "Δb*"}
rng = np.random.default_rng(20261112)
V, A = K["vung"], K["doi_chung"]


def auc(p, n):
    p, n = np.asarray(p, float), np.asarray(n, float)
    if not len(p) or not len(n): return np.nan
    r = (p[:, None] > n[None]).mean() + 0.5 * (p[:, None] == n[None]).mean()
    return float(max(r, 1 - r))


def chieu(p, n):
    return ">" if np.median(p) >= np.median(n) else "<"


def boot(P, N, k):
    vids = sorted({o["video"] for o in P + N}); out = []
    for _ in range(1000):
        s = rng.choice(vids, len(vids))
        pp = [o[k] for v in s for o in P if o["video"] == v and k in o]; nn = [o[k] for v in s for o in N if o["video"] == v and k in o]
        if pp and nn: out.append(auc(pp, nn))
    return (float(np.percentile(out, 2.5)), float(np.percentile(out, 97.5))) if out else (np.nan, np.nan)


def youden(p, n, c):
    xs = np.unique(np.r_[p, n]); best = (-1, None)
    for t in xs:
        tp = np.mean(np.asarray(p) > t) if c == ">" else np.mean(np.asarray(p) < t)
        fp = np.mean(np.asarray(n) > t) if c == ">" else np.mean(np.asarray(n) < t)
        if tp - fp > best[0]: best = (tp - fp, float(t))
    return best[1]


def dai(L, k):
    x = [o[k] for o in L if k in o]
    return [round(float(np.percentile(x, q)), 3) for q in (10, 50, 90)] if x else None


nhom = {"mang": [o for o in V if o["nhom"] == "mang"], "cham": [o for o in V if o["nhom"] == "cham"], "mo": [o for o in V if o["nhom"] == "mo"], "doi_chung": A}
out = {"n": {g: len(L) for g, L in nhom.items()}, "dai": {g: {k: dai(L, k) for k in DT} for g, L in nhom.items()}, "auc": {}}
for ten, P0 in (("deposit", [o for o in V if not o["mo"]]), ("cham", nhom["cham"]), ("mang", nhom["mang"])):
    R = []
    for k in DT:
        Pc = [o[k] for o in P0 if o["tap"] == "chon" and k in o]; Nc = [o[k] for o in A if o["tap"] == "chon" and k in o]
        Pk = [o for o in P0 if o["tap"] == "kiem" and k in o]; Nk = [o for o in A if o["tap"] == "kiem" and k in o]
        if not Pc or not Nc or not Pk or not Nk: continue
        c = chieu(Pc, Nc); t = youden(Pc, Nc, c)
        pk, nk = np.array([o[k] for o in Pk]), np.array([o[k] for o in Nk])
        tpr = float(np.mean(pk > t) if c == ">" else np.mean(pk < t)); fpr = float(np.mean(nk > t) if c == ">" else np.mean(nk < t))
        a = auc(pk, nk); lo, hi = boot(Pk, Nk, k)
        R.append({"chi_tieu": k, "ten": TEN[k], "chieu": c, "nguong_chon": round(t, 3), "auc_kiem": round(a, 3), "ktc": [round(lo, 3), round(hi, 3)],
                  "tpr_kiem": round(tpr, 3), "fpr_kiem": round(fpr, 3), "auc_chon": round(auc(Pc, Nc), 3)})
    out["auc"][ten] = sorted(R, key=lambda r: -r["auc_kiem"])
best = out["auc"]["deposit"][0] if out["auc"]["deposit"] else None
n_co_diem = K["n_anh"]
dat = best and n_co_diem >= 80 and best["auc_kiem"] >= 0.80 and best["ktc"][0] > 0.70
mp = best and 0.70 <= best["auc_kiem"] < 0.80
out["ket_luan"] = "ĐẠT (chờ tấm kiểm Andy ≥ 16 / 20)" if dat else ("MỘT PHẦN" if mp else "KHÔNG")
(ROOT / "runs/ALN-EXP-094" / SUB / "thong_ke.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
(HERE / f"thong_ke{HAU}.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
print("n:", out["n"], "| kết luận:", out["ket_luan"])
for ten in out["auc"]:
    print("==", ten)
    for r in out["auc"][ten][:6]: print("  ", r["ten"], r["chieu"], r["nguong_chon"], "AUC kiểm", r["auc_kiem"], r["ktc"], "TPR / FPR", r["tpr_kiem"], r["fpr_kiem"])
for g in ("mang", "cham", "doi_chung"):
    print(g, {TEN[k]: out["dai"][g][k] for k in ("dien_tich_toi_soi2", "rong_soi", "dai_soi", "dL", "C_vet", "coh", "bong_min", "do_toi_lom")})
# hình: hộp các chỉ tiêu theo nhóm
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
ks = ["dien_tich_toi_soi2", "rong_soi", "dL", "C_vet", "coh", "canh", "bong_min", "do_toi_lom"]
fig, ax = plt.subplots(2, 4, figsize=(16, 7))
mau = {"mang": "#8c564b", "cham": "#d62728", "doi_chung": "#7f7f7f"}
for a, k in zip(ax.ravel(), ks):
    data = [[o[k] for o in nhom[g] if k in o] for g in ("mang", "cham", "doi_chung")]
    b = a.boxplot(data, showfliers=False, patch_artist=True)
    for patch, g in zip(b["boxes"], ("mang", "cham", "doi_chung")): patch.set_facecolor(mau[g]); patch.set_alpha(0.55)
    a.set_xticks([1, 2, 3], [f"deposit mảng\n(n={len(data[0])})", f"deposit chấm\n(n={len(data[1])})", f"vết tối khác\n(n={len(data[2])})"], fontsize=8)
    if k == "dien_tich_toi_soi2": a.set_yscale("log")
    a.set_title(TEN[k], fontsize=10)
fig.suptitle("ALN-EXP-094 — đặc tính deposit LineVue (431 điểm Andy) so với vết tối Andy không chấm, cùng ảnh", fontsize=11)
fig.tight_layout(); fig.savefig(HERE / "figs" / f"ban_do_deposit{HAU}.png", dpi=110)
print("hình:", HERE / "figs" / f"ban_do_deposit{HAU}.png")
