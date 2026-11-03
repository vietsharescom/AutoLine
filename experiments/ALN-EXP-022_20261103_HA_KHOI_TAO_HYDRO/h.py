"""ALN-EXP-022 H-a / H-a1 (QĐ 108): RF-DETR ô dải khởi tạo từ checkpoint Hydro thay COCO — mọi thứ khác = EXP-021.

    python scripts/run_exp.py ALN-EXP-022 -- python experiments/ALN-EXP-022_20261103_HA_KHOI_TAO_HYDRO/h.py --buoc train --nhanh hydro7
    ... --buoc cham --nhanh hydro7[,hydro1]
Dữ liệu ô, tiles, phép chia, hàm chấm: dùng nguyên của EXP-021 (`a.py`) + E1. Mốc COCO = dự đoán đã lưu runs/ALN-EXP-021/preds/T1_f*_last.json.
"""
import argparse
import hashlib
import importlib.util
import json
import time
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
C = yaml.safe_load((HERE / "config.yaml").read_text(encoding="utf-8"))
RUNS = ROOT / "runs" / C["exp"]
NEN = ROOT / "runs" / C["nen"]
sp = importlib.util.spec_from_file_location("a", next((ROOT / "experiments").glob(f"{C['nen']}_*/a.py")))
A = importlib.util.module_from_spec(sp)
sp.loader.exec_module(A)
E1 = A.E1


def _w(p, o):
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(o, ensure_ascii=False, indent=1), encoding="utf-8")


def kiem_sha(nh):
    n = C["nhanh"][nh]
    h = hashlib.sha256((ROOT / n["khoi_tao"]).read_bytes()).hexdigest()
    if h != n["sha256"]:
        raise SystemExit(f"sha khởi tạo {nh} lệch: {h}")


def train(nh):
    import rfdetr
    import torch
    kiem_sha(nh)
    b = C["box"]
    for f in C["folds"]:
        out = RUNS / "models" / f"{nh}_f{f}"
        if (out / "train_info.json").exists():
            print("đã có", out)
            continue
        out.mkdir(parents=True, exist_ok=True)
        A.G.preflight("train", dataset_dir=NEN / f"dataset_T1_f{f}", out_dir=out)      # FID-013 v1.2 §3.3b (QĐ 115)
        torch.cuda.reset_peak_memory_stats()
        t0 = time.time()
        # checkpoint ít lớp hơn dữ liệu (hydro1: 1 lớp < 4 lớp pilot) → khai num_classes để RF-DETR tạo đầu lớp mới (backbone / decoder
        # vẫn nạp từ checkpoint); không khai thì RF-DETR giữ số lớp checkpoint → nhãn vượt chỉ số, lỗi CUDA (lượt …155956z-bfcc61)
        so_lop = len(json.loads((NEN / "du_lieu.json").read_text(encoding="utf-8"))["fold"][str(f)]["T1"]["classes"])
        kw = {"num_classes": so_lop} if nh == "hydro1" else {}
        m = rfdetr.RFDETRSmall(pretrain_weights=str(ROOT / C["nhanh"][nh]["khoi_tao"]), **kw)
        m.train(dataset_dir=str(NEN / f"dataset_T1_f{f}"), output_dir=str(out), epochs=b["epochs"], batch_size=b["batch_size"],
                grad_accum_steps=b["grad_accum_steps"], lr=b["lr"], num_workers=b["num_workers"], tensorboard=False, seed=C["seed"])
        last = out / "last.ckpt"
        info = {"nhanh": nh, "fold": f, "khoi_tao": C["nhanh"][nh]["khoi_tao"], "last": str(last.relative_to(ROOT)) if last.exists() else None,
                "giay": round(time.time() - t0, 1), "vram_dinh_mb": round(torch.cuda.max_memory_reserved() / 2 ** 20)}
        _w(out / "train_info.json", info)
        print(json.dumps(info, ensure_ascii=False))


