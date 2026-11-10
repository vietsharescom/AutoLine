"""ALN-224 / ALN-229 (Andy phiên 33): "theo hydro deposit khá lớn rộng, thậm chí có cao độ … deposit Hydro có cả vết cháy đen
nhưng độ đen do overheat chứ không phải mold hay bụi bẩn. phân biệt màu thế nào đo lại".

So 3 nhóm, đo CÙNG cách trên ảnh gốc:
  HY  = deposit Hydro (ALN-DS-002 cable_1|2|3.json, mẫu ≤ 3 box / vết anomaly_id, seed cố định)
  LV  = deposit LineVue (29 box nhóm Andy, nhom_andy_v1)
  MOC = mốc / bụi đen (18 vết tối Andy chấm, tấm kiểm kho_ve)
Vùng vết = pixel TỐI trong box (xám < trung vị box − 1 MAD box). Nền = vành ngoài box rộng 0,5 sợi (bỏ phần ngoài ảnh).
MÀU (OpenCV Lab, đo CHÊNH so nền để bớt lệch máy ảnh / cân trắng): ΔL* · Δa* (xanh lá −, đỏ +) · Δb* (xanh dương −, vàng / nâu +)
· độ màu C* của vết · góc màu h° · bão hoà HSV vết − nền.
CAO ĐỘ (gợi ý, ảnh 2D không đo được độ cao thật): tỉ lệ pixel SÁNG NỔI trong box (> nền + 2 MAD nền) · độ dốc biên (gradient TB ở mép vùng tối).
CỠ: diện tích box (sợi²).
V0 — Hydro khác máy ảnh / cỡ sợi (33 px) / quy ước box to → so trong từng bộ là chính; Hydro chỉ tham chiếu. CPU, 0 USD.
Ra: runs/ALN-EXP-065/deposit_mau.json + figs/kho_ve/deposit_mau.png
"""
import ast
import json
import sys
from collections import defaultdict
from pathlib import Path

import cv2
import numpy as np

EXP = Path(__file__).resolve().parent
ROOT = EXP.parents[1]
sys.path.insert(0, str(EXP))
import nhom_andy as N  # noqa: E402

HY = ROOT / "data/raw/cableinspect_ad"
LV = ROOT / "data/raw/linevue"
OUT = ROOT / "runs/ALN-EXP-065"
DT = ["dL", "da", "db", "C_vet", "h_vet", "dS", "sang_noi", "doc_bien", "dien_tich_soi2"]


def do(path, box, soi):
    im = cv2.imread(str(path))
    if im is None:
        return None
    H, W = im.shape[:2]
    x, y, w, h = [int(round(v)) for v in box]
    x, y = max(0, x), max(0, y)
    w, h = min(W - x, w), min(H - y, h)
    if w < 3 or h < 3:
        return None
    m = int(0.5 * soi)
    X0, Y0, X1, Y1 = max(0, x - m), max(0, y - m), min(W, x + w + m), min(H, y + h + m)
    lab = cv2.cvtColor(im, cv2.COLOR_BGR2LAB).astype(np.float32)
    hsv = cv2.cvtColor(im, cv2.COLOR_BGR2HSV).astype(np.float32)
    g = lab[..., 0]
    trong = np.zeros((H, W), bool); trong[y:y + h, x:x + w] = True
    vanh = np.zeros((H, W), bool); vanh[Y0:Y1, X0:X1] = True; vanh &= ~trong
    gb = g[trong]
    mad = 1.4826 * np.median(np.abs(gb - np.median(gb))) or 1.0
    toi = trong & (g < np.median(gb) - mad)
    if toi.sum() < 5 or vanh.sum() < 20:
        return None
    L = lab[..., 0] * 100 / 255
    a = lab[..., 1] - 128
    b = lab[..., 2] - 128
    S = hsv[..., 1]
    nen = lambda arr: float(np.median(arr[vanh]))   # noqa: E731
    av, bv = float(np.median(a[toi])), float(np.median(b[toi]))
    gn = g[vanh]
    madn = 1.4826 * np.median(np.abs(gn - np.median(gn))) or 1.0
    sang = trong & (g > np.median(gn) + 2 * madn)
    gx = cv2.Sobel(g, cv2.CV_32F, 1, 0); gy = cv2.Sobel(g, cv2.CV_32F, 0, 1)
    bien = toi & ~cv2.erode(toi.astype(np.uint8), np.ones((3, 3), np.uint8)).astype(bool)
    return {"dL": float(np.median(L[toi])) - nen(L), "da": av - nen(a), "db": bv - nen(b),
            "C_vet": float(np.hypot(av, bv)), "h_vet": float(np.degrees(np.arctan2(bv, av)) % 360),
            "dS": float(np.median(S[toi])) - nen(S), "sang_noi": float(sang.sum() / trong.sum()),
            "doc_bien": float(np.mean(np.hypot(gx, gy)[bien])) / max(1.0, nen(g)) if bien.any() else 0.0,
            "dien_tich_soi2": w * h / soi ** 2}


def hydro(rng):
    out = []
    for cap in (1, 2, 3):
        d = json.loads((HY / f"cable_{cap}.json").read_text(encoding="utf-8"))
        cat = {c["id"]: c["name"] for c in d["categories"]}
        im = {i["id"]: i["file_name"] for i in d["images"]}
        theo = defaultdict(list)
        for a in d["annotations"]:
            if cat[a["category_id"]] == "deposit":
                at = a["attributes"] if isinstance(a["attributes"], dict) else ast.literal_eval(a["attributes"])
                b = a["bbox"] if isinstance(a["bbox"], list) else ast.literal_eval(a["bbox"])
                theo[f"C{cap}:{at['anomaly_id']}"].append((im[a["image_id"]], [float(v) for v in b], at.get("gradation")))
        for vet, L in theo.items():
            idx = rng.permutation(len(L))[:3]
            for i in idx:
                fn, b, muc = L[i]
                f = do(HY / fn, b, 33.0)
                if f:
                    out.append({"nhom": "HY", "vet": vet, "muc": muc, **f})
    return out


