"""ALN-EXP-026 độ vững khởi tạo Hydro (QĐ 113): RF-DETR COCO / Hydro 7 lớp / Hydro 1 lớp × seed 0–2 × fold 1–5 trên đủ 25 ảnh / 82 vết.
Công thức = EXP-021 / 022. Tận dụng lượt seed 0 fold 1–3 đã có (EXP-021 `T1_f*`, EXP-022 `hydro7_f*` / `hydro1_f*`); train mới 36 lượt.

    python scripts/run_exp.py ALN-EXP-026 -- python experiments/ALN-EXP-026_20261103_DO_VUNG_KHOI_TAO_HYDRO/dv.py --buoc train
    ... --buoc cham
"""
import argparse
import importlib.util
import json
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sp = importlib.util.spec_from_file_location("h", next((ROOT / "experiments").glob("ALN-EXP-022_*/h.py")))
H = importlib.util.module_from_spec(sp)
sp.loader.exec_module(H)            # A (EXP-021), E1, lay_nhap, nhánh khởi tạo của EXP-022
A, E1 = H.A, H.E1
RUNS = ROOT / "runs" / "ALN-EXP-026"
NEN = ROOT / "runs" / "ALN-EXP-021"
NHANH = {"coco": A.C["model"]["pretrain_weights"], "hydro7": H.C["nhanh"]["hydro7"]["khoi_tao"], "hydro1": H.C["nhanh"]["hydro1"]["khoi_tao"]}
SEEDS, FOLDS = (0, 1, 2), (1, 2, 3, 4, 5)


def cu(nh, s, f):
    """Lượt đã có (seed 0, fold 1–3): (thư mục model, tệp dự đoán) hoặc None."""
    if s != 0 or f > 3:
        return None
    if nh == "coco":
        return NEN / "models" / f"T1_f{f}", NEN / "preds" / f"T1_f{f}_last.json"
    return ROOT / "runs/ALN-EXP-022/models" / f"{nh}_f{f}", ROOT / "runs/ALN-EXP-022/preds" / f"{nh}_f{f}_last.json"


def thu_tu():
    """f4–5 seed 0 (3 nhánh) → seed 1 → seed 2 (README §2)."""
    out = [(nh, 0, f) for f in (4, 5) for nh in NHANH]
    out += [(nh, s, f) for s in (1, 2) for f in FOLDS for nh in NHANH]
    return out


def train():
    import rfdetr
    import torch
    for nh in ("hydro7", "hydro1"):
        H.kiem_sha(nh)
    b = A.C["box"]
    du = json.loads((NEN / "du_lieu.json").read_text(encoding="utf-8"))
    for nh, s, f in thu_tu():
        out = RUNS / "models" / f"{nh}_s{s}_f{f}"
        if (out / "train_info.json").exists():
            continue
        out.mkdir(parents=True, exist_ok=True)
        kw = {"num_classes": len(du["fold"][str(f)]["T1"]["classes"])} if nh == "hydro1" else {}
        A.G.preflight("train", dataset_dir=NEN / f"dataset_T1_f{f}", out_dir=out)      # FID-013 v1.2 §3.3b (QĐ 115) — chỉ thêm guard (câu 9)
        torch.cuda.reset_peak_memory_stats()
        t0 = time.time()
        m = rfdetr.RFDETRSmall(pretrain_weights=str(ROOT / NHANH[nh]), **kw)
        m.train(dataset_dir=str(NEN / f"dataset_T1_f{f}"), output_dir=str(out), epochs=b["epochs"], batch_size=b["batch_size"],
                grad_accum_steps=b["grad_accum_steps"], lr=b["lr"], num_workers=b["num_workers"], tensorboard=False, seed=s)
        last = out / "last.ckpt"
        info = {"nhanh": nh, "seed": s, "fold": f, "last": str(last.relative_to(ROOT)) if last.exists() else None,
                "giay": round(time.time() - t0, 1), "vram_dinh_mb": round(torch.cuda.max_memory_reserved() / 2 ** 20)}
        H._w(out / "train_info.json", info)
        print(json.dumps(info, ensure_ascii=False), flush=True)


