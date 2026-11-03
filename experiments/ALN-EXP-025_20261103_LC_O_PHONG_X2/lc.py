"""ALN-EXP-025 L-c (QĐ 112): RF-DETR ô dải phóng ×2 — lưới ô 256 × 256 gốc (2 chiều) → phóng 512, khởi tạo Hydro 1 lớp.
Mọi thứ khác = EXP-022 `hydro1` (phép chia, lặp lớp hiếm, công thức, thước, cách lấy nháp).

    python scripts/run_exp.py ALN-EXP-025 -- python experiments/ALN-EXP-025_20261103_LC_O_PHONG_X2/lc.py --buoc du_lieu
    ... --buoc thu_kho | --buoc train | --buoc cham
"""
import argparse
import importlib.util
import json
import math
import time
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sp = importlib.util.spec_from_file_location("h", next((ROOT / "experiments").glob("ALN-EXP-022_*/h.py")))
H = importlib.util.module_from_spec(sp)
sp.loader.exec_module(H)            # A (EXP-021), E1, lay_nhap, C của EXP-022
A, E1 = H.A, H.E1
RUNS = ROOT / "runs" / "ALN-EXP-025"
NEN = ROOT / "runs" / "ALN-EXP-021"
O, PHONG, CHONG, FOLDS = 256, 2, 0.10, (1, 2, 3)
KHOI_TAO = H.C["nhanh"]["hydro1"]


def truc(a, b, lim):
    """Các điểm bắt đầu ô cỡ O phủ [a, b], chồng CHONG, nằm trong [0, lim]."""
    L = b - a
    n = max(1, math.ceil((L - O * CHONG) / (O * (1 - CHONG)))) if L > O else 1
    st = (L - O) / (n - 1) if n > 1 else 0
    return [min(max(0, a + k * st), max(0, lim - O)) for k in range(n)] if L > O else [min(max(0, (a + b) / 2 - O / 2), max(0, lim - O))]


def luoi(crop, W, Hh):
    x0, y0, x1, y1 = crop
    return [(round(x, 1), round(y, 1), round(x + O, 1), round(y + O, 1)) for y in truc(y0, y1, Hh) for x in truc(x0, x1, W)]


def phong_box(bs):
    return [{**b, "bbox": [v * PHONG for v in b["bbox"]]} for b in bs]


def du_lieu():
    from PIL import Image
    ds, ref, crops = A.nap()
    A.G.preflight("train", images=[a["ma"] for a in ds], out_dir=RUNS)     # FID-013 v1.2 §3.3b (QĐ 115)
    tom_cu = json.loads((NEN / "du_lieu.json").read_text(encoding="utf-8"))
    fold_video = tom_cu["fold_video"]
    tdir = RUNS / "tiles"
    tdir.mkdir(parents=True, exist_ok=True)
    tiles, tinfo = {}, {}
    for a in ds:
        im = Image.open(ROOT / E1.CFG["lv"]["anh"] / a["path"]).convert("RGB")
        ts = luoi(crops[a["ma"]], *im.size)
        tinfo[a["ma"]] = ts
        for k, t in enumerate(ts):
            tid = f"{a['ma']}__t{k}"
            p = tdir / f"{tid}.jpg"
            if not p.exists():
                im.crop(tuple(int(round(v)) for v in t)).resize((O * PHONG, O * PHONG), Image.BICUBIC).save(p, "JPEG", quality=95)
            tiles[tid] = (a["ma"], t, str(p))
    classes = tom_cu["lop"]
    tom = {"o": O, "phong": PHONG, "so_o": len(tiles), "fold": {}}
    for f in FOLDS:
        kiem = [a["ma"] for a in ds if fold_video[a["video"]] == f]
        train = [a["ma"] for a in ds if fold_video[a["video"]] != f]
        assert kiem == tom_cu["fold"][str(f)]["T1"]["kiem"], f"fold {f} lệch EXP-021"

        def lbl(ma):
            return [{"bbox": b["bbox"], "class_id": b["lop"]} for b in ref[ma]["box"]]
        tot = Counter(x["class_id"] for m in train for x in lbl(m))
        hiem = {k for k in classes if tot.get(k, 0) < A.C["rare_repeat"]["min_box"]}
        rep = [m for m in train if any(x["class_id"] in hiem for x in lbl(m))] * (A.C["rare_repeat"]["times"] - 1)
        L, P = {}, {}
        for tid, (ma, t, p) in tiles.items():
            L[tid] = phong_box(A.boxes_in_tile(lbl(ma), t, A.C["tile"]["min_box_frac"]))
            P[tid] = p
        tr_t = sorted(t for t in tiles if tiles[t][0] in train)
        va_t = sorted(t for t in tiles if tiles[t][0] in kiem)
        extra = {f"{t}__rep{k}": t for k, m in enumerate(rep) for t in tr_t if tiles[t][0] == m}
        for e, t in extra.items():
            L[e], P[e] = L[t], P[t]
        d = RUNS / f"dataset_f{f}"
        cnt = {"train": A.coco_dataset(d / "train", tr_t + list(extra), L, P, classes),
               "valid": A.coco_dataset(d / "valid", va_t, L, P, classes), "lap_hiem": len(extra)}
        tom["fold"][str(f)] = {"train_anh": len(train), "kiem": kiem, "classes": classes, **cnt}
        print("fold", f, cnt)
    H._w(RUNS / "du_lieu.json", tom)
    H._w(RUNS / "tiles.json", tinfo)
    print("số ô:", len(tiles), "(×1 EXP-021:", tom_cu["so_o"], ")")


