"""ALN-EXP-021 thử nghiệm A — RF-DETR Small ô dải cáp (công thức LVL-EXP-056 R1-tile) trên pilot T11 chuẩn Hydro, 5-fold theo video.
README v1.0 APPROVED (QĐ 103; luật QĐ 102: chỉ cần xu hướng, không cắt chỉ số).

    python scripts/run_exp.py ALN-EXP-021 -- python experiments/ALN-EXP-021_20261103_A_RFDETR_TILE_PILOT_CHUAN_HYDRO/a.py --buoc du_lieu
    ... --buoc thu_kho | --buoc train --fold 1 [--nhanh T1] | --buoc cham --fold 1,2,3 [--nhanh T1]
Ô / box trong ô / NMS / coco: viết lại theo LVL-EXP-056 `exp056.py` (square_tiles, boxes_in_tile, nms_keep) và `lvl.stage2_rfdetr.coco_dataset`.
Thước + hàm chấm: ALN-EXP-019 (`nap_lv`, `_anh_lv`, `_du_lieu_lv`) + `autoline.tim_vung`.
"""
import argparse
import importlib.util
import json
import math
import os
import random
import shutil
import sys
import time
from collections import Counter
from pathlib import Path

import numpy as np
import yaml

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "src"))
from autoline import leak_guard as G  # noqa: E402  — FID-013 v1.2 §3.3b (QĐ 115): guard truoc moi lan dung tap / train
C = yaml.safe_load((HERE / "config.yaml").read_text(encoding="utf-8"))
RUNS = ROOT / "runs" / C["exp"]


def _mod(ten, tep):
    sp = importlib.util.spec_from_file_location(ten, tep)
    m = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)
    return m


E1 = _mod("e1", next((ROOT / "experiments").glob("ALN-EXP-019_*/e1.py")))


def _w(p, o):
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(o, ensure_ascii=False, indent=1), encoding="utf-8")


def _r(p):
    return json.loads(Path(p).read_text(encoding="utf-8"))


# ---------------------------------------------------------------- hình học ô (theo LVL-EXP-056)
def square_tiles(crop_xyxy, W, H, size=512, overlap=0.10):
    """Ô vuông `size` px độ phân giải gốc dọc trục dài khung cáp, chồng `overlap`, nằm trong ảnh."""
    x0, y0, x1, y1 = crop_xyxy
    vertical = (y1 - y0) >= (x1 - x0)
    a, b = (y0, y1) if vertical else (x0, x1)
    c = ((x0 + x1) / 2) if vertical else ((y0 + y1) / 2)
    L = b - a
    n = max(1, math.ceil((L - size * overlap) / (size * (1 - overlap)))) if L > size else 1
    step = (L - size) / (n - 1) if n > 1 else 0
    lim_c, lim_a = (W, H) if vertical else (H, W)
    cs = min(max(0, c - size / 2), max(0, lim_c - size))
    out = []
    for k in range(n):
        s = min(max(0, a + k * step), max(0, lim_a - size))
        out.append((cs, s, cs + size, s + size) if vertical else (s, cs, s + size, cs + size))
    return [tuple(round(v, 1) for v in t) for t in out]


def boxes_in_tile(boxes, tile, min_frac=0.5):
    tx0, ty0, tx1, ty1 = tile
    out = []
    for b in boxes:
        x, y, w, h = b["bbox"]
        ix0, iy0, ix1, iy1 = max(x, tx0), max(y, ty0), min(x + w, tx1), min(y + h, ty1)
        if ix1 <= ix0 or iy1 <= iy0 or (ix1 - ix0) * (iy1 - iy0) < min_frac * w * h:
            continue
        out.append({**b, "bbox": [ix0 - tx0, iy0 - ty0, ix1 - ix0, iy1 - iy0]})
    return out


def nms_keep(boxes, thr):
    from autoline import score
    keep = []
    for b in sorted(boxes, key=lambda b: -b["score"]):
        if all(score.iou(tuple(b["box"]), tuple(k["box"])) < thr for k in keep):
            keep.append(b)
    return keep


