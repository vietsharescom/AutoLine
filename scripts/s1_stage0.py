#!/usr/bin/env python3
"""S1 — chạy thử Stage 0 (kế hoạch pipeline_map `ke_hoach` S1, ALN-057; Andy #661 cách A, #664 "làm ngay").
Model nền RF-DETR Small 7 lớp Hydro train trên ảnh Hydro GỐC (RAW, không tô nền) → đề xuất trên ảnh LineVue gốc → Andy sửa CVAT.

  python scripts/s1_stage0.py dataset [--limit N] [--neg 1.0]   # B1: ô 512 quanh thân cáp → runs/S1/dataset/{train,valid}/_annotations.coco.json
  python scripts/s1_stage0.py train [--epochs 15] [--patience 3] [--dataset dataset_v2] [--max-steps N]  # B2 (đo nhanh) / B3 (train thật) → runs/S1/models/<tag>/

Dữ liệu: data/raw/cableinspect_ad (ảnh gốc) + box chuyên gia (data.load_hydro, rotation_correct) + tệp chia khoá projects/autoline/split.
Vị trí ô: hàng giữa của thân cáp lấy từ mask M_CORE của FID-003 (data/derived/…/manifest.json) — chỉ dùng để chọn vị trí cắt, điểm ảnh vẫn là ảnh GỐC.
Chia: valid = fold 0; train = fold 1–4 bỏ khung drop_f0 = 1 (vùng đệm chống rò của fold 0). Gold LineVue không đụng tới (đây là Hydro).
Ô: 512 × 512, 4 ô / khung theo trục x (x = 0, 469, 938, 1408), y căn giữa thân cáp. Box giữ khi ≥ 50 % diện tích nằm trong ô (cắt mép).
Ô không box: giữ theo tỉ lệ --neg so với số ô có box (seed cố định).
"""
import argparse
import collections
import csv
import hashlib
import json
import random
import sys
import time
from pathlib import Path

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))
from autoline import data, normalize  # noqa: E402

RAW = ROOT / "data" / "raw" / "cableinspect_ad"
SPLIT = ROOT / "projects" / "autoline" / "split"
DER = ROOT / "data" / "derived" / "cableinspect_ad_nen_v1_xam128"
OUT = ROOT / "runs" / "S1"
PRETRAIN = ROOT / "models" / "pretrain" / "rf-detr-small.pth"
LOP = ["broken strand", "welded strand", "bent strand", "long scratch", "crushed", "spaced strand", "deposit"]   # thứ tự class_id Hydro 1..7
TILE, XS, SEED = 512, (0, 469, 938, 1408), 20261102


def _y_center(mask_path):
    lab = np.asarray(Image.open(mask_path))
    rows = np.where((lab == normalize.M_CORE).any(axis=1))[0]
    return int(np.median(rows)) if rows.size else lab.shape[0] // 2


LUAT = {"v1": "giu manh khi >= 50 % dien tich box", "v2": "giu manh khi >= 50 % dien tich HOAC (dai theo truc x >= 64 px VA cao >= 50 % box)"}
VER = "v1"


def _clip(box, x0, y0, ver=None):
    """Manh box trong o (toa do o) hoac None. v2 (CONS-038 / GPT P0.1, gia thuyet dang ky truoc): box dai doc cap bi cat qua ranh o
    van giu manh du dai — 64 px ~ 1/2 be rong soi Hydro (EXP-016: 1 soi ~ 12,3 % be ngang cap ~ 296 px -> ~36 px; 64 px ~ 1,7 soi)."""
    ver = ver or VER
    x, y, w, h = box
    a0, b0, a1, b1 = max(x, x0), max(y, y0), min(x + w, x0 + TILE), min(y + h, y0 + TILE)
    if a1 <= a0 or b1 <= b0:
        return None
    ok = (a1 - a0) * (b1 - b0) >= 0.5 * w * h or (ver == "v2" and a1 - a0 >= 64 and b1 - b0 >= 0.5 * h)
    return [round(a0 - x0, 2), round(b0 - y0, 2), round(a1 - a0, 2), round(b1 - b0, 2)] if ok else None


def _cham(box, x0, y0):
    x, y, w, h = box
    return min(x + w, x0 + TILE) > max(x, x0) and min(y + h, y0 + TILE) > max(y, y0)


