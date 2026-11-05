"""ALN-EXP-029 v0.7 APPROVED (QĐ 139): chọn engine điền sẵn lớp — chuỗi 029A → E (README §2–§3).
Không gọi API. Gold E3 đọc MỘT lượt ở bước chấm (ghi sổ); Q4 ghi sổ mỗi lần đọc.

    python scripts/run_exp.py ALN-EXP-029 -- python experiments/ALN-EXP-029_20261104_GOI_TEN_LOP_GOLD_E3/gt.py --buoc a
"""
import argparse
import hashlib
import importlib.util
import json
import random
import sys
import time
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "src"))
from autoline import leak_guard as G  # noqa: E402

RUNS = ROOT / "runs" / "ALN-EXP-029"
KHO = ROOT / "data" / "raw" / "linevue"
SO_NHOM, SEED = 5, 20261104
NGUON = {
    "pilot": {"ds": "runs/ALN-044/pilot/danh_sach.json", "khoa": "anh", "nhan": "runs/ALN-044/cvat/vong1_khoa_20261103_b3.json",
              "vai": "hoc", "loai": ["P17", "P19"]},                       # QĐ 114: cùng cụm khung gold E3
    "L01": {"ds": "runs/STAGE1/lo_L01/danh_sach.json", "khoa": "anh", "nhan": "runs/STAGE1/lo_L01/nhan_khoa_L01.json", "vai": "hoc_phu"},
    "E3": {"ds": "runs/ALN-135/e2_e3_danh_sach.json", "khoa": "e3", "nhan": None, "vai": "thuoc"},     # nhãn E3 KHÔNG đọc ở bước a
    "Q4": {"ds": "runs/ALN-EXP-032/lo_quyet_dinh.json", "khoa": "anh", "nhan": "runs/ALN-135/cvat/q4_khoa_20261104.json", "vai": "thuoc"},
}
LOVO = ROOT / "experiments" / "ALN-EXP-033_20261104_LOVO_EXP027_FID000_V08" / "lovo.json"   # số vết E3 / lượt (đã tính, không đọc gold)


def _r(p):
    return json.loads(Path(p).read_text(encoding="utf-8"))


def _w(p, o):
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(o, ensure_ascii=False, indent=1), encoding="utf-8")


def _sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def dung(msg):
    raise SystemExit(f"DỪNG (029A): {msg}")


def _ghi_q4():
    with open(RUNS / "so_doc_q4.jsonl", "a", encoding="utf-8") as f:
        f.write(json.dumps({"at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "buoc": "ALN-EXP-029 a (đếm vết / lượt)",
                            "q4_nhan_sha256": _sha(ROOT / NGUON["Q4"]["nhan"])}) + "\n")


def buoc_a():
    """Lineage + 5 nhóm lượt quay (README §2.2). Dừng nếu: trùng sha giữa bộ · ảnh học cùng cụm khung ảnh thước · thiếu run / khung."""
    RUNS.mkdir(parents=True, exist_ok=True)
    cl = G.lv_clusters(KHO / "manifest_sha256.json")
    anh = []
    for bo, cf in NGUON.items():
        for a in _r(ROOT / cf["ds"])[cf["khoa"]]:
            stem = Path(a["path"]).stem
            if a.get("ma") in cf.get("loai", []):
                continue
            r = cl.get(stem)
            run = a.get("run") or G._run_of(stem, a.get("video"))
            if r is None or not run:
                dung(f"{bo} {a.get('ma')}: không có trong kho / thiếu lượt quay ({stem})")
            if r["run"] != run:
                dung(f"{bo} {a.get('ma')}: lượt quay danh sách {run} ≠ kho {r['run']}")
            anh.append({"bo": bo, "vai": cf["vai"], "ma": a["ma"], "stem": stem, "sha256": a["sha256"], "run": run, "frame": r["frame"],
                        "cum": r["linevue_cluster_id"]})
    # (a) trùng sha giữa các bộ
    by_sha = defaultdict(set)
    for x in anh:
        by_sha[x["sha256"]].add(x["bo"])
    trung = {s: sorted(b) for s, b in by_sha.items() if len(b) > 1}
    if trung:
        dung(f"ảnh trùng sha giữa các bộ: {list(trung.items())[:3]}")
    # (b) ảnh học cùng cụm khung ảnh thước
    cum_thuoc = {x["cum"] for x in anh if x["vai"] == "thuoc"}
    ro = [f"{x['bo']}/{x['ma']}" for x in anh if x["vai"] != "thuoc" and x["cum"] in cum_thuoc]
    if ro:
        dung(f"ảnh học cùng cụm khung ảnh thước: {ro}")
    # số vết thước / lượt quay: E3 từ EXP-033 (không đọc gold) · Q4 đọc nhãn (ghi sổ)
    rows = _r(LOVO)["theo_seed"]["u2_gpt_hydro1"][0]["do_nhay"]["bang_14_luot"]
    vet_e3 = {r["luot_bo"]: 60 - r["gold_con"] for r in rows}
    _ghi_q4()
    q4 = _r(ROOT / NGUON["Q4"]["nhan"])["anh"]
    run_q4 = {x["ma"]: x["run"] for x in anh if x["bo"] == "Q4"}
    vet_q4 = Counter()
    for ma, v in q4.items():
        vet_q4[run_q4[ma]] += len(v["box"])
    runs_thuoc = sorted({x["run"] for x in anh if x["vai"] == "thuoc"})
    if set(vet_e3) - set(runs_thuoc):
        dung(f"lượt quay E3 ở EXP-033 không khớp danh sách: {set(vet_e3) - set(runs_thuoc)}")
    vet = {r: vet_e3.get(r, 0) + vet_q4.get(r, 0) for r in runs_thuoc}
    # (c) gom 5 nhóm: tham lam theo số vết giảm dần (hoà → thứ tự trộn theo seed), mỗi lượt đúng 1 nhóm
    rd = random.Random(SEED)
    thu_tu = sorted(runs_thuoc, key=lambda r: (-vet[r], rd.random()))
    nhom = [[] for _ in range(SO_NHOM)]
    tong = [0] * SO_NHOM
    for r in thu_tu:
        k = min(range(SO_NHOM), key=lambda i: (tong[i], len(nhom[i])))
        nhom[k].append(r)
        tong[k] += vet[r]
    run_nhom = {r: k for k, rs in enumerate(nhom) for r in rs}
    if len(run_nhom) != len(runs_thuoc):
        dung("một lượt quay rơi vào ≠ 1 nhóm")
    for x in anh:
        x["nhom"] = run_nhom.get(x["run"])                     # None = lượt quay chỉ có ảnh học → luôn dùng để học
    fold = {"loai": "ALN-EXP-029 029A — 5 nhóm lượt quay (grouped CV nội bộ, không phải video mới)", "seed": SEED,
            "nhom": [{"k": k, "luot": rs, "vet_thuoc": tong[k], "vet_E3": sum(vet_e3.get(r, 0) for r in rs),
                      "vet_Q4": sum(vet_q4.get(r, 0) for r in rs),
                      "anh_hoc_bi_loai": sum(1 for x in anh if x["vai"] != "thuoc" and x["run"] in rs)} for k, rs in enumerate(nhom)],
            "luot_chi_hoc": sorted({x["run"] for x in anh if x["nhom"] is None}),
            "kiem": {"trung_sha": 0, "anh_hoc_cung_cum_thuoc": 0, "moi_luot_1_nhom": True},
            "so_anh": dict(Counter(x["bo"] for x in anh)), "anh": anh}
    _w(RUNS / "fold.json", fold)
    sha = _sha(RUNS / "fold.json")
    (RUNS / "fold.sha256").write_text(f"{sha}  fold.json\n", encoding="utf-8")
    _w(HERE / "fold_tom_tat.json", {k: v for k, v in fold.items() if k != "anh"} | {"sha256": sha})
    for n in fold["nhom"]:
        print(f"nhóm {n['k']}: {len(n['luot'])} lượt · vết thước {n['vet_thuoc']} (E3 {n['vet_E3']} · Q4 {n['vet_Q4']}) · ảnh học bị loại {n['anh_hoc_bi_loai']}")
    print(f"lượt chỉ có ảnh học: {fold['luot_chi_hoc']} · ảnh {fold['so_anh']} · fold.json sha {sha[:12]}")


