"""ALN-230 / QĐ 220 (Andy phiên 33: "xem lại data có gì đặc trưng thì bổ sung vào đặc trưng cho đúng ngưỡng").
Đo lại WELDED ↔ DEPOSIT theo định nghĩa mới (welded = kim loại CHẢY; overheat chưa chảy = deposit) và nhóm LineVue v2.

Nhóm: HY_W welded Hydro · HY_D deposit Hydro (≤ 3 box / vết anomaly_id, seed cố định, sợi 33 px)
      LV_W welded LineVue v2 (4) · LV_Dg deposit LineVue gốc (29, v1) · LV_Do deposit LineVue overheat (32, chuyển từ welded ở v2)
Đặc trưng: 16 chỉ số bề mặt REF-018 (dac_tinh_be_mat.do_vung, cả box) + màu Lab chênh nền (deposit_mau.do).
Dấu hiệu "chảy" kỳ vọng: phá vân (coh thấp) · tối lõm · nhám / nhiều cạnh · khối liền.
V0 — LV_W chỉ 4 box → chỉ mô tả; ngưỡng đặt trên HY_W ↔ HY_D (đủ mẫu) rồi xem LineVue rơi phía nào. CPU, 0 USD.
Ra: runs/ALN-EXP-065/welded_deposit_v2.json + figs/welded_deposit_v2.png
"""
import ast
import csv
import json
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np

EXP = Path(__file__).resolve().parent
ROOT = EXP.parents[1]
sys.path.insert(0, str(EXP))
sys.path.insert(0, str(ROOT / "docs/records/references/ALN-REF-018"))
import dac_tinh_be_mat as BM  # noqa: E402
import deposit_mau as DM  # noqa: E402

HY = ROOT / "data/raw/cableinspect_ad"
LV = ROOT / "data/raw/linevue"
DT = BM.CU + list(BM.MOI) + ["dL", "C_vet", "da", "db"]


def dac(path, box, soi):
    g, rgb = BM._nap(path)
    f = BM.do_vung(g, rgb, tuple(box), soi)
    if not f:
        return None
    m = DM.do(path, box, soi) or {}
    return f | {k: m.get(k, np.nan) for k in ("dL", "C_vet", "da", "db")}


def hydro(lop, rng):
    out = []
    for cap in (1, 2, 3):
        d = json.loads((HY / f"cable_{cap}.json").read_text(encoding="utf-8"))
        cat = {c["id"]: c["name"] for c in d["categories"]}
        im = {i["id"]: i["file_name"] for i in d["images"]}
        theo = defaultdict(list)
        for a in d["annotations"]:
            if cat[a["category_id"]] == lop:
                at = a["attributes"] if isinstance(a["attributes"], dict) else ast.literal_eval(a["attributes"])
                b = a["bbox"] if isinstance(a["bbox"], list) else ast.literal_eval(a["bbox"])
                theo[f"C{cap}:{at['anomaly_id']}"].append((im[a["image_id"]], [float(v) for v in b]))
        for vet, L in theo.items():
            for i in rng.permutation(len(L))[:3]:
                f = dac(HY / L[i][0], L[i][1], 33.0)
                if f:
                    out.append(f | {"vet": vet})
    return out


def auc(p, n):
    p = np.asarray([x for x in p if np.isfinite(x)], float)
    n = np.asarray([x for x in n if np.isfinite(x)], float)
    if len(p) == 0 or len(n) == 0:
        return None
    return round(float(((p[:, None] > n[None, :]).mean() + 0.5 * (p[:, None] == n[None, :]).mean())), 3)


def youden(p, n):
    p, n = np.asarray(p, float), np.asarray(n, float)
    best = (None, -1.0)
    for t in np.unique(np.r_[p, n]):
        j = (p >= t).mean() - (n >= t).mean()
        if j > best[1]:
            best = (float(t), float(j))
    return best


