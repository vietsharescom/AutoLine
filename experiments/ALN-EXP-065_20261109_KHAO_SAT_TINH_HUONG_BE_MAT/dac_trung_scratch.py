"""ALN-EXP-065 — đặc trưng nhóm SCRATCH sau QĐ 213 (long scratch + gouge gộp) → yêu cầu kỹ thuật.

So nhóm scratch gộp với: NỀN sạch (cửa sổ pilot, REF-018 gom_nen) · abrasion · deposit · welded (nhóm Andy 09/11).
Mỗi cặp × 16 đặc tính: AUC + KTC 95 % bootstrap 2.000 cụm video; tiêu chí EXP-065 §5. Hình học bỏ khi so nền
(cửa sổ nền cỡ cố định). Thêm thuộc tính độ dài (ngắn / vừa / dài). CPU, 0 USD.
"""
from __future__ import annotations

import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

EXP = Path(__file__).resolve().parent
ROOT = EXP.parents[1]
sys.path.insert(0, str(EXP))
sys.path.insert(0, str(ROOT / "src"))
import nhom_andy as N  # noqa: E402
from autoline import be_rong_soi as BR  # noqa: E402

BM = N.BM
HH = ["rong_soi", "dai_soi", "dai_tren_rong"]
RNG = np.random.default_rng(20261109)


def _kl(m, lo):
    return "TACH" if m >= .85 and lo >= .75 else ("MOT PHAN" if m >= .70 else "KHONG TACH")


def so_cap(A, B, dts):
    va, vb = defaultdict(list), defaultdict(list)
    for x in A:
        va[x["vid"]].append(x["f"])
    for x in B:
        vb[x["vid"]].append(x["f"])
    ka, kb = list(va), list(vb)
    out = {}
    for d in dts:
        a = N.TC.auc([x["f"][d] for x in A], [x["f"][d] for x in B])
        m, sg = max(a, 1 - a), (1 if a >= .5 else -1)
        bs = []
        for _ in range(2000):
            p = [f[d] for v in RNG.choice(ka, len(ka)) for f in va[v]]
            q = [f[d] for v in RNG.choice(kb, len(kb)) for f in vb[v]]
            b = N.TC.auc(p, q)
            bs.append(b if sg > 0 else 1 - b)
        lo, hi = np.percentile(bs, [2.5, 97.5])
        out[d] = {"auc": round(m, 3), "ktc": [round(float(lo), 3), round(float(hi), 3)], "ket_luan": _kl(m, lo),
                  "huong": "scratch CAO hơn" if sg > 0 else "scratch THẤP hơn",
                  "tv_scratch": round(float(np.median([x["f"][d] for x in A])), 3),
                  "tv_kia": round(float(np.median([x["f"][d] for x in B])), 3)}
    return out


def main():
    dong, _ = N.khoa()
    ds = N.do(dong)
    for x in ds:
        x["vid"] = BR.khoa_video(x["anh_goc"])
    sc = [x for x in ds if x["nhom_andy"] in ("long_scratch", "gouge_nick")]
    nen_f, nen_mau = BM.gom_nen(BM._soi())
    nen = [{"f": f, "vid": BR.khoa_video(str(Path(m[0]).relative_to(ROOT / "data/raw/linevue")).replace("\\", "/"))}
           for f, m in zip(nen_f, nen_mau)]
    doi = {"nen": (nen, [d for d in N.DTS if d not in HH])}
    for k in ("abrasion", "deposit", "welded_strand"):
        doi[k] = ([x for x in ds if x["nhom_andy"] == k], N.DTS)
    ket = {"so": {"scratch_gop": len(sc), "tu_long": sum(x["nhom_andy"] == "long_scratch" for x in sc),
                  "tu_gouge": sum(x["nhom_andy"] == "gouge_nick" for x in sc), "video": len({x["vid"] for x in sc})},
           "dai_tinh": BM.KS._pct([x["f"]["dai_soi"] for x in sc]),
           "thuoc_tinh_do_dai": dict(Counter("ngan < 1 soi" if x["f"]["dai_soi"] < 1 else ("vua 1-3 soi" if x["f"]["dai_soi"] <= 3 else "dai > 3 soi") for x in sc)),
           "scratch": {d: BM.KS._pct([x["f"][d] for x in sc]) for d in N.DTS}, "cap": {}}
    for k, (B, dts) in doi.items():
        ket["so"][k] = len(B)
        r = so_cap(sc, B, dts)
        ket["cap"][k] = {"top": sorted(r, key=lambda d: -r[d]["auc"])[:4], "chi_tiet": r}
    (ROOT / "runs/ALN-EXP-065/dac_trung_scratch.json").write_text(json.dumps(ket, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps({k: ket[k] for k in ("so", "dai_tinh", "thuoc_tinh_do_dai")}, ensure_ascii=False))
    for k, v in ket["cap"].items():
        print("== scratch vs", k)
        for d in v["top"]:
            z = v["chi_tiet"][d]
            print(f"   {d:13s} {z['huong']:16s} tv {z['tv_scratch']} vs {z['tv_kia']} | AUC {z['auc']} {z['ktc']} {z['ket_luan']}")
    _ve(ket)


def _ve(ket):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    ks = list(ket["cap"])
    dts = N.DTS
    M = np.array([[ket["cap"][k]["chi_tiet"].get(d, {}).get("auc", np.nan) for k in ks] for d in dts])
    fig, ax = plt.subplots(figsize=(7.5, 8))
    im = ax.imshow(M, cmap="Greens", vmin=.5, vmax=1)
    for i, d in enumerate(dts):
        for j, k in enumerate(ks):
            z = ket["cap"][k]["chi_tiet"].get(d)
            if z:
                ax.text(j, i, f"{z['auc']:.2f}\n{'TÁCH' if z['ket_luan'] == 'TACH' else ('1 phần' if z['ket_luan'] == 'MOT PHAN' else '')}",
                        ha="center", va="center", fontsize=7)
            else:
                ax.text(j, i, "—", ha="center", va="center", fontsize=7)
    ax.set_xticks(range(len(ks)), [f"vs {k}\n(n={ket['so'][k]})" for k in ks], fontsize=8)
    ax.set_yticks(range(len(dts)), dts, fontsize=8)
    fig.colorbar(im, fraction=.04, label="AUC (0,5 = không tách)")
    ax.set_title(f"Scratch gộp (QĐ 213, n={ket['so']['scratch_gop']}) — đặc tính nào nhận ra scratch\nKTC cụm video; '—' = hình học bỏ khi so nền", fontsize=9)
    fig.tight_layout()
    fig.savefig(EXP / "figs" / "dac_trung_scratch.png", dpi=110)


if __name__ == "__main__":
    main()