def coco_dataset(out_dir, ids, labels, paths, classes):
    out_dir.mkdir(parents=True, exist_ok=True)
    cid = {c: k + 1 for k, c in enumerate(classes)}
    imgs, anns = [], []
    for k, i in enumerate(sorted(ids), 1):
        p = Path(paths[i])
        name = i + p.suffix
        if not (out_dir / name).exists():
            try:
                os.link(p, out_dir / name)
            except OSError:
                shutil.copyfile(p, out_dir / name)
        imgs.append({"id": k, "file_name": name, "width": C["tile"]["size"], "height": C["tile"]["size"]})
        for l in labels.get(i, []):
            x, y, bw, bh = l["bbox"]
            anns.append({"id": len(anns) + 1, "image_id": k, "category_id": cid[l["class_id"]], "bbox": [x, y, bw, bh],
                         "area": bw * bh, "iscrowd": 0})
    (out_dir / "_annotations.coco.json").write_text(json.dumps({
        "images": imgs, "annotations": anns,
        "categories": [{"id": v, "name": c, "supercategory": "defect"} for c, v in cid.items()]}), encoding="utf-8")
    return {"images": len(imgs), "boxes": len(anns)}


# ---------------------------------------------------------------- dữ liệu
def nap():
    E1.kiem_khoa()
    ds, ref = E1.nap_lv()
    crops = {r["ma"]: r["crop_xyxy"] for r in _r(ROOT / C["dai_cap"])["anh"]}
    return ds, ref, crops


def chia_fold(ds):
    vids = sorted({a["video"] for a in ds})
    random.Random(C["seed_fold"]).shuffle(vids)
    n = C["so_fold"]
    return {v: (k % n) + 1 for k, v in enumerate(vids)}


def buoc_du_lieu():
    from PIL import Image
    ds, ref, crops = nap()
    G.preflight("train", images=[a["ma"] for a in ds], out_dir=RUNS)       # anh gold / cum khoa E3 -> dung, khong ghi tap nao
    fold = chia_fold(ds)
    tdir = RUNS / "tiles"
    tdir.mkdir(parents=True, exist_ok=True)
    tiles, tinfo = {}, {}
    for a in ds:
        im = Image.open(ROOT / E1.CFG["lv"]["anh"] / a["path"]).convert("RGB")
        ts = square_tiles(crops[a["ma"]], *im.size, C["tile"]["size"], C["tile"]["overlap"])
        tinfo[a["ma"]] = ts
        for k, t in enumerate(ts):
            tid = f"{a['ma']}__t{k}"
            p = tdir / f"{tid}.jpg"
            if not p.exists():
                im.crop(tuple(int(round(x)) for x in t)).save(p, "JPEG", quality=95)
            tiles[tid] = (a["ma"], t, str(p))
    lop_tat_ca = sorted({b["lop"] for a in ds for b in ref[a["ma"]]["box"]})
    tom = {"fold_video": fold, "lop": lop_tat_ca, "so_o": len(tiles), "fold": {}}
    for f in range(1, C["so_fold"] + 1):
        kiem = [a["ma"] for a in ds if fold[a["video"]] == f]
        train = [a["ma"] for a in ds if fold[a["video"]] != f]
        vid_tr, vid_k = {a["video"] for a in ds if a["ma"] in train}, {a["video"] for a in ds if a["ma"] in kiem}
        if vid_tr & vid_k:
            raise SystemExit(f"DỪNG: fold {f} chung video {vid_tr & vid_k}")
        for nh, kieu in C["nhanh"].items():
            classes = ["defect"] if kieu == "mot_lop" else lop_tat_ca

            def lbl(ma):
                return [{"bbox": b["bbox"], "class_id": "defect" if kieu == "mot_lop" else b["lop"]} for b in ref[ma]["box"]]
            rep = []
            if kieu != "mot_lop":
                tot = Counter(x["class_id"] for m in train for x in lbl(m))
                hiem = {k for k in classes if tot.get(k, 0) < C["rare_repeat"]["min_box"]}
                rep = [m for m in train if any(x["class_id"] in hiem for x in lbl(m))] * (C["rare_repeat"]["times"] - 1)
            L, P = {}, {}
            for tid, (ma, t, p) in tiles.items():
                L[tid] = boxes_in_tile(lbl(ma), t, C["tile"]["min_box_frac"])
                P[tid] = p
            tr_t = sorted(t for t in tiles if tiles[t][0] in train)
            va_t = sorted(t for t in tiles if tiles[t][0] in kiem)
            extra = {f"{t}__rep{k}": t for k, m in enumerate(rep) for t in tr_t if tiles[t][0] == m}
            for e, t in extra.items():
                L[e], P[e] = L[t], P[t]
            d = RUNS / f"dataset_{nh}_f{f}"
            cnt = {"train": coco_dataset(d / "train", tr_t + list(extra), L, P, classes),
                   "valid": coco_dataset(d / "valid", va_t, L, P, classes), "lap_hiem": len(extra)}
            tom["fold"].setdefault(str(f), {})[nh] = {"train_anh": len(train), "kiem_anh": len(kiem), "kiem": kiem,
                                                     "video_kiem": sorted(vid_k), "classes": classes, **cnt}
    _w(RUNS / "du_lieu.json", tom)
    _w(RUNS / "tiles.json", tinfo)
    print(json.dumps({k: v for k, v in tom.items() if k != "fold"}, ensure_ascii=False))
    for f, v in tom["fold"].items():
        print("fold", f, {nh: (x["train_anh"], x["kiem_anh"], x["train"], x["valid"]) for nh, x in v.items()})


