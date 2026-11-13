"""EXP-102 — ảnh mẫu vết mất (seed 0): 3 ô top-7 · 2 ô gate cả ảnh · 1 ô gộp dài · 2 ô 'box gần nhưng IoU thấp' ở RF thô.
Trắng = người vẽ (vết đang xét) · xanh = box cuối Hạng 1 · đỏ = box phủ vết bị loại (tốt nhất). Chọn theo thứ tự ảnh / vết (không chọn tay)."""
import sys
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
import tv102 as T  # noqa: E402

KHO = ROOT / "data" / "raw" / "linevue"


def main():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.patches import Rectangle
    from PIL import Image
    X82 = T._nap(next((ROOT / "experiments").glob("ALN-EXP-082_*/gop_moi.py")), "x082")
    G6 = X82._mod("ALN-EXP-046_*/g.py", "g046")
    cf, _ = G6._cau_hinh()
    bang = G6._bang_soi(cf)
    rcf = {"gate": cf["rf"]["gate"], "iom": cf["rf"]["iom"], "top_k": cf["rf"]["top_k"]}
    v = pd.read_csv(HERE / "vet_mat.csv", encoding="utf-8-sig").fillna("")
    v = v[v["seed"] == 0]
    chon = []
    for tap, buoc, n in (("pilot", "top7", 2), ("q4", "top7", 1), ("pilot", "gate", 1), ("q4", "gate", 1), ("pilot", "gop_dai", 1)):
        g = v[(v["tap"] == tap) & (v["buoc_mat_dau_tien"] == buoc)].drop_duplicates("anh").head(n)
        chon += [(tap, r) for _, r in g.iterrows()]
    for tap in ("pilot", "q4"):
        g = v[(v["tap"] == tap) & (v["loai_khong_phu"] == "gan_iou_thap")].head(1)
        chon += [(tap, r) for _, r in g.iterrows()]
    nap = {tap: G6.nap_tap(tap) for tap in ("pilot", "q4")}
    fig, axs = plt.subplots(2, 4, figsize=(16, 8.4))
    for ax, (tap, r) in zip(axs.flat, chon):
        anh, refs, bd, G, raw, mdir, seeds, no = nap[tap]
        a = next(x for x in anh if x["ma"] == r["anh"])
        m = a["ma"]
        mk = G6._mask_gian(mdir / f"{m}.png", cf["loc_dai_cap_k_px"])
        khe = G6._khe(a, cf, bang, mdir)[0]
        rf = [{"id": f"R{i}", "box": list(b["box"]), "score": b["score"]} for i, b in enumerate(raw(0).get(m, []))]
        t = G6.truy_vet_anh([], rf, rcf, mask=mk, khe_px=khe, nms="iou", u2="iou")
        bb = T.bo_theo_buoc(t)
        im = np.asarray(Image.open(KHO / a["path"]).convert("RGB"))
        gx, gy, gw, gh = next(x["box"] for x in refs[m] if x["id"] == r["vet_id"])
        pad = max(gw, gh) * 1.2 + 60
        x0, y0 = max(0, int(gx - pad)), max(0, int(gy - pad))
        x1, y1 = min(im.shape[1], int(gx + gw + pad)), min(im.shape[0], int(gy + gh + pad))
        ax.imshow(im[y0:y1, x0:x1])
        for b in bb["gop_dai"].values():
            ax.add_patch(Rectangle((b[0] - x0, b[1] - y0), b[2], b[3], fill=False, ec="#2e9d4a", lw=1.6))
        k = r["box_bi_loai"] or r["box_tho_tot"]
        if k and k in bb["tho"]:
            b = bb["tho"][k]
            ax.add_patch(Rectangle((b[0] - x0, b[1] - y0), b[2], b[3], fill=False, ec="#d92d20", lw=1.6, ls="--"))
        ax.add_patch(Rectangle((gx - x0, gy - y0), gw, gh, fill=False, ec="white", lw=1.8))
        diem = next((x["score"] for x in rf if x["id"] == k), None)
        nhan = {"top7": "mất ở top-7", "gate": "mất ở gate cả ảnh", "gop_dai": "mất ở gộp dài", "tho": "RF thô: gần, IoU thấp"}[r["buoc_mat_dau_tien"]]
        ax.set_title(f"{tap} {m} · {nhan}\nbox đỏ điểm {diem:.2f} · IoU {r['iou_tot']:.2f} · dài {r['dai_soi']} sợi" if diem is not None
                     else f"{tap} {m} · {nhan}", fontsize=9)
        ax.axis("off")
    for ax in list(axs.flat)[len(chon):]:
        ax.axis("off")
    fig.suptitle("EXP-102 — vết mất (seed 0) · trắng = người vẽ · xanh = box cuối Hạng 1 · đỏ nét đứt = box phủ vết bị loại", fontsize=11)
    fig.tight_layout()
    (HERE / "figs").mkdir(exist_ok=True)
    fig.savefig(HERE / "figs" / "mau_vet_mat.png", dpi=110)
    print("ô:", len(chon))


if __name__ == "__main__":
    main()