# ================================================================ chung cho 029B → E
sys.path.insert(0, str(HERE))
import ta  # noqa: E402
import tb  # noqa: E402

GOLD_E3 = {"tep": "runs/ALN-135/cvat/e3_khoa_20261103.json", "sha256": "86e6344f75019ddac7d8a84ced788ad15347dff90468d13829b1c3f8d578e31d"}
SO_DOC_GOLD = ROOT / "runs" / "ALN-EXP-027" / "so_doc_gold.jsonl"        # sổ chung gold E3 (lần 1–6 ở đây) — EXP-029 = lần 7
BO_HOC = {"pilot": ["pilot"], "pilot_L01": ["pilot", "L01"]}             # chính · nhánh phụ (ablation, không vào số chính)
ENGINE_A = ("A1", "A2", "A3", "K5", "moc")
ENGINE_B = ("K3", "R7k")
SEED_BOOT, N_BOOT = 20261104, 2000


def _fold():
    f = RUNS / "fold.json"
    if not f.exists() or _sha(f) != (RUNS / "fold.sha256").read_text(encoding="utf-8").split()[0]:
        dung("fold.json thiếu / lệch sha khoá — chạy lại --buoc a")
    return _r(f)


def _path_anh():
    p = {}
    for bo, cf in NGUON.items():
        for a in _r(ROOT / cf["ds"])[cf["khoa"]]:
            p[(bo, a["ma"])] = KHO / a["path"]
    return p


def _muc(bo, nhan, fold, paths):
    """Box của một bộ → list mục {id, bo, ma, run, nhom, sha, path, bbox, obb, lop, W, H, k5}. Ảnh lệch sha / không mở được → dừng."""
    from PIL import Image
    anh = {x["ma"]: x for x in fold["anh"] if x["bo"] == bo}
    out = []
    for ma in sorted(anh):
        a = anh[ma]
        p = paths[(bo, ma)]
        if _sha(p) != a["sha256"]:
            dung(f"{bo} {ma}: ảnh lệch sha")
        W, H = Image.open(p).size
        for i, b in enumerate(nhan.get(ma, {}).get("box", [])):
            if b["lop"] not in ta.LOP:
                dung(f"{bo} {ma}: lớp {b['lop']!r} ngoài 4 lớp pilot")
            out.append({"id": f"{bo}:{ma}:b{i}", "bo": bo, "ma": ma, "run": a["run"], "nhom": a["nhom"], "sha": a["sha256"], "path": str(p),
                        "bbox": [float(v) for v in b["bbox"]], "obb": b.get("obb"), "lop": b["lop"], "W": W, "H": H,
                        "k5": ta.k5_dac_trung(b["bbox"], W, H, b.get("obb"))})
    thieu = set(nhan) - set(anh) - set(NGUON[bo].get("loai", []))
    if thieu:
        dung(f"{bo}: nhãn có ảnh ngoài fold.json: {sorted(thieu)[:5]}")
    return out


def muc_hoc():
    """Mục học pilot + L01 (README §2.1) + kiểm 0 ảnh thước trong dữ liệu học (sha + mã ảnh)."""
    fold, paths = _fold(), _path_anh()
    hoc = []
    for bo in ("pilot", "L01"):
        hoc += _muc(bo, _r(ROOT / NGUON[bo]["nhan"])["anh"], fold, paths)
    thuoc = [x for x in fold["anh"] if x["vai"] == "thuoc"]
    sha_t, ma_t = {x["sha256"] for x in thuoc}, {x["ma"] for x in thuoc}
    ro = [x["id"] for x in hoc if x["sha"] in sha_t or x["ma"] in ma_t]
    if ro:
        dung(f"ảnh thước trong dữ liệu học: {ro[:5]}")
    return hoc, fold, paths


def _dino():
    import torch
    from transformers import AutoModel
    dv = AutoModel.from_pretrained(str(ROOT / "models/dinov2_small")).eval().to("cuda")         # như EXP-032 tp.py dòng 377
    mu, sd = torch.tensor([0.485, 0.456, 0.406]).view(3, 1, 1), torch.tensor([0.229, 0.224, 0.225]).view(3, 1, 1)
    return dv, mu, sd


def dac_trung(items, mo_anh):
    """{(id, crop): {patch, cls}} — patch = trung bình patch-token có tâm trong box (crop co về 224 × 224), cls = token CLS (phụ).
    NaN / Inf → dừng. mo_anh(item) → ảnh PIL RGB."""
    import torch
    dv, mu, sd = _dino()
    out, cache = {}, {}
    for x in items:
        if x["path"] not in cache:
            cache = {x["path"]: mo_anh(x)}
        im = cache[x["path"]]
        for c, hs in ta.CROP.items():
            cr = ta.crop_xyxy(x["bbox"], im.width, im.height, hs)
            o = im.crop(cr).resize((ta.CO, ta.CO))
            t = (torch.tensor(np.asarray(o), dtype=torch.float32).permute(2, 0, 1) / 255 - mu) / sd
            with torch.no_grad():
                h = dv(pixel_values=t[None].to("cuda")).last_hidden_state[0].float().cpu().numpy()
            idx = ta.patch_trong_box(x["bbox"], cr)
            v = {"patch": h[1:][idx].mean(0), "cls": h[0]}
            if not all(np.isfinite(a).all() for a in v.values()):
                dung(f"embedding NaN / Inf: {x['id']} {c}")
            out[(x["id"], c)] = v
    del dv
    torch.cuda.empty_cache()
    return out


