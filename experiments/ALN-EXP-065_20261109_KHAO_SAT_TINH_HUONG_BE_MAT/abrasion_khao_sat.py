"""ALN-EXP-065 — ABRASION LineVue có đặc tính gì; khác crushed / scratch / nền thế nào; giống lớp Hydro nào (Andy phiên 32).

Đo TRÊN VẾT (cửa sổ 1 × 2 sợi tại chỗ chi tiết mảnh mạnh nhất trong box; box nhỏ hơn → cả box), CÙNG CỠ 33 px / sợi
(LineVue thu nhỏ). Nhóm: LineVue abrasion (nhóm Andy 09/11) · LineVue scratch gộp (QĐ 213) · nền LineVue (cửa sổ pilot) ·
Hydro 7 lớp chuyên gia (ALN-DS-002 cable_1|2|3.json). AUC + KTC bootstrap cụm video / cụm Hydro. CPU, 0 USD, không train.
"""
from __future__ import annotations

import json
import re
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np
from PIL import Image

EXP = Path(__file__).resolve().parent
ROOT = EXP.parents[1]
sys.path.insert(0, str(EXP))
sys.path.insert(0, str(ROOT / "src"))
import dac_trung_scratch as DS  # noqa: E402
import hydro_scratch as HS  # noqa: E402
import nhom_andy as N  # noqa: E402
from autoline import be_rong_soi as BR  # noqa: E402

BM = N.BM
HS.CUA_SO = (1.0, 2.0)       # abrasion là mảng → cửa sổ 1 × 2 sợi cho MỌI nhóm (cùng thước)
SOI = HS.HY_SOI              # 33 px / sợi


def _do_anh(p, boxes, soi_goc):
    im = Image.open(p).convert("RGB")
    k = SOI / soi_goc
    if abs(k - 1) > 1e-3:
        im = im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS)
    rgb, g = np.asarray(im), np.asarray(im.convert("L"), np.float32)
    return [HS.tren_vet(g, rgb, tuple(v * k for v in b), SOI) for b in boxes]


def linevue(ds):
    kho = N._kho()
    nhom = {"abrasion": "LV abrasion", "long_scratch": "LV scratch", "gouge_nick": "LV scratch"}
    theo = defaultdict(list)
    for x in ds:
        if x["nhom_andy"] in nhom:
            p = (ROOT / "data/raw/linevue" / x["anh_goc"]) if x["nguon"].startswith("EXP-045") else (kho / x["anh_goc"])
            theo[(p, float(x["soi_px_goc"]))].append(x)
    out = []
    for (p, s), xs in theo.items():
        for x, f in zip(xs, _do_anh(p, [json.loads(x["box"]) for x in xs], s)):
            if f:
                out.append({"lop": nhom[x["nhom_andy"]], "f": f, "vid": BR.khoa_video(x["anh_goc"])})
    _, mau = BM.gom_nen(BM._soi())
    soi_f = BM._soi()
    for path, box, _f in mau:
        rel = str(Path(path).relative_to(ROOT / "data/raw/linevue")).replace("\\", "/")
        f = _do_anh(path, [box], soi_f(rel) or BM.SOI_MAC_DINH)[0]
        if f:
            out.append({"lop": "LV nền", "f": f, "vid": BR.khoa_video(rel)})
    return out


def hydro():
    out = []
    for cap in (1, 2, 3):
        d = json.loads((HS.HY / f"cable_{cap}.json").read_text(encoding="utf-8"))
        cat = {c["id"]: c["name"] for c in d["categories"]}
        im = {i["id"]: i for i in d["images"]}
        theo = defaultdict(list)
        for a in d["annotations"]:
            theo[a["image_id"]].append((cat[a["category_id"]], a["bbox"]))
        for iid, bs in theo.items():
            fn = im[iid]["file_name"]
            m = re.search(r"(C\d+_A\d+)", fn)
            cum = m.group(1) if m else str(Path(fn).parent)
            for (lop, _), f in zip(bs, _do_anh(HS.HY / fn, [b for _, b in bs], SOI)):
                if f:
                    out.append({"lop": "HY " + lop, "f": f, "vid": cum})
        print("hydro cable", cap, "xong", flush=True)
    return out


