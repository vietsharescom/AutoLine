"""ALN-224 (Andy phiên 33: "phân tích cat_chuan/khác") — 5 box nhóm Andy "khác (corrosion / bóc lớp)" (A7-002…007).
So MÀU (Lab chênh vành nền, cả vùng tối lẫn cả box) với deposit LV (v3) · mốc / bụi đen · abrasion LV.
Kỳ vọng nếu gỉ / corrosion / bóc lớp: ngả ĐỎ–NÂU (Δa* > 0, Δb* > 0) rõ hơn deposit (đen trung tính) và mốc (vàng xám).
V0 — 5 box nhưng chỉ 2 khung của 1 video → thực chất 2 mẫu. CPU, 0 USD. Ra: runs/ALN-EXP-065/phan_tich_khac.json + figs/phan_tich_khac.png
"""
import csv
import json
import sys
from pathlib import Path

import cv2
import numpy as np

EXP = Path(__file__).resolve().parent
ROOT = EXP.parents[1]
sys.path.insert(0, str(EXP))
import deposit_mau as DM  # noqa: E402

LV = ROOT / "data/raw/linevue"


def ca_box(path, box, soi):
    """Màu TRUNG BÌNH cả box (không chỉ vùng tối) − vành nền 0,5 sợi."""
    im = cv2.imread(str(path))
    H, W = im.shape[:2]
    x, y, w, h = [int(round(v)) for v in box]
    x, y = max(0, x), max(0, y)
    m = int(0.5 * soi)
    lab = cv2.cvtColor(im, cv2.COLOR_BGR2LAB).astype(np.float32)
    tr = np.zeros((H, W), bool); tr[y:y + h, x:x + w] = True
    va = np.zeros((H, W), bool); va[max(0, y - m):y + h + m, max(0, x - m):x + w + m] = True; va &= ~tr
    a, b = lab[..., 1] - 128, lab[..., 2] - 128
    return {"da_box": float(np.median(a[tr]) - np.median(a[va])), "db_box": float(np.median(b[tr]) - np.median(b[va])),
            "C_box": float(np.hypot(np.median(a[tr]), np.median(b[tr])))}


def main():
    with open(EXP / "nhom_andy_v3_20261110.csv", encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))
    G = {"khac": [], "deposit": [], "abrasion": []}
    for r in rows:
        n = {"khác": "khac", "deposit": "deposit", "abrasion": "abrasion"}.get(r["nhom_andy"])
        if not n:
            continue
        box, soi = json.loads(r["box"]), float(r["soi_px_goc"])
        f1 = DM.do(LV / r["anh_goc"], box, soi) or {}
        G[n].append({"id": r["id"], "anh": r["anh_goc"], **f1, **ca_box(LV / r["anh_goc"], box, soi)})
    moc = [x for x in json.loads((ROOT / "runs/ALN-EXP-065/deposit_mau.json").read_text(encoding="utf-8"))["rows"] if x["nhom"] == "MOC"]
    G["moc"] = moc
    DT = ["dL", "da", "db", "C_vet", "da_box", "db_box", "C_box"]
    ket = {"n": {k: len(v) for k, v in G.items()}, "so_khung_khac": len({x["anh"] for x in G["khac"]}),
           "trung_vi": {k: {d: (round(float(np.nanmedian([x.get(d, np.nan) for x in v])), 2) if v else None) for d in DT} for k, v in G.items()},
           "khac_tung_box": [{d: (round(x[d], 2) if isinstance(x.get(d), float) else x.get(d)) for d in ["id"] + DT} for x in G["khac"]]}
    (ROOT / "runs/ALN-EXP-065/phan_tich_khac.json").write_text(json.dumps(ket, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(ket, ensure_ascii=False, indent=1))
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    fig, ax = plt.subplots(1, 2, figsize=(13, 5.5))
    mau = {"deposit": ("tab:brown", 0.5), "abrasion": ("tab:cyan", 0.5), "moc": ("tab:gray", 0.7), "khac": ("red", 1.0)}
    ten = {"deposit": "deposit LV", "abrasion": "abrasion LV", "moc": "mốc / bụi đen", "khac": "khác (corrosion / bóc lớp)"}
    for k, L in G.items():
        c, al = mau[k]
        s = 120 if k == "khac" else 25
        mk = "*" if k == "khac" else "o"
        ax[0].scatter([x.get("da_box", np.nan) for x in L], [x.get("db_box", np.nan) for x in L], color=c, alpha=al, s=s, marker=mk, label=f"{ten[k]} ({len(L)})")
        ax[1].scatter([x.get("da", np.nan) for x in L], [x.get("db", np.nan) for x in L], color=c, alpha=al, s=s, marker=mk, label=ten[k])
    for a, t in zip(ax, ["CẢ BOX so vành nền", "VÙNG TỐI trong box so vành nền"]):
        a.axhline(0, color="k", lw=0.5); a.axvline(0, color="k", lw=0.5)
        a.set_xlabel("Δa* (− xanh lá · + đỏ)"); a.set_ylabel("Δb* (− xanh dương · + vàng / nâu)"); a.set_title(t, fontsize=10)
    ax[0].legend(fontsize=8)
    fig.suptitle("Nhóm 'khác' (corrosion / bóc lớp, 5 box · 2 khung · 1 video) so deposit / abrasion / mốc — màu Lab, V0", fontsize=11)
    fig.tight_layout()
    fig.savefig(EXP / "figs/phan_tich_khac.png", dpi=100)


if __name__ == "__main__":
    main()