def thu_kho():
    """Box Andy → ô → ×2 → ÷2 + gốc ô: lệch ≤ 1 px với phần box nằm trong ô (kiểm quy đổi)."""
    ds, ref, _ = A.nap()
    tinfo = json.loads((RUNS / "tiles.json").read_text(encoding="utf-8"))
    lech, n = 0.0, 0
    for a in ds:
        for t in tinfo[a["ma"]]:
            for b in A.boxes_in_tile([{"bbox": x["bbox"]} for x in ref[a["ma"]]["box"]], t, 0.5):
                x, y, w, h = [v * PHONG for v in b["bbox"]]
                g = (x / PHONG + t[0], y / PHONG + t[1], w / PHONG, h / PHONG)
                ix0, iy0 = b["bbox"][0] + t[0], b["bbox"][1] + t[1]
                lech = max(lech, abs(g[0] - ix0), abs(g[1] - iy0))
                n += 1
    print(f"thử khô: {n} box qua ô, lệch tối đa {lech:.3f} px")
    assert lech <= 1.0


def train():
    import rfdetr
    import torch
    H.kiem_sha("hydro1")
    b = H.C["box"]
    for f in FOLDS:
        out = RUNS / "models" / f"f{f}"
        if (out / "train_info.json").exists():
            continue
        out.mkdir(parents=True, exist_ok=True)
        so_lop = len(json.loads((RUNS / "du_lieu.json").read_text(encoding="utf-8"))["fold"][str(f)]["classes"])
        A.G.preflight("train", dataset_dir=RUNS / f"dataset_f{f}", out_dir=out)       # FID-013 v1.2 §3.3b (QĐ 115)
        torch.cuda.reset_peak_memory_stats()
        t0 = time.time()
        m = rfdetr.RFDETRSmall(pretrain_weights=str(ROOT / KHOI_TAO["khoi_tao"]), num_classes=so_lop)
        m.train(dataset_dir=str(RUNS / f"dataset_f{f}"), output_dir=str(out), epochs=b["epochs"], batch_size=b["batch_size"],
                grad_accum_steps=b["grad_accum_steps"], lr=b["lr"], num_workers=b["num_workers"], tensorboard=False, seed=H.C["seed"])
        last = out / "last.ckpt"
        info = {"fold": f, "last": str(last.relative_to(ROOT)) if last.exists() else None, "giay": round(time.time() - t0, 1),
                "vram_dinh_mb": round(torch.cuda.max_memory_reserved() / 2 ** 20)}
        H._w(out / "train_info.json", info)
        print(json.dumps(info, ensure_ascii=False))