# ---------------------------------------------------------------- train
def buoc_train(fold, nh, epochs=None):
    import rfdetr
    import torch
    out = RUNS / "models" / f"{nh}_f{fold}" if epochs is None else RUNS / "models" / f"thu_kho_{nh}_f{fold}"
    out.mkdir(parents=True, exist_ok=True)
    G.preflight("train", dataset_dir=RUNS / f"dataset_{nh}_f{fold}", out_dir=out)
    b = C["box"]
    torch.cuda.reset_peak_memory_stats()
    t0 = time.time()
    m = getattr(rfdetr, C["model"]["cls"])(pretrain_weights=str(ROOT / C["model"]["pretrain_weights"]))
    m.train(dataset_dir=str(RUNS / f"dataset_{nh}_f{fold}"), output_dir=str(out), epochs=epochs or b["epochs"], batch_size=b["batch_size"],
            grad_accum_steps=b["grad_accum_steps"], lr=b["lr"], num_workers=b["num_workers"], tensorboard=False, seed=C["seed"])
    best = out / "checkpoint_best_total.pth"
    last = out / "last.ckpt"
    info = {"nhanh": nh, "fold": fold, "epochs": epochs or b["epochs"], "best": str(best.relative_to(ROOT)) if best.exists() else None,
            "last": str(last.relative_to(ROOT)) if last.exists() else None, "giay": round(time.time() - t0, 1),
            "vram_dinh_mb": round(torch.cuda.max_memory_reserved() / 2 ** 20)}
    _w(out / "train_info.json", info)
    print(json.dumps(info, ensure_ascii=False))
    return info


def du_doan(fold, nh, ck, ten_model=None):
    from PIL import Image
    import rfdetr
    ds, _, _ = nap()
    tinfo = _r(RUNS / "tiles.json")
    info = _r(RUNS / "models" / (ten_model or f"{nh}_f{fold}") / "train_info.json")
    m = rfdetr.RFDETRSmall(pretrain_weights=str(ROOT / info[ck]))
    du = _r(RUNS / "du_lieu.json")["fold"][str(fold)][nh]
    classes = du["classes"]
    out = {}
    for a in ds:
        if a["ma"] not in du["kiem"]:
            continue
        im = Image.open(ROOT / E1.CFG["lv"]["anh"] / a["path"]).convert("RGB")
        got = []
        for t in tinfo[a["ma"]]:
            d = m.predict(im.crop(tuple(int(round(x)) for x in t)), threshold=C["predict"]["min_score"])
            for (x1, y1, x2, y2), s, c in zip(d.xyxy, d.confidence, d.class_id):
                got.append({"box": [float(x1) + t[0], float(y1) + t[1], float(x2 - x1), float(y2 - y1)], "score": float(s),
                            "lop": classes[int(c)] if int(c) < len(classes) else f"slot{int(c)}"})
        out[a["ma"]] = nms_keep(got, C["predict"]["nms_iou"])
    _w(RUNS / "preds" / f"{nh}_f{fold}_{ck}.json", out)
    return out