def du_doan(nh, s, f):
    c = cu(nh, s, f)
    if c and c[1].exists():
        return json.loads(c[1].read_text(encoding="utf-8"))
    p = RUNS / "preds" / f"{nh}_s{s}_f{f}_last.json"
    if p.exists():
        return json.loads(p.read_text(encoding="utf-8"))
    if not (RUNS / "models" / f"{nh}_s{s}_f{f}" / "train_info.json").exists():
        return None                        # QĐ 116: dừng ở 30 / 36 lượt (ổ D đầy) — lượt chưa train bỏ qua, ghi vào `thieu`
    from PIL import Image
    import rfdetr
    ds, _, _ = A.nap()
    tinfo = json.loads((NEN / "tiles.json").read_text(encoding="utf-8"))
    kiem = json.loads((NEN / "du_lieu.json").read_text(encoding="utf-8"))["fold"][str(f)]["T1"]["kiem"]
    info = json.loads((RUNS / "models" / f"{nh}_s{s}_f{f}" / "train_info.json").read_text(encoding="utf-8"))
    m = rfdetr.RFDETRSmall(pretrain_weights=str(ROOT / info["last"]))
    out = {}
    for a in ds:
        if a["ma"] not in kiem:
            continue
        im = Image.open(ROOT / E1.CFG["lv"]["anh"] / a["path"]).convert("RGB")
        got = []
        for t in tinfo[a["ma"]]:
            d = m.predict(im.crop(tuple(int(round(v)) for v in t)), threshold=A.C["predict"]["min_score"])
            for (x1, y1, x2, y2), sc in zip(d.xyxy, d.confidence):
                got.append({"box": [float(x1) + t[0], float(y1) + t[1], float(x2 - x1), float(y2 - y1)], "score": float(sc)})
        out[a["ma"]] = A.nms_keep(got, A.C["predict"]["nms_iou"])
    H._w(p, out)
    return out


def cham():
    from autoline import tim_vung as tv
    ds, ref, crops = A.nap()
    c3 = dict(E1.CFG["cham"], iou=0.3, fp_nho_px=10, phu_ti_le=0.5)
    c5 = dict(E1.CFG["cham"], iou=0.5, fp_nho_px=10, phu_ti_le=0.5)
    sach = {a["ma"] for a in ds if not ref[a["ma"]]["box"]}
    kq, thieu = {}, []
    for nh in NHANH:
        kq[nh] = {}
        for s in SEEDS:
            raw = {}
            for f in FOLDS:
                x = du_doan(nh, s, f)
                if x is None:
                    thieu.append(f"{nh}_s{s}_f{f}")
                    continue
                raw.update(x)
            ds_k = [a for a in ds if a["ma"] in raw]
            pr_box = {m: H.lay_nhap(raw[m], 0.3, 0.5, 10) for m in raw}
            pr = {m: [(f"p{n:03d}", b) for n, b in enumerate(v)] for m, v in pr_box.items()}
            k3, _ = A._cham_tap(ds_k, ref, crops, pr, c3)
            k5, _ = A._cham_tap(ds_k, ref, crops, pr, c5)
            h3, h5 = A._tong(k3, ds_k, ref), A._tong(k5, ds_k, ref)
            ktc = tv.bootstrap(k3, "iou", 2000, 20261103)
            kq[nh][str(s)] = {"anh": len(ds_k), "P": h3["iou"]["p"], "R03": h3["iou"]["r"], "R03_ktc": ktc["r"], "R05": h5["iou"]["r"],
                              "R_tam": h3["tam"]["r"], "box_anh": h3["box_moi_anh"], "box_anh_sach": sum(len(pr_box[m]) for m in sach if m in pr_box),
                              "nho20_tam": h3["theo_canh_ngan"]["<20"]}
        r = [kq[nh][str(s)]["R03"] for s in SEEDS]
        p = [kq[nh][str(s)]["P"] or 0 for s in SEEDS]
        kq[nh]["tong"] = {"R03_tb": sum(r) / 3, "R03_min": min(r), "R03_max": max(r), "P_tb": sum(p) / 3, "P_min": min(p), "P_max": max(p)}
    tb = {nh: kq[nh]["tong"]["R03_tb"] for nh in NHANH}
    vung = all(tb[nh] >= tb["coco"] + 0.05 for nh in ("hydro7", "hydro1")) and \
        all(kq[nh][str(s)]["R03"] >= kq["coco"][str(s)]["R03"] for nh in ("hydro7", "hydro1") for s in SEEDS)
    d = [kq["hydro1"][str(s)]["R03"] - kq["hydro7"][str(s)]["R03"] for s in SEEDS]
    q2 = ("Hydro 1 lớp HƠN" if sum(d) / 3 >= 0.05 and all(x > 0 for x in d) else
          "Hydro 7 lớp HƠN" if sum(d) / 3 <= -0.05 and all(x < 0 for x in d) else "NGANG")
    out = {"loai": "khám phá (QĐ 102 / 113) — 25 ảnh / 82 vết / 5 ảnh sạch, 5 fold theo video, 3 seed; QĐ 116: dừng 30 / 36 lượt "
                   "(seed 2 chỉ fold 1–3 → ảnh kiểm theo seed ở `anh`)", "thieu": thieu, "ket_qua": kq,
           "muc_ghi_truoc": {"Q1": "VỮNG" if vung else "KHÔNG VỮNG", "Q2": q2, "R03_tb": tb, "hydro1_tru_hydro7_theo_seed": d}}
    for pth in (RUNS / "ket_qua.json", HERE / "ket_qua.json"):
        H._w(pth, out)
    for nh in NHANH:
        for s in SEEDS:
            h = kq[nh][str(s)]
            print(f"{nh:7s} s{s} P {h['P'] and round(h['P'], 3)!s:6} R@0,3 {h['R03']:.3f} KTC {tuple(round(x, 3) for x in h['R03_ktc'])} R@0,5 {h['R05']:.3f} "
                  f"R tâm {h['R_tam']:.3f} box/ảnh {h['box_anh']:.1f} ảnh sạch {h['box_anh_sach']} <20 {h['nho20_tam']}")
        print(nh, "tổng:", {k: round(v, 3) for k, v in kq[nh]["tong"].items()})
    print("mức ghi trước:", out["muc_ghi_truoc"])
    ve(kq)