def _mo_lv(x):
    from PIL import Image
    return Image.open(x["path"]).convert("RGB")


def _phan_hoc(hoc, bo_hoc, k):
    return [x for x in hoc if x["bo"] in BO_HOC[bo_hoc] and x["nhom"] != k]


# ================================================================ 029B — tầng A: chọn cỡ crop + ngưỡng cờ TRÊN PHẦN HỌC, khoá
def buoc_b(thu_kho=False):
    hoc, fold, _ = muc_hoc()
    print(f"mục học: {Counter(x['bo'] for x in hoc)} · lớp pilot {Counter(x['lop'] for x in hoc if x['bo'] == 'pilot')}", flush=True)
    feat = dac_trung(hoc, _mo_lv)
    if thu_kho:                                           # README §2.6: 2 vết / engine trên pilot — chỉ kiểm kỹ thuật
        p = [x for x in hoc if x["bo"] == "pilot"]
        for e in ENGINE_A:
            print("thử khô", e, ta.du_doan(e, p[2:], p[:2], feat, "s10"), flush=True)
        return
    khoa = {"loai": "ALN-EXP-029 029B — cấu hình tầng A chọn trên PHẦN HỌC từng nhóm (CV lồng để-một-lượt-quay-ra), khoá TRƯỚC khi mở E3 / Q4",
            "fold_sha256": _sha(RUNS / "fold.json"), "nhan_sha256": {bo: _sha(ROOT / NGUON[bo]["nhan"]) for bo in ("pilot", "L01")},
            "co_dinh": {"k": ta.K, "C": ta.C_LP, "crop": ta.CROP, "crop_min_px": ta.CROP_MIN_PX, "co": ta.CO, "nguong_dung": ta.NGUONG_DUNG,
                        "nguong_n": ta.NGUONG_N}, "bo_hoc": {}}
    for bo_hoc in BO_HOC:
        nh = {}
        for k in range(SO_NHOM):
            tr = _phan_hoc(hoc, bo_hoc, k)
            g = {"so_muc": len(tr), "lop": dict(Counter(x["lop"] for x in tr)), "luot": sorted({x["run"] for x in tr}),
                 "id": [x["id"] for x in tr], "moc": ta.moc([x["lop"] for x in tr]), "engine": {}}
            for e in ("A1", "A2", "A3", "K5"):
                crops = ta.CROP if e in ta.ENGINE_DINO else {"-": None}
                oof = {c: ta.oof_theo_luot(e, tr, feat, c) for c in crops}
                mac = {c: ta.macro_f1([p["that"] for p in o], [p["lop"] for p in o]) for c, o in oof.items()}
                c = ta.chon_crop(mac) if e in ta.ENGINE_DINO else "-"
                g["engine"][e] = {"macro_oof": mac, "crop": c, "nguong": ta.chon_nguong(oof[c]),
                                  "dung_oof": sum(p["lop"] == p["that"] for p in oof[c]) / len(oof[c])}
            nh[str(k)] = g
            print(bo_hoc, k, len(tr), {e: (v["crop"], round(v["macro_oof"][v["crop"]] or 0, 3), v["nguong"]) for e, v in g["engine"].items()},
                  flush=True)
        tk = {e: {"crop": ta.da_so([nh[str(k)]["engine"][e]["crop"] for k in range(SO_NHOM)]) if e in ta.ENGINE_DINO else "-",
                  "nguong": ta.trung_vi_nguong([nh[str(k)]["engine"][e]["nguong"] for k in range(SO_NHOM)])} for e in ("A1", "A2", "A3", "K5")}
        khoa["bo_hoc"][bo_hoc] = {"nhom": nh, "trien_khai": tk}
    _w(RUNS / "khoa_tang_A.json", khoa)
    sha = _sha(RUNS / "khoa_tang_A.json")
    (RUNS / "khoa_tang_A.sha256").write_text(f"{sha}  khoa_tang_A.json\n", encoding="utf-8")
    print("khoá tầng A", sha[:12], json.dumps(khoa["bo_hoc"]["pilot"]["trien_khai"], ensure_ascii=False), flush=True)
    hydro_mien()


def hydro_mien():
    """Đối chiếu miền (README §2.1): 236 đơn vị Hydro EXP-017, phép chia split_hydro_lock — học fold khác, đoán fold giữ lại. Chỉ tầng A."""
    import cv2
    from PIL import Image
    n1 = importlib.util.module_from_spec(sp := importlib.util.spec_from_file_location("n1", next((ROOT / "experiments").glob("ALN-EXP-017_*/n1.py"))))
    sp.loader.exec_module(n1)
    X = importlib.util.module_from_spec(sp2 := importlib.util.spec_from_file_location("exp016", next((ROOT / "experiments").glob("ALN-EXP-016_*/do.py"))))
    sp2.loader.exec_module(X)
    D = X.nap({"du_lieu": n1.CFG["du_lieu"]})
    units = n1.chon_don_vi(D["boxes"], n1.CFG["chon_don_vi"])
    lock = _r(ROOT / n1.CFG["du_lieu"]["split"] / "split_hydro_lock.json")
    fo = {n: c["fold"] for c in lock["fold_cum"] for n in c["nhom"]}
    items = [{"id": u["id"], "lop": u["lop"], "fold": fo[u["nhom"]], "run": fo[u["nhom"]], "bbox": u["bbox"],
              "path": str(D["raw"] / D["khung"][u["khung"]]["tep"]), "k5": ta.k5_dac_trung(u["bbox"], u["W"], u["H"])} for u in units]
    if len(items) != 236:
        dung(f"Hydro: {len(items)} đơn vị ≠ 236 (EXP-017)")

    def mo(x):
        im = cv2.imdecode(np.fromfile(x["path"], np.uint8), cv2.IMREAD_COLOR)
        return Image.fromarray(cv2.cvtColor(im, cv2.COLOR_BGR2RGB))
    feat = dac_trung(items, mo)
    lops = sorted({x["lop"] for x in items})
    kq = {}
    for e in ENGINE_A:
        for c in (ta.CROP if e in ta.ENGINE_DINO else {"-": None}):
            pr = {}
            for f in sorted({x["fold"] for x in items}):
                tr, te = [x for x in items if x["fold"] != f], [x for x in items if x["fold"] == f]
                for x, p in zip(te, ta.du_doan(e, tr, te, feat, c)):
                    pr[x["id"]] = p["lop"]
            yt, yp = [x["lop"] for x in items], [pr[x["id"]] for x in items]
            kq[f"{e}|{c}"] = {"macro_f1": ta.macro_f1(yt, yp, lops), "dung": sum(a == b for a, b in zip(yt, yp)) / len(yt),
                              "recall_lop": {l: f"{sum(a == b == l for a, b in zip(yt, yp))} / {yt.count(l)}" for l in lops}}
    out = {"loai": "ALN-EXP-029 — đối chiếu miền Hydro (tầng A, 236 đơn vị EXP-017, fold split_hydro_lock); không dùng để quyết LineVue",
           "so_don_vi": len(items), "lop": dict(Counter(x["lop"] for x in items)), "ket_qua": kq,
           "so_cu_EXP017_M1_macro": 0.579}
    _w(HERE / "hydro_tang_A.json", out)
    for k, v in kq.items():
        print("Hydro", k, round(v["macro_f1"], 3), round(v["dung"], 3), flush=True)


