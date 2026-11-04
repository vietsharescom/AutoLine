"""ALN-EXP-027 bước 2a (QĐ 118): chấm nháp Stage 0 trên gold E3 (20 ảnh / 60 vết) — RF-DETR ô dải (Hydro 1 / Hydro 7 / COCO,
đầu phân lớp mới, train 23 ảnh pilot [+ E2]) · GPT-6.1 Sol v2.3 · gộp U2. Dùng lại nguyên hàm đã chạy thật: E1 (dải cáp, GPT, đọc nháp),
EXP-021 a.py (ô, COCO, chấm), EXP-022 h.py (khởi tạo + sha), EXP-026 dv.py (dự đoán pilot cho chọn điểm làm việc).

    python scripts/run_exp.py ALN-EXP-027 -- python experiments/ALN-EXP-027_20261103_STAGE0_GOLD_E3/s0.py --buoc <dai_cap|thu_kho|train|gpt|diem|cham>
"""
import argparse
import copy
import hashlib
import importlib.util
import json
import time
from collections import Counter
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
C = yaml.safe_load((HERE / "config.yaml").read_text(encoding="utf-8"))
RUNS = ROOT / "runs" / C["exp"]
sp = importlib.util.spec_from_file_location("h", next((ROOT / "experiments").glob("ALN-EXP-022_*/h.py")))
H = importlib.util.module_from_spec(sp)
sp.loader.exec_module(H)                               # A (EXP-021), E1, lay_nhap, khởi tạo Hydro
A, E1 = H.A, H.E1
G = A.G                                                # leak_guard (FID-013 v1.2)
E1_CFG = copy.deepcopy(E1.CFG)                         # cấu hình E1 gốc (thước chấm) — giữ trước khi vá cho dải cáp / GPT
RAW = ROOT / E1_CFG["lv"]["anh"]
C3 = dict(E1_CFG["cham"], iou=0.3, fp_nho_px=10, phu_ti_le=0.5)
C5 = dict(E1_CFG["cham"], iou=0.5, fp_nho_px=10, phu_ti_le=0.5)


def _sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def _w(p, o):
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(o, ensure_ascii=False, indent=1), encoding="utf-8")


def _r(p):
    return json.loads(Path(p).read_text(encoding="utf-8"))


# ---------------------------------------------------------------- tập ảnh (kiểm sha khoá)
def nap():
    for k in ("danh_sach", "gold", "e2"):
        if _sha(ROOT / C[k]["tep"] if k != "danh_sach" else ROOT / C[k]["tep"]) != C[k]["sha256"]:
            raise SystemExit(f"DỪNG: {C[k]['tep']} lệch sha khoá")
    ds = _r(ROOT / C["danh_sach"]["tep"])
    ref_e3, ref_e2 = _r(ROOT / C["gold"]["tep"])["anh"], _r(ROOT / C["e2"]["tep"])["anh"]
    e3, e2 = ds["e3"], ds["e2"]
    g = C["gold"]
    if len(e3) != g["so_anh"] or sum(len(v["box"]) for v in ref_e3.values()) != g["so_box"] \
            or sum(len(v["bat_dinh"]) for v in ref_e3.values()) != g["so_bat_dinh"]:
        raise SystemExit("DỪNG: số ảnh / box / bat_dinh gold E3 lệch README")
    if len(e2) != C["e2"]["so_anh"] or sum(len(v["box"]) for v in ref_e2.values()) != C["e2"]["so_box"]:
        raise SystemExit("DỪNG: E2 lệch README")
    for a in e3 + e2:
        if _sha(RAW / a["path"]) != a["sha256"]:
            raise SystemExit(f"DỪNG: ảnh {a['ma']} lệch sha danh sách")
    p_ds, p_ref, p_crop = A.nap()                      # pilot 25 (E1 khoá b3) + dải cáp EXP-019
    return {"e3": e3, "e2": e2, "ref_e3": ref_e3, "ref_e2": ref_e2, "p_ds": p_ds, "p_ref": p_ref, "p_crop": p_crop}


