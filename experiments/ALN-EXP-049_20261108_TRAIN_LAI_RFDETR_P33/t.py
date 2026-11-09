"""ALN-EXP-049 (ALN-199, QĐ 198) — train lại RF-DETR: pilot 23 + L01 10 + 13 box Andy xác nhận, công thức p23_hydro1 giữ nguyên.

    python scripts/run_exp.py ALN-EXP-049 -- python experiments/ALN-EXP-049_20261108_TRAIN_LAI_RFDETR_P33/t.py --buoc tat_ca

Bước: du_lieu → train (3 seed) → du_doan (Q4) → cham (đường cơ sở p23 vs p33; chỉ detector + pipeline B0). 0 USD, GPU máy.
"""
import argparse
import hashlib
import importlib.util
import json
import sys
import time
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "src"))
RUNS = ROOT / "runs" / "ALN-199"
SEEDS = (0, 1, 2)
LOAI = ("P17", "P19")                         # QĐ 114 — cùng cụm khung gold E3
L01_NHAN = ROOT / "runs/ALN-176/cvat/stage1_L01_khoa_20261105_qd138.json"
L01_DC = ROOT / "runs/STAGE1/lo_L01/dai_cap/dai_cap.json"
L01_DS = ROOT / "runs/STAGE1/lo_L01/danh_sach.json"
LOP_TAM_AUDIT = "long scratch"                # QĐ 198: box vet_chua_ve không có lớp → lớp tạm (lớp chiếm 77 %); chấm không theo lớp


def _mod(glob, ten):
    sp = importlib.util.spec_from_file_location(ten, next((ROOT / "experiments").glob(glob)))
    m = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)
    return m


def _r(p):
    return json.loads(Path(p).read_text(encoding="utf-8"))


def _w(p, o):
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(o, ensure_ascii=False, indent=1), encoding="utf-8")


def _sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def gop_nhan(p_ref, l01_ref, them):
    """Thuần: nhãn train = pilot (bỏ P17 / P19) + L01 + box audit (nguồn may_andy_xac_nhan). → {ma: {"box": [...]}}."""
    out = {}
    for m, x in p_ref.items():
        if m in LOAI:
            continue
        out[m] = {"box": [dict(b, nguon="andy_ve") for b in x["box"]]}
    for m, x in l01_ref.items():
        out[m] = {"box": [dict(b, nguon="andy_kiem_nhap") for b in x["box"]]}
    for bo in them.values():
        for m, bs in bo.items():
            if m in out:
                out[m]["box"] += [{"lop": LOP_TAM_AUDIT, "bbox": list(b), "nguon": "may_andy_xac_nhan"} for b in bs]
    return out


def buoc_du_lieu():
    from PIL import Image
    S0 = _mod("ALN-EXP-027_*/s0.py", "s0")
    G6 = _mod("ALN-EXP-046_*/g.py", "g046")
    A, G = S0.A, S0.G
    d = S0.nap()
    l01 = _r(L01_NHAN)["anh"]
    dc = {r["ma"]: r for r in _r(L01_DC)["anh"]}
    by_sha = {a["sha256"]: a for a in _r(L01_DS)["anh"]}
    l01_ds = [{"ma": m, "path": by_sha[dc[m]["anh_sha256"]]["path"]} for m in sorted(l01)]
    anh = [a for a in d["p_ds"] if a["ma"] not in LOAI] + l01_ds
    crop = {**d["p_crop"], **{m: dc[m]["crop_xyxy"] for m in l01}}
    them = G6._them_audit()
    them = {"pilot": them.get("pilot", {}), "l01": them.get("l01", {})}
    ref = gop_nhan(d["p_ref"], l01, them)
    G.preflight("train", images=[a["ma"] for a in anh], out_dir=RUNS / "guard" / "p33")
    tdir = RUNS / "tiles"
    tdir.mkdir(parents=True, exist_ok=True)
    tiles = {}
    for a in anh:
        im = Image.open(S0.RAW / a["path"]).convert("RGB")
        for k, t in enumerate(A.square_tiles(crop[a["ma"]], *im.size, A.C["tile"]["size"], A.C["tile"]["overlap"])):
            tid = f"{a['ma']}__t{k}"
            p = tdir / f"{tid}.jpg"
            if not p.exists():
                im.crop(tuple(int(round(x)) for x in t)).save(p, "JPEG", quality=95)
            tiles[tid] = (a["ma"], t, str(p))
    classes = sorted({b["lop"] for a in anh for b in ref[a["ma"]]["box"]})

    def lbl(ma):
        return [{"bbox": b["bbox"], "class_id": b["lop"]} for b in ref[ma]["box"]]
    tot = Counter(x["class_id"] for a in anh for x in lbl(a["ma"]))
    hiem = {k for k in classes if tot.get(k, 0) < A.C["rare_repeat"]["min_box"]}
    rep = [a["ma"] for a in anh if any(x["class_id"] in hiem for x in lbl(a["ma"]))] * (A.C["rare_repeat"]["times"] - 1)
    L, P = {}, {}
    for tid, (ma, t, p) in tiles.items():
        L[tid], P[tid] = A.boxes_in_tile(lbl(ma), t, A.C["tile"]["min_box_frac"]), p
    tr = sorted(tiles)
    extra = {f"{t}__rep{k}": t for k, m in enumerate(rep) for t in tr if tiles[t][0] == m}
    for e_, t in extra.items():
        L[e_], P[e_] = L[t], P[t]
    out = RUNS / "dataset_p33"
    cnt = {"train": A.coco_dataset(out / "train", tr + list(extra), L, P, classes),
           "valid": A.coco_dataset(out / "valid", tr[:S0.C["valid_so_o"]], L, P, classes)}   # valid chỉ để chạy — checkpoint CUỐI
    info = {"anh": [a["ma"] for a in anh], "so_anh": len(anh), "classes": classes, "box_theo_lop": dict(tot),
            "box_theo_nguon": dict(Counter(b["nguon"] for a in anh for b in ref[a["ma"]]["box"])),
            "so_o": len(tr), "lap_hiem": len(extra), **cnt}
    _w(RUNS / "du_lieu_p33.json", info)
    print(json.dumps(info, ensure_ascii=False)[:600], flush=True)


