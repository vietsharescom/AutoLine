"""ALN-EXP-063 (QĐ 210) — Đ2: train lại RF-DETR công thức `p23_hydro1` trên nhãn pilot lớp QĐ 138 + 12 vết chưa vẽ.

    python scripts/run_exp.py ALN-EXP-063 -- python experiments/ALN-EXP-063_20261109_TRAIN_LAI_NHAN_QD138/t63.py --buoc du_lieu
    ... --buoc train          (GPU máy Andy; nối tiếp được — bỏ qua model đã có train_info.json)
    ... --buoc du_doan        (GPU)
    ... --buoc cham           (CPU)

Fold OOF = đúng 5 fold theo video của `p23` (runs/ALN-EXP-021/du_lieu.json); ô = runs/ALN-EXP-021/tiles.
Khác `p23` OOF: (1) nhãn lớp QĐ 138 + 12 vết audit (giả thuyết) · (2) P17 / P19 KHÔNG vào train (QĐ 114 — p23 OOF cũ có) → ghi giới hạn.
Phần thuần (doi_lop · nhan_train · chia_fold · diem_vet) có test: tests/test_train_lai_qd138.py.
"""
import argparse
import hashlib
import importlib.util
import json
import sys
import time
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "src"))
RUNS = ROOT / "runs" / "ALN-EXP-063"
NEN = ROOT / "runs" / "ALN-EXP-021"
NHAN_QD138 = ROOT / "runs/ALN-176/cvat/pilot_t11_khoa_20261105_qd138.json"
LOAI = ("P17", "P19")                      # QĐ 114 — cùng cụm khung gold E3
SEEDS = (0, 1, 2)
FOLDS = (1, 2, 3, 4, 5)
LOP_TAM_AUDIT = "long scratch"             # như EXP-049: vết audit không có lớp → lớp tạm; chấm không theo lớp
KHOI_TAO = ROOT / "models/rfdetr_hydro_cal_production/checkpoint_best_total.pth"
KHOI_TAO_SHA = "df4ef674b27e2801f89c0d14dca30fac625ef7a2e33375d660f736baa4e8dccc"
BOX = {"epochs": 15, "batch_size": 2, "grad_accum_steps": 8, "lr": 1.0e-4, "num_workers": 0}   # = EXP-021 / 022 / 027
VALID_SO_O = 6


# ============================================================ phần thuần
def doi_lop(cu, moi):
    """So nhãn cũ ↔ QĐ 138 theo ảnh: toạ độ phải trùng (sắp theo bbox); trả {ma: [(lớp cũ, lớp mới)]} cho box đổi lớp."""
    out = {}
    for m in sorted(cu):
        a = sorted(((tuple(round(v, 1) for v in b["bbox"]), b["lop"]) for b in cu[m]["box"]))
        b_ = sorted(((tuple(round(v, 1) for v in b["bbox"]), b["lop"]) for b in moi[m]["box"]))
        if [x[0] for x in a] != [x[0] for x in b_]:
            raise SystemExit(f"DỪNG: toạ độ nhãn {m} khác giữa bản cũ và QĐ 138")
        d = [(x[1], y[1]) for x, y in zip(a, b_) if x[1] != y[1]]
        if d:
            out[m] = d
    return out


def nhan_train(moi, them, loai=LOAI):
    """Nhãn train = QĐ 138 (bỏ ảnh cấm) + box audit `vet_chua_ve` (lớp tạm, nguồn may_andy_xac_nhan)."""
    out = {}
    for m, x in moi.items():
        if m in loai:
            continue
        out[m] = {"box": [dict(b, nguon="andy_ve") for b in x["box"]]
                  + [{"lop": LOP_TAM_AUDIT, "bbox": list(b), "nguon": "may_andy_xac_nhan"} for b in them.get(m, [])]}
    return out


def chia_fold(ds_ma, kiem_theo_fold, loai=LOAI):
    """Fold OOF giữ nguyên ảnh kiểm của p23; train = phần còn lại trừ ảnh cấm."""
    out = {}
    for f, kiem in kiem_theo_fold.items():
        train = [m for m in ds_ma if m not in kiem and m not in loai]
        if set(train) & set(kiem):
            raise SystemExit(f"DỪNG: fold {f} chồng train / kiểm")
        out[f] = {"train": train, "kiem": list(kiem)}
    return out