def _va_e1(anh, ref, kp=None):
    """Vá E1 để chạy dải cáp / GPT trên tập ảnh này, ghi vào runs/ALN-EXP-027 (không đụng runs/ALN-EXP-019)."""
    f_ds, f_ref = RUNS / "e1_ds.json", RUNS / "e1_ref.json"
    _w(f_ds, {"anh": anh})
    _w(f_ref, {"anh": ref})
    c = copy.deepcopy(E1_CFG)
    c["lv"].update(danh_sach=str(f_ds.relative_to(ROOT)), danh_sach_sha256=_sha(f_ds), tham_chieu=str(f_ref.relative_to(ROOT)),
                   tham_chieu_sha256=_sha(f_ref), so_anh=len(anh), so_box=sum(len(v["box"]) for v in ref.values()),
                   so_bat_dinh=sum(len(v["bat_dinh"]) for v in ref.values()))
    if kp:
        g = C["gpt"]
        c["kham_pha"][kp] = {"prompt": g["prompt"], "sha256": g["sha256"], "jsonl": g["jsonl"], "zoom": g["zoom"], "on_dinh": False,
                             "loai": "ALN-EXP-027 — GPT v2.3 trên gold E3 (QĐ 118)"}
        c["chi_phi"]["tran_usd"] = g["tran_usd"]
    E1.CFG, E1.RUNS = c, RUNS
    E1.kiem_khoa = lambda: None                        # sha đã kiểm ở nap() + tệp vá vừa ghi


# ---------------------------------------------------------------- 1. dải cáp E3 + E2 (Qwen → SAM 3 → crop, như E1)
def _va_qwen():
    """Máy 2026-11-03: transformers 5.14 nạp Qwen THẲNG lên cuda:0 chết native (0xC0000005); nạp CPU rồi .to(cuda) chạy được
    (cùng trọng số fp16, cùng thiết bị suy luận → kết quả không đổi). Chỉ vá trong lượt này, không sửa src/autoline/dai_cap.py."""
    from autoline import dai_cap as dc

    def __init__(self, model_dir, max_pixels, max_new_tokens):
        import torch
        from transformers import AutoModelForImageTextToText, AutoProcessor
        self.torch = torch
        self.model = AutoModelForImageTextToText.from_pretrained(str(model_dir), dtype=torch.float16, device_map="cpu").eval().to("cuda:0")
        self.proc = AutoProcessor.from_pretrained(str(model_dir))
        if max_pixels:
            self.proc.image_processor.size = {"shortest_edge": self.proc.image_processor.size.get("shortest_edge", 65536),
                                              "longest_edge": int(max_pixels)}
        self.max_new_tokens = max_new_tokens
    dc.Qwen.__init__ = __init__


def buoc_dai_cap():
    _va_qwen()
    d = nap()
    _va_e1(d["e3"] + d["e2"], {**d["ref_e3"], **d["ref_e2"]})
    E1.buoc_dai_cap()


def _crops():
    return {r["ma"]: r["crop_xyxy"] for r in _r(RUNS / "dai_cap" / "dai_cap.json")["anh"]}


# ---------------------------------------------------------------- 2. dữ liệu + train
def du_lieu(tap):
    from PIL import Image
    d = nap()
    them = C["tap_train"][tap]["them_e2"]
    cr = _crops() if them else {}
    anh = [a for a in d["p_ds"] if a["ma"] not in C["loai_khoi_train"]] + (d["e2"] if them else [])
    ref = {**d["p_ref"], **(d["ref_e2"] if them else {})}
    crop = {**d["p_crop"], **({a["ma"]: cr[a["ma"]] for a in d["e2"]} if them else {})}
    G.preflight("train", images=[a["ma"] for a in anh], out_dir=RUNS / "guard" / tap)     # ảnh gold / cùng cụm khung gold → dừng
    tdir = RUNS / "tiles"
    tdir.mkdir(parents=True, exist_ok=True)
    tiles = {}
    for a in anh:
        if crop.get(a["ma"]) is None:
            raise SystemExit(f"DỪNG: {a['ma']} không có dải cáp")
        im = Image.open(RAW / a["path"]).convert("RGB")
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
    out = RUNS / f"dataset_{tap}"
    cnt = {"train": A.coco_dataset(out / "train", tr + list(extra), L, P, classes),
           "valid": A.coco_dataset(out / "valid", tr[:C["valid_so_o"]], L, P, classes)}       # valid chỉ để chạy (checkpoint cuối)
    info = {"tap": tap, "anh": [a["ma"] for a in anh], "so_anh": len(anh), "classes": classes, "lap_hiem": len(extra), **cnt}
    _w(RUNS / f"du_lieu_{tap}.json", info)
    print(json.dumps(info, ensure_ascii=False)[:400], flush=True)
    return info