def dataset(limit=None, neg=1.0):
    global DSO
    t0 = time.time()
    DSO = OUT / f"dataset_{VER}"
    if DSO.exists() and (DSO / "INFO.json").exists():
        raise SystemExit(f"{DSO} da co — phien ban moi, khong ghi de (GPT P0.3)")
    ds = data.load_hydro(RAW, SPLIT, verify="manifest")
    frames = list(ds.frames.values()) if isinstance(ds.frames, dict) else list(ds.frames)
    gts = list(ds.gts.values()) if isinstance(ds.gts, dict) else list(ds.gts)
    split = {Path(r["tep"]).stem: r for r in csv.DictReader(open(SPLIT / "hydro_split_v1.csv", encoding="utf-8"))}
    man = {r["parent_image_id"]: r for r in json.loads((DER / "manifest.json").read_text(encoding="utf-8"))["records"]}
    by_frame = {}
    for g in gts:
        by_frame.setdefault(g.frame_id, []).append(g)
    rnd = random.Random(SEED)
    frames = sorted(frames, key=lambda f: f.frame_id)[:limit] if limit else sorted(frames, key=lambda f: f.frame_id)
    coco = {s: {"images": [], "annotations": [], "categories": [{"id": i + 1, "name": n, "supercategory": "none"} for i, n in enumerate(LOP)]}
            for s in ("train", "valid")}
    pos, negs, dem = {"train": [], "valid": []}, {"train": [], "valid": []}, {"bo_fold_trong": 0, "bo_dem_f0": 0}
    ds_rows, bo_khung = [], collections.Counter()
    for f in frames:
        stem = Path(f.filename).stem
        sp = split.get(stem)
        if not sp or sp["fold"] == "":
            dem["bo_fold_trong"] += 1
            bo_khung["fold_trong"] += len(by_frame.get(f.frame_id, []))
            continue
        part = "valid" if sp["fold"] == "0" else "train"
        if part == "train" and sp["drop_f0"] == "1":
            dem["bo_dem_f0"] += 1
            bo_khung["dem_f0"] += len(by_frame.get(f.frame_id, []))
            continue
        yc = _y_center(DER / man[stem]["mask_id"])
        y0 = min(max(0, yc - TILE // 2), f.height - TILE)
        fb = by_frame.get(f.frame_id, [])
        for g in fb:
            n_o = sum(1 for x0 in XS if _clip(g.box, x0, y0))
            ds_rows.append({"gt_id": g.gt_id, "anh": stem, "lop": g.label, "phan": part, "so_o": n_o,
                            "trang_thai": "roi" if n_o == 0 else ("nhan_ban" if n_o > 1 else "giu"),
                            "ly_do": "" if n_o else ("ngoai_dai_y" if not any(_cham(g.box, x0, y0) for x0 in XS) else "cat_duoi_nguong")})
        for x0 in XS:
            boxes = [(g, c) for g in fb if (c := _clip(g.box, x0, y0))]
            if boxes:
                pos[part].append((f, stem, x0, y0, boxes))
            elif sp["clean_status"] == "CONFIRMED_CLEAN" and not any(_cham(g.box, x0, y0) for g in fb):
                negs[part].append((f, stem, x0, y0, boxes))
    for part in ("train", "valid"):
        keep_neg = rnd.sample(negs[part], min(len(negs[part]), int(round(neg * len(pos[part])))))
        d = DSO / part
        d.mkdir(parents=True, exist_ok=True)
        for f, stem, x0, y0, boxes in sorted(pos[part] + keep_neg, key=lambda t: (t[1], t[2])):
            name = f"{stem}_x{x0}_y{y0}.jpg"
            if not (d / name).exists():
                Image.open(ROOT / f.path).convert("RGB").crop((x0, y0, x0 + TILE, y0 + TILE)).save(d / name, quality=95)
            iid = len(coco[part]["images"]) + 1
            coco[part]["images"].append({"id": iid, "file_name": name, "width": TILE, "height": TILE})
            for g, c in boxes:
                coco[part]["annotations"].append({"id": len(coco[part]["annotations"]) + 1, "image_id": iid, "category_id": LOP.index(g.label) + 1,
                                                  "bbox": c, "area": round(c[2] * c[3], 2), "iscrowd": 0})
        (d / "_annotations.coco.json").write_text(json.dumps(coco[part]), encoding="utf-8")
    with open(DSO / "doi_soat.csv", "w", newline="", encoding="utf-8") as fo:
        w = csv.DictWriter(fo, fieldnames=list(ds_rows[0]))
        w.writeheader()
        w.writerows(ds_rows)
    tt = collections.Counter(r["trang_thai"] for r in ds_rows)
    roi_lop = collections.Counter(r["lop"] for r in ds_rows if r["trang_thai"] == "roi")
    tong_lop = collections.Counter(r["lop"] for r in ds_rows)
    info = {"lenh": "dataset", "ver": VER, "luat": LUAT[VER], "doi_soat": {"box_tong": len(gts), "box_khung_bi_bo": dict(bo_khung),
            "box_trong_tap": len(ds_rows), "giu_1_o": tt["giu"], "nhan_ban_nhieu_o": tt["nhan_ban"], "roi": tt["roi"],
            "roi_ly_do": dict(collections.Counter(r["ly_do"] for r in ds_rows if r["trang_thai"] == "roi")),
            "roi_theo_lop": {l: f"{roi_lop[l]} / {tong_lop[l]}" for l in sorted(tong_lop)}},
            "o_am": "chi khung CONFIRMED_CLEAN, o khong cham box nao",
            "sha_annotations": {p: hashlib.sha256((DSO / p / "_annotations.coco.json").read_bytes()).hexdigest() for p in ("train", "valid")}, "limit": limit, "neg": neg, "seed": SEED, "tile": TILE, "xs": XS, "nguon_anh": "RAW (cách A)",
            **dem, **{f"{p}_o": len(coco[p]["images"]) for p in coco}, **{f"{p}_box": len(coco[p]["annotations"]) for p in coco},
            **{f"{p}_o_co_box": len(pos[p]) for p in pos}, "giay": round(time.time() - t0, 1)}
    (DSO / "INFO.json").write_text(json.dumps(info, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(info, ensure_ascii=False))


DATASET = "dataset_v2"   # B3 dùng dataset v2 (CONS-038 §4, rơi 1 / 3.560 box); V0 "dataset" chỉ còn để đối chiếu B1 / B2
MAX_EPOCHS, PATIENCE = 15, 3   # đăng ký trước B3 (CONS-038 §4, GPT P0): dừng sớm khi mAP valid không tăng 3 epoch liền; lưu best + last


def _sha_ann(ds):
    return {p: hashlib.sha256((ds / p / "_annotations.coco.json").read_bytes()).hexdigest() for p in ("train", "valid")}


def train(epochs, max_steps=None, tag=None, batch=2, accum=8, lr=1e-4, patience=PATIENCE):
    import rfdetr
    import torch
    ds = OUT / DATASET
    sha = _sha_ann(ds)   # khoá dữ liệu train vào INFO trước khi chạy
    tag = tag or (f"thu_{max_steps}buoc" if max_steps else f"e{epochs}")
    out = OUT / "models" / tag
    out.mkdir(parents=True, exist_ok=True)
    torch.cuda.reset_peak_memory_stats()
    t0 = time.time()
    m = rfdetr.RFDETRSmall(pretrain_weights=str(PRETRAIN))
    kw = dict(dataset_dir=str(ds), output_dir=str(out), epochs=epochs, batch_size=batch, grad_accum_steps=accum, lr=lr,
              num_workers=0, tensorboard=False, seed=SEED)
    if patience:
        kw.update(early_stopping=True, early_stopping_patience=patience)
    if max_steps:
        kw["max_steps"] = max_steps
    m.train(**kw)
    info = {"lenh": "train", "tag": tag, "dataset": DATASET, "sha_annotations": sha, "epochs": epochs, "patience": patience,
            "max_steps": max_steps, "batch": batch, "accum": accum, "lr": lr,
            "giay": round(time.time() - t0, 1), "vram_dinh_mb": round(torch.cuda.max_memory_reserved() / 2 ** 20),
            "rfdetr": getattr(rfdetr, "__version__", "?"), "pretrain": str(PRETRAIN.relative_to(ROOT))}
    (out / "INFO.json").write_text(json.dumps(info, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(info, ensure_ascii=False))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("lenh", choices=["dataset", "train"])
    ap.add_argument("--limit", type=int)
    ap.add_argument("--neg", type=float, default=1.0)
    ap.add_argument("--epochs", type=int, default=MAX_EPOCHS)
    ap.add_argument("--patience", type=int, default=PATIENCE)   # 0 = tắt dừng sớm
    ap.add_argument("--max-steps", type=int)
    ap.add_argument("--tag")
    ap.add_argument("--ver", default="v1", choices=["v1", "v2"])
    ap.add_argument("--dataset", default=DATASET)
    a = ap.parse_args()
    VER, DATASET = a.ver, a.dataset   # trước đây --dataset đọc nhưng không dùng → train lấy nhầm V0
    dataset(a.limit, a.neg) if a.lenh == "dataset" else train(a.epochs, a.max_steps, a.tag, patience=a.patience)