def diem_vet(gt_xywh, preds):
    """Điểm RF cao nhất trong các box có TÂM nằm trong box vết (xywh); không có → 0."""
    x, y, w, h = gt_xywh
    best = 0.0
    for p in preds:
        b = p["box"]
        cx, cy = b[0] + b[2] / 2, b[1] + b[3] / 2
        if x <= cx <= x + w and y <= cy <= y + h:
            best = max(best, float(p["score"]))
    return best


# ============================================================ tiện ích
def _mod(glob, ten):
    sp = importlib.util.spec_from_file_location(ten, next((ROOT / "experiments").glob(glob)))
    m = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)
    return m


def _r(p):
    return json.loads(Path(p).read_text(encoding="utf-8"))


def _w(p, o):
    p = Path(p)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(o, ensure_ascii=False, indent=1), encoding="utf-8")


def _sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def _A():
    return _mod("ALN-EXP-021_*/a.py", "a021")


# ============================================================ bước
def buoc_du_lieu():
    A = _A()
    G6 = _mod("ALN-EXP-046_*/g.py", "g046")
    ds, ref_cu, _ = A.nap()
    ds_ma = [a["ma"] for a in ds]
    goc = _r(NHAN_QD138)
    moi = goc["anh"]
    dl = doi_lop({m: ref_cu[m] for m in ds_ma}, {m: moi[m] for m in ds_ma})
    them = G6._them_audit().get("pilot", {})
    nhan = nhan_train(moi, them)
    du = _r(NEN / "du_lieu.json")
    classes = du["lop"]                                       # giữ đầu 4 lớp như p23
    tinfo = _r(NEN / "tiles.json")
    fold = chia_fold(ds_ma, {f: v["T1"]["kiem"] for f, v in du["fold"].items()})
    A.G.preflight("train", images=sorted(nhan), out_dir=RUNS / "guard")      # ảnh gold / cùng cụm gold → dừng

    def lbl(m):
        return [{"bbox": b["bbox"], "class_id": b["lop"]} for b in nhan[m]["box"]]

    def dung(ten, train, valid_ids):
        A.G.preflight("train", images=sorted(train), out_dir=RUNS / "guard" / ten)       # FID-013 §3.3b — mỗi tập dựng qua guard
        tiles ={f"{m}__t{k}": (m, t) for m in train for k, t in enumerate(tinfo[m])}
        L = {t: A.boxes_in_tile(lbl(m), tt, A.C["tile"]["min_box_frac"]) for t, (m, tt) in tiles.items()}
        P = {t: str(NEN / "tiles" / f"{t}.jpg") for t in tiles}
        tot = Counter(b["lop"] for m in train for b in nhan[m]["box"])
        hiem = {k for k in classes if tot.get(k, 0) < A.C["rare_repeat"]["min_box"]}
        rep = [m for m in train if any(b["lop"] in hiem for b in nhan[m]["box"])] * (A.C["rare_repeat"]["times"] - 1)
        tr = sorted(tiles)
        extra = {f"{t}__rep{k}": t for k, m in enumerate(rep) for t in tr if tiles[t][0] == m}
        for e, t in extra.items():
            L[e], P[e] = L[t], P[t]
        va = valid_ids(tr)
        for t in va:
            if t not in L:
                m, k = t.split("__t")
                L[t] = A.boxes_in_tile(lbl(m) if m in nhan else [{"bbox": b["bbox"], "class_id": b["lop"]} for b in moi[m]["box"]],
                                       tinfo[m][int(k)], A.C["tile"]["min_box_frac"])
                P[t] = str(NEN / "tiles" / f"{t}.jpg")
        d = RUNS / f"dataset_{ten}"
        return {"train": A.coco_dataset(d / "train", tr + list(extra), L, P, classes),
                "valid": A.coco_dataset(d / "valid", va, L, P, classes), "lap_hiem": len(extra), "box_theo_lop": dict(tot)}

    info = {"nhan_qd138": str(NHAN_QD138.relative_to(ROOT)), "nhan_qd138_sha": _sha(NHAN_QD138), "classes": classes,
            "doi_lop": {m: [list(x) for x in v] for m, v in dl.items()}, "so_box_doi_lop": sum(len(v) for v in dl.values()),
            "vet_audit_pilot": {m: len(v) for m, v in them.items() if m not in LOAI},
            "box_theo_lop_cu": dict(Counter(b["lop"] for m in ds_ma if m not in LOAI for b in ref_cu[m]["box"])),
            "box_theo_lop_moi": dict(Counter(b["lop"] for m in nhan for b in nhan[m]["box"])),
            "loai_khoi_train": list(LOAI), "fold": {}}
    for f, v in fold.items():
        kiem_t = [f"{m}__t{k}" for m in v["kiem"] if m not in LOAI for k in range(len(tinfo[m]))]   # guard R20: không ô P17 / P19 kể cả valid
        info["fold"][f] = {"anh_train": v["train"], "kiem": v["kiem"], **dung(f"f{f}", v["train"], lambda tr, kt=kiem_t: kt)}
    info["full"] = {"anh_train": sorted(nhan), **dung("full", sorted(nhan), lambda tr: tr[:VALID_SO_O])}
    _w(RUNS / "du_lieu.json", info)
    print(json.dumps({k: v for k, v in info.items() if k != "fold"}, ensure_ascii=False)[:1500], flush=True)
    for f, v in info["fold"].items():
        print("fold", f, len(v["anh_train"]), v["kiem"], v["train"], v["valid"], flush=True)


