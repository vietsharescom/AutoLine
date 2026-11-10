"""ALN-224 (Andy phiên 33: "khi nào là nhận biết deposit và khi nào là cảnh báo — ngưỡng phân biệt rõ ràng giữa hai loại").
So DEPOSIT LineVue (29 box Andy xếp nhóm deposit, nhom_andy_v1) với MỐC / BỤI ĐEN (21 vết Andy chấm mốc đen, tấm kiểm kho_ve)
bằng cùng cách đo pixel v3 (ứng viên z ≥ 2,0, mask dải cáp). Đơn vị theo sợi để so ảnh khác cỡ.
Mỗi deposit box → vết TỐI lớn nhất trong box (+ tổng px tối trong box). Mỗi mốc → chính vết Andy chấm.
Đặc trưng: tỉ lệ tương phản · diện tích (sợi²) · dài (sợi) · rộng (sợi) · cách mép (sợi) · |z|.
V0: 2 nguồn khác nhau (RPT-030 v3 vs tấm kiểm, phần lớn Q4) → chỉ gợi ý ngưỡng, chưa khoá. CPU, 0 USD.
Ra: runs/ALN-EXP-065/deposit_vs_moc.json + figs/kho_ve/deposit_vs_moc.png
"""
import json
import sys
from pathlib import Path

import numpy as np
from scipy import ndimage as ndi

EXP = Path(__file__).resolve().parent
ROOT = EXP.parents[1]
sys.path.insert(0, str(EXP))
sys.path.insert(0, str(ROOT / "src"))
import nen_theo_soi_v3 as V3  # noqa: E402
import nhom_andy as N  # noqa: E402

OUT = ROOT / "runs/ALN-EXP-065"
DT = ["tl", "dien_tich_soi2", "dai_soi", "rong_soi", "mep_soi", "z_abs"]


def dac(v, soi, dmep):
    x, y, w, h = v["x"]
    return {"tl": v["ti_le_tuong_phan"], "dien_tich_soi2": v["so_px"] / soi ** 2, "dai_soi": max(w, h) / soi,
            "rong_soi": min(w, h) / soi, "mep_soi": float(dmep[y:y + h, x:x + w].min()) / soi, "z_abs": abs(v["z_tb"])}


def auc(p, n):
    p, n = np.asarray(p, float), np.asarray(n, float)
    return round(float(((p[:, None] > n[None, :]).mean() + 0.5 * (p[:, None] == n[None, :]).mean())), 3)


def youden(p, n):
    vs = sorted(set(p) | set(n))
    best = (None, -1)
    for t in vs:
        j = np.mean(np.asarray(p) >= t) - np.mean(np.asarray(n) >= t)
        if j > best[1]:
            best = (t, j)
    return round(float(best[0]), 3), round(float(best[1]), 3), round(float(np.mean(np.asarray(p) >= best[0])), 3), round(float(np.mean(np.asarray(n) >= best[0])), 3)


