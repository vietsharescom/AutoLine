"""ALN-EXP-024 U5 (QĐ 108): gộp nháp GPT v2.3 + RF-DETR; cổng ảnh RF-DETR bỏ cả box GPT trên ảnh RF-DETR coi là sạch. Offline, 0 USD.
Biến thể khai trước README §2: U2 · U5-0,2 / 0,3 / 0,35 · U1-g0,3 — cho từng nguồn RF-DETR (--nguon coco,hydro7,hydro1).
"""
import argparse
import importlib.util
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sp = importlib.util.spec_from_file_location("h", next((ROOT / "experiments").glob("ALN-EXP-022_*/h.py")))
H = importlib.util.module_from_spec(sp)
sp.loader.exec_module(H)            # dùng lại A (EXP-021), E1, iomin / nms_iomin / lay_nhap của EXP-022
A, E1 = H.A, H.E1
OUT = ROOT / "runs" / "ALN-EXP-024"


def doc(nguon):
    raw = {}
    for f in (1, 2, 3):
        p = (ROOT / "runs" / "ALN-EXP-021" / "preds" / f"T1_f{f}_last.json" if nguon == "coco"
             else ROOT / "runs" / "ALN-EXP-022" / "preds" / f"{nguon}_f{f}_last.json")
        raw.update(json.loads(p.read_text(encoding="utf-8")))
    return raw


def main(nguon_ds):
    ds, ref, crops = A.nap()
    _, _, rs = E1._du_lieu_lv("goi_lv_v23.jsonl")
    c3 = dict(E1.CFG["cham"], iou=0.3, fp_nho_px=10, phu_ti_le=0.5)
    c5 = dict(E1.CFG["cham"], iou=0.5, fp_nho_px=10, phu_ti_le=0.5)
    kq = {}
    for ng in nguon_ds:
        raw = doc(ng)
        ds_k = [a for a in ds if a["ma"] in raw]
        sach = {a["ma"] for a in ds_k if not ref[a["ma"]]["box"]}
        co_vet = {a["ma"] for a in ds_k} - sach
        G = {a["ma"]: [tuple(b) for _, b in E1._anh_lv(a, ref, rs.get(f"lv|{a['ma']}|x1|0"))[0]] for a in ds_k}
        R = {m: H.lay_nhap(raw[m], 0.3, 0.5, 10) for m in raw}
        diem = {m: max((b["score"] for b in raw[m]), default=0.0) for m in raw}

        def gop(m, loc=True):
            bx = [(b, 2.0) for b in G[m]] + [(b, 1.0 - i * 1e-3) for i, b in enumerate(R.get(m, []))]
            return [b[0] for b in (H.nms_iomin(bx) if loc else bx)]

        def do(pr_box):
            pr = {m: [(f"p{n:03d}", b) for n, b in enumerate(v)] for m, v in pr_box.items()}
            k3, _ = A._cham_tap(ds_k, ref, crops, pr, c3)
            k5, _ = A._cham_tap(ds_k, ref, crops, pr, c5)
            h3, h5 = A._tong(k3, ds_k, ref), A._tong(k5, ds_k, ref)
            return {"P": h3["iou"]["p"], "R03": h3["iou"]["r"], "R05": h5["iou"]["r"], "R_tam": h3["tam"]["r"],
                    "box_anh": h3["box_moi_anh"], "box_anh_sach": sum(len(pr_box[m]) for m in sach),
                    "anh_co_vet_bi_chan": sum(1 for m in co_vet if not pr_box[m])}

        bien = {"U2": {m: gop(m) for m in G}}
        for g in (0.2, 0.3, 0.35):
            bien[f"U5-{g}"] = {m: (gop(m) if diem[m] >= g else []) for m in G}
        bien["U1-g0.3"] = {m: (gop(m, loc=False) if diem[m] >= 0.3 else []) for m in G}
        kq[ng] = {t: do(v) for t, v in bien.items()}
        u2, u5 = kq[ng]["U2"], kq[ng]["U5-0.3"]
        giam = 1 - u5["box_anh_sach"] / max(1, u2["box_anh_sach"])
        dr = u2["R03"] - u5["R03"]
        kq[ng]["muc_ghi_truoc"] = ("CÓ ÍCH" if giam >= 0.5 and dr <= 0.02 else "ĐÁNH ĐỔI" if giam >= 0.5 else "KHÔNG ÍCH") + \
            f" (box sạch −{giam:.0%}, R @ 0,3 −{dr:.3f})"
    out = {"loai": "khám phá (QĐ 102 / 108) — 15 ảnh kiểm fold 1–3, 43 vết, 4 ảnh sạch", "ket_qua": kq}
    for p in (OUT / "u5.json", HERE / "u5.json"):
        H._w(p, out)
    for ng, v in kq.items():
        for t, h in v.items():
            if isinstance(h, dict):
                print(f"{ng:7s} {t:8s} P {h['P'] and round(h['P'], 3)!s:6} R@0,3 {round(h['R03'], 3):5} R@0,5 {round(h['R05'], 3):5} "
                      f"R tâm {round(h['R_tam'], 3):5} box/ảnh {h['box_anh']:4.1f} ảnh sạch {h['box_anh_sach']:3d} ảnh có vết bị chặn {h['anh_co_vet_bi_chan']}")
        print(ng, "mức ghi trước:", v["muc_ghi_truoc"])
    ve(kq)


