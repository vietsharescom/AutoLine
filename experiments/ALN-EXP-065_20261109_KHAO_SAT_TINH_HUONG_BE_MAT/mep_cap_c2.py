"""ALN-224 / CT-028 (Andy phiên 33): (1) sơ đồ "dải mép cáp" vs "vùng sát khe" trên ảnh thật · (2) kiểm dải mép 0,25 sợi
có bỏ nhầm chấm đen dọc biên C2 (F141 số 1 · 2 · 3, Andy: "chấm đen dọc theo biên cáp như bụi dơ") không.
F141 = ảnh Q4 f00069781_000295 (cùng ảnh F082) — CHẨN ĐOÁN vì Andy chỉ đích danh, không đặt ngưỡng (như §8.0).
Đo pixel v3 (ứng viên z ≥ 2,0, vùng đo = cả mask dải cáp) → mỗi vết tối: khoảng cách tới mép mask (sợi) · tỉ lệ tương phản.
Ra: figs/mep_cap/so_do_mep_cap.png · runs/ALN-EXP-065/mep_cap_c2.json. CPU, 0 USD.
"""
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage as ndi

EXP = Path(__file__).resolve().parent
ROOT = EXP.parents[1]
sys.path.insert(0, str(EXP))
sys.path.insert(0, str(ROOT / "src"))
import nen_theo_soi_v3 as V3  # noqa: E402
import pixel_vet as PV  # noqa: E402

MEP = 0.25
NGUONG_RO = 0.30   # QĐ 217


def main():
    c = PV.o_tu_ma("F141")
    soi = float(c["soi"])
    mk = V3.mask_cap(c["path"])
    V3.K = 2.0
    k = V3.do("F141_mep", {"path": c["path"], "box": None, "soi": soi}, mask=mk,
              out=ROOT / "runs/ALN-EXP-065/mep_cap", ve_hinh=False)
    d = ndi.distance_transform_edt(mk) / soi
    bx, by, bw, bh = c["box"]
    vet = []
    for v in k["vet"]:
        if v["loai"] != "toi":
            continue
        x, y, w, h = v["x"]
        v["mep_soi"] = round(float(d[y:y + h, x:x + w].min()), 3)
        v["trong_o_F141"] = bool(bx <= v["tam_xy"][0] <= bx + bw and by <= v["tam_xy"][1] <= by + bh)
        vet.append(v)
    o = [v for v in vet if v["trong_o_F141"]]
    tom = {"soi_px": soi, "vet_toi_ca_anh": len(vet),
           "bo_vi_mep_ca_anh": sum(v["mep_soi"] < MEP for v in vet),
           "trong_o_F141": len(o), "trong_o_bi_bo_vi_mep": sum(v["mep_soi"] < MEP for v in o),
           "trong_o_ro_ge_0_30": sum(v["ti_le_tuong_phan"] >= NGUONG_RO for v in o),
           "trong_o_ro_va_bi_bo": sum(v["ti_le_tuong_phan"] >= NGUONG_RO and v["mep_soi"] < MEP for v in o),
           "mep_soi_trong_o": [round(float(np.min([v["mep_soi"] for v in o])), 2), round(float(np.median([v["mep_soi"] for v in o])), 2),
                               round(float(np.max([v["mep_soi"] for v in o])), 2)] if o else None,
           "o_F141_cach_mep_soi": [round(float(d[int(by) + 5:int(by + bh) - 5, int(bx):int(bx + bw)].min()), 2),
                                   round(float(d[int(by) + 5:int(by + bh) - 5, int(bx):int(bx + bw)].max()), 2)]}
    (ROOT / "runs/ALN-EXP-065/mep_cap_c2.json").write_text(json.dumps({"tom": tom, "vet": vet}, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(tom, ensure_ascii=False))
    ve(c, mk, d, vet, soi, k)


def ve(c, mk, d, vet, soi, k):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    im = np.asarray(Image.open(PV.ANH / c["path"]).convert("RGB"))
    ys, xs = np.nonzero(mk)
    x0, x1 = max(0, xs.min() - 40), min(im.shape[1], xs.max() + 40)
    y0, y1 = 0, 420                                    # đoạn trên — đủ thấy mép, khe, chấm 1–2
    crop = im[y0:y1, x0:x1]
    band = (d[y0:y1, x0:x1] < MEP) & mk[y0:y1, x0:x1]
    fig, ax = plt.subplots(1, 2, figsize=(14, 9))
    ax[0].imshow(crop); ax[0].set_title("1. Ảnh gốc (đoạn trên F141 / F082, ảnh Q4 — chẩn đoán)")
    ax[1].imshow(crop)
    ov = np.zeros((*band.shape, 4)); ov[band] = (1, 0, 1, 0.45)
    ax[1].imshow(ov)
    ax[1].contour(mk[y0:y1, x0:x1].astype(float), levels=[0.5], colors="yellow", linewidths=1.2)
    for v in vet:
        x, y, w, h = v["x"]
        if not (y0 <= y < y1):
            continue
        bo = v["mep_soi"] < MEP
        ro = v["ti_le_tuong_phan"] >= NGUONG_RO
        ax[1].add_patch(plt.Rectangle((x - x0 - 1.5, y - y0 - 1.5), w + 3, h + 3, fill=False,
                                      ec=("0.6" if bo else ("red" if ro else "orange")), lw=1.2, ls="--" if bo else "-"))
    bx, by, bw, bh = c["box"]
    ax[1].add_patch(plt.Rectangle((bx - x0, by - y0), bw, min(bh, y1 - by), fill=False, ec="lime", lw=1.5, ls=":"))
    ax[1].set_title("2. Vàng = mép cáp (mask SAM) · tím = DẢI MÉP 0,25 sợi (BỎ)\n"
                    "đỏ = vết tối rõ (≥ 0,30) · cam = vết tối mờ · xám đứt = vết bị bỏ vì nằm trong dải mép\n"
                    "xanh lá chấm = ô F141 (Andy: chấm đen 1–3 dọc biên)", fontsize=9)
    H, W = crop.shape[:2]
    for a in ax:
        a.set_xlim(0, W); a.set_ylim(H, 0)
        a.set_xticks([]); a.set_yticks([])
    # chú thích trên ảnh gốc: mép cáp (bỏ) · khe giữa 2 sợi (giữ vùng sát khe)
    xl = xs[ys < y1].min() - x0
    ax[0].annotate("mép cáp ↔ nền\n(bóng mặt trụ → BỎ)", xy=(xl + 4, 300), xytext=(xl - 80 if xl > 90 else 5, 380),
                   color="magenta", fontsize=10, fontweight="bold", arrowprops=dict(arrowstyle="->", color="magenta"))
    ax[0].annotate("khe giữa 2 sợi\n(vết sát khe là THẬT → GIỮ)", xy=(int(W * 0.42), 300), xytext=(int(W * 0.55), 395),
                   color="red", fontsize=10, fontweight="bold", arrowprops=dict(arrowstyle="->", color="red"))
    fig.suptitle(f"Dải mép cáp (bóng mặt trụ, bỏ) vs vùng sát khe (giữ) — sợi {soi:.0f} px · dải mép = {MEP * soi:.0f} px", fontsize=11)
    fig.tight_layout()
    fig.subplots_adjust(top=0.86)
    out = EXP / "figs/mep_cap"
    out.mkdir(parents=True, exist_ok=True)
    fig.savefig(out / "so_do_mep_cap.png", dpi=95)


if __name__ == "__main__":
    main()