# ================================================================ 029C — tầng B: train K3 / R7k × 5 nhóm (1 seed)
def _H():
    s = importlib.util.spec_from_file_location("h", next((ROOT / "experiments").glob("ALN-EXP-022_*/h.py")))
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


def du_lieu_b(eng, k, H):
    """Dataset ô dải cáp (công thức EXP-027 s0.du_lieu) — pilot (bỏ P17 / P19) TRỪ ảnh thuộc lượt quay của nhóm k; nhãn khoá b3."""
    from PIL import Image
    A = H.A
    ds, _, crops = A.nap()
    fold = _fold()
    nhom = {x["ma"]: x["nhom"] for x in fold["anh"] if x["bo"] == "pilot"}
    ref = _r(ROOT / NGUON["pilot"]["nhan"])["anh"]
    anh = [a for a in ds if a["ma"] in nhom and nhom[a["ma"]] != k]
    G.preflight("train", images=[a["ma"] for a in anh], out_dir=RUNS / "guard" / f"{eng}_k{k}")
    classes = ta.LOP if eng == "K3" else tb.HYDRO7

    def lbl(ma):
        return [{"bbox": b["bbox"], "class_id": b["lop"] if eng == "K3" else tb.sang_hydro(b["lop"])} for b in ref[ma]["box"]]
    tdir = RUNS / "tiles"
    tdir.mkdir(parents=True, exist_ok=True)
    tiles = {}
    for a in anh:
        im = Image.open(KHO / a["path"]).convert("RGB")
        for i, t in enumerate(A.square_tiles(crops[a["ma"]], *im.size, A.C["tile"]["size"], A.C["tile"]["overlap"])):
            tid = f"{a['ma']}__t{i}"
            p = tdir / f"{tid}.jpg"
            if not p.exists():
                im.crop(tuple(int(round(v)) for v in t)).save(p, "JPEG", quality=95)
            tiles[tid] = (a["ma"], t, str(p))
    tot = Counter(x["class_id"] for a in anh for x in lbl(a["ma"]))
    hiem = {c for c in tot if tot[c] < A.C["rare_repeat"]["min_box"]}
    rep = [a["ma"] for a in anh if any(x["class_id"] in hiem for x in lbl(a["ma"]))] * (A.C["rare_repeat"]["times"] - 1)
    L, P = {}, {}
    for tid, (ma, t, p) in tiles.items():
        L[tid], P[tid] = A.boxes_in_tile(lbl(ma), t, A.C["tile"]["min_box_frac"]), p
    tr = sorted(tiles)
    extra = {f"{t}__rep{i}": t for i, m in enumerate(rep) for t in tr if tiles[t][0] == m}
    for e_, t in extra.items():
        L[e_], P[e_] = L[t], P[t]
    out = RUNS / f"dataset_{eng}_k{k}"
    cnt = {"train": A.coco_dataset(out / "train", tr + list(extra), L, P, classes),
           "valid": A.coco_dataset(out / "valid", tr[:6], L, P, classes)}       # valid chỉ để RF-DETR chạy (checkpoint CUỐI) — như EXP-027
    info = {"eng": eng, "k": k, "anh": [a["ma"] for a in anh], "classes": classes, "box_theo_lop": dict(tot), "lap_hiem": len(extra), **cnt}
    _w(RUNS / f"du_lieu_{eng}_k{k}.json", info)
    return info


def buoc_c(thu_kho=False):
    import rfdetr
    import torch
    H = _H()
    A = H.A
    b = A.C["box"]
    viec = [("K3", 0)] if thu_kho else [(e, k) for e in ENGINE_B for k in range(SO_NHOM)]
    for eng, k in viec:
        out = RUNS / "models" / (f"thu_kho_{eng}_k{k}" if thu_kho else f"{eng}_k{k}")
        if (out / "train_info.json").exists():
            print("đã có", out, flush=True)
            continue
        out.mkdir(parents=True, exist_ok=True)
        info_d = du_lieu_b(eng, k, H)
        G.preflight("train", dataset_dir=RUNS / f"dataset_{eng}_k{k}", out_dir=out)
        nh = "hydro1" if eng == "K3" else "hydro7"
        H.kiem_sha(nh)
        kw = {"num_classes": len(ta.LOP)} if eng == "K3" else {}               # R7k GIỮ đầu 7 lớp checkpoint (như EXP-022 hydro7)
        torch.cuda.reset_peak_memory_stats()
        t0 = time.time()
        m = rfdetr.RFDETRSmall(pretrain_weights=str(ROOT / H.C["nhanh"][nh]["khoi_tao"]), **kw)
        m.train(dataset_dir=str(RUNS / f"dataset_{eng}_k{k}"), output_dir=str(out), epochs=1 if thu_kho else b["epochs"], batch_size=b["batch_size"],
                grad_accum_steps=b["grad_accum_steps"], lr=b["lr"], num_workers=b["num_workers"], tensorboard=False, seed=0)
        for f in out.glob("checkpoint_*.ckpt"):
            f.unlink()
        last = out / "last.ckpt"
        info = {"eng": eng, "k": k, "khoi_tao": H.C["nhanh"][nh]["khoi_tao"], "classes": info_d["classes"], "seed": 0,
                "epochs": 1 if thu_kho else b["epochs"], "last": str(last.relative_to(ROOT)) if last.exists() else None,
                "giay": round(time.time() - t0, 1), "vram_dinh_mb": round(torch.cuda.max_memory_reserved() / 2 ** 20),
                "kiem_class_id": kiem_class_id(eng, out, last)}
        _w(out / "train_info.json", info)
        print(json.dumps(info, ensure_ascii=False), flush=True)
        del m
        torch.cuda.empty_cache()