def ve(kq):
    """dataviz: 2 panel cùng trục x (biến thể): box trên ảnh sạch · R @ 0,3; màu theo nguồn RF-DETR (slot cam / aqua / vàng)."""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    MAU = {"coco": "#eb6834", "hydro7": "#1baf7a", "hydro1": "#eda100"}
    INK, INK2, NEN = "#0b0b0b", "#52514e", "#fcfcfb"
    bien = [t for t in next(iter(kq.values())) if t != "muc_ghi_truoc"]
    fig, axs = plt.subplots(1, 2, figsize=(10, 3.8), facecolor=NEN)
    for ax, key, nhan in ((axs[0], "box_anh_sach", "box trên 4 ảnh sạch"), (axs[1], "R03", "R @ IoU 0,3 (43 vết)")):
        ax.set_facecolor(NEN)
        w = 0.8 / len(kq)
        for j, (ng, v) in enumerate(kq.items()):
            xs = [i + (j - (len(kq) - 1) / 2) * w for i in range(len(bien))]
            ys = [v[t][key] for t in bien]
            ax.bar(xs, ys, width=w - 0.03, color=MAU.get(ng, "#6250d6"), edgecolor=NEN, linewidth=2, label=f"RF-DETR {ng}")
            for x, y in zip(xs, ys):
                ax.text(x, y, f"{y:.2f}" if key == "R03" else str(y), ha="center", va="bottom", fontsize=7.5, color=INK)
        ax.set_xticks(range(len(bien)), bien, color=INK2, fontsize=8.5)
        ax.set_title(nhan, fontsize=9.5, color=INK)
        ax.spines[["top", "right"]].set_visible(False)
        ax.tick_params(colors=INK2)
        ax.grid(axis="y", alpha=0.25, color=INK2)
    h, l = axs[1].get_legend_handles_labels()
    fig.legend(h, l, frameon=False, fontsize=8.5, labelcolor=INK2, ncol=3, loc="lower center")
    fig.suptitle("U5 — cổng ảnh RF-DETR áp cho cả nháp GPT (gộp với GPT v2.3)", fontsize=10, color=INK)
    fig.tight_layout(rect=(0, 0.07, 1, 1))
    (HERE / "figs").mkdir(exist_ok=True)
    fig.savefig(HERE / "figs" / "u5.png", dpi=140, facecolor=NEN)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--nguon", default="coco")
    main(ap.parse_args().nguon.split(","))