def buoc_thu_kho():
    """1 fold × 2 epoch: đường ống chạy + box ô → ảnh gốc khớp (box Andy đi xuôi vào ô rồi ngược ra)."""
    ds, ref, crops = nap()
    tinfo = _r(RUNS / "tiles.json")
    lech = 0.0
    for a in ds[:2]:
        for t in tinfo[a["ma"]]:
            for b in boxes_in_tile([{"bbox": x["bbox"]} for x in ref[a["ma"]]["box"]], t, 0.999):
                g = [b["bbox"][0] + t[0], b["bbox"][1] + t[1]]
                lech = max(lech, min(abs(g[0] - x["bbox"][0]) + abs(g[1] - x["bbox"][1]) for x in ref[a["ma"]]["box"]))
    print("lệch ô → gốc (px):", round(lech, 3))
    if lech > 1:
        raise SystemExit("DỪNG: quy đổi ô → gốc lệch > 1 px")
    buoc_train(1, "T1", epochs=2)
    p = du_doan(1, "T1", "last", ten_model="thu_kho_T1_f1")
    print("thử khô: dự đoán", sum(len(v) for v in p.values()), "box /", len(p), "ảnh")


# ---------------------------------------------------------------- chấm
def _cham_tap(ds_k, ref, crops, preds_by_ma, c):
    from autoline import score
    from autoline import tim_vung as tv
    kq, tl = [], []
    for a in ds_k:
        _, refs, bd, _ = E1._anh_lv(a, ref, None)
        pr = preds_by_ma.get(a["ma"], [])
        k = tv.cham_anh(pr, refs, bd, c, che_do="a")
        k.update(cum=a["video"], ma=a["ma"], tp_ref=[r["id"] for r in refs if r["id"] not in k["fn_id"]], so_pred=len(pr))
        kq.append(k)
        m = score.match([score.Pred(i, "a", "x", tuple(b)) for i, b in pr],
                        [score.GoldBox(r["id"], "a", "x", tuple(r["box"])) for r in refs], iou=0.1, by_class=False)
        bp, br = dict(pr), {r["id"]: r["box"] for r in refs}
        tl += [(bp[p][2] * bp[p][3]) / max(1e-6, br[g][2] * br[g][3]) for p, g, _ in m.pairs]
    return kq, tl


def _tong(kq, ds_k, ref):
    from autoline import tim_vung as tv
    refs = [r for a in ds_k for r in E1._anh_lv(a, ref, None)[1]]
    tp, hit = {i for k in kq for i in k["tp_ref"]}, {i for k in kq for i in k["vet_tim_thay"]}
    co = {"<20": [0, 0, 0], "20-40": [0, 0, 0], ">40": [0, 0, 0]}
    for r in refs:
        g = "<20" if r["canh"] < 20 else "20-40" if r["canh"] <= 40 else ">40"
        co[g][0] += r["id"] in tp
        co[g][1] += r["id"] in hit
        co[g][2] += 1
    return {"iou": tv.tong_hop(kq, "iou"), "tam": tv.tong_hop(kq, "tam"), "n_vet": len(refs), "hit_ref": sorted(hit),
            "box_moi_anh": sum(k["so_pred"] for k in kq) / max(1, len(kq)),
            "theo_canh_ngan": {k: {"tp_iou": v[0], "hit_tam": v[1], "n": v[2]} for k, v in co.items()}}