def _khoi_tao(nh):
    if nh == "coco":
        return ROOT / A.C["model"]["pretrain_weights"]
    H.kiem_sha(nh)
    return ROOT / H.C["nhanh"][nh]["khoi_tao"]


def _train_mot(tap, nh, s, out, epochs=None):
    import rfdetr
    import torch
    info_d = _r(RUNS / f"du_lieu_{tap}.json") if (RUNS / f"du_lieu_{tap}.json").exists() else du_lieu(tap)
    G.preflight("train", dataset_dir=RUNS / f"dataset_{tap}", out_dir=out)
    b = A.C["box"]
    torch.cuda.reset_peak_memory_stats()
    t0 = time.time()
    m = rfdetr.RFDETRSmall(pretrain_weights=str(_khoi_tao(nh)), num_classes=len(info_d["classes"]))     # đầu phân lớp mới (QĐ 118 câu 4)
    m.train(dataset_dir=str(RUNS / f"dataset_{tap}"), output_dir=str(out), epochs=epochs or b["epochs"], batch_size=b["batch_size"],
            grad_accum_steps=b["grad_accum_steps"], lr=b["lr"], num_workers=b["num_workers"], tensorboard=False, seed=s)
    for f in out.glob("checkpoint_*.ckpt"):            # QĐ 118 câu 5: chỉ giữ last.ckpt (+ best .pth)
        f.unlink()
    last = out / "last.ckpt"
    info = {"tap": tap, "nhanh": nh, "seed": s, "epochs": epochs or b["epochs"], "last": str(last.relative_to(ROOT)) if last.exists() else None,
            "giay": round(time.time() - t0, 1), "vram_dinh_mb": round(torch.cuda.max_memory_reserved() / 2 ** 20)}
    _w(out / "train_info.json", info)
    print(json.dumps(info, ensure_ascii=False), flush=True)


def buoc_thu_kho():
    _train_mot("p23", "hydro1", 0, RUNS / "models" / "thu_kho_p23_hydro1_s0", epochs=1)


def buoc_train():
    for tap in C["tap_train"]:                         # p23 trước (dải cáp pilot đã có), p23e2 sau (cần dải cáp E2)
        for nh in [n for n, cf in C["nhanh"].items() if tap in cf["tap"]]:
            if C["tap_train"][tap]["them_e2"] and not (RUNS / "dai_cap" / "dai_cap.json").exists():
                print(f"bỏ qua {tap}_{nh}: chưa có dải cáp E2 (--buoc dai_cap)", flush=True)
                continue
            for s in C["seeds"]:
                out = RUNS / "models" / f"{tap}_{nh}_s{s}"
                if (out / "train_info.json").exists():
                    continue
                out.mkdir(parents=True, exist_ok=True)
                _train_mot(tap, nh, s, out)


# ---------------------------------------------------------------- 3. GPT v2.3 trên 20 ảnh E3
def buoc_gpt():
    d = nap()
    _va_e1(d["e3"], d["ref_e3"], kp=C["gpt"]["kp"])
    E1.buoc_lv(C["gpt"]["kp"])