def du_doan(nh, f):
    """= A.du_doan, nhưng đọc model EXP-022 và ghi preds vào runs/ALN-EXP-022."""
    p = RUNS / "preds" / f"{nh}_f{f}_last.json"
    if p.exists():
        return json.loads(p.read_text(encoding="utf-8"))
    from PIL import Image
    import rfdetr
    ds, _, _ = A.nap()
    tinfo = json.loads((NEN / "tiles.json").read_text(encoding="utf-8"))
    du = json.loads((NEN / "du_lieu.json").read_text(encoding="utf-8"))["fold"][str(f)]["T1"]
    info = json.loads((RUNS / "models" / f"{nh}_f{f}" / "train_info.json").read_text(encoding="utf-8"))
    m = rfdetr.RFDETRSmall(pretrain_weights=str(ROOT / info["last"]))
    out = {}
    for a in ds:
        if a["ma"] not in du["kiem"]:
            continue
        im = Image.open(ROOT / E1.CFG["lv"]["anh"] / a["path"]).convert("RGB")
        got = []
        for t in tinfo[a["ma"]]:
            d = m.predict(im.crop(tuple(int(round(x)) for x in t)), threshold=A.C["predict"]["min_score"])
            for (x1, y1, x2, y2), s in zip(d.xyxy, d.confidence):
                got.append({"box": [float(x1) + t[0], float(y1) + t[1], float(x2 - x1), float(y2 - y1)], "score": float(s)})
        out[a["ma"]] = A.nms_keep(got, A.C["predict"]["nms_iou"])
    _w(p, out)
    return out


def iomin(a, b):
    ix0, iy0 = max(a[0], b[0]), max(a[1], b[1])
    ix1, iy1 = min(a[0] + a[2], b[0] + b[2]), min(a[1] + a[3], b[1] + b[3])
    if ix1 <= ix0 or iy1 <= iy0:
        return 0.0
    return (ix1 - ix0) * (iy1 - iy0) / max(1e-6, min(a[2] * a[3], b[2] * b[3]))


def nms_iomin(bx, t=0.5):
    keep = []
    for b in sorted(bx, key=lambda b: -b[1]):
        if all(iomin(b[0], k[0]) < t for k in keep):
            keep.append(b)
    return keep


def lay_nhap(v, gate=None, iom=None, top_k=None):
    v = sorted(v, key=lambda b: -b["score"])
    if gate is not None and (not v or v[0]["score"] < gate):
        return []
    bx = [(tuple(b["box"]), b["score"]) for b in v]
    if iom is not None:
        bx = nms_iomin(bx, iom)
    return [b[0] for b in (bx[:top_k] if top_k else bx)]


def cham(nhanh):
    ds, ref, crops = A.nap()
    _, _, rs = E1._du_lieu_lv(Path(C["gop_gpt"]["tep"]).name)
    c3 = dict(E1.CFG["cham"], iou=0.3, fp_nho_px=10, phu_ti_le=0.5)
    c5 = dict(E1.CFG["cham"], iou=0.5, fp_nho_px=10, phu_ti_le=0.5)
    nguon = {"coco (EXP-021)": {}}
    for f in C["folds"]:
        nguon["coco (EXP-021)"].update(json.loads((NEN / "preds" / f"T1_f{f}_last.json").read_text(encoding="utf-8")))
    for nh in nhanh:
        nguon[nh] = {}
        for f in C["folds"]:
            nguon[nh].update(du_doan(nh, f))
    ds_k = [a for a in ds if a["ma"] in nguon["coco (EXP-021)"]]
    sach = {a["ma"] for a in ds_k if not ref[a["ma"]]["box"]}
    G = {a["ma"]: [tuple(b) for _, b in E1._anh_lv(a, ref, rs.get(f"lv|{a['ma']}|x1|0"))[0]] for a in ds_k}
    md, cu = C["lay_nhap"]["mac_dinh"], C["lay_nhap"]["cu"]

    def do(pr_box):
        pr = {m: [(f"p{n:03d}", b) for n, b in enumerate(v)] for m, v in pr_box.items()}
        k3, _ = A._cham_tap(ds_k, ref, crops, pr, c3)
        k5, _ = A._cham_tap(ds_k, ref, crops, pr, c5)
        h3, h5 = A._tong(k3, ds_k, ref), A._tong(k5, ds_k, ref)
        return {"P": h3["iou"]["p"], "R03": h3["iou"]["r"], "R05": h5["iou"]["r"], "R_tam": h3["tam"]["r"],
                "box_anh": h3["box_moi_anh"], "box_anh_sach": sum(len(pr_box.get(m, [])) for m in sach),
                "nho20_tam": h3["theo_canh_ngan"]["<20"]["hit_tam"]}

    kq = {}
    for ten, raw in nguon.items():
        R = {m: lay_nhap(raw[m], md["gate"], md["iomin"], md["top_k"]) for m in raw}
        R10 = {m: lay_nhap(raw[m], top_k=cu["top_k"]) for m in raw}
        U2 = {m: [b[0] for b in nms_iomin([(b, 2.0) for b in G[m]] + [(b, 1.0 - i * 1e-3) for i, b in enumerate(R.get(m, []))])] for m in G}
        kq[ten] = {"mac_dinh": do(R), "top10_cu": do(R10), "gop_U2_gpt": do(U2)}
    kq["GPT v2.3 (mốc)"] = {"mac_dinh": do(G)}
    coco = kq["coco (EXP-021)"]["mac_dinh"]["R03"]
    muc = {nh: ("GIÚP" if kq[nh]["mac_dinh"]["R03"] - coco >= C["ghi_truoc"]["giup"] else
                "HẠI" if coco - kq[nh]["mac_dinh"]["R03"] >= C["ghi_truoc"]["giup"] else "NGANG") for nh in nhanh}
    tg = {nh: [json.loads((RUNS / "models" / f"{nh}_f{f}" / "train_info.json").read_text(encoding="utf-8")).get("giay") for f in C["folds"]] for nh in nhanh}
    out = {"loai": "khám phá (QĐ 102 / 108) — 15 ảnh kiểm fold 1–3, 43 vết, IoU 0,3 trừ R05", "anh_kiem": len(ds_k), "anh_sach": len(sach),
           "ket_qua": kq, "muc_ghi_truoc": muc, "giay_train": tg}
    for p in (RUNS / f"ket_qua_{'_'.join(nhanh)}.json", HERE / f"ket_qua_{'_'.join(nhanh)}.json"):
        _w(p, out)
    for ten, v in kq.items():
        for cach, h in v.items():
            print(f"{ten:16s} {cach:11s} P {h['P'] and round(h['P'], 3)!s:6} R@0,3 {round(h['R03'], 3):5} R@0,5 {round(h['R05'], 3):5} "
                  f"R tâm {round(h['R_tam'], 3):5} box/ảnh {h['box_anh']:4.1f} ảnh sạch {h['box_anh_sach']:3d} <20 {h['nho20_tam']}")
    print("mức ghi trước:", muc, "· giây train:", tg)
    ve(kq)