def main():
    rng = np.random.default_rng(20261110)
    G = {"HY_W": hydro("welded strand", rng), "HY_D": hydro("deposit", rng), "LV_W": [], "LV_Dg": [], "LV_Do": []}
    with open(EXP / "nhom_andy_v2_20261110.csv", encoding="utf-8-sig") as f:
        for r in csv.DictReader(f):
            n = r["nhom_andy"]
            k = "LV_W" if n == "welded_strand" else ("LV_Do" if (n == "deposit" and r["nhom_andy_v1"] == "welded_strand") else
                                                    ("LV_Dg" if n == "deposit" else None))
            if not k:
                continue
            x = dac(LV / r["anh_goc"], json.loads(r["box"]), float(r["soi_px_goc"]))
            if x:
                G[k].append(x | {"id": r["id"]})
    ket = {"n": {k: len(v) for k, v in G.items()},
           "trung_vi": {k: {d: (round(float(np.nanmedian([x[d] for x in v])), 3) if v else None) for d in DT} for k, v in G.items()}}
    cap = {"HY_W>HY_D": ("HY_W", "HY_D"), "LV_W>LV_D": ("LV_W", None), "LV_Do>LV_Dg": ("LV_Do", "LV_Dg"),
           "LV_Do>HY_D": ("LV_Do", "HY_D"), "LV_Do>HY_W": ("LV_Do", "HY_W")}
    ket["auc"] = {}
    for ten, (a, b) in cap.items():
        B = G["LV_Dg"] + G["LV_Do"] if b is None else G[b]
        ket["auc"][ten] = {d: auc([x[d] for x in G[a]], [x[d] for x in B]) for d in DT}
    # ngưỡng chảy trên Hydro (đủ mẫu): 4 đặc trưng tách tốt nhất
    top = sorted(((abs(v - 0.5), d, v) for d, v in ket["auc"]["HY_W>HY_D"].items() if v is not None), reverse=True)[:5]
    ket["nguong_hydro"] = {}
    for _, d, v in top:
        p, n = [x[d] for x in G["HY_W"]], [x[d] for x in G["HY_D"]]
        if v < 0.5:
            p, n = [-x for x in p], [-x for x in n]
        t, j = youden(p, n)
        thr = t if v >= 0.5 else -t
        # LineVue: tỉ lệ rơi phía "welded"
        ph = (lambda L: round(float(np.mean([(x[d] >= thr) if v >= 0.5 else (x[d] <= thr) for x in L])), 3) if L else None)
        ket["nguong_hydro"][d] = {"auc": v, "nguong": round(thr, 3), "chieu": "welded ≥" if v >= 0.5 else "welded ≤", "J": round(j, 3),
                                  "phia_welded": {k: ph(G[k]) for k in G}}
    ket["lv_w_tung_anh"] = [{"id": x["id"], **{d: round(float(x[d]), 3) for d in ("coh", "do_toi_lom", "canh", "do_nham", "khoi_toi", "dL", "C_vet")}} for x in G["LV_W"]]
    (ROOT / "runs/ALN-EXP-065/welded_deposit_v2.json").write_text(json.dumps(ket, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(ket, ensure_ascii=False, indent=1))
    ve(G, ket, [d for _, d, _ in top[:2]])


def ve(G, ket, d2):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    mau = {"HY_W": ("tab:red", "welded Hydro", 0.35), "HY_D": ("tab:blue", "deposit Hydro", 0.35),
           "LV_W": ("darkred", "welded LineVue (4)", 1.0), "LV_Dg": ("tab:brown", "deposit LineVue gốc", 0.9),
           "LV_Do": ("orange", "deposit LineVue overheat (từ welded v1)", 0.9)}
    fig, ax = plt.subplots(1, 2, figsize=(14, 6))
    a, b = d2
    for k, L in G.items():
        c, t, al = mau[k]
        mk = "*" if k == "LV_W" else "o"
        ax[0].scatter([x[a] for x in L], [x[b] for x in L], color=c, alpha=al, s=110 if k == "LV_W" else 25, marker=mk, label=f"{t} ({len(L)})")
        ax[1].scatter([x["dL"] for x in L], [x["C_vet"] for x in L], color=c, alpha=al, s=110 if k == "LV_W" else 25, marker=mk, label=t)
    for d, ax_set in ((a, ax[0].axvline), (b, ax[0].axhline)):
        ax_set(ket["nguong_hydro"][d]["nguong"], ls=":", color="k")
    ax[0].set_xlabel(a); ax[0].set_ylabel(b)
    ax[0].set_title(f"2 đặc trưng tách welded ↔ deposit Hydro tốt nhất (AUC {ket['nguong_hydro'][a]['auc']} · {ket['nguong_hydro'][b]['auc']})\nđường chấm = ngưỡng Youden Hydro", fontsize=9)
    ax[1].set_xlabel("ΔL* so nền"); ax[1].set_ylabel("độ màu C*"); ax[1].set_title("Màu vùng tối", fontsize=9)
    ax[0].legend(fontsize=7)
    fig.suptitle("QĐ 220 — welded (kim loại chảy) ↔ deposit (kể cả overheat chưa chảy): Hydro + LineVue v2 (V0)", fontsize=11)
    fig.tight_layout()
    fig.savefig(EXP / "figs/welded_deposit_v2.png", dpi=100)


if __name__ == "__main__":
    main()