def ve(kq):
    """dataviz: chấm = từng seed, gạch ngang = trung bình; màu theo nhánh (cam COCO · aqua Hydro 7 · vàng Hydro 1); 2 panel R @ 0,3 · P."""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    MAU = {"coco": "#eb6834", "hydro7": "#1baf7a", "hydro1": "#eda100"}
    TEN = {"coco": "COCO", "hydro7": "Hydro 7 lớp", "hydro1": "Hydro 1 lớp"}
    INK, INK2, NEN_ = "#0b0b0b", "#52514e", "#fcfcfb"
    fig, axs = plt.subplots(1, 2, figsize=(9.5, 3.9), facecolor=NEN_)
    for ax, key, nhan in ((axs[0], "R03", "R @ IoU 0,3 (82 vết)"), (axs[1], "P", "P @ IoU 0,3")):
        ax.set_facecolor(NEN_)
        for i, nh in enumerate(kq):
            ys = [kq[nh][str(s)][key] or 0 for s in SEEDS]
            ax.scatter([i] * 3, ys, s=60, color=MAU[nh], edgecolor=NEN_, linewidth=2, zorder=3)
            m = sum(ys) / 3
            ax.hlines(m, i - 0.25, i + 0.25, color=MAU[nh], linewidth=2)
            ax.text(i + 0.28, m, f"{m:.2f}", va="center", fontsize=8.5, color=INK)
        ax.set_xticks(range(len(kq)), [TEN[n] for n in kq], color=INK2)
        ax.set_title(nhan, fontsize=9.5, color=INK)
        ax.set_xlim(-0.5, len(kq) - 0.3)
        ax.spines[["top", "right"]].set_visible(False)
        ax.tick_params(colors=INK2)
        ax.grid(axis="y", alpha=0.25, color=INK2)
    fig.suptitle("Độ vững theo seed — chấm = seed 0 / 1 / 2 · gạch = trung bình · 25 ảnh, 5 fold theo video", fontsize=10, color=INK)
    fig.tight_layout()
    (HERE / "figs").mkdir(exist_ok=True)
    fig.savefig(HERE / "figs" / "dv_seed.png", dpi=140, facecolor=NEN_)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--buoc", required=True, choices=["train", "cham"])
    {"train": train, "cham": cham}[ap.parse_args().buoc]()