def buoc_cham(folds, nh):
    ds, ref, crops = nap()
    du = _r(RUNS / "du_lieu.json")["fold"]
    ma_k = [m for f in folds for m in du[str(f)][nh]["kiem"]]
    ds_k = [a for a in ds if a["ma"] in ma_k]
    out = {"nhanh": nh, "folds": folds, "anh_kiem": len(ds_k), "loai": "khám phá (QĐ 97) · QĐ 102: chỉ xu hướng", "model": {}, "gpt": {}}
    for ck in ("last", "best"):
        raw = {}
        for f in folds:
            p = RUNS / "preds" / f"{nh}_f{f}_{ck}.json"
            raw.update(_r(p) if p.exists() else du_doan(f, nh, ck))
        res = {}
        for iou in C["iou_do"]:
            c = dict(E1.CFG["cham"], iou=iou, fp_nho_px=10, phu_ti_le=0.5)
            for t in C["duong_nguong"]:
                pr = {m: [(f"r{n:03d}", tuple(b["box"])) for n, b in enumerate(v) if b["score"] >= t] for m, v in raw.items()}
                kq, tl = _cham_tap(ds_k, ref, crops, pr, c)
                h = _tong(kq, ds_k, ref)
                h["dien_tich_box_tren_vet_trung_vi"] = float(np.median(tl)) if tl else None
                res[f"iou{iou}_t{t}"] = h
            for K in C["top_k"]:
                pr = {m: [(f"r{n:03d}", tuple(b["box"])) for n, b in enumerate(sorted(v, key=lambda b: -b["score"])[:K or None])]
                      for m, v in raw.items()}
                kq, tl = _cham_tap(ds_k, ref, crops, pr, c)
                h = _tong(kq, ds_k, ref)
                h["dien_tich_box_tren_vet_trung_vi"] = float(np.median(tl)) if tl else None
                res[f"iou{iou}_top{K or 'all'}"] = h
        out["model"][ck] = res
    for ten, tep in (("v22", "goi_lv.jsonl"), ("mo", "goi_lv_mo.jsonl"), ("v23", "goi_lv_v23.jsonl")):
        _, _, rs = E1._du_lieu_lv(tep)
        pr = {a["ma"]: E1._anh_lv(a, ref, rs.get(f"lv|{a['ma']}|x1|0"))[0] for a in ds_k}
        out["gpt"][ten] = {}
        for iou in C["iou_do"]:
            c = dict(E1.CFG["cham"], iou=iou, fp_nho_px=10, phu_ti_le=0.5)
            kq, tl = _cham_tap(ds_k, ref, crops, pr, c)
            h = _tong(kq, ds_k, ref)
            h["dien_tich_box_tren_vet_trung_vi"] = float(np.median(tl)) if tl else None
            out["gpt"][ten][f"iou{iou}"] = h
    # xu hướng (README §2 bảng S2): checkpoint cuối, ngưỡng cố định, IoU 0,5 → R tâm (thước tâm không phụ thuộc iou)
    m = out["model"]["last"][f"iou0.5_t{C['nguong_co_dinh']}"]["tam"]["r"] or 0.0
    mb = max((v["tam"]["r"] or 0.0) for k, v in out["model"]["best"].items())
    g = out["gpt"]["v22"]["iou0.5"]["tam"]["r"] or 0.0
    xu = ("CÓ HIỆU QUẢ (rõ)" if m >= C["dung_som"]["gap_gpt"] * g and m > 0 else
          "KHÔNG HIỆU QUẢ (rõ)" if m < C["dung_som"]["gan_khong"] and mb < C["dung_som"]["gan_khong"] else "CHƯA RÕ")
    out["xu_huong"] = {"r_tam_model_cuoi_nguong_co_dinh": m, "r_tam_model_tot_nhat_lac_quan": mb, "r_tam_gpt_v22": g, "ket_luan": xu}
    tag = f"{nh}_f{''.join(map(str, folds))}"
    _w(RUNS / f"ket_qua_{tag}.json", out)
    _w(HERE / f"ket_qua_{tag}.json", out)
    L = out["model"]["last"]
    for k in (f"iou0.5_t{C['nguong_co_dinh']}", f"iou0.3_t{C['nguong_co_dinh']}", "iou0.3_top10", "iou0.3_topall", "iou0.1_t0.1"):
        h = L[k]
        print(f"model cuối {k:18s} P {h['iou']['p']} R {h['iou']['r']} · R tâm {h['tam']['r']} · box/ảnh {h['box_moi_anh']:.1f} · "
              f"S box/vết {h['dien_tich_box_tren_vet_trung_vi']} · <20 px {h['theo_canh_ngan']['<20']}")
    for ten, v in out["gpt"].items():
        h = v["iou0.3"]
        print(f"GPT {ten:4s} iou0.3 P {h['iou']['p']} R {h['iou']['r']} · R tâm {h['tam']['r']} · box/ảnh {h['box_moi_anh']:.1f}")
    print("XU HƯỚNG:", out["xu_huong"])


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--buoc", required=True, choices=["du_lieu", "thu_kho", "train", "cham"])
    ap.add_argument("--fold", default="1")
    ap.add_argument("--nhanh", default="T1")
    a = ap.parse_args()
    if a.buoc == "du_lieu":
        buoc_du_lieu()
    elif a.buoc == "thu_kho":
        buoc_thu_kho()
    elif a.buoc == "train":
        for f in map(int, a.fold.split(",")):
            buoc_train(f, a.nhanh)
    else:
        buoc_cham([int(x) for x in a.fold.split(",")], a.nhanh)