def main():
    dong, _ = N.khoa()
    ds = N.do(dong)
    tat = linevue(ds) + hydro()
    G = defaultdict(list)
    for x in tat:
        G[x["lop"]].append(x)
    A = G["LV abrasion"]
    ket = {"so": {k: len(v) for k, v in G.items()},
           "abrasion": {d: BM.KS._pct([x["f"][d] for x in A]) for d in N.DTS},
           "trung_vi": {k: {d: round(float(np.median([x["f"][d] for x in v])), 3) for d in N.DTS} for k, v in G.items()},
           "cap": {}, "gan_nhat": {}}
    iqr = {d: (np.subtract(*np.percentile([x["f"][d] for x in tat], [75, 25])) or 1.0) for d in N.DTS}
    for k in G:
        if k == "LV abrasion":
            continue
        r = DS.so_cap(A, G[k], N.DTS)
        ket["cap"][k] = {"top": sorted(r, key=lambda d: -r[d]["auc"])[:4], "chi_tiet": r,
                         "auc_tb": round(float(np.mean([r[d]["auc"] for d in N.DTS])), 3)}
        ket["gan_nhat"][k] = round(float(np.mean([abs(ket["trung_vi"]["LV abrasion"][d] - ket["trung_vi"][k][d]) / iqr[d] for d in N.DTS])), 3)
    (ROOT / "runs/ALN-EXP-065/abrasion_khao_sat.json").write_text(json.dumps(ket, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(ket["so"], ensure_ascii=False))
    print("GẦN NHẤT (khoảng cách trung vị chuẩn hoá, nhỏ = giống):", sorted(ket["gan_nhat"].items(), key=lambda t: t[1]))
    for k, v in sorted(ket["cap"].items(), key=lambda t: t[1]["auc_tb"]):
        s = " · ".join(f"{d} {v['chi_tiet'][d]['huong'].replace('scratch', 'abr')} {v['chi_tiet'][d]['tv_scratch']}/{v['chi_tiet'][d]['tv_kia']} AUC {v['chi_tiet'][d]['auc']} {v['chi_tiet'][d]['ket_luan']}" for d in v["top"][:3])
        print(f"== vs {k} (n={len(G[k])}, AUC TB {v['auc_tb']}): {s}")
    _ve(G, ket)


def _ve(G, ket):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    thu = ["LV abrasion", "LV nền", "LV scratch"] + sorted(k for k in G if k.startswith("HY"))
    chon = ["bong_min", "chenh_sang", "coh", "canh", "do_toi_lom", "do_nham", "khoi_toi", "tuong_phan"]
    fig, axs = plt.subplots(2, 4, figsize=(22, 9))
    for ax, d in zip(axs.ravel(), chon):
        ax.boxplot([[x["f"][d] for x in G[k]] for k in thu], showfliers=False)
        ax.set_xticks(range(1, len(thu) + 1), [f"{k}\n{len(G[k])}" for k in thu], rotation=60, fontsize=7)
        ax.axhline(np.median([x["f"][d] for x in G["LV abrasion"]]), color="orange", ls="--", lw=1)
        ax.set_title(d, fontsize=9)
        ax.grid(alpha=.3)
    fig.suptitle("ABRASION LineVue (cam đứt = trung vị) vs nền · scratch LineVue · 7 lớp Hydro — đo TRÊN VẾT (cửa sổ 1 × 2 sợi), CÙNG CỠ 33 px / sợi", fontsize=11)
    fig.tight_layout()
    fig.savefig(EXP / "figs" / "abrasion_khao_sat.png", dpi=100)


if __name__ == "__main__":
    main()