def main():
    V3.K = 2.0
    dep = []
    for r in [x for x in N.khoa()[0] if x["nhom_andy"] == "deposit"]:
        box = json.loads(r["box"])
        soi = float(r["soi_px_goc"])
        mk = V3.mask_cap(r["anh_goc"])
        if mk is None:
            continue
        k = V3.do("dep_" + r["id"], {"path": r["anh_goc"], "box": box, "soi": soi}, mask=mk, out=OUT / "deposit_vs_moc_px", ve_hinh=False)
        if not k:
            continue
        dmep = ndi.distance_transform_edt(mk)
        x0, y0, w0, h0 = box
        toi = [v for v in k["vet"] if v["loai"] == "toi" and x0 <= v["tam_xy"][0] <= x0 + w0 and y0 <= v["tam_xy"][1] <= y0 + h0]
        if not toi:
            dep.append({"id": r["id"], "co_vet": False})
            continue
        v = max(toi, key=lambda u: u["so_px"])
        dep.append({"id": r["id"], "co_vet": True, **dac(v, soi, dmep),
                    "tong_toi_soi2": sum(u["so_px"] for u in toi) / soi ** 2, "so_vet_toi": len(toi)})
        print(r["id"], {kk: round(vv, 2) for kk, vv in dep[-1].items() if isinstance(vv, float)}, flush=True)
    g = json.loads((OUT / "kho_ve_do/ghep.json").read_text(encoding="utf-8"))["o"]
    khoa = {v["o"]: v for v in json.loads((OUT / "kho_ve_do/khoa_tam_kiem.json").read_text(encoding="utf-8"))}
    moc = []
    for r in g:
        if r["loai"] != "moc_den" or r["vet"] != "toi":
            continue
        v = khoa[r["o"]]
        soi = float(v["soi_px"])
        mk = V3.mask_cap(v["anh"])
        moc.append({"o": r["o"], **dac(v, soi, ndi.distance_transform_edt(mk))})
    d = [x for x in dep if x.get("co_vet")]
    ket = {"n_deposit": len(dep), "n_deposit_co_vet": len(d), "n_moc": len(moc), "auc_deposit_gt_moc": {}, "youden": {},
           "trung_vi": {"deposit": {t: round(float(np.median([x[t] for x in d])), 3) for t in DT},
                        "moc": {t: round(float(np.median([x[t] for x in moc])), 3) for t in DT}}}
    for t in DT:
        a = auc([x[t] for x in d], [x[t] for x in moc])
        ket["auc_deposit_gt_moc"][t] = a
        p, n = ([x[t] for x in d], [x[t] for x in moc]) if a >= 0.5 else ([-x[t] for x in d], [-x[t] for x in moc])
        y = youden(p, n)
        ket["youden"][t] = {"nguong": abs(y[0]), "chieu": "deposit ≥" if a >= 0.5 else "deposit ≤", "J": y[1],
                            "deposit_qua": y[2], "moc_qua": y[3]}
    ket["deposit"], ket["moc"] = dep, moc
    (OUT / "deposit_vs_moc.json").write_text(json.dumps(ket, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps({k: v for k, v in ket.items() if k not in ("deposit", "moc")}, ensure_ascii=False, indent=1))
    ve(d, moc, ket)


def ve(d, moc, ket):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    fig, ax = plt.subplots(1, 2, figsize=(13, 5.5))
    for L, c, n in ((d, "tab:brown", f"deposit LineVue ({len(d)})"), (moc, "tab:gray", f"mốc / bụi đen ({len(moc)})")):
        ax[0].scatter([x["dien_tich_soi2"] for x in L], [x["tl"] for x in L], color=c, label=n, s=45)
        ax[1].scatter([x["rong_soi"] for x in L], [x["dai_soi"] for x in L], color=c, label=n, s=45)
    y = ket["youden"]["dien_tich_soi2"]
    ax[0].axvline(y["nguong"], ls=":", color="k")
    ax[0].axhline(0.30, ls=":", color="tab:red")
    ax[0].set_xscale("log"); ax[0].set_xlabel("diện tích vết tối lớn nhất (sợi², thang log)"); ax[0].set_ylabel("tỉ lệ tương phản")
    ax[0].set_title(f"Diện tích ↔ tương phản · đường chấm đen = ngưỡng diện tích {y['nguong']:.3f} sợi² (AUC {ket['auc_deposit_gt_moc']['dien_tich_soi2']})\nđường chấm đỏ = ngưỡng thấy rõ 0,30", fontsize=9)
    ax[1].set_xlabel("rộng (sợi)"); ax[1].set_ylabel("dài (sợi)")
    ax[1].set_title(f"Rộng ↔ dài · AUC rộng {ket['auc_deposit_gt_moc']['rong_soi']} · dài {ket['auc_deposit_gt_moc']['dai_soi']}", fontsize=9)
    for a in ax:
        a.legend(fontsize=8)
    fig.suptitle("Deposit (lớp Hydro, đo trên LineVue) ↔ mốc / bụi đen (cảnh báo) — đo pixel v3, V0", fontsize=11)
    fig.tight_layout()
    fig.savefig(EXP / "figs/kho_ve/deposit_vs_moc.png", dpi=100)


if __name__ == "__main__":
    main()