def kiem_class_id(eng, out, last):
    """Kiểm tự động (README §2.6): model vừa train đoán trên 6 ô train của chính nó — class_id phải trong 1..số lớp, và box khớp
    (IoU ≥ 0,5) với nhãn ô phải mang đúng lớp ở đa số → ánh xạ class_id ↔ tên đúng. Sai → dừng."""
    import rfdetr
    from PIL import Image
    import torch
    ann = _r(next(out.parent.parent.glob(f"dataset_{eng}_k{out.name.rsplit('_k', 1)[1]}")) / "train" / "_annotations.coco.json")
    cat = {c["id"]: c["name"] for c in ann["categories"]}
    # last.ckpt (Lightning) không lưu class_names → RF-DETR gắn tên COCO khi nạp; thứ tự lớp thật = args.class_names của .pth CÙNG lượt train
    ten_lop = torch.load(out / "checkpoint_best_total.pth", map_location="cpu", weights_only=False)["args"]["class_names"]
    if list(ten_lop) != (ta.LOP if eng == "K3" else tb.HYDRO7):
        dung(f"{eng}: class_names checkpoint {ten_lop} ≠ bảng ánh xạ")
    m = rfdetr.RFDETRSmall(pretrain_weights=str(last))
    imgs = [i for i in ann["images"] if any(a["image_id"] == i["id"] for a in ann["annotations"])][:6]
    khop = dung_lop = nen = 0
    for i in imgs:
        d = m.predict(Image.open(out.parent.parent / f"dataset_{eng}_k{out.name.rsplit('_k', 1)[1]}" / "train" / i["file_name"]).convert("RGB"),
                      threshold=0.01)
        for (x1, y1, x2, y2), cid in zip(d.xyxy, d.class_id):
            ten = tb.ten_tu_class_id(eng, int(cid))                         # ngoài khoảng → ValueError (dừng)
            if ten is None:
                nen += 1
                continue
            for a in ann["annotations"]:
                if a["image_id"] == i["id"] and tb.iou([float(x1), float(y1), float(x2 - x1), float(y2 - y1)], a["bbox"]) >= 0.5:
                    khop += 1
                    dung_lop += ten == tb.tu_hydro(cat[a["category_id"]]) if eng == "R7k" else ten == cat[a["category_id"]]
    return {"so_o": len(imgs), "box_khop": khop, "dung_lop": dung_lop, "box_no_object": nen}


def kiem_class_id_top1(eng, k, so_o=12):
    """Kiểm ánh xạ class_id (v2, sau 029C): mỗi nhãn ô train lấy box khớp (IoU ≥ 0,5) ĐIỂM CAO NHẤT → đúng lớp?
    So ánh xạ đúng với ánh xạ lệch ±1 (cùng box). Bản v1 (`kiem_class_id`) đếm mọi box ngưỡng 0,01 → bị pha loãng bởi box điểm thấp."""
    import rfdetr
    from PIL import Image
    d = RUNS / f"dataset_{eng}_k{k}" / "train"
    ann = _r(d / "_annotations.coco.json")
    cat = {c["id"]: c["name"] for c in ann["categories"]}
    bang = ta.LOP if eng == "K3" else tb.HYDRO7
    m = rfdetr.RFDETRSmall(pretrain_weights=str(ROOT / _r(RUNS / "models" / f"{eng}_k{k}" / "train_info.json")["last"]))
    imgs = [i for i in ann["images"] if any(a["image_id"] == i["id"] for a in ann["annotations"])][:so_o]
    dem = Counter()
    for i in imgs:
        p = m.predict(Image.open(d / i["file_name"]).convert("RGB"), threshold=0.01)
        dets = [([float(x1), float(y1), float(x2 - x1), float(y2 - y1)], float(s), int(c)) for (x1, y1, x2, y2), s, c in zip(p.xyxy, p.confidence, p.class_id)
                if int(c) < len(bang)]
        for a in ann["annotations"]:
            if a["image_id"] != i["id"]:
                continue
            k_ = [x for x in dets if tb.iou(a["bbox"], x[0]) >= 0.5]
            if not k_:
                continue
            cid = max(k_, key=lambda x: x[1])[2]
            dem["n"] += 1
            that = cat[a["category_id"]]
            for lech in (-1, 0, 1):
                dem[lech] += bang[(cid + lech) % len(bang)] == that
    del m
    return {"so_o": len(imgs), "nhan_co_box": dem["n"], "dung_anh_xa": dem[0], "dung_lech_-1": dem[-1], "dung_lech_+1": dem[1],
            "ti_le": dem[0] / dem["n"] if dem["n"] else None}


# ================================================================ chấm — gold E3 MỘT lượt cho tầng A + B (README §3 dòng 102), Q4 ghi sổ
def _kiem_truoc_cham():
    k = RUNS / "khoa_tang_A.json"
    if not k.exists() or _sha(k) != (RUNS / "khoa_tang_A.sha256").read_text(encoding="utf-8").split()[0]:
        dung("chưa khoá tầng A (--buoc b) hoặc khoá bị sửa")
    for eng in ENGINE_B:
        for n in range(SO_NHOM):
            f = RUNS / "models" / f"{eng}_k{n}" / "train_info.json"
            if not f.exists():
                dung(f"thiếu model {eng}_k{n} (--buoc c)")
    # kiểm ánh xạ class_id v2 (top-1 / nhãn, so lệch ±1) — kiem_class_id_top1.json; bản v1 trong train_info bị pha loãng (README §4.2)
    ki = _r(RUNS / "kiem_class_id_top1.json") if (RUNS / "kiem_class_id_top1.json").exists() else dung("chưa kiểm ánh xạ class_id v2")
    for key, v in ki.items():
        if not v["nhan_co_box"] or v["dung_anh_xa"] <= max(v["dung_lech_-1"], v["dung_lech_+1"]):
            dung(f"{key}: ánh xạ class_id không hơn ánh xạ lệch ±1 {v}")
    return _r(k)


def du_doan_b(eng, k, items):
    """Tầng B trên crop quanh box thước (tb.crop_b) — giữ lớp; box ô no-object bị bỏ. → {id: {lop, tin, n_khop}}."""
    import rfdetr
    import torch
    from PIL import Image
    H = _H()
    m = rfdetr.RFDETRSmall(pretrain_weights=str(ROOT / _r(RUNS / "models" / f"{eng}_k{k}" / "train_info.json")["last"]))
    out = {}
    for x in items:
        im = Image.open(x["path"]).convert("RGB")
        c = tb.crop_b(x["bbox"], im.width, im.height)
        d = m.predict(im.crop(c), threshold=H.A.C["predict"]["min_score"])
        dets = []
        for (x1, y1, x2, y2), sc, cid in zip(d.xyxy, d.confidence, d.class_id):
            ten = tb.ten_tu_class_id(eng, int(cid))
            if ten is not None:
                dets.append({"box": [float(x1) + c[0], float(y1) + c[1], float(x2 - x1), float(y2 - y1)], "score": float(sc), "lop": ten})
        dets = H.A.nms_keep(dets, H.A.C["predict"]["nms_iou"])
        b, n = tb.chon_khop(x["bbox"], dets)
        out[x["id"]] = {"lop": b["lop"] if b else None, "tin": b["score"] if b else None, "n_khop": n, "so_box_crop": len(dets)}
    del m
    torch.cuda.empty_cache()
    return out