# ---------------------------------------------------------------- 4. điểm làm việc — chọn trên pilot (EXP-026), KHÔNG đọc E3
def lay_nhap(v, gate=None, nguong=None, top_k=None, iom=None):
    v = sorted(v, key=lambda b: -b["score"])
    if gate is not None and (not v or v[0]["score"] < gate):
        return []
    if nguong is not None:
        v = [b for b in v if b["score"] >= nguong]
    bx = [(tuple(b["box"]), b["score"]) for b in v]
    if iom is not None:
        bx = H.nms_iomin(bx, iom)
    return [b[0] for b in (bx[:top_k] if top_k else bx)]


def _cham(ds, ref, crops, pr_box):
    pr = {m: [(f"p{n:03d}", b) for n, b in enumerate(v)] for m, v in pr_box.items()}
    k3, _ = A._cham_tap(ds, ref, crops, pr, C3)
    k5, _ = A._cham_tap(ds, ref, crops, pr, C5)
    return k3, A._tong(k3, ds, ref), A._tong(k5, ds, ref)


def buoc_diem():
    import itertools
    spd = importlib.util.spec_from_file_location("dv", next((ROOT / "experiments").glob("ALN-EXP-026_*/dv.py")))
    DV = importlib.util.module_from_spec(spd)
    spd.loader.exec_module(DV)
    d = nap()
    ds, ref, crops = d["p_ds"], d["p_ref"], d["p_crop"]
    raw = {}
    for nh in ("coco", "hydro7", "hydro1"):
        for s in C["diem_lam_viec"]["seeds"]:
            r = {}
            for f in (1, 2, 3, 4, 5):
                r.update(DV.du_doan(nh, s, f))
            raw[(nh, s)] = r

    def do(cf):
        rt, pp = [], []
        for r in raw.values():
            _, h3, _ = _cham(ds, ref, crops, {m: lay_nhap(v, **cf) for m, v in r.items()})
            rt.append(h3["tam"]["r"] or 0)
            pp.append(h3["iou"]["p"] or 0)
        return sum(rt) / len(rt), sum(pp) / len(pp)
    md = C["diem_lam_viec"]["mac_dinh"]
    r_md, p_md = do(md)
    lu = C["diem_lam_viec"]["luoi"]
    bang = []
    for g, t, k, i in itertools.product(lu["gate"], lu["nguong"], lu["top_k"], lu["iom"]):
        cf = {"gate": g, "nguong": t, "top_k": k, "iom": i}
        r_, p_ = do(cf)
        bang.append({**cf, "r_tam": r_, "p": p_})
    hop = [x for x in bang if x["p"] >= p_md - 1e-9]
    best = max(hop, key=lambda x: (round(x["r_tam"], 4), x["p"]))
    out = {"nguon": "dự đoán EXP-026 seed 0–1, 5 fold pilot (25 ảnh / 82 vết) — không đọc gold E3 (R26)", "mac_dinh": {**md, "r_tam": r_md, "p": p_md},
           "chon": {k: best[k] for k in ("gate", "nguong", "top_k", "iom")}, "chon_so": {"r_tam": best["r_tam"], "p": best["p"]}, "luoi": bang}
    _w(RUNS / "diem_lam_viec.json", out)
    print("mặc định", {k: round(v, 3) if isinstance(v, float) else v for k, v in out["mac_dinh"].items()})
    print("chọn", out["chon"], {k: round(v, 3) for k, v in out["chon_so"].items()})


# ---------------------------------------------------------------- 5. dự đoán + chấm trên gold E3
def du_doan(tap, nh, s, e3, crops):
    p = RUNS / "preds" / f"{tap}_{nh}_s{s}.json"
    if p.exists():
        return _r(p)
    from PIL import Image
    import rfdetr
    info = _r(RUNS / "models" / f"{tap}_{nh}_s{s}" / "train_info.json")
    m = rfdetr.RFDETRSmall(pretrain_weights=str(ROOT / info["last"]))
    out = {}
    for a in e3:
        im = Image.open(RAW / a["path"]).convert("RGB")
        got = []
        for t in A.square_tiles(crops[a["ma"]], *im.size, A.C["tile"]["size"], A.C["tile"]["overlap"]):
            dd = m.predict(im.crop(tuple(int(round(v)) for v in t)), threshold=A.C["predict"]["min_score"])
            for (x1, y1, x2, y2), sc in zip(dd.xyxy, dd.confidence):
                got.append({"box": [float(x1) + t[0], float(y1) + t[1], float(x2 - x1), float(y2 - y1)], "score": float(sc)})
        out[a["ma"]] = A.nms_keep(got, A.C["predict"]["nms_iou"])
    _w(p, out)
    return out


