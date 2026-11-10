"""ALN-EXP-065 — Andy phiên 32: "nếu đổ màu z lên, crush sẽ thấy độ sâu hơn abrasion" → kiểm bằng bản đồ z.

z = (ảnh − nền trung vị ô ½ sợi) ÷ độ nhám; ĐỘ NHÁM lấy ở VÀNH bề mặt quanh box (0,5 sợi, ngoài box) — không lấy trong box
(sửa điểm yếu 13,84 của REF-018 §7). Cùng cỡ 33 px / sợi. Nhóm: abrasion LineVue (nhóm Andy, 47) · crushed Hydro (chuyên gia,
1 khung giữa / vết). Chỉ số trong box: đuôi tối z p5 · tỉ lệ pixel z ≤ −2,5 · đuôi sáng z p95 · tỉ lệ z ≥ +2,5.
AUC + KTC bootstrap theo cụm (video LV / vết Hydro). Hình: figs/z_crush_abrasion.png (ảnh + bản đồ z cùng thang −6…+6).
Giới hạn: z = độ TỐI tương phản, không phải độ sâu mm (REF-018 §7.5); khe sợi trong box làm tối cả 2 nhóm. CPU, 0 USD.
"""
from __future__ import annotations

import ast
import json
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage as ndi

EXP = Path(__file__).resolve().parent
ROOT = EXP.parents[1]
sys.path.insert(0, str(EXP))
sys.path.insert(0, str(ROOT / "src"))
import nhom_andy as N  # noqa: E402
from autoline import be_rong_soi as BR  # noqa: E402

SOI = 33.0
HY = ROOT / "data/raw/cableinspect_ad"
RNG = np.random.default_rng(20261109)


def z_box(g, b):
    """Trả (z trong box, ảnh cắt, z cắt, box trong khung cắt)."""
    x, y, w, h = b
    m = int(0.5 * SOI) + 20
    H, W = g.shape
    X0, Y0, X1, Y1 = int(max(0, x - m)), int(max(0, y - m)), int(min(W, x + w + m)), int(min(H, y + h + m))
    c = g[Y0:Y1, X0:X1]
    r = c - ndi.median_filter(c, size=int(0.5 * SOI) | 1)
    bx, by = int(x - X0), int(y - Y0)
    trong = np.zeros(c.shape, bool)
    trong[max(0, by):by + int(h), max(0, bx):bx + int(w)] = True
    vanh = ndi.binary_dilation(trong, iterations=int(0.5 * SOI)) & ~trong
    if vanh.sum() < 30 or trong.sum() < 30:
        return None
    mad = 1.4826 * float(np.median(np.abs(r[vanh] - np.median(r[vanh])))) or 1.0
    z = r / mad
    return z[trong], c, z, (bx, by, int(w), int(h)), mad


def chi_so(zt):
    return {"z_p5": float(np.percentile(zt, 5)), "toi_25": float((zt <= -2.5).mean()),
            "z_p95": float(np.percentile(zt, 95)), "sang_25": float((zt >= 2.5).mean())}


def abrasion():
    dong, _ = N.khoa()
    kho = N._kho()
    out = []
    for x in dong:
        if x["nhom_andy"] != "abrasion":
            continue
        p = (ROOT / "data/raw/linevue" / x["anh_goc"]) if x["nguon"].startswith("EXP-045") else (kho / x["anh_goc"])
        im = Image.open(p).convert("L")
        k = SOI / float(x["soi_px_goc"])
        g = np.asarray(im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS), np.float32)
        r = z_box(g, [v * k for v in json.loads(x["box"])])
        if r:
            out.append({"nhom": "abrasion LV", "cum": BR.khoa_video(x["anh_goc"]), "id": x["id"], "cs": chi_so(r[0]), "ve": r[1:]})
    return out