def du_doan(f):
    p = RUNS / "preds" / f"f{f}_last.json"
    if p.exists():
        return json.loads(p.read_text(encoding="utf-8"))
    from PIL import Image
    import rfdetr
    ds, _, _ = A.nap()
    tinfo = json.loads((RUNS / "tiles.json").read_text(encoding="utf-8"))
    kiem = json.loads((RUNS / "du_lieu.json").read_text(encoding="utf-8"))["fold"][str(f)]["kiem"]
    info = json.loads((RUNS / "models" / f"f{f}" / "train_info.json").read_text(encoding="utf-8"))
    m = rfdetr.RFDETRSmall(pretrain_weights=str(ROOT / info["last"]))
    out, t0 = {}, time.time()
    for a in ds:
        if a["ma"] not in kiem:
            continue
        im = Image.open(ROOT / E1.CFG["lv"]["anh"] / a["path"]).convert("RGB")
        got = []
        for t in tinfo[a["ma"]]:
            o = im.crop(tuple(int(round(v)) for v in t)).resize((O * PHONG, O * PHONG), Image.BICUBIC)
            d = m.predict(o, threshold=A.C["predict"]["min_score"])
            for (x1, y1, x2, y2), s in zip(d.xyxy, d.confidence):
                got.append({"box": [float(x1) / PHONG + t[0], float(y1) / PHONG + t[1], float(x2 - x1) / PHONG, float(y2 - y1) / PHONG],
                            "score": float(s)})
        out[a["ma"]] = A.nms_keep(got, A.C["predict"]["nms_iou"])
    H._w(p, out)
    print(f"fold {f}: suy luận {time.time() - t0:.1f} s / {len(out)} ảnh")
    return out


def cham():
    ds, ref, crops = A.nap()
    c3 = dict(E1.CFG["cham"], iou=0.3, fp_nho_px=10, phu_ti_le=0.5)
    c5 = dict(E1.CFG["cham"], iou=0.5, fp_nho_px=10, phu_ti_le=0.5)
    nguon = {"x1 (EXP-022 hydro1)": {}, "x2 (L-c)": {}}
    for f in FOLDS:
        nguon["x1 (EXP-022 hydro1)"].update(json.loads((ROOT / f"runs/ALN-EXP-022/preds/hydro1_f{f}_last.json").read_text(encoding="utf-8")))
        nguon["x2 (L-c)"].update(du_doan(f))
    ds_k = [a for a in ds if a["ma"] in nguon["x2 (L-c)"]]
    sach = {a["ma"] for a in ds_k if not ref[a["ma"]]["box"]}
    refs = {r["id"]: r for a in ds_k for r in E1._anh_lv(a, ref, None)[1]}
    kq = {}
    for ten, raw in nguon.items():
        pr_box = {m: H.lay_nhap(raw[m], 0.3, 0.5, 10) for m in raw}
        pr = {m: [(f"p{n:03d}", b) for n, b in enumerate(v)] for m, v in pr_box.items()}
        k3, _ = A._cham_tap(ds_k, ref, crops, pr, c3)
        k5, _ = A._cham_tap(ds_k, ref, crops, pr, c5)
        h3, h5 = A._tong(k3, ds_k, ref), A._tong(k5, ds_k, ref)
        tp = {i for k in k3 for i in k["tp_ref"]}
        lop = {}
        for i, r in refs.items():
            lop.setdefault(r.get("lop", "?"), [0, 0])
            lop[r.get("lop", "?")][0] += i in tp
            lop[r.get("lop", "?")][1] += 1
        kq[ten] = {"P": h3["iou"]["p"], "R03": h3["iou"]["r"], "R05": h5["iou"]["r"], "R_tam": h3["tam"]["r"],
                   "box_anh": h3["box_moi_anh"], "box_anh_sach": sum(len(pr_box[m]) for m in sach),
                   "theo_canh_ngan": h3["theo_canh_ngan"], "theo_lop_iou03": {k: f"{v[0]} / {v[1]}" for k, v in sorted(lop.items())}}
    x1, x2 = kq["x1 (EXP-022 hydro1)"], kq["x2 (L-c)"]
    nho = x2["theo_canh_ngan"]["<20"]["hit_tam"] - x1["theo_canh_ngan"]["<20"]["hit_tam"]
    dR = x2["R03"] - x1["R03"]
    def ls(h):                       # tỉ lệ long scratch đúng @ IoU 0,3
        a, b = h["theo_lop_iou03"].get("long scratch", "0 / 1").split(" / ")
        return int(a) / max(1, int(b))
    tinfo = json.loads((RUNS / "du_lieu.json").read_text(encoding="utf-8"))
    xau = dR < -0.05 or ls(x2) < ls(x1) - 0.05 or x2["box_anh"] > 1.5 * x1["box_anh"]
    if nho <= 0:                      # README §2: vết < 20 px không tăng
        muc = "KHÔNG GIÚP"
    elif xau:                         # vết nhỏ tăng nhưng R / long scratch giảm > 0,05 hoặc box / ảnh > +50 %
        muc = "ĐÁNH ĐỔI"
    elif nho >= 2:
        muc = "GIÚP VẾT NHỎ"
    else:                             # +1 vết nhỏ = trong nhiễu (README: ±1 vết là nhiễu)
        muc = "KHÔNG RÕ (+1 vết nhỏ)"
    out = {"loai": "xu hướng (QĐ 102 / 112) — 15 ảnh kiểm fold 1–3, 43 vết, 4 ảnh sạch", "so_o_x2": tinfo["so_o"],
           "ket_qua": kq, "muc_ghi_truoc": {"vet_nho_them": nho, "dR03": dR, "ket": muc}}
    for p in (RUNS / "ket_qua.json", HERE / "ket_qua.json"):
        H._w(p, out)
    for t, h in kq.items():
        print(f"{t:22s} P {h['P'] and round(h['P'], 3)!s:6} R@0,3 {round(h['R03'], 3):5} R@0,5 {round(h['R05'], 3):5} R tâm {round(h['R_tam'], 3):5} "
              f"box/ảnh {h['box_anh']:4.1f} ảnh sạch {h['box_anh_sach']:3d} cỡ {h['theo_canh_ngan']} lớp {h['theo_lop_iou03']}")
    print("mức ghi trước:", out["muc_ghi_truoc"])
    ve(kq)