def _iomin(a, b):
    ix0, iy0, ix1, iy1 = max(a[0], b[0]), max(a[1], b[1]), min(a[0] + a[2], b[0] + b[2]), min(a[1] + a[3], b[1] + b[3])
    return 0.0 if ix1 <= ix0 or iy1 <= iy0 else (ix1 - ix0) * (iy1 - iy0) / max(1e-6, min(a[2] * a[3], b[2] * b[3]))


def gop_u2(g, r):
    """U2 (EXP-023 la.py): G ∪ R, bỏ box lồng / trùng IoMin ≥ 0,5, GPT ưu tiên."""
    out = {}
    for m in g:
        bx = sorted([(b, 2.0) for b in g[m]] + [(b, 1.0 - i * 1e-3) for i, b in enumerate(r.get(m, []))], key=lambda x: -x[1])
        keep = []
        for b in bx:
            if all(_iomin(b[0], k[0]) < 0.5 for k in keep):
                keep.append(b)
        out[m] = [b[0] for b in keep]
    return out


def _poly(b):
    return [tuple(p) for p in b["obb"]] if b.get("obb") else [(b["bbox"][0], b["bbox"][1]), (b["bbox"][0] + b["bbox"][2], b["bbox"][1]),
                                                            (b["bbox"][0] + b["bbox"][2], b["bbox"][1] + b["bbox"][3]), (b["bbox"][0], b["bbox"][1] + b["bbox"][3])]


def _trong(pt, poly):
    x, y, n, c = pt[0], pt[1], len(poly), False
    for i in range(n):
        (x1, y1), (x2, y2) = poly[i], poly[(i + 1) % n]
        if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1 + 1e-12) + x1:
            c = not c
    return c


def _iou_poly(box, poly):
    """IoU hộp thẳng máy ↔ đa giác box xoay, raster 1 px (không có shapely)."""
    from PIL import Image, ImageDraw
    xs = [p[0] for p in poly] + [box[0], box[0] + box[2]]
    ys = [p[1] for p in poly] + [box[1], box[1] + box[3]]
    x0, y0 = int(min(xs)) - 1, int(min(ys)) - 1
    w, h = int(max(xs) - x0) + 2, int(max(ys) - y0) + 2
    a, b = Image.new("1", (w, h)), Image.new("1", (w, h))
    ImageDraw.Draw(a).polygon([(px - x0, py - y0) for px, py in poly], fill=1)
    ImageDraw.Draw(b).rectangle([box[0] - x0, box[1] - y0, box[0] + box[2] - x0, box[1] + box[3] - y0], fill=1)
    import numpy as np
    A_, B_ = np.array(a, bool), np.array(b, bool)
    u = (A_ | B_).sum()
    return float((A_ & B_).sum() / u) if u else 0.0


def thuoc_obb(pr_box, ref):
    """Thước phụ có box xoay (README §2): (a) tâm box máy trong obb · (b) IoU đa giác ≥ 0,3. Recall theo vết, không ghép 1–1."""
    n = ta = tb = 0
    for m, v in ref.items():
        for g in v["box"]:
            n += 1
            poly = _poly(g)
            ta += any(_trong((b[0] + b[2] / 2, b[1] + b[3] / 2), poly) for b in pr_box.get(m, []))
            tb += any(_iou_poly(b, poly) >= 0.3 for b in pr_box.get(m, []))
    return {"r_tam_obb": ta / n, "r_iou03_obb": tb / n, "n_vet": n}