def _viec_train():
    """Thứ tự: OOF mới s0 → p23 cũ s2 f4 / f5 (đối chứng thiếu) → OOF mới s1, s2 → cả pilot × 3 seed (cho Q4)."""
    # p23 cũ seed 2 fold 4 / 5 KHÔNG train lại được: dataset_T1_f4 / f5 cũ chứa P17 / P19 → guard R20 chặn (đúng) → so ghép cặp seed 0 / 1
    v = [("moi", s, f) for s in (0,) for f in FOLDS]
    v += [("moi", s, f) for s in (1, 2) for f in FOLDS]
    v += [("moi", s, "full") for s in SEEDS]
    return v


def _ten_model(loai, s, f):
    return f"{loai}_s{s}_f{f}" if f != "full" else f"{loai}_s{s}_full"


def _epoch_ckpt(p):
    import torch
    if not Path(p).exists():
        return None
    return torch.load(p, map_location="cpu", weights_only=False).get("epoch")


def buoc_train():
    import rfdetr
    import torch
    A = _A()
    if _sha(KHOI_TAO) != KHOI_TAO_SHA:
        raise SystemExit("DỪNG: sha khởi tạo Hydro 1 lớp lệch")
    du = _r(RUNS / "du_lieu.json")
    for loai, s, f in _viec_train():
        out = RUNS / "models" / _ten_model(loai, s, f)
        if (out / "train_info.json").exists():
            continue
        ds_dir = (NEN / f"dataset_T1_f{f}") if loai == "p23cu" else (RUNS / f"dataset_{'full' if f == 'full' else f'f{f}'}")
        A.G.preflight("train", dataset_dir=ds_dir, out_dir=out)
        torch.cuda.reset_peak_memory_stats()
        t0 = time.time()
        ghi_chu = None
        if out.exists() and (out / "last.ckpt").exists() and _epoch_ckpt(out / "last.ckpt") == BOX["epochs"] - 1:
            ghi_chu = "train xong lượt trước, lỗi khoá tệp Windows khi rf-detr strip checkpoint_best_total (WinError 5); last.ckpt đủ epoch — nhận, không train lại"
        else:
            m = rfdetr.RFDETRSmall(pretrain_weights=str(KHOI_TAO), num_classes=len(du["classes"]))
            try:
                m.train(dataset_dir=str(ds_dir), output_dir=str(out), epochs=BOX["epochs"], batch_size=BOX["batch_size"],
                        grad_accum_steps=BOX["grad_accum_steps"], lr=BOX["lr"], num_workers=BOX["num_workers"], tensorboard=False, seed=s)
            except PermissionError as e:
                if _epoch_ckpt(out / "last.ckpt") != BOX["epochs"] - 1:
                    raise
                ghi_chu = f"lỗi khoá tệp sau khi train xong ({e.__class__.__name__}); last.ckpt đủ epoch — nhận"
        for c in out.glob("checkpoint_*.ckpt"):
            c.unlink()
        info = {"loai": loai, "seed": s, "fold": f, "dataset": str(ds_dir.relative_to(ROOT)), "last": str((out / "last.ckpt").relative_to(ROOT)),
                "giay": round(time.time() - t0, 1), "vram_dinh_mb": round(torch.cuda.max_memory_reserved() / 2 ** 20)}
        if ghi_chu:
            info["ghi_chu"] = ghi_chu
        _w(out / "train_info.json", info)
        print(json.dumps(info, ensure_ascii=False), flush=True)