def ve(kq):
    """dataviz: 2 nguồn (vàng = ×1, tím = ×2), cột theo nhóm cỡ vết (hit ghép tâm) + R chung; số ghi trực tiếp."""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    MAU = {"x1 (EXP-022 hydro1)": "#eda100", "x2 (L-c)": "#6250d6"}
    INK, INK2, NEN_ = "#0b0b0b", "#52514e", "#fcfcfb"
    nhom = [("<20", "vết < 20 px"), ("20-40", "20–40 px"), (">40", "> 40 px")]
    fig, axs = plt.subplots(1, 2, figsize=(10, 3.9), facecolor=NEN_, gridspec_kw={"width_ratios": [3, 2]})
    for ax in axs:
        ax.set_facecolor(NEN_)
    w = 0.38
    for j, (ten, h) in enumerate(kq.items()):
        xs = [i + (j - 0.5) * w for i in range(len(nhom))]
        ys = [h["theo_canh_ngan"][g]["hit_tam"] / max(1, h["theo_canh_ngan"][g]["n"]) for g, _ in nhom]
        axs[0].bar(xs, ys, width=w - 0.03, color=MAU[ten], edgecolor=NEN_, linewidth=2, label=ten)
        for x, (g, _), y in zip(xs, nhom, ys):
            axs[0].text(x, y + 0.01, f"{h['theo_canh_ngan'][g]['hit_tam']}/{h['theo_canh_ngan'][g]['n']}", ha="center", va="bottom", fontsize=8, color=INK)
        for i, key in enumerate(("R03", "R05", "P")):
            axs[1].bar(i + (j - 0.5) * w, h[key] or 0, width=w - 0.03, color=MAU[ten], edgecolor=NEN_, linewidth=2)
            axs[1].text(i + (j - 0.5) * w, (h[key] or 0) + 0.01, f"{(h[key] or 0):.2f}", ha="center", va="bottom", fontsize=8, color=INK)
    axs[0].set_xticks(range(len(nhom)), [n for _, n in nhom], color=INK2)
    axs[0].set_title("Tỉ lệ vết chạm tâm theo cỡ (cạnh ngắn)", fontsize=9.5, color=INK)
    axs[1].set_xticks(range(3), ["R @ 0,3", "R @ 0,5", "P"], color=INK2)
    axs[1].set_title("Chỉ số chung (15 ảnh kiểm)", fontsize=9.5, color=INK)
    for ax in axs:
        ax.spines[["top", "right"]].set_visible(False)
        ax.tick_params(colors=INK2)
        ax.grid(axis="y", alpha=0.25, color=INK2)
    h, l = axs[0].get_legend_handles_labels()
    fig.legend(h, l, frameon=False, fontsize=8.5, labelcolor=INK2, ncol=2, loc="lower center")
    fig.suptitle("L-c — RF-DETR Hydro 1 lớp: ô 512 gốc (×1) vs ô 256 phóng ×2", fontsize=10, color=INK)
    fig.tight_layout(rect=(0, 0.08, 1, 1))
    (HERE / "figs").mkdir(exist_ok=True)
    fig.savefig(HERE / "figs" / "lc_so_sanh.png", dpi=140, facecolor=NEN_)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--buoc", required=True, choices=["du_lieu", "thu_kho", "train", "cham"])
    b = ap.parse_args().buoc
    {"du_lieu": du_lieu, "thu_kho": thu_kho, "train": train, "cham": cham}[b]()
