"""ALN-EXP-065 — khảo sát MỌI lớp còn lại trong bộ ảnh cắt (Andy phiên 32: "chuẩn bị phần kế tiếp folder ảnh còn lại").

Andy: "mỗi lớp có đặc tính riêng" → MỖI LỚP 1 THƯỚC: cửa sổ đo = trung vị cỡ box LineVue của CHÍNH lớp đó (sợi);
khi khảo sát lớp A, MỌI nhóm (LineVue khác · nền · 7 lớp Hydro) đo bằng thước của A (cặp so công bằng). Đo TRÊN VẾT, CÙNG CỠ
33 px / sợi. Cache theo lớp: runs/ALN-EXP-065/dac_tinh_tren_vet_33px_<lop>.json. So mọi nhóm (AUC + KTC cụm) + gần nhất + hình.
Chạy: python .../khao_sat_lop.py --lop deposit welded_strand   (thêm --do_lai để đo lại). CPU, 0 USD, không train.
"""
from __future__ import annotations

import json
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np

EXP = Path(__file__).resolve().parent
ROOT = EXP.parents[1]
sys.path.insert(0, str(EXP))
sys.path.insert(0, str(ROOT / "src"))
import abrasion_khao_sat as AK  # noqa: E402
import dac_trung_scratch as DS  # noqa: E402
import nhom_andy as N  # noqa: E402
from autoline import be_rong_soi as BR  # noqa: E402

BM = N.BM
GOP = {"long_scratch": "scratch", "gouge_nick": "scratch"}       # QĐ 213 / 214
# cách đặt cửa sổ theo đặc tính lớp: abrasion = mảng SÁNG mịn · deposit = mảng TỐI · scratch / welded = chi tiết mảnh
CHON = {"abrasion": "sang", "deposit": "toi", "scratch": "chi_tiet", "welded_strand": "chi_tiet"}


def cua_so(ds, nhom):
    """Thước của lớp = trung vị ngang × dài (sợi) box LineVue của lớp đó (đo cả box, ảnh gốc)."""
    v = [x["f"] for x in ds if GOP.get(x["nhom_andy"], x["nhom_andy"]) == nhom]
    return (round(max(0.3, float(np.median([f["rong_soi"] for f in v]))), 2), round(max(0.6, float(np.median([f["dai_soi"] for f in v]))), 2))


def do_tat_ca(ds, cs, cache, chon):
    AK.HS.CUA_SO = cs
    AK.HS.CHON = chon
    kho = N._kho()
    theo = defaultdict(list)
    for x in ds:
        p = (ROOT / "data/raw/linevue" / x["anh_goc"]) if x["nguon"].startswith("EXP-045") else (kho / x["anh_goc"])
        theo[(str(p), float(x["soi_px_goc"]))].append(x)
    out = []
    for (p, s), xs in theo.items():
        for x, f in zip(xs, AK._do_anh(p, [json.loads(x["box"]) for x in xs], s)):
            if f:
                out.append({"lop": "LV " + GOP.get(x["nhom_andy"], x["nhom_andy"]), "id": x["id"], "f": f,
                            "vid": BR.khoa_video(x["anh_goc"])})
    _, mau = BM.gom_nen(BM._soi())
    soi_f = BM._soi()
    for path, box, _f in mau:
        rel = str(Path(path).relative_to(ROOT / "data/raw/linevue")).replace("\\", "/")
        f = AK._do_anh(path, [box], soi_f(rel) or BM.SOI_MAC_DINH)[0]
        if f:
            out.append({"lop": "LV nền", "id": rel, "f": f, "vid": BR.khoa_video(rel)})
    out += [x | {"id": ""} for x in AK.hydro()]
    cache.write_text(json.dumps({"cua_so_soi": list(cs), "chon": chon, "soi_px": AK.SOI, "nhom_andy": "nhom_andy_v1_20261109.csv",
                                 "muc": out}, ensure_ascii=False), encoding="utf-8")
    return out