def buoc_train():
    import rfdetr
    import torch
    S0 = _mod("ALN-EXP-027_*/s0.py", "s0")
    info_d = _r(RUNS / "du_lieu_p33.json")
    b = S0.A.C["box"]
    for s in SEEDS:
        out = RUNS / "models" / f"p33_hydro1_s{s}"
        if (out / "train_info.json").exists():
            continue
        S0.G.preflight("train", dataset_dir=RUNS / "dataset_p33", out_dir=out)
        torch.cuda.reset_peak_memory_stats()
        t0 = time.time()
        m = rfdetr.RFDETRSmall(pretrain_weights=str(S0._khoi_tao("hydro1")), num_classes=len(info_d["classes"]))
        m.train(dataset_dir=str(RUNS / "dataset_p33"), output_dir=str(out), epochs=b["epochs"], batch_size=b["batch_size"],
                grad_accum_steps=b["grad_accum_steps"], lr=b["lr"], num_workers=b["num_workers"], tensorboard=False, seed=s)
        for f in out.glob("checkpoint_*.ckpt"):
            f.unlink()
        info = {"seed": s, "epochs": b["epochs"], "last": str((out / "last.ckpt").relative_to(ROOT)), "giay": round(time.time() - t0, 1),
                "vram_dinh_mb": round(torch.cuda.max_memory_reserved() / 2 ** 20)}
        _w(out / "train_info.json", info)
        print(json.dumps(info, ensure_ascii=False), flush=True)


def buoc_du_doan():
    from PIL import Image
    import rfdetr
    T = _mod("ALN-EXP-032_*/tp.py", "tp")
    ds, _ = T.nap_q4()
    crops = {r["ma"]: r["crop_xyxy"] for r in T._r(T.Q4 / "dai_cap" / "dai_cap.json")["anh"]}
    A, S0 = T.A, T.S0
    for s in SEEDS:
        p = RUNS / "q4" / "preds" / f"p33_hydro1_s{s}.json"
        if p.exists():
            continue
        m = rfdetr.RFDETRSmall(pretrain_weights=str(ROOT / _r(RUNS / "models" / f"p33_hydro1_s{s}" / "train_info.json")["last"]))
        out = {}
        for a in ds:
            im = Image.open(ROOT / S0.E1_CFG["lv"]["anh"] / a["path"]).convert("RGB")
            got = []
            for t in A.square_tiles(crops[a["ma"]], *im.size, A.C["tile"]["size"], A.C["tile"]["overlap"]):
                dd = m.predict(im.crop(tuple(int(round(v)) for v in t)), threshold=A.C["predict"]["min_score"])
                for (x1, y1, x2, y2), sc in zip(dd.xyxy, dd.confidence):
                    got.append({"box": [float(x1) + t[0], float(y1) + t[1], float(x2 - x1), float(y2 - y1)], "score": float(sc)})
            out[a["ma"]] = A.nms_keep(got, A.C["predict"]["nms_iou"])
        _w(p, out)
        print(f"p33_hydro1_s{s}: {sum(len(v) for v in out.values())} box thô Q4", flush=True)


