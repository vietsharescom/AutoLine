"""ALN-EXP-050 (QĐ 200) — train lại hướng A âm khó: EXP-049 + ô 512 quanh box rac_that Andy gán (ảnh train), lặp × 3.

    python scripts/run_exp.py ALN-EXP-050 -- python experiments/ALN-EXP-050_20261109_AM_KHO_RAC_ANDY/ak.py --buoc tat_ca

Phần thuần (chon_rac_train · o_am_kho · dung_o_am_kho) có test: tests/test_am_kho.py.
"""
import argparse
import importlib.util
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "src"))
RUNS = ROOT / "runs" / "ALN-199" / "am_kho"
LAP = 3


def _mod(glob, ten):
    sp = importlib.util.spec_from_file_location(ten, next((ROOT / "experiments").glob(glob)))
    m = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)
    return m


# ============================================================ phần thuần
def chon_rac_train(rows, ma_train):
    """Box rac_that Andy gán (nhóm A / B) thuộc ảnh train."""
    return [{"ma": r["ma"], "box": list(r["box"])} for r in rows
            if r["nhan"] == "rac_that" and r["nhom"] in ("A", "B") and r["ma"] in ma_train]


def o_am_kho(box, crop, W, H, size):
    """Ô vuông size có tâm ≈ tâm box, dịch vào trong dải cáp (crop) rồi vào trong ảnh."""
    cx, cy = box[0] + box[2] / 2, box[1] + box[3] / 2
    x0, y0 = cx - size / 2, cy - size / 2
    cx0, cy0, cx1, cy1 = crop
    if cx1 - cx0 >= size:
        x0 = min(max(x0, cx0), cx1 - size)
    if cy1 - cy0 >= size:
        y0 = min(max(y0, cy0), cy1 - size)
    x0 = int(round(min(max(x0, 0), W - size)))
    y0 = int(round(min(max(y0, 0), H - size)))
    return x0, y0, x0 + size, y0 + size


def dung_o_am_kho(rac, crops, sizes, lbl, size, min_frac, lap=LAP, boxes_in_tile=None):
    """→ [(tile_id, ma, xyxy, nhãn vết trong ô)] — giữ nhãn vết thật, lặp × lap."""
    if boxes_in_tile is None:
        def boxes_in_tile(ls, t, f):
            out = []
            for l in ls:
                x, y, w, h = l["bbox"]
                ix0, iy0, ix1, iy1 = max(x, t[0]), max(y, t[1]), min(x + w, t[2]), min(y + h, t[3])
                if ix1 > ix0 and iy1 > iy0 and (ix1 - ix0) * (iy1 - iy0) >= f * w * h:
                    out.append({"bbox": [ix0 - t[0], iy0 - t[1], ix1 - ix0, iy1 - iy0], "class_id": l["class_id"]})
            return out
    out = []
    for k, r in enumerate(rac):
        t = o_am_kho(r["box"], crops[r["ma"]], *sizes[r["ma"]], size)
        nhan = boxes_in_tile(lbl[r["ma"]], t, min_frac)
        for j in range(lap):
            out.append((f"{r['ma']}__ak{k}_r{j}", r["ma"], t, nhan))
    return out


def o_cham_bat_dinh(t, bds):
    """Thuần: ô (xyxy) giao ít nhất một vùng bat_dinh (xywh)."""
    return any(min(b[0] + b[2], t[2]) > max(b[0], t[0]) and min(b[1] + b[3], t[3]) > max(b[1], t[1]) for b in bds)