def _tom(k3, h3, h5, pr_box, ref, sach):
    from autoline import tim_vung as tv
    bs = C["bootstrap"]
    ci_t, ci_i = tv.bootstrap(k3, "tam", bs["n"], bs["seed"]), tv.bootstrap(k3, "iou", bs["n"], bs["seed"])
    refs = {r["id"]: r["lop"] for a_m in ref for r in E1._anh_lv({"ma": a_m}, ref, None)[1]}
    hit = set(h3["hit_ref"])
    lop = {}
    for i, l in refs.items():
        lop.setdefault(l, [0, 0])
        lop[l][0] += i in hit
        lop[l][1] += 1
    return {"r_tam": h3["tam"]["r"], "r_tam_ktc": ci_t["r"], "r03": h3["iou"]["r"], "r03_ktc": ci_i["r"], "r05": h5["iou"]["r"],
            "p": h3["iou"]["p"], "p_ktc": ci_i["p"], "box_anh": h3["box_moi_anh"], "box_anh_sach": sum(len(pr_box.get(m, [])) for m in sach),
            "nho20": h3["theo_canh_ngan"]["<20"], "theo_lop_tam": {k: f"{v[0]} / {v[1]}" for k, v in sorted(lop.items())}, **thuoc_obb(pr_box, ref)}


def _tb(xs, k):
    v = [x[k] for x in xs if x.get(k) is not None]
    return sum(v) / len(v) if v else None