def buoc_cham(thu_kho=False):
    """thu_kho: 12 vết PILOT giả làm thước (gắn nhãn E3 / Q4 xen kẽ) — chỉ kiểm kỹ thuật cả chuỗi, KHÔNG đọc gold E3 / Q4, ghi runs/…/thu_kho_cham."""
    khoa = _kiem_truoc_cham()
    hoc, fold, paths = muc_hoc()
    out = RUNS / "thu_kho_cham" if thu_kho else RUNS
    if thu_kho:
        p = [x for x in hoc if x["bo"] == "pilot" and x["nhom"] is not None][:12]
        thuoc = [{**x, "bo": "E3" if i % 2 else "Q4"} for i, x in enumerate(p)]
        hoc = [x for x in hoc if x["id"] not in {y["id"] for y in p}]
        khoa = {"bo_hoc": {bh: {"nhom": {k: {**v, "id": [i for i in v["id"] if i not in {y["id"] for y in p}]} for k, v in b["nhom"].items()}}
                           for bh, b in khoa["bo_hoc"].items()}}
    else:
        thuoc = _doc_thuoc(fold, paths)
    _cham_tiep(khoa, hoc, thuoc, out)


def _doc_thuoc(fold, paths):
    # Q4 (ghi sổ) + gold E3 (ghi sổ chung, lần 7) — đọc MỘT lần ở đây; bước d / e chỉ đọc du_doan_thuoc.json
    with open(RUNS / "so_doc_q4.jsonl", "a", encoding="utf-8") as f:
        f.write(json.dumps({"at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "buoc": "ALN-EXP-029 cham (tầng A + B)",
                            "q4_nhan_sha256": _sha(ROOT / NGUON["Q4"]["nhan"]), "khoa_tang_A_sha256": _sha(RUNS / "khoa_tang_A.json")}) + "\n")
    q4 = _muc("Q4", _r(ROOT / NGUON["Q4"]["nhan"])["anh"], fold, paths)
    if _sha(ROOT / GOLD_E3["tep"]) != GOLD_E3["sha256"]:
        dung("gold E3 lệch sha khoá")
    with open(SO_DOC_GOLD, "a", encoding="utf-8") as f:                       # LG-5: mọi lần đọc gold ghi sổ
        f.write(json.dumps({"at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "buoc": "ALN-EXP-029 cham (lần 7 — tầng A + B một lượt)",
                            "gold_sha256": GOLD_E3["sha256"], "khoa_tang_A_sha256": _sha(RUNS / "khoa_tang_A.json"),
                            "script_sha256": _sha(Path(__file__))}) + "\n")
    e3 = _muc("E3", _r(ROOT / GOLD_E3["tep"])["anh"], fold, paths)
    if (len(e3), len(q4)) != (60, 55):
        dung(f"số vết thước E3 {len(e3)} / Q4 {len(q4)} ≠ 60 / 55")
    thuoc = e3 + q4
    if any(x["nhom"] is None for x in thuoc):
        dung("vết thước không thuộc nhóm nào")
    return thuoc


def _cham_tiep(khoa, hoc, thuoc, out):
    feat = dac_trung(hoc + thuoc, _mo_lv)
    rows = []

    def hang(x, bo_hoc, eng, p, co):
        rows.append({"id": x["id"], "thuoc": x["bo"], "run": x["run"], "nhom": x["nhom"], "that": x["lop"], "bo_hoc": bo_hoc, "engine": eng,
                     "du": p.get("lop"), "tin": p.get("tin"), "co": co, "n_khop": p.get("n_khop"),
                     "canh_ngan": min(x["k5"][1], x["k5"][2]) * x["H"], "canh_dai": max(x["k5"][1], x["k5"][2]) * x["H"]})
    for bo_hoc in BO_HOC:
        for k in range(SO_NHOM):
            cfg = khoa["bo_hoc"][bo_hoc]["nhom"][str(k)]
            tr = _phan_hoc(hoc, bo_hoc, k)
            if [x["id"] for x in tr] != cfg["id"]:
                dung(f"{bo_hoc} nhóm {k}: phần học lệch khoá tầng A")
            te = [x for x in thuoc if x["nhom"] == k]
            if not te:                                                          # chỉ xảy ra ở thử khô
                continue
            for e in ENGINE_A:
                if e == "moc":
                    for x in te:
                        hang(x, bo_hoc, e, {"lop": cfg["moc"]}, True)
                    continue
                ce = cfg["engine"][e]
                for x, p in zip(te, ta.du_doan(e, tr, te, feat, ce["crop"] if e != "K5" else None)):
                    hang(x, bo_hoc, e, p, ta.co_kiem_ky(p["tin"], ce["nguong"]))
                if e in ta.ENGINE_DINO:                                             # CLS — báo phụ, cùng crop, luôn cờ
                    for x, p in zip(te, ta.du_doan(e, tr, te, feat, ce["crop"], loai="cls")):
                        hang(x, bo_hoc, f"{e}_cls", p, True)
    for eng in ENGINE_B:
        for k in range(SO_NHOM):
            te = [x for x in thuoc if x["nhom"] == k]
            if not te:
                continue
            pb = du_doan_b(eng, k, te)
            for x in te:
                hang(x, "pilot", eng, pb[x["id"]], None)
    n_vao = len(thuoc)
    for (bh, e), v in Counter((r["bo_hoc"], r["engine"]) for r in rows).items():
        if v != n_vao:
            dung(f"{bh}/{e}: {v} dự đoán ≠ {n_vao} vết thước")
    _w(out / "du_doan_thuoc.json", {"loai": "ALN-EXP-029 — dự đoán ngoài fold trên vết thước (E3 + Q4); nguồn DUY NHẤT cho bước d / e",
                                     "khoa_tang_A_sha256": _sha(RUNS / "khoa_tang_A.json"), "rows": rows})
    (out / "du_doan_thuoc.sha256").write_text(f"{_sha(out / 'du_doan_thuoc.json')}  du_doan_thuoc.json\n", encoding="utf-8")
    tong_hop(out, HERE if out == RUNS else out)


# ================================================================ tổng hợp chỉ số (README §2.4) + 029D crushed ↔ long scratch — chỉ đọc du_doan_thuoc.json
def _boot_macro(rs, seed=SEED_BOOT, n=N_BOOT):
    """KTC bootstrap theo lượt quay — CHỈ MÔ TẢ (README §2.4)."""
    runs = sorted({r["run"] for r in rs})
    by = {u: [r for r in rs if r["run"] == u] for u in runs}
    rng = np.random.default_rng(seed)
    v = []
    for _ in range(n):
        s = [r for u in rng.choice(runs, len(runs)) for r in by[u]]
        m = ta.macro_f1([r["that"] for r in s], [r["du"] or "khong_box" for r in s])
        if m is not None:
            v.append(m)
    return [float(np.percentile(v, 2.5)), float(np.percentile(v, 97.5))] if v else None


