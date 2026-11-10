"""ALN-EXP-065 — TẤM KIỂM từng ảnh của 1 lớp (Andy phiên 32: "xác nhận claude đã đo gì … có hình ảnh?").

Mỗi ảnh của lớp (nhóm Andy): cắt ảnh GỐC quanh box (đã đưa về 33 px / sợi như lúc đo) · khung cam = box gốc ·
khung xanh lá = CỬA SỔ THẬT đã đo (thước riêng của lớp, đặt theo cách của lớp) · 4 chỉ số chính in dưới ảnh.
Chạy: python .../tam_kiem_lop.py abrasion   → figs/tam_kiem_<lop>.png. CPU, 0 USD.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image

EXP = Path(__file__).resolve().parent
ROOT = EXP.parents[1]
sys.path.insert(0, str(EXP))
import hydro_scratch as HS  # noqa: E402
import khao_sat_lop as KL  # noqa: E402
import nhom_andy as N  # noqa: E402

CHI_SO = {"abrasion": ["do_sang_noi", "bong_min", "coh", "chenh_sang"], "deposit": ["chenh_sang", "bao_hoa", "do_nham", "canh"],
          "welded_strand": ["canh", "do_nham", "bao_hoa", "coh"], "scratch": ["canh", "bong_min", "rong_soi", "dai_tren_rong"]}
TEN = {"do_sang_noi": "sáng nổi", "bong_min": "bóng mịn", "coh": "vân", "chenh_sang": "chênh sáng", "bao_hoa": "bão hoà",
       "do_nham": "nhám", "canh": "cạnh", "rong_soi": "ngang", "dai_tren_rong": "dài/rộng"}


def main(lop):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.patches import Rectangle
    dong, _ = N.khoa()
    ds = N.do(dong)
    nhom = KL.GOP.get(lop, lop)
    cs, chon = KL.cua_so(ds, nhom), KL.CHON.get(nhom, "chi_tiet")
    HS.CUA_SO, HS.CHON = cs, chon
    xs = [x for x in ds if KL.GOP.get(x["nhom_andy"], x["nhom_andy"]) == nhom]
    kho = N._kho()
    cot = 8
    hang = int(np.ceil(len(xs) / cot))
    fig, axs = plt.subplots(hang, cot, figsize=(cot * 2.4, hang * 3.0))
    ghi = []
    for ax, x in zip(axs.ravel(), xs):
        p = (ROOT / "data/raw/linevue" / x["anh_goc"]) if x["nguon"].startswith("EXP-045") else (kho / x["anh_goc"])
        im = Image.open(p).convert("RGB")
        k = HS.HY_SOI / float(x["soi_px_goc"])
        im = im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS)
        rgb, g = np.asarray(im), np.asarray(im.convert("L"), np.float32)
        b = [v * k for v in json.loads(x["box"])]
        f = HS.tren_vet(g, rgb, tuple(b), HS.HY_SOI)
        w = HS.LAST_WIN
        m = 1.0 * HS.HY_SOI
        X0, Y0 = int(max(0, b[0] - m)), int(max(0, b[1] - m))
        X1, Y1 = int(min(im.width, b[0] + b[2] + m)), int(min(im.height, b[1] + b[3] + m))
        ax.imshow(rgb[Y0:Y1, X0:X1])
        ax.add_patch(Rectangle((b[0] - X0, b[1] - Y0), b[2], b[3], fill=False, ec="orange", lw=1))
        if w:
            ax.add_patch(Rectangle((w[0] - X0, w[1] - Y0), w[2], w[3], fill=False, ec="lime", lw=1.6))
        ax.set_xticks([]); ax.set_yticks([])
        if f:
            s = " · ".join(f"{TEN[d]} {f[d]:.2f}" if abs(f[d]) < 10 else f"{TEN[d]} {f[d]:.0f}" for d in CHI_SO.get(nhom, []))
            ax.set_title(f"{x['id']}" + (" (Andy chuyển)" if x["doi"] else ""), fontsize=7, color="red" if x["doi"] else "black")
            ax.set_xlabel(s, fontsize=6)
            ghi.append({"id": x["id"], "doi": x["doi"], "cua_so": [round(v, 1) for v in w] if w else None} | {d: round(f[d], 3) for d in CHI_SO.get(nhom, [])})
    for ax in axs.ravel()[len(xs):]:
        ax.axis("off")
    fig.suptitle(f"TẤM KIỂM {nhom} ({len(xs)} ảnh) — ảnh GỐC 33 px / sợi · cam = box · XANH LÁ = cửa sổ đã đo ({cs[0]} × {cs[1]} sợi, đặt chỗ {chon}) · đỏ = Andy chuyển vào", fontsize=10)
    fig.tight_layout()
    fig.savefig(EXP / "figs" / f"tam_kiem_{nhom}.png", dpi=90)
    (ROOT / f"runs/ALN-EXP-065/tam_kiem_{nhom}.json").write_text(json.dumps(ghi, ensure_ascii=False, indent=1), encoding="utf-8")
    print(len(ghi), "ảnh →", EXP / "figs" / f"tam_kiem_{nhom}.png")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "abrasion")
