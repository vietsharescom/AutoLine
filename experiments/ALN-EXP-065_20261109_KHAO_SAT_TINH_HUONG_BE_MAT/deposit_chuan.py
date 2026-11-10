"""ALN-EXP-065 — DEPOSIT bài bản: chuẩn riêng + kiểm 2 tiêu chuẩn mức Hydro (Andy phiên 32).

Andy: "deposit cũng làm tương tự bài bản có số liệu và đo chuẩn riêng. lưu ý hydro còn có tiêu chuẩn chiều cao … đọc lại".
- S1 Hydro (REF-015 §3.5, HYDRO_SOURCE): light = deposit NHỎ hơn bề rộng 1 sợi · important = LỚN hơn 1 sợi.
- H-05 (Andy, QĐ 74, HYPOTHESIS): mức theo ĐỘ CAO / NHÔ (nhô cao → important · phẳng / loang → light), theo đa số khung.
Dữ liệu: Hydro ALN-DS-002 data/raw/cableinspect_ad/cable_1|2|3.json lớp deposit (attributes.gradation · anomaly_id · rotation),
sợi 33 px · LineVue ALN-DS-003 deposit nhóm Andy (nhom_andy_v1_20261109.csv). Đo CẢ BOX (deposit lấp box) bằng 16 chỉ số REF-018
+ cỡ box theo sợi. AUC light ↔ important, KTC bootstrap 2.000 theo VẾT (anomaly_id); mức vết = đa số khung.
Tấm kiểm: figs/tam_kiem_deposit_hydro.png (light / important) · figs/tam_kiem_deposit_lv.png. CPU, 0 USD, không train.
"""
from __future__ import annotations

import ast
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

EXP = Path(__file__).resolve().parent
ROOT = EXP.parents[1]
sys.path.insert(0, str(EXP))
import nhom_andy as N  # noqa: E402

BM = N.BM
HY = ROOT / "data/raw/cableinspect_ad"
SOI = 33.0
RNG = np.random.default_rng(20261109)
CAO = ["do_toi_lom", "chenh_sang", "khoi_toi", "canh", "tuong_phan", "bao_hoa", "do_nham", "bong_min", "do_sang_noi"]  # thay "độ cao"


def hydro():
    out = []
    for cap in (1, 2, 3):
        d = json.loads((HY / f"cable_{cap}.json").read_text(encoding="utf-8"))
        cat = {c["id"]: c["name"] for c in d["categories"]}
        im = {i["id"]: i for i in d["images"]}
        theo = defaultdict(list)
        for a in d["annotations"]:
            if cat[a["category_id"]] == "deposit":
                at = a["attributes"] if isinstance(a["attributes"], dict) else ast.literal_eval(a["attributes"])
                theo[a["image_id"]].append((a["bbox"], at))
        for iid, bs in theo.items():
            fn = im[iid]["file_name"]
            g, rgb = BM._nap(HY / fn)
            for b, at in bs:
                b = [float(v) for v in (b if isinstance(b, list) else ast.literal_eval(b))]
                f = BM.do_vung(g, rgb, tuple(b), SOI)
                if f:
                    out.append({"f": f | {"canh_ngan_soi": min(b[2], b[3]) / SOI, "canh_dai_soi": max(b[2], b[3]) / SOI},
                                "muc": at["gradation"], "vet": f"C{cap}:{at['anomaly_id']}", "xoay": float(at.get("rotation", 0)),
                                "anh": fn, "box": b})
    return out


def lv():
    dong, _ = N.khoa()
    ds = N.do(dong)
    return [{"f": x["f"] | {"canh_ngan_soi": min(x["f"]["rong_soi"], x["f"]["dai_soi"]), "canh_dai_soi": max(x["f"]["rong_soi"], x["f"]["dai_soi"])},
             "id": x["id"], "x": x} for x in ds if x["nhom_andy"] == "deposit"]


def auc_vet(L, I, d):
    """AUC important > light; KTC bootstrap theo vết."""
    vl, vi = defaultdict(list), defaultdict(list)
    for x in L:
        vl[x["vet"]].append(x["f"][d])
    for x in I:
        vi[x["vet"]].append(x["f"][d])
    a = N.TC.auc([v for z in vi.values() for v in z], [v for z in vl.values() for v in z])
    kl, ki = list(vl), list(vi)
    bs = [N.TC.auc([v for k in RNG.choice(ki, len(ki)) for v in vi[k]], [v for k in RNG.choice(kl, len(kl)) for v in vl[k]]) for _ in range(2000)]
    lo, hi = np.percentile(bs, [2.5, 97.5])
    return round(a, 3), [round(float(lo), 3), round(float(hi), 3)]