def _chi_so(rs, tang_a):
    from autoline import score, stats
    yt, yp = [r["that"] for r in rs], [r["du"] or "khong_box" for r in rs]
    cm = score.class_metrics(yt, yp, ta.LOP)
    o = {"n": len(rs), "dung": sum(a == b for a, b in zip(yt, yp)) / len(rs), "macro_f1": cm["macro_f1"], "balanced_accuracy": cm["balanced_accuracy"],
         "macro_f1_2lop": ta.macro_f1(yt, yp, ["crushed", "long scratch"]), "theo_lop": cm["theo_lop"], "confusion": cm["confusion"],
         "macro_ktc_luot_mo_ta": _boot_macro(rs),
         "theo_nhom": {str(k): {"n": len(s), "dung": sum(r["that"] == r["du"] for r in s) / len(s),
                                "macro_f1": ta.macro_f1([r["that"] for r in s], [r["du"] or "khong_box" for r in s])}
                       for k in range(SO_NHOM) if (s := [r for r in rs if r["nhom"] == k])}}
    o["macro_nhom_min_max"] = [min(v["macro_f1"] for v in o["theo_nhom"].values()), max(v["macro_f1"] for v in o["theo_nhom"].values())]
    if tang_a:
        kc = [r for r in rs if not r["co"]]
        ci = stats.bootstrap_ci([stats.Unit(u, sum(r["that"] == r["du"] for r in kc if r["run"] == u), sum(r["run"] == u for r in kc))
                                 for u in sorted({r["run"] for r in kc})], seed=SEED_BOOT) if kc else None
        co = [r for r in rs if r["co"]]
        o["co"] = {"ti_le_co": len(co) / len(rs), "n_khong_co": len(kc),
                   "dung_khong_co": (sum(r["that"] == r["du"] for r in kc) / len(kc)) if len(kc) >= ta.NGUONG_N else None,
                   "dung_khong_co_mo_ta": (sum(r["that"] == r["du"] for r in kc) / len(kc)) if kc else None,
                   "ktc_khong_co": [ci.low, ci.high] if ci and len(kc) >= ta.NGUONG_N else None,
                   "dung_co": (sum(r["that"] == r["du"] for r in co) / len(co)) if co else None,
                   "accepted_recall": {c: f"{sum(r['that'] == r['du'] == c and not r['co'] for r in rs)} / {sum(r['that'] == c for r in rs)}"
                                       for c in ta.LOP if any(r["that"] == c for r in rs)}}
        if all(r["tin"] is not None and 0 <= r["tin"] <= 1 for r in rs) and rs[0]["engine"] in ("A1", "A2", "K5"):
            o["ece_mo_ta"] = score.class_metrics(yt, yp, ta.LOP, conf=[r["tin"] for r in rs])["ece"]
    else:
        o["phat_hien"] = {"co_box_khop": sum(r["n_khop"] > 0 for r in rs) / len(rs), "khong_box": sum(r["n_khop"] == 0 for r in rs) / len(rs),
                          "nhieu_box": sum(r["n_khop"] > 1 for r in rs) / len(rs)}
        kh = [r for r in rs if r["n_khop"] > 0]
        o["lop_tren_box_khop"] = {"n": len(kh), "dung": sum(r["that"] == r["du"] for r in kh) / len(kh) if kh else None,
                                  "macro_f1": ta.macro_f1([r["that"] for r in kh], [r["du"] for r in kh]) if kh else None}
    return o


def _crushed_ls(rs):
    """029D: crushed ↔ long scratch — nhầm hai chiều · theo cạnh ngắn box · theo lượt quay."""
    def dem(s):
        return {"crushed→long scratch": f"{sum(r['that'] == 'crushed' and r['du'] == 'long scratch' for r in s)} / {sum(r['that'] == 'crushed' for r in s)}",
                "long scratch→crushed": f"{sum(r['that'] == 'long scratch' and r['du'] == 'crushed' for r in s)} / "
                                        f"{sum(r['that'] == 'long scratch' for r in s)}"}
    bins = {"<15 px": lambda v: v < 15, "15–30 px": lambda v: 15 <= v < 30, "≥30 px": lambda v: v >= 30}
    return {"tong": dem(rs), "theo_canh_ngan": {b: dem([r for r in rs if f(r["canh_ngan"])]) for b, f in bins.items()},
            "theo_luot": {u: dem([r for r in rs if r["run"] == u]) for u in sorted({r["run"] for r in rs})}}


def tong_hop(src=RUNS, dst=HERE):
    d = _r(src / "du_doan_thuoc.json")
    if _sha(src / "du_doan_thuoc.json") != (src / "du_doan_thuoc.sha256").read_text(encoding="utf-8").split()[0]:
        dung("du_doan_thuoc.json bị sửa sau khi chấm")
    rows = d["rows"]
    kq = {"loai": "ALN-EXP-029 — chỉ số ngoài fold (README §2.4) + 029D; crushed / long scratch: 'crushed chưa chỉnh theo QĐ 138'",
          "du_doan_sha256": _sha(src / "du_doan_thuoc.json"), "khoa_tang_A_sha256": d["khoa_tang_A_sha256"], "lop_thuoc": {}, "chi_so": {}, "d": {}}
    for th in ("E3", "Q4"):
        s = [r for r in rows if r["thuoc"] == th and r["engine"] == "moc" and r["bo_hoc"] == "pilot"]
        kq["lop_thuoc"][th] = {c: {"n": sum(r["that"] == c for r in s), "so_luot": len({r["run"] for r in s if r["that"] == c}),
                                   "so_nhom": len({r["nhom"] for r in s if r["that"] == c})} for c in ta.LOP}
    for (bh, e) in sorted({(r["bo_hoc"], r["engine"]) for r in rows}):
        for th in ("E3", "Q4", "gop_mo_ta"):
            rs = [r for r in rows if r["bo_hoc"] == bh and r["engine"] == e and (th == "gop_mo_ta" or r["thuoc"] == th)]
            kq["chi_so"][f"{bh}|{e}|{th}"] = _chi_so(rs, e not in ENGINE_B)
            if e in ("A1", "A2", "A3", "K5", "K3", "R7k"):
                kq["d"][f"{bh}|{e}|{th}"] = _crushed_ls(rs)
    _w(dst / "ket_qua.json", kq)
    for k, v in kq["chi_so"].items():
        if "|gop" not in k:
            print(f"{k:28s} macro {v['macro_f1']:.3f} dung {v['dung']:.3f} nhóm {v['macro_nhom_min_max'][0]:.2f}–{v['macro_nhom_min_max'][1]:.2f}"
                  + (f" · cờ {v['co']['ti_le_co']:.2f} không cờ {v['co']['n_khong_co']}" if "co" in v else "")
                  + (f" · khớp {v['phat_hien']['co_box_khop']:.2f}" if "phat_hien" in v else ""), flush=True)