def crushed():
    out = []
    for cap in (1, 2, 3):
        d = json.loads((HY / f"cable_{cap}.json").read_text(encoding="utf-8"))
        cat = {c["id"]: c["name"] for c in d["categories"]}
        im = {i["id"]: i for i in d["images"]}
        theo = defaultdict(list)
        for a in d["annotations"]:
            if cat[a["category_id"]] == "crushed":
                at = a["attributes"] if isinstance(a["attributes"], dict) else ast.literal_eval(a["attributes"])
                theo[f"C{cap}:{at['anomaly_id']}"].append((a, at))
        for vet, ds in theo.items():
            a, at = ds[len(ds) // 2]            # 1 khung giữa / vết
            g = np.asarray(Image.open(HY / im[a["image_id"]]["file_name"]).convert("L"), np.float32)
            b = [float(v) for v in (a["bbox"] if isinstance(a["bbox"], list) else ast.literal_eval(a["bbox"]))]
            r = z_box(g, b)
            if r:
                out.append({"nhom": "crushed HY", "cum": vet, "id": f"{vet} {at['gradation']}", "cs": chi_so(r[0]), "ve": r[1:]})
    return out


def auc_cum(A, B, k):
    va, vb = defaultdict(list), defaultdict(list)
    for x in A:
        va[x["cum"]].append(x["cs"][k])
    for x in B:
        vb[x["cum"]].append(x["cs"][k])
    a = N.TC.auc([v for z in va.values() for v in z], [v for z in vb.values() for v in z])
    ka, kb = list(va), list(vb)
    bs = [N.TC.auc([v for c in RNG.choice(ka, len(ka)) for v in va[c]], [v for c in RNG.choice(kb, len(kb)) for v in vb[c]]) for _ in range(2000)]
    return round(a, 3), [round(float(v), 3) for v in np.percentile(bs, [2.5, 97.5])]


def main():
    C, A = crushed(), abrasion()
    ket = {"so": {"crushed_HY_vet": len(C), "abrasion_LV": len(A)}, "chi_so": {}}
    for k in ("z_p5", "toi_25", "z_p95", "sang_25"):
        a, ci = auc_cum(C, A, k)   # AUC = P(crushed > abrasion)
        ket["chi_so"][k] = {"tv_crushed": round(float(np.median([x["cs"][k] for x in C])), 3),
                            "tv_abrasion": round(float(np.median([x["cs"][k] for x in A])), 3), "auc_crushed_lon_hon": a, "ktc": ci}
    (ROOT / "runs/ALN-EXP-065/z_crush_abrasion.json").write_text(json.dumps(ket, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(ket, ensure_ascii=False, indent=1))
    ve(C, A)


def ve(C, A):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.patches import Rectangle
    chon = [C[i] for i in RNG.choice(len(C), min(8, len(C)), replace=False)] + [A[i] for i in RNG.choice(len(A), min(8, len(A)), replace=False)]
    fig, axs = plt.subplots(4, 8, figsize=(22, 13))
    for j, x in enumerate(chon):
        c, z, (bx, by, w, h), mad = x["ve"]
        a0, a1 = axs[(j // 8) * 2, j % 8], axs[(j // 8) * 2 + 1, j % 8]
        a0.imshow(c, cmap="gray", vmin=0, vmax=255)
        a1.imshow(np.clip(z, -6, 6), cmap="RdBu", vmin=-6, vmax=6)
        for a in (a0, a1):
            a.add_patch(Rectangle((bx, by), w, h, fill=False, ec="orange", lw=1))
            a.set_xticks([]); a.set_yticks([])
        a0.set_title(f"{x['nhom']}\n{x['id']}", fontsize=7, color="red" if "crushed" in x["nhom"] else "blue")
        a1.set_xlabel(f"z p5 {x['cs']['z_p5']:.1f} · tối≤−2,5 {x['cs']['toi_25']:.0%} · nhám {mad:.1f}", fontsize=7)
    fig.suptitle("Bản đồ z (đỏ = tối hơn nền · xanh = sáng hơn; thang −6…+6; độ nhám lấy ở VÀNH quanh box) — hàng 1–2: CRUSHED Hydro · hàng 3–4: ABRASION LineVue · cùng 33 px / sợi", fontsize=11)
    fig.tight_layout()
    fig.savefig(EXP / "figs" / "z_crush_abrasion.png", dpi=85)


if __name__ == "__main__":
    main()