def buoc_cham():
    d = nap()
    if not (RUNS / "diem_lam_viec.json").exists():
        raise SystemExit("DỪNG: chưa chọn điểm làm việc (--buoc diem) — phải chốt trên pilot TRƯỚC khi đọc gold E3")
    dl = _r(RUNS / "diem_lam_viec.json")
    cf = dl["chon"]
    e3, ref = d["e3"], d["ref_e3"]
    crops = _crops()
    sach = {m for m, v in ref.items() if not v["box"]}
    with open(RUNS / "so_doc_gold.jsonl", "a", encoding="utf-8") as f:     # LG-5: mọi lần đọc gold ghi sổ
        f.write(json.dumps({"at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "buoc": "cham", "gold_sha256": C["gold"]["sha256"],
                            "config_sha256": _sha(HERE / "config.yaml"), "diem_sha256": _sha(RUNS / "diem_lam_viec.json")}) + "\n")
    kq = {"nhanh": {}, "theo_seed": {}}
    rf_box = {}
    for nh, c_ in C["nhanh"].items():
        for tap in c_["tap"]:
            key = f"{tap}_{nh}"
            ss = []
            for s in C["seeds"]:
                raw = du_doan(tap, nh, s, e3, crops)
                pb = {m: lay_nhap(raw.get(m, []), **cf) for m in ref}
                rf_box[(key, s)] = pb
                k3, h3, h5 = _cham(e3, ref, crops, pb)
                ss.append(_tom(k3, h3, h5, pb, ref, sach))
            kq["theo_seed"][key] = ss
    rs = {}
    for x in (RUNS / C["gpt"]["jsonl"]).read_text(encoding="utf-8").splitlines():
        if x.strip():
            r = json.loads(x)
            if r["key"] not in rs or not r.get("error"):
                rs[r["key"]] = r
    gb = {a["ma"]: [tuple(b) for _, b in E1._anh_lv(a, ref, rs.get(f"lv|{a['ma']}|x1|0"))[0]] for a in e3}
    k3, h3, h5 = _cham(e3, ref, crops, gb)
    kq["theo_seed"]["gpt_v23"] = [_tom(k3, h3, h5, gb, ref, sach)]
    ss = []
    for s in C["seeds"]:
        ub = gop_u2(gb, rf_box[("p23_hydro1", s)])
        k3, h3, h5 = _cham(e3, ref, crops, ub)
        ss.append(_tom(k3, h3, h5, ub, ref, sach))
    kq["theo_seed"]["u2_gpt_hydro1"] = ss
    for key, ss in kq["theo_seed"].items():
        kq["nhanh"][key] = {k: _tb(ss, k) for k in ("r_tam", "r03", "r05", "p", "box_anh", "box_anh_sach", "r_tam_obb", "r_iou03_obb")}
        kq["nhanh"][key]["r_tam_ktc_duoi_tb"] = sum(x["r_tam_ktc"][0] for x in ss) / len(ss)
        kq["nhanh"][key]["r_tam_min_max"] = [min(x["r_tam"] for x in ss), max(x["r_tam"] for x in ss)]
    chinh = ["p23_hydro1", "p23_hydro7", "p23_coco", "gpt_v23", "u2_gpt_hydro1"]       # p23e2 = nhánh phụ, không dùng cho cổng
    tot = max(chinh, key=lambda k: kq["nhanh"][k]["r_tam"])
    n = kq["nhanh"][tot]
    cg = C["cong"]
    if n["r_tam"] >= cg["yes"]["r_tam"] and n["r03"] >= cg["yes"]["r03"] and n["r_tam_ktc_duoi_tb"] >= cg["yes"]["r_tam_ktc_duoi"]:
        cong = "YES"
    elif n["r_tam"] < cg["no"]["r_tam_duoi"] or n["r03"] < cg["no"]["r03_duoi"]:
        cong = "NO"
    else:
        cong = "CHƯA RÕ"
    q2 = {}
    for k in chinh:
        if k == tot:
            continue
        a_, b_ = kq["theo_seed"][tot], kq["theo_seed"][k]
        ch = kq["nhanh"][tot]["r_tam"] - kq["nhanh"][k]["r_tam"]
        cung = all(x["r_tam"] > y["r_tam"] for x, y in zip(a_, b_)) if len(a_) == len(b_) == 3 else ch > 0
        q2[k] = {"chenh_r_tam": ch, "ket_luan": f"{tot} HƠN" if ch >= C["q2_chenh"] and cung else "NGANG"}
    kq.update(diem_lam_viec=dl["chon"], cong_o5=cong, tot_nhat=tot, q2=q2,
              limitations=["CUNG_VIDEO_KHAC_KHUNG: gold E3 cùng 14 lượt quay với pilot, khác cụm khung — không phải độc lập theo video",
                           "20 ảnh / 60 vết — chỉ mở cổng Stage 0, không chốt kiến trúc dài hạn (QĐ 117)",
                           "trí nhớ người: Andy vẽ cả pilot lẫn E3; 1 ảnh sạch → box ảnh sạch là xu hướng"],
              loai="ALN-EXP-027 bước 2a — chấm 1 lượt chính thức trên gold E3 (QĐ 118)")
    for pth in (RUNS / "ket_qua.json", HERE / "ket_qua.json"):
        _w(pth, kq)
    for k, v in kq["nhanh"].items():
        print(f"{k:16s} R tâm {v['r_tam']:.3f} {[round(x, 3) for x in v['r_tam_min_max']]} KTC↓ {v['r_tam_ktc_duoi_tb']:.3f} · R@0,3 {v['r03']:.3f} · "
              f"R@0,5 {v['r05']:.3f} · P {v['p'] or 0:.3f} · box/ảnh {v['box_anh']:.1f} · ảnh sạch {v['box_anh_sach']:.1f} · "
              f"R tâm∈obb {v['r_tam_obb']:.3f} · R IoU obb {v['r_iou03_obb']:.3f}")
    print("điểm làm việc:", cf, "· tốt nhất:", tot, "· cổng ô 5:", cong)
    print("Q2:", {k: v["ket_luan"] for k, v in q2.items()})


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--buoc", required=True, choices=["dai_cap", "thu_kho", "train", "gpt", "diem", "cham"])
    a = ap.parse_args()
    {"dai_cap": buoc_dai_cap, "thu_kho": buoc_thu_kho, "train": buoc_train, "gpt": buoc_gpt, "diem": buoc_diem, "cham": buoc_cham}[a.buoc]()


if __name__ == "__main__":
    main()