# ================================================================ 029E — bảng quyết theo §2.5 + hình (chỉ đọc ket_qua.json)
NGUONG_HON = 0.10                                                          # README §2.5 — quy ước vận hành chốt trước


def quyet(cs):
    """cs = ket_qua['chi_so']. Luật §2.5 (bộ học chính pilot): engine A thắng riêng E3 và riêng Q4 · cùng engine · hơn CẢ mốc lẫn K5 ≥ 0,10 trên MỖI thước."""
    m = {th: {e: cs[f"pilot|{e}|{th}"]["macro_f1"] for e in ENGINE_A + ENGINE_B} for th in ("E3", "Q4")}
    thang = {th: max(ta.ENGINE_DINO, key=lambda e: m[th][e]) for th in m}
    hon = {th: {e: m[th][e] - max(m[th]["moc"], m[th]["K5"]) for e in ta.ENGINE_DINO} for th in m}
    if thang["E3"] == thang["Q4"] and all(hon[th][thang[th]] >= NGUONG_HON for th in m):
        kl = "ENGINE_DIEN_LOP"
    elif not any(m[th][e] - m[th]["K5"] >= NGUONG_HON for th in m for e in ta.ENGINE_DINO):
        kl = "CHUA_CO_ENGINE_TOT"
    else:
        kl = "INCONCLUSIVE"
    tot_a = {th: m[th][thang[th]] for th in m}
    b = {e: all(m[th][e] - tot_a[th] >= NGUONG_HON for th in m) for e in ENGINE_B}
    return {"macro": m, "thang": thang, "hon_moc_K5": hon, "ket_luan_tang_A": kl, "tang_B_thay_A": b,
            "luat": "README v0.7 §2.5 — ngưỡng 0,10 = quy ước vận hành (không phải ngưỡng khoa học)"}


def buoc_e():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    kq = _r(HERE / "ket_qua.json")
    cs = kq["chi_so"]
    q = quyet(cs)
    kq["quyet"] = q
    _w(HERE / "ket_qua.json", kq)
    print(json.dumps(q, ensure_ascii=False, indent=1))
    figs = HERE / "figs"
    figs.mkdir(exist_ok=True)
    INK, INK2, GRID = "#0b0b0b", "#52514e", "#e4e3df"
    MAU = {"E3": "#2a78d6", "Q4": "#eb6834"}                                 # dataviz palette — slot 1 · 2 (thứ tự cố định)
    ten = {"A1": "A1 DINOv2 kNN", "A2": "A2 DINOv2 linear probe", "A3": "A3 DINOv2 prototype", "K5": "K5 box shape only (control)",
           "moc": "Majority class (baseline)", "K3": "K3 RF-DETR 4-class (tier iii)", "R7k": "R7k RF-DETR Hydro-7 (tier iii)"}
    eng = ["A2", "A3", "A1", "K3", "R7k", "K5", "moc"]
    fig, ax = plt.subplots(figsize=(8.6, 4.8), dpi=150)
    y = np.arange(len(eng))
    for i, th in enumerate(("E3", "Q4")):
        v = [cs[f"pilot|{e}|{th}"]["macro_f1"] for e in eng]
        lo = [cs[f"pilot|{e}|{th}"]["macro_nhom_min_max"][0] for e in eng]
        hi = [cs[f"pilot|{e}|{th}"]["macro_nhom_min_max"][1] for e in eng]
        yy = y + (i - 0.5) * 0.38
        ax.barh(yy, v, height=0.34, color=MAU[th], label=f"{th} ({cs[f'pilot|moc|{th}']['n']} marks)", edgecolor="white", linewidth=2)
        ax.hlines(yy, lo, hi, color=INK2, linewidth=1)
        for a, b, h_ in zip(yy, v, hi):
            ax.text(max(b, h_) + 0.012, a, f"{b:.2f}", va="center", fontsize=8, color=INK)
    ax.set_yticks(y, [ten[e] for e in eng], fontsize=9, color=INK)
    ax.invert_yaxis()
    ax.set_xlim(0, 1)
    ax.set_xlabel("macro-F1 on held-out recording groups (line = min–max over 5 groups)", fontsize=9, color=INK2)
    ax.grid(axis="x", color=GRID, linewidth=0.8)
    ax.set_axisbelow(True)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.legend(frameon=False, fontsize=9, loc="lower right")
    ax.set_title("Which engine fills the class best? (trained on pilot, crop of the reference box)", fontsize=10, color=INK, loc="left")
    fig.tight_layout()
    fig.savefig(figs / "f1_macro_engine.png")
    plt.close(fig)
    # ma trận nhầm engine thắng (mỗi thước)
    fig, axs = plt.subplots(1, 2, figsize=(9.2, 3.9), dpi=150)
    nhan = ta.LOP
    for ax, th in zip(axs, ("E3", "Q4")):
        e = q["thang"][th]
        cf = cs[f"pilot|{e}|{th}"]["confusion"]
        M = np.array([[cf.get(t, {}).get(p, 0) for p in nhan] for t in nhan])
        ax.imshow(M, cmap="Blues", vmin=0)
        for i in range(len(nhan)):
            for j in range(len(nhan)):
                ax.text(j, i, M[i, j], ha="center", va="center", fontsize=9, color="white" if M[i, j] > M.max() * 0.6 else INK)
        ax.set_xticks(range(len(nhan)), nhan, rotation=25, ha="right", fontsize=8)
        ax.set_yticks(range(len(nhan)), nhan, fontsize=8)
        ax.set_xlabel("filled class", fontsize=8, color=INK2)
        ax.set_ylabel("reference class", fontsize=8, color=INK2)
        ax.set_title(f"{th} — {ten[e]}", fontsize=9, color=INK, loc="left")
    fig.tight_layout()
    fig.savefig(figs / "f2_nham_engine_thang.png")
    plt.close(fig)
    print("hình:", [p.name for p in figs.glob("f*.png")])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--buoc", required=True, choices=["a", "b", "c", "cham", "d", "e"])
    ap.add_argument("--thu-kho", action="store_true")
    a = ap.parse_args()
    if a.buoc == "a":
        buoc_a()
    elif a.buoc == "cham":
        buoc_cham(a.thu_kho)
    elif a.buoc == "d":
        tong_hop()
    elif a.buoc == "e":
        buoc_e()
    else:
        {"b": buoc_b, "c": buoc_c}[a.buoc](a.thu_kho)


if __name__ == "__main__":
    main()