def auc(p, n):
    p, n = np.asarray(p, float), np.asarray(n, float)
    return round(float(((p[:, None] > n[None, :]).mean() + 0.5 * (p[:, None] == n[None, :]).mean())), 3)


def main():
    rng = np.random.default_rng(20261110)
    rows = hydro(rng)
    for r in [x for x in N.khoa()[0] if x["nhom_andy"] == "deposit"]:
        f = do(LV / r["anh_goc"], json.loads(r["box"]), float(r["soi_px_goc"]))
        if f:
            rows.append({"nhom": "LV", "id": r["id"], **f})
    khoa = {v["o"]: v for v in json.loads((OUT / "kho_ve_do/khoa_tam_kiem.json").read_text(encoding="utf-8"))}
    g = json.loads((OUT / "kho_ve_do/ghep.json").read_text(encoding="utf-8"))["o"]
    for r in g:
        if r["loai"] == "moc_den" and r["vet"] == "toi":
            v = khoa[r["o"]]
            x, y, w, h = v["x"]
            f = do(LV / v["anh"], [x - 2, y - 2, w + 4, h + 4], float(v["soi_px"]))
            if f:
                rows.append({"nhom": "MOC", "id": r["o"], **f})
    G = {n: [r for r in rows if r["nhom"] == n] for n in ("HY", "LV", "MOC")}
    ket = {"n": {n: len(L) for n, L in G.items()},
           "trung_vi": {n: {t: round(float(np.median([r[t] for r in L])), 3) for t in DT} for n, L in G.items()},
           "auc_LV_vs_MOC": {t: auc([r[t] for r in G["LV"]], [r[t] for r in G["MOC"]]) for t in DT},
           "auc_HY_vs_MOC": {t: auc([r[t] for r in G["HY"]], [r[t] for r in G["MOC"]]) for t in DT},
           "auc_HY_vs_LV": {t: auc([r[t] for r in G["HY"]], [r[t] for r in G["LV"]]) for t in DT}}
    hm = [r for r in G["HY"] if r.get("muc")]
    if hm:
        ket["HY_theo_muc"] = {m: {t: round(float(np.median([r[t] for r in hm if r["muc"] == m])), 3) for t in DT}
                              for m in sorted({r["muc"] for r in hm})}
    (OUT / "deposit_mau.json").write_text(json.dumps(ket | {"rows": rows}, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(ket, ensure_ascii=False, indent=1))
    ve(G, ket)


def ve(G, ket):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    mau = {"HY": ("tab:blue", "deposit Hydro"), "LV": ("tab:brown", "deposit LineVue"), "MOC": ("tab:gray", "mốc / bụi đen LineVue")}
    fig, ax = plt.subplots(1, 3, figsize=(18, 5.5))
    for n, L in G.items():
        c, t = mau[n]
        al = 0.35 if n == "HY" else 0.85
        ax[0].scatter([r["da"] for r in L], [r["db"] for r in L], color=c, alpha=al, s=25, label=f"{t} ({len(L)})")
        ax[1].scatter([r["dL"] for r in L], [r["C_vet"] for r in L], color=c, alpha=al, s=25, label=t)
        ax[2].scatter([r["sang_noi"] for r in L], [r["doc_bien"] for r in L], color=c, alpha=al, s=25, label=t)
    ax[0].axhline(0, color="k", lw=0.5); ax[0].axvline(0, color="k", lw=0.5)
    ax[0].set_xlabel("Δa* so nền (− xanh lá · + đỏ)"); ax[0].set_ylabel("Δb* so nền (− xanh dương · + vàng / nâu)")
    ax[0].set_title(f"MÀU vết so nền · AUC LV↔mốc: Δa* {ket['auc_LV_vs_MOC']['da']} · Δb* {ket['auc_LV_vs_MOC']['db']}", fontsize=9)
    ax[1].set_xlabel("ΔL* so nền (càng âm càng tối)"); ax[1].set_ylabel("độ màu C* của vết")
    ax[1].set_title(f"ĐỘ TỐI ↔ ĐỘ MÀU · AUC LV↔mốc: ΔL* {ket['auc_LV_vs_MOC']['dL']} · C* {ket['auc_LV_vs_MOC']['C_vet']}", fontsize=9)
    ax[2].set_xlabel("tỉ lệ pixel sáng nổi trong box"); ax[2].set_ylabel("độ dốc biên vùng tối (÷ nền)")
    ax[2].set_title(f"GỢI Ý CAO ĐỘ · AUC LV↔mốc: sáng nổi {ket['auc_LV_vs_MOC']['sang_noi']} · dốc biên {ket['auc_LV_vs_MOC']['doc_bien']}", fontsize=9)
    for a in ax:
        a.legend(fontsize=8)
    fig.suptitle("Deposit (Hydro · LineVue) ↔ mốc / bụi đen — màu, độ tối, gợi ý cao độ (đo chênh so nền quanh vết, V0)", fontsize=11)
    fig.tight_layout()
    fig.savefig(EXP / "figs/kho_ve/deposit_mau.png", dpi=100)


if __name__ == "__main__":
    main()