# ============================================================ chạy
def buoc_du_lieu(bo_l01=False, am_kho=True, bo_o_bat_dinh=False):
    from PIL import Image
    T49 = _mod("ALN-EXP-049_*/t.py", "t049")
    src = T49.RUNS                                                   # dữ liệu p33 của EXP-049 (đã dựng)
    info49 = json.loads((src / "du_lieu_p33.json").read_text(encoding="utf-8"))
    S0 = _mod("ALN-EXP-027_*/s0.py", "s0")
    G6 = _mod("ALN-EXP-046_*/g.py", "g046")
    A = S0.A
    d = S0.nap()
    l01 = json.loads(T49.L01_NHAN.read_text(encoding="utf-8"))["anh"]
    dc = {r["ma"]: r for r in json.loads(T49.L01_DC.read_text(encoding="utf-8"))["anh"]}
    by_sha = {a["sha256"]: a for a in json.loads(T49.L01_DS.read_text(encoding="utf-8"))["anh"]}
    path = {**{a["ma"]: a["path"] for a in d["p_ds"]}, **{m: by_sha[dc[m]["anh_sha256"]]["path"] for m in l01}}
    crop = {**d["p_crop"], **{m: dc[m]["crop_xyxy"] for m in l01}}
    them = G6._them_audit()
    ref = T49.gop_nhan(d["p_ref"], l01, {"pilot": them.get("pilot", {}), "l01": them.get("l01", {})})
    ma_train = {m for m in info49["anh"] if not (bo_l01 and m.startswith("L01"))}       # EXP-051 (QĐ 202): bo_l01
    S0.G.preflight("train", images=sorted(ma_train), out_dir=RUNS / "guard" / "p33ak")   # ảnh gold / cùng cụm gold → dừng
    audit = json.loads((ROOT / "runs/ALN-EXP-046/audit_nguon_046a.json").read_text(encoding="utf-8"))
    o_box = {x["id_noi"]: x for x in json.loads((ROOT / "runs/ALN-EXP-045/o.json").read_text(encoding="utf-8"))["o_luot1"]}
    rows = [{"nhan": x["nhan"], "nhom": x["nhom"], "ma": o_box[x["id_noi"]]["ma"], "box": o_box[x["id_noi"]]["box"]} for x in audit if x["id_noi"] in o_box]
    rac = chon_rac_train(rows, ma_train)
    sizes = {}
    for m in {r["ma"] for r in rac}:
        with Image.open(S0.RAW / path[m]) as im:
            sizes[m] = im.size
    lbl = {m: [{"bbox": b["bbox"], "class_id": b["lop"]} for b in ref[m]["box"]] for m in ma_train}
    sz = A.C["tile"]["size"]
    o = dung_o_am_kho(rac, crop, sizes, lbl, sz, A.C["tile"]["min_box_frac"], boxes_in_tile=A.boxes_in_tile) if am_kho else []   # EXP-052: am_kho=False
    bd = {m: [x["bbox"] for x in (d["p_ref"].get(m) or l01.get(m) or {}).get("bat_dinh", [])] for m in ma_train}
    # dựng lại dataset = toàn bộ ô EXP-049 + ô âm khó
    tdir = RUNS / "tiles"
    tdir.mkdir(parents=True, exist_ok=True)
    tiles49 = sorted(p.stem for p in (src / "tiles").glob("*.jpg") if p.stem.split("__")[0] in ma_train)
    L, P, bo_bd = {}, {}, []
    for tid in tiles49:
        ma = tid.split("__")[0]
        k = int(tid.split("__t")[1])
        with Image.open(S0.RAW / path[ma]) as im:
            t = A.square_tiles(crop[ma], *im.size, sz, A.C["tile"]["overlap"])[k]
        if bo_o_bat_dinh and o_cham_bat_dinh(t, bd[ma]):                       # EXP-052 (QĐ 203): ô chứa vùng bat_dinh không học như nền
            bo_bd.append(tid)
            continue
        L[tid], P[tid] = A.boxes_in_tile(lbl[ma], t, A.C["tile"]["min_box_frac"]), str(src / "tiles" / f"{tid}.jpg")
    tiles49 = [x for x in tiles49 if x not in bo_bd]
    classes = info49["classes"]
    tot = Counter(b["lop"] for m in ma_train for b in ref[m]["box"])
    hiem = {k for k in classes if tot.get(k, 0) < A.C["rare_repeat"]["min_box"]}
    rep = [m for m in sorted(ma_train) if any(b["lop"] in hiem for b in ref[m]["box"])] * (A.C["rare_repeat"]["times"] - 1)
    extra = {f"{t}__rep{k}": t for k, m in enumerate(rep) for t in tiles49 if t.split("__")[0] == m}
    for e_, t in extra.items():
        L[e_], P[e_] = L[t], P[t]
    for tid, ma, t, nhan in o:
        p = tdir / f"{tid.rsplit('_r', 1)[0]}.jpg"
        if not p.exists():
            with Image.open(S0.RAW / path[ma]) as im:
                im.convert("RGB").crop(t).save(p, "JPEG", quality=95)
        L[tid], P[tid] = nhan, str(p)
    out = RUNS / "dataset_p33"
    cnt = {"train": A.coco_dataset(out / "train", tiles49 + list(extra) + [x[0] for x in o], L, P, classes),
           "valid": A.coco_dataset(out / "valid", tiles49[:S0.C["valid_so_o"]], L, P, classes)}
    info = {"anh": sorted(ma_train), "so_anh": len(ma_train), "classes": classes, "box_theo_lop": dict(tot),
            "box_theo_nguon": dict(Counter(b["nguon"] for m in ma_train for b in ref[m]["box"])), "bo_l01": bo_l01, "am_kho": am_kho, "o_bo_bat_dinh": bo_bd, "so_o": len(tiles49),
            "lap_hiem": len(extra), "rac_andy_train": len(rac), "rac_theo_bo": dict(Counter("l01" if r["ma"].startswith("L01") else "pilot" for r in rac)),
            "o_am_kho": len(o), "o_am_kho_co_vet": sum(1 for x in o if x[3]), **cnt}
    RUNS.mkdir(parents=True, exist_ok=True)
    (RUNS / "du_lieu_p33.json").write_text(json.dumps(info, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(info, ensure_ascii=False)[:600], flush=True)


def _t49():
    T49 = _mod("ALN-EXP-049_*/t.py", "t049")
    T49.RUNS = RUNS                                                  # cùng công thức / tên, thư mục riêng
    return T49


def buoc_train():
    _t49().buoc_train()


def buoc_du_doan():
    _t49().buoc_du_doan()


def buoc_cham(moi="p33ak", them_raw=None, out_json=None, loai=None):
    """Như EXP-049 buoc_cham + so thêm p33 (EXP-049) — cùng ảnh / seed / thước."""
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
    r49 = ROOT / "runs" / "ALN-199" / "q4" / "preds"
    raw = {"p23": raw_cu, "p33": lambda s: T._r(r49 / f"p33_hydro1_s{s}.json"), moi: lambda s: T._r(RUNS / "q4" / "preds" / f"p33_hydro1_s{s}.json"), **(them_raw or {})}
    kq = defaultdict(lambda: defaultdict(list))
    for s in (0, 1, 2):
        U = {}
        for mo, f in raw.items():
            R = f(s)
            for nh, dung_gpt in (("chi_rf", False), ("B0", True)):
                U[(mo, nh)] = {}
                for a in anh:
                    m = a["ma"]
                    gp = [{"id": f"G{i}", "box": list(b)} for i, b in enumerate(G.get(m, []))] if dung_gpt else []
                    rf = [{"id": f"R{i}", "box": list(b["box"]), "score": b["score"]} for i, b in enumerate(R.get(m, []))]
                    U[(mo, nh)][m] = [tuple(x["final_xywh"]) for x in G6.truy_vet_anh(gp, rf, rcf, mask=masks[m], khe_px=khe[m])["final"]]
        for tt, rf_ in (("cu", ref), ("cu_audit", G6.thuoc_audit(ref, them.get("q4", {})))):
            per = {}
            for k, Uk in U.items():
                d = gv.danh_gia(T, ds, rf_, crops, Uk)
                per[k] = {a["ma"]: gv.thao_tac(T, [a], rf_, {a["ma"]: Uk[a["ma"]]}) for a in ds}
                kq[tt][f"{k[0]}|{k[1]}"].append({"seed": s, **{x: d[x] for x in ("P03", "R03", "F03", "P05", "R05", "R_tam", "P_tam", "box_anh",
                                                                                   "thao_tac_anh", "xoa_anh", "ve_them_anh")}})
            for nh in ("chi_rf", "B0"):
                for goc in [k for k in raw if k != moi]:
                    for chi in ("thao_tac_anh", "xoa_anh"):
                        dv = defaultdict(lambda: [0.0, 0])
                        for a in ds:
                            m = a["ma"]
                            dv[vid[m]][0] += per[(moi, nh)][m][chi] - per[(goc, nh)][m][chi]
                            dv[vid[m]][1] += 1
                        tb, ktc = G6._bootstrap_video({k: tuple(v) for k, v in dv.items()})
                        kq[tt][f"chenh_{chi}_{moi}_vs_{goc}|{nh}"].append({"seed": s, "tb": tb, "ktc95_video": ktc})
    tom = {}
    for tt, rows in kq.items():
        for k, L_ in rows.items():
            if k.startswith("chenh"):
                tom[f"{tt}|{k}"] = {"theo_seed": [r["tb"] for r in L_], "ktc_theo_seed": [r["ktc95_video"] for r in L_]}
            else:
                tom[f"{tt}|{k}"] = {x: round(float(np.mean([r[x] for r in L_ if r[x] is not None])), 4) for x in L_[0] if x != "seed"}
    train = {s: json.loads((RUNS / "models" / f"p33_hydro1_s{s}" / "train_info.json").read_text(encoding="utf-8")) for s in (0, 1, 2)}
    out = {"loai": loai or "ALN-EXP-050 — p33ak (âm khó) vs p33 (EXP-049) vs p23; Q4 cùng video train → chỉ hướng", "cau_hinh_sha": cf_sha,
           "du_lieu": json.loads((RUNS / "du_lieu_p33.json").read_text(encoding="utf-8")), "train": train, "tom": tom,
           "chi_tiet": {k: dict(v) for k, v in kq.items()}}
    (out_json or HERE / "ket_qua.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps({"du_lieu": out["du_lieu"], "train": train, "tom": tom}, ensure_ascii=False, indent=1))


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--buoc", required=True, choices=("du_lieu", "train", "du_doan", "cham", "tat_ca"))
    a = ap.parse_args(argv)
    for b in (("du_lieu", "train", "du_doan", "cham") if a.buoc == "tat_ca" else (a.buoc,)):
        globals()[f"buoc_{b}"]()


if __name__ == "__main__":
    main()
