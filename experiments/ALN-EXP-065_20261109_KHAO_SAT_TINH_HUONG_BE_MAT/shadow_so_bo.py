"""Báo cáo SƠ BỘ SHADOW (Andy phiên 33: "shadow chừng đó ảnh đã đủ báo cáo sơ bộ … rảnh thì báo cáo phần này trước").
Dữ liệu: các ảnh Andy1011/Shadow đã đo xong bằng do_andy1011.py (hiện 72, đều video inspection_14 = tập để dành → CHỈ MÔ TẢ, không đặt ngưỡng).
So với deposit Andy1011 đã đo (ảnh không để dành). Mỗi ảnh: vết tối RÕ (tương phản ≥ 0,30) → lớn nhất; quy tắc T2-S16 có báo deposit không;
đặc trưng: phủ ngang (rộng vết / rộng dải cáp) · diện tích · dài · màu Δb* / ΔL* / C*.
Ra: runs/ALN-EXP-065/shadow_so_bo.json + figs/andy1011/shadow_so_bo.png (+ tấm xem vết shadow bị T2-S16 báo deposit). CPU, 0 USD.
"""
import json
import sys
from pathlib import Path

import cv2
import numpy as np

EXP = Path(__file__).resolve().parent
ROOT = EXP.parents[1]
sys.path.insert(0, str(EXP))
import quet_nau_do as Q  # noqa: E402

D = ROOT / "runs/ALN-EXP-065/andy1011"
LV = ROOT / "data/raw/linevue"
FIG = EXP / "figs/andy1011"


def doc(nhom_tien_to, chi_dung):
    out = []
    for f in sorted(D.glob("*.json")):
        r = json.loads(f.read_text(encoding="utf-8"))
        if "vet" not in r or not any(n.startswith(nhom_tien_to) for n in r["nhom"]):
            continue
        if chi_dung and r["de_danh"]:
            continue
        mk = Q.mask_sam(r["anh"])
        ro = [v for v in r["vet"] if v["loai"] == "toi" and v["tl"] >= 0.30]
        for v in ro:
            x, y, w, h = v["x"]
            v["phu_ngang"] = w / max(1, mk[min(mk.shape[0] - 1, y + h // 2)].sum())
        dep = [v for v in ro if v["dien_tich_soi2"] >= 0.014 and v["rong_soi"] >= 0.07]
        out.append({"anh": r["anh"], "video": r["video"], "so_ro": len(ro), "t2s16": bool(dep),
                    "lon": max(dep or ro, key=lambda v: v["dien_tich_soi2"]) if ro else None})
    return out


def main():
    S = doc("Shadow", False)
    Dp = doc("Deposit", True)
    def tom(L):
        lon = [x["lon"] for x in L if x["lon"]]
        g = lambda k: round(float(np.nanmedian([v.get(k, np.nan) for v in lon])), 3) if lon else None  # noqa: E731
        return {"n_anh": len(L), "co_vet_ro": round(np.mean([x["so_ro"] > 0 for x in L]), 3) if L else None,
                "vet_ro_tb_moi_anh": round(float(np.mean([x["so_ro"] for x in L])), 1) if L else None,
                "T2S16_bao_deposit": round(np.mean([x["t2s16"] for x in L]), 3) if L else None,
                "vet_lon_nhat_trung_vi": {k: g(k) for k in ("phu_ngang", "dien_tich_soi2", "dai_soi", "rong_soi", "tl", "dL", "db", "C_vet")}}
    ket = {"shadow (72, _14 để dành — chỉ mô tả)": tom(S), "deposit (không để dành, đã đo tới giờ)": tom(Dp)}
    (ROOT / "runs/ALN-EXP-065/shadow_so_bo.json").write_text(json.dumps(ket, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(ket, ensure_ascii=False, indent=1))
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    FIG.mkdir(parents=True, exist_ok=True)
    fig, ax = plt.subplots(1, 2, figsize=(13, 5.5))
    for L, c, t in ((Dp, "tab:brown", "deposit"), (S, "tab:blue", "shadow (_14)")):
        v = [x["lon"] for x in L if x["lon"]]
        ax[0].scatter([a["phu_ngang"] for a in v], [a["dien_tich_soi2"] for a in v], color=c, s=22, alpha=0.6, label=f"{t} ({len(v)})")
        ax[1].scatter([a.get("db", np.nan) for a in v], [a.get("dL", np.nan) for a in v], color=c, s=22, alpha=0.6, label=t)
    ax[0].set_yscale("log"); ax[0].set_xlabel("phủ ngang = rộng vết / rộng dải cáp"); ax[0].set_ylabel("diện tích vết (sợi², log)")
    ax[0].axhline(0.014, ls=":", color="k")
    ax[0].set_title("Vết tối rõ lớn nhất mỗi ảnh · đường chấm = ngưỡng deposit 0,014 sợi² (T2-S16)", fontsize=9)
    ax[1].set_xlabel("Δb* (− xanh · + vàng / nâu)"); ax[1].set_ylabel("ΔL*"); ax[1].set_title("Màu vết lớn nhất", fontsize=9)
    for a in ax:
        a.legend(fontsize=8)
    fig.suptitle("SƠ BỘ — shadow (Andy, khách xếp 'good') vs deposit: vết mà máy coi là vết tối rõ", fontsize=11)
    fig.tight_layout()
    fig.savefig(FIG / "shadow_so_bo.png", dpi=100)
    # tấm xem: 8 ảnh shadow bị T2-S16 báo deposit
    bn = [x for x in S if x["t2s16"]][:8]
    if bn:
        fig, ax = plt.subplots(2, 4, figsize=(16, 9))
        for a in ax.flat:
            a.axis("off")
        for a, x in zip(ax.flat, bn):
            v = x["lon"]
            im = cv2.cvtColor(cv2.imread(str(LV / x["anh"])), cv2.COLOR_BGR2RGB)
            H, W = im.shape[:2]
            bx, by, bw, bh = v["x"]
            r = max(140, max(bw, bh) // 2 + 40)
            cx, cy = bx + bw // 2, by + bh // 2
            x0, x1, y0, y1 = max(0, cx - r), min(W, cx + r), max(0, cy - r), min(H, cy + r)
            a.imshow(im[y0:y1, x0:x1])
            a.add_patch(plt.Rectangle((bx - x0, by - y0), bw, bh, fill=False, ec="red", lw=1.4))
            a.set_title(f"phủ {v['phu_ngang']:.2f} · {v['dien_tich_soi2']:.3f} sợi² · Δb {v.get('db')}", fontsize=8)
        fig.suptitle("Shadow bị quy tắc deposit T2-S16 báo nhầm (khung đỏ = vết tối rõ lớn nhất)", fontsize=11)
        fig.tight_layout()
        fig.savefig(FIG / "shadow_bao_nham.png", dpi=80)


if __name__ == "__main__":
    main()