def buoc_cham():
    """Q4 30 ảnh (cùng video train → chỉ hướng). Cùng ảnh / seed / thước. 'chi_rf' = pipeline B0 bỏ nhánh GPT; 'B0' = pipeline hiện hành."""
    G6 = _mod("ALN-EXP-046_*/g.py", "g046")
    cf, cf_sha = G6._cau_hinh()
    T, gv = G6._tp()
    rcf = {"gate": cf["rf"]["gate"], "iom": cf["rf"]["iom"], "top_k": cf["rf"]["top_k"]}
    bang = G6._bang_soi(cf)
    them = G6._them_audit()
    anh, refs, bd, G, raw_cu, mdir, seeds, no = G6.nap_tap("q4")
    ds, ref = T.nap_q4()
    crops = {r["ma"]: r["crop_xyxy"] for r in T._r(T.Q4 / "dai_cap" / "dai_cap.json")["anh"]}
    masks = {a["ma"]: G6._mask_gian(mdir / f"{a['ma']}.png", cf["loc_dai_cap_k_px"]) for a in anh}
    khe = {a["ma"]: G6._khe(a, cf, bang, mdir)[0] for a in anh}
    vid = {a["ma"]: a["video"] for a in anh}
    raw = {"p23": raw_cu, "p33": lambda s: _r(RUNS / "q4" / "preds" / f"p33_hydro1_s{s}.json")}
    kq = defaultdict(lambda: defaultdict(list))
    for s in SEEDS:
        U = {}
        for mo in ("p23", "p33"):
            R = raw[mo](s)
            for nh, dung_gpt in (("chi_rf", False), ("B0", True)):
                U[(mo, nh)] = {}
                for a in anh:
                    m = a["ma"]
                    gp = [{"id": f"G{i}", "box": list(b)} for i, b in enumerate(G.get(m, []))] if dung_gpt else []
                    rf = [{"id": f"R{i}", "box": list(b["box"]), "score": b["score"]} for i, b in enumerate(R.get(m, []))]
                    U[(mo, nh)][m] = [tuple(f["final_xywh"]) for f in G6.truy_vet_anh(gp, rf, rcf, mask=masks[m], khe_px=khe[m])["final"]]
        for tt, rf_ in (("cu", ref), ("cu_audit", G6.thuoc_audit(ref, them.get("q4", {})))):
            per = {}
            for k, Uk in U.items():
                d = gv.danh_gia(T, ds, rf_, crops, Uk)
                per[k] = {a["ma"]: gv.thao_tac(T, [a], rf_, {a["ma"]: Uk[a["ma"]]})["thao_tac_anh"] for a in ds}
                kq[tt][f"{k[0]}|{k[1]}"].append({"seed": s, **{x: d[x] for x in ("P03", "R03", "F03", "P05", "R05", "R_tam", "P_tam", "box_anh",
                                                                                   "thao_tac_anh", "xoa_anh", "ve_them_anh")}})
            for nh in ("chi_rf", "B0"):
                dv = defaultdict(lambda: [0.0, 0])
                for a in ds:
                    m = a["ma"]
                    dv[vid[m]][0] += per[("p33", nh)][m] - per[("p23", nh)][m]
                    dv[vid[m]][1] += 1
                tb, ktc = G6._bootstrap_video({k: tuple(v) for k, v in dv.items()})
                kq[tt][f"chenh_thao_tac_p33_vs_p23|{nh}"].append({"seed": s, "tb": tb, "ktc95_video": ktc,
                                                                  "theo_video": {k: round(v[0] / v[1], 3) for k, v in dv.items()}})
    tom = {}
    for tt, rows in kq.items():
        for k, L in rows.items():
            if k.startswith("chenh"):
                tom[f"{tt}|{k}"] = {"theo_seed": [r["tb"] for r in L], "ktc_theo_seed": [r["ktc95_video"] for r in L]}
            else:
                tom[f"{tt}|{k}"] = {x: round(float(np.mean([r[x] for r in L if r[x] is not None])), 4) for x in L[0] if x != "seed"}
    train = {s: _r(RUNS / "models" / f"p33_hydro1_s{s}" / "train_info.json") for s in SEEDS}
    out = {"loai": "ALN-EXP-049 — p33 (pilot 23 + L01 10 + 13 box audit) vs p23 đường cơ sở; Q4 cùng video train → chỉ hướng",
           "cau_hinh_sha": cf_sha, "du_lieu": _r(RUNS / "du_lieu_p33.json"), "train": train, "tom": tom, "chi_tiet": {k: dict(v) for k, v in kq.items()}}
    _w(HERE / "ket_qua.json", out)
    print(json.dumps({"train": train, "tom": tom}, ensure_ascii=False, indent=1))


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--buoc", required=True, choices=("du_lieu", "train", "du_doan", "cham", "tat_ca"))
    a = ap.parse_args(argv)
    for b in (("du_lieu", "train", "du_doan", "cham") if a.buoc == "tat_ca" else (a.buoc,)):
        globals()[f"buoc_{b}"]()


if __name__ == "__main__":
    main()