def main():
    hy = hydro()
    # mức của VẾT = đa số khung (H-05); khung lệch mức vết = "đổi theo khung"
    theo_vet = defaultdict(list)
    for x in hy:
        theo_vet[x["vet"]].append(x["muc"])
    muc_vet = {v: Counter(m).most_common(1)[0][0] for v, m in theo_vet.items()}
    lech = sum(x["muc"] != muc_vet[x["vet"]] for x in hy)
    L = [x for x in hy if x["muc"] == "light"]
    I = [x for x in hy if x["muc"] == "important"]
    ket = {"so": {"hydro_box": len(hy), "light": len(L), "important": len(I), "so_vet": len(muc_vet),
                  "vet_light": sum(m == "light" for m in muc_vet.values()), "vet_important": sum(m == "important" for m in muc_vet.values()),
                  "khung_lech_muc_vet": lech, "box_xoay": sum(abs(x["xoay"]) > 0.5 for x in hy)},
           "S1_co": {}, "H05_cao": {}, "lv": {}}
    # S1: cỡ theo sợi
    for d in ("canh_ngan_soi", "canh_dai_soi"):
        a, k = auc_vet(L, I, d)
        dung = np.mean([(x["f"][d] > 1) == (x["muc"] == "important") for x in hy])
        ket["S1_co"][d] = {"tv_light": round(float(np.median([x["f"][d] for x in L])), 2), "tv_important": round(float(np.median([x["f"][d] for x in I])), 2),
                           "auc": a, "ktc": k, "luat_1_soi_dung": round(float(dung), 3)}
    # H-05: chỉ số thay độ cao
    for d in CAO:
        a, k = auc_vet(L, I, d)
        ket["H05_cao"][d] = {"tv_light": round(float(np.median([x["f"][d] for x in L])), 3), "tv_important": round(float(np.median([x["f"][d] for x in I])), 3),
                             "auc_important_cao_hon": a, "ktc": k}
    # LineVue deposit: áp S1 + so với 2 mức Hydro
    lvd = lv()
    ket["lv"]["so"] = len(lvd)
    ket["lv"]["S1_canh_dai_gt_1_soi"] = int(sum(x["f"]["canh_dai_soi"] > 1 for x in lvd))
    ket["lv"]["trung_vi"] = {d: round(float(np.median([x["f"][d] for x in lvd])), 3) for d in ["canh_ngan_soi", "canh_dai_soi"] + CAO}
    (ROOT / "runs/ALN-EXP-065/deposit_chuan.json").write_text(json.dumps(ket, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(ket, ensure_ascii=False, indent=1))
    tam_kiem(hy, muc_vet, lvd)


def tam_kiem(hy, muc_vet, lvd):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.patches import Rectangle
    from PIL import Image
    # Hydro: 1 khung / vết (khung giữa), 16 vết light + 16 vết important
    chon = []
    for muc in ("light", "important"):
        vets = sorted(v for v, m in muc_vet.items() if m == muc)
        for v in [vets[i] for i in RNG.choice(len(vets), min(16, len(vets)), replace=False)]:
            xs = [x for x in hy if x["vet"] == v]
            chon.append(xs[len(xs) // 2])
    for ten, ds, f_tieu in (("hydro", chon, lambda x: f"{x['vet']} · {x['muc']}"), ("lv", lvd, lambda x: x["id"])):
        cot = 8
        hang = int(np.ceil(len(ds) / cot))
        fig, axs = plt.subplots(hang, cot, figsize=(cot * 2.4, hang * 2.9))
        for ax, x in zip(axs.ravel(), ds):
            if ten == "hydro":
                p, b, s = HY / x["anh"], x["box"], SOI
            else:
                r = x["x"]
                p = (ROOT / "data/raw/linevue" / r["anh_goc"]) if r["nguon"].startswith("EXP-045") else (N._kho() / r["anh_goc"])
                b, s = json.loads(r["box"]), float(r["soi_px_goc"])
            im = np.asarray(Image.open(p).convert("RGB"))
            m = 1.5 * s
            X0, Y0 = int(max(0, b[0] - m)), int(max(0, b[1] - m))
            X1, Y1 = int(min(im.shape[1], b[0] + b[2] + m)), int(min(im.shape[0], b[1] + b[3] + m))
            ax.imshow(im[Y0:Y1, X0:X1])
            ax.add_patch(Rectangle((b[0] - X0, b[1] - Y0), b[2], b[3], fill=False, ec="orange", lw=1.2))
            ax.add_patch(Rectangle((2, 2), s, 4, color="cyan"))   # thước 1 sợi
            ax.set_xticks([]); ax.set_yticks([])
            f = x["f"]
            ax.set_title(f_tieu(x), fontsize=7, color=("red" if x.get("muc") == "important" else "black"))
            ax.set_xlabel(f"dài {f['canh_dai_soi']:.1f} · ngắn {f['canh_ngan_soi']:.1f} sợi\ntối lõm {f['do_toi_lom']:.1f} · khối {f['khoi_toi']:.2f} · bão hoà {f['bao_hoa']:.0f}", fontsize=6)
        for ax in axs.ravel()[len(ds):]:
            ax.axis("off")
        fig.suptitle(("HYDRO deposit — 1 khung / vết · đỏ = important · đen = light" if ten == "hydro" else "LINEVUE deposit (nhóm Andy)")
                     + " · cam = box · vạch xanh = 1 sợi", fontsize=10)
        fig.tight_layout()
        fig.savefig(EXP / "figs" / f"tam_kiem_deposit_{ten}.png", dpi=90)
        plt.close(fig)


if __name__ == "__main__":
    main()