def ve(kq):
    """dataviz: slot 1 xanh = GPT, 2 cam = COCO, 3 aqua = hydro7, 4 vàng = hydro1; nhóm cột theo cách lấy nháp; số ghi trực tiếp."""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    MAU = {"GPT v2.3 (mốc)": "#2a78d6", "coco (EXP-021)": "#eb6834", "hydro7": "#1baf7a", "hydro1": "#eda100"}
    TEN = {"GPT v2.3 (mốc)": "GPT v2.3", "coco (EXP-021)": "RF-DETR · COCO", "hydro7": "RF-DETR · Hydro 7 lớp", "hydro1": "RF-DETR · Hydro 1 lớp"}
    INK, INK2, NEN_ = "#0b0b0b", "#52514e", "#fcfcfb"
    cach = [("mac_dinh", "nháp riêng (cách mặc định)"), ("gop_U2_gpt", "gộp U2 với GPT v2.3")]
    nguon = [k for k in MAU if k in kq]
    fig, ax = plt.subplots(figsize=(9, 4.4), facecolor=NEN_)
    ax.set_facecolor(NEN_)
    w = 0.8 / len(nguon)
    for i, (ck, nhan) in enumerate(cach):
        for j, k in enumerate(nguon):
            if ck not in kq[k]:
                continue
            v = kq[k][ck]["R03"]
            x = i + (j - (len(nguon) - 1) / 2) * w
            ax.bar(x, v, width=w - 0.03, color=MAU[k], edgecolor=NEN_, linewidth=2, label=TEN[k] if i == 0 else None)
            ax.text(x, v + 0.01, f"{v:.2f}", ha="center", va="bottom", fontsize=8.5, color=INK)
    ax.set_xticks(range(len(cach)), [c[1] for c in cach], color=INK2)
    ax.set_ylabel("R @ IoU 0,3 (43 vết, 15 ảnh kiểm)", color=INK2)
    ax.set_ylim(0, 0.7)
    ax.set_title("Khởi tạo RF-DETR: COCO vs checkpoint Hydro — cùng ~20 ảnh LineVue train", fontsize=10, color=INK)
    ax.legend(frameon=False, fontsize=8.5, labelcolor=INK2, ncol=4, loc="upper center", bbox_to_anchor=(0.5, -0.1))
    ax.spines[["top", "right"]].set_visible(False)
    ax.tick_params(colors=INK2)
    ax.grid(axis="y", alpha=0.25, color=INK2)
    fig.tight_layout()
    (HERE / "figs").mkdir(exist_ok=True)
    fig.savefig(HERE / "figs" / "ha_so_sanh.png", dpi=140, facecolor=NEN_)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--buoc", required=True, choices=["train", "cham"])
    ap.add_argument("--nhanh", default="hydro7")
    a = ap.parse_args()
    nh = a.nhanh.split(",")
    if a.buoc == "train":
        for x in nh:
            train(x)
    else:
        cham(nh)