def phan_tich(tat, lop, cs, chon):
    G = defaultdict(list)
    for x in tat:
        G[x["lop"]].append(x)
    A = G[lop]
    ket = {"lop": lop, "cua_so_soi": list(cs), "chon": chon, "so": {k: len(v) for k, v in G.items()}, "dac_tinh": {d: BM.KS._pct([x["f"][d] for x in A]) for d in N.DTS},
           "cap": {}, "gan_nhat": {}}
    tv = {k: {d: float(np.median([x["f"][d] for x in v])) for d in N.DTS} for k, v in G.items()}
    iqr = {d: (np.subtract(*np.percentile([x["f"][d] for x in tat], [75, 25])) or 1.0) for d in N.DTS}
    for k, B in G.items():
        if k == lop or len(B) < 5:
            continue
        r = DS.so_cap(A, B, N.DTS)
        ket["cap"][k] = {"top": sorted(r, key=lambda d: -r[d]["auc"])[:4], "chi_tiet": r,
                         "auc_tb": round(float(np.mean([r[d]["auc"] for d in N.DTS])), 3)}
        ket["gan_nhat"][k] = round(float(np.mean([abs(tv[lop][d] - tv[k][d]) / iqr[d] for d in N.DTS])), 3)
    ten = lop.replace(" ", "_")
    (ROOT / f"runs/ALN-EXP-065/khao_sat_{ten}.json").write_text(json.dumps(ket, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"##### {lop} (n={len(A)}) — thước {cs[0]} × {cs[1]} sợi · đặt cửa sổ: {chon}")
    print("  gần nhất:", sorted(ket["gan_nhat"].items(), key=lambda t: t[1])[:5])
    for k, v in sorted(ket["cap"].items(), key=lambda t: t[1]["auc_tb"])[:6]:
        s = " · ".join(f"{d} {v['chi_tiet'][d]['tv_scratch']}/{v['chi_tiet'][d]['tv_kia']} AUC {v['chi_tiet'][d]['auc']} {v['chi_tiet'][d]['ket_luan']}" for d in v["top"][:3])
        print(f"  vs {k} (n={len(G[k])}, AUC TB {v['auc_tb']}): {s}")
    _ve(G, lop, ten, cs, chon)
    return ket


def _ve(G, lop, ten, cs, chon):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    thu = [lop] + [k for k in sorted(G) if k != lop and len(G[k]) >= 5]
    dts = ["bong_min", "chenh_sang", "coh", "canh", "do_toi_lom", "do_nham", "khoi_toi", "bao_hoa"]
    fig, axs = plt.subplots(2, 4, figsize=(22, 9))
    for ax, d in zip(axs.ravel(), dts):
        ax.boxplot([[x["f"][d] for x in G[k]] for k in thu], showfliers=False)
        ax.set_xticks(range(1, len(thu) + 1), [f"{k}\n{len(G[k])}" for k in thu], rotation=60, fontsize=7)
        ax.axhline(np.median([x["f"][d] for x in G[lop]]), color="orange", ls="--", lw=1)
        ax.set_title(d, fontsize=9)
        ax.grid(alpha=.3)
    fig.suptitle(f"{lop} (cam đứt = trung vị) vs nhóm LineVue khác · nền · 7 lớp Hydro — TRÊN VẾT, THƯỚC RIÊNG {cs[0]} × {cs[1]} sợi, đặt tại chỗ {chon}, CÙNG CỠ 33 px / sợi", fontsize=11)
    fig.tight_layout()
    fig.savefig(EXP / "figs" / f"khao_sat_{ten}.png", dpi=100)


def main():
    i = sys.argv.index("--lop") if "--lop" in sys.argv else None
    lops = [a for a in sys.argv[i + 1:] if not a.startswith("--")] if i is not None else ["abrasion", "deposit", "welded_strand"]
    dong, _ = N.khoa()
    ds = N.do(dong)
    for l in lops:
        nhom = GOP.get(l, l)
        cs = cua_so(ds, nhom)
        chon = CHON.get(nhom, "chi_tiet")
        cache = ROOT / f"runs/ALN-EXP-065/dac_tinh_tren_vet_33px_{nhom}.json"
        tat = do_tat_ca(ds, cs, cache, chon) if ("--do_lai" in sys.argv or not cache.exists()) else json.loads(cache.read_text(encoding="utf-8"))["muc"]
        phan_tich(tat, "LV " + nhom, cs, chon)


if __name__ == "__main__":
    main()