def _du_doan_anh(m, A, im, tiles):
    got = []
    for t in tiles:
        d = m.predict(im.crop(tuple(int(round(x)) for x in t)), threshold=A.C["predict"]["min_score"])
        for (x1, y1, x2, y2), sc, c in zip(d.xyxy, d.confidence, d.class_id):
            got.append({"box": [float(x1) + t[0], float(y1) + t[1], float(x2 - x1), float(y2 - y1)], "score": float(sc), "class_id": int(c)})
    return A.nms_keep(got, A.C["predict"]["nms_iou"])


def buoc_du_doan():
    from PIL import Image
    import rfdetr
    A = _A()
    E1 = A.E1
    ds, _, _ = A.nap()
    path = {a["ma"]: a["path"] for a in ds}
    tinfo = _r(NEN / "tiles.json")
    du = _r(RUNS / "du_lieu.json")
    for loai, s, f in _viec_train():
        if f == "full":
            continue
        p = RUNS / "preds" / f"{_ten_model(loai, s, f)}.json"
        if p.exists():
            continue
        m = rfdetr.RFDETRSmall(pretrain_weights=str(ROOT / _r(RUNS / "models" / _ten_model(loai, s, f) / "train_info.json")["last"]))
        kiem = du["fold"][str(f)]["kiem"]
        out = {}
        for ma in kiem:
            if ma in LOAI:
                continue
            im = Image.open(ROOT / E1.CFG["lv"]["anh"] / path[ma]).convert("RGB")
            out[ma] = _du_doan_anh(m, A, im, tinfo[ma])
        _w(p, out)
        print(f"{p.name}: {sum(len(v) for v in out.values())} box", flush=True)
    T = _mod("ALN-EXP-032_*/tp.py", "tp")
    dq, _ = T.nap_q4()
    crops = {r["ma"]: r["crop_xyxy"] for r in T._r(T.Q4 / "dai_cap" / "dai_cap.json")["anh"]}
    for s in SEEDS:
        p = RUNS / "q4" / "preds" / f"moi_s{s}_full.json"
        if p.exists():
            continue
        m = rfdetr.RFDETRSmall(pretrain_weights=str(ROOT / _r(RUNS / "models" / _ten_model("moi", s, "full") / "train_info.json")["last"]))
        out = {}
        for a in dq:
            im = Image.open(ROOT / T.S0.E1_CFG["lv"]["anh"] / a["path"]).convert("RGB")
            out[a["ma"]] = _du_doan_anh(m, A, im, A.square_tiles(crops[a["ma"]], *im.size, A.C["tile"]["size"], A.C["tile"]["overlap"]))
        _w(p, out)
        print(f"{p.name}: {sum(len(v) for v in out.values())} box Q4", flush=True)


def pred_oof(loai, s):
    """Gộp dự đoán OOF 5 fold → {ma: [box]}. p23 cũ: EXP-022 (s0 f1–3) / EXP-026 (còn lại) / EXP-063 (s2 f4–5 nếu train thêm)."""
    out = {}
    for f in FOLDS:
        if loai == "moi":
            p = RUNS / "preds" / f"moi_s{s}_f{f}.json"
        else:
            p = (ROOT / "runs/ALN-EXP-022/preds" / f"hydro1_f{f}_last.json") if s == 0 and f <= 3 else \
                (ROOT / "runs/ALN-EXP-026/preds" / f"hydro1_s{s}_f{f}_last.json")
            if not p.exists():
                p = RUNS / "preds" / f"p23cu_s{s}_f{f}.json"
        out.update(_r(p))
    return out


def buoc_cham():
    C = _mod("ALN-EXP-063_*/cham63.py", "cham63")
    C.cham()


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--buoc", required=True, choices=("du_lieu", "train", "du_doan", "cham", "tat_ca"))
    a = ap.parse_args(argv)
    for b in (("du_lieu", "train", "du_doan", "cham") if a.buoc == "tat_ca" else (a.buoc,)):
        globals()[f"buoc_{b}"]()


if __name__ == "__main__":
    main()
