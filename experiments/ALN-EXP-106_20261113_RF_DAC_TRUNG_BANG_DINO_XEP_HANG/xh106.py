"""ALN-EXP-106 v0.1 (QĐ 273) — W9 kéo sớm: RF box → đặc trưng A → số đo BANG_CHINH B (không ngưỡng) → DINOv2-kNN C → xếp hạng; giữ 7 box.

    python scripts/run_exp.py ALN-EXP-106 -- python experiments/ALN-EXP-106_20261113_RF_DAC_TRUNG_BANG_DINO_XEP_HANG/xh106.py

Phần thuần (dac_trung_a · z_hoa · knn_diem · prec_at_k) có test: tests/test_exp106.py.
Box xét = box RF sau NMS IoU 0,5 theo điểm RF (EXP-102: NMS không làm mất vết). Nhãn y = IoU ≥ 0,3 với một vết (bỏ box chỉ trong bat_dinh).
B: `ban_do` (EXP-094) 1 lần / ảnh, đo lõi box 70 % ∩ dải cáp bằng `_vung_do` (EXP-095); z so 40 cửa sổ nền chung của ảnh (cỡ = trung vị box ảnh).
C: DINOv2-small CLS (EXP-048 `_nhung_dino`, crop +25 %, 224 px); điểm kNN K 5 cos, trọng số 1 / khoảng cách, kho = box video học.
"""
import csv
import hashlib
import importlib.util
import json
import sys
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
for _p in ("src", "experiments/ALN-EXP-094_20261112_BAN_DO_DAC_TRUNG_DEPOSIT_LV", "experiments/ALN-EXP-067_20261110_DAC_TINH_VET_TRONG_BOX_CHUYEN_GIA",
           "experiments/ALN-EXP-065_20261109_KHAO_SAT_TINH_HUONG_BE_MAT"):
    sys.path.insert(0, str(ROOT / _p))
RUNS = ROOT / "runs" / "ALN-EXP-106"
KHO = ROOT / "data" / "raw" / "linevue"
DA = ("rf", "dai_soi", "rong_soi", "ti_le_canh", "p1", "mat_do_vet", "ti_le_dt_vet")
DB = ("nham", "canh", "b", "L_p10", "L_p90", "ti_sang", "ti_toi", "lech_huong", "coh", "C")
BO = {"X0": None, "LA": ("A",), "LAB": ("A", "B"), "LAC": ("A", "C"), "LABC": ("A", "B", "C"), "GABC": ("A", "B", "C")}
GATE = ("G1", "G0")
K = 7
K_PHU = (5, 10)
K_NN = 5
N_NEN = 40
CO = 0.15


# ============================================================ phần thuần
def dac_trung_a(box, score, vet, soi):
    """Nhóm A (sửa thiên cỡ EXP-108): mật độ vết pixel / sợi² và tỉ lệ diện tích box có vết pixel thay cho đếm thô."""
    x, y, w, h = box
    vv = [v for v in vet if x <= v["tam_xy"][0] <= x + w and y <= v["tam_xy"][1] <= y + h]
    s = soi or 1.0
    dt = max(w * h, 1e-6)
    return {"rf": float(score), "dai_soi": max(w, h) / s, "rong_soi": min(w, h) / s, "ti_le_canh": max(w, h) / max(min(w, h), 1e-6),
            "p1": float(max((v["ti_le_tuong_phan"] for v in vv), default=0.0)), "mat_do_vet": len(vv) / (dt / s ** 2),
            "ti_le_dt_vet": min(1.0, sum(v.get("so_px", 0) for v in vv) / dt)}


def z_hoa(gia_tri, nen):
    """z = (giá trị − trung vị nền) / (1,4826 · MAD nền); None / thiếu nền → 0 (trung tính)."""
    if gia_tri is None or not nen:
        return 0.0
    a = np.asarray(nen, dtype=float)
    med = float(np.median(a))
    mad = float(np.median(np.abs(a - med))) * 1.4826
    return float((gia_tri - med) / (mad + 1e-6))


def knn_diem(E_cham, E_kho, y_kho, k=K_NN):
    """Điểm kNN cos: Σ w·y / Σ w trên k láng giềng gần nhất, w = 1 / (1 − cos + 1e-6). E đã chuẩn hoá L2."""
    if len(E_kho) == 0:
        return np.zeros(len(E_cham))
    S = E_cham @ E_kho.T
    k = min(k, S.shape[1])
    idx = np.argpartition(-S, k - 1, axis=1)[:, :k]
    s = np.take_along_axis(S, idx, axis=1)
    w = 1.0 / (1.0 - s + 1e-6)
    return (w * np.asarray(y_kho)[idx]).sum(1) / w.sum(1)


def prec_at_k(rows, diem, k=K):
    """precision@k: trung bình theo (seed, ảnh có ≥ 1 box y = 1 hoặc có vết) của tỉ lệ y = 1 trong k box điểm cao nhất."""
    nhom = {}
    for r in rows:
        nhom.setdefault((r["seed"], r["ma"]), []).append(r)
    v = []
    for key, rs in nhom.items():
        if not rs[0]["co_vet"]:
            continue
        top = sorted(rs, key=lambda r: -diem[r["id"]])[:k]
        v.append(float(np.mean([r["y"] for r in top])))
    return float(np.mean(v)) if v else float("nan")


# ============================================================ đo B (song song theo ảnh)
def _do_b_anh(job):
    import cv2
    from PIL import Image
    import khao_sat_v04 as K94
    sp = importlib.util.spec_from_file_location("dd095", next((ROOT / "experiments").glob("ALN-EXP-095_*/do_dac_trung.py")))
    DD = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(DD)
    im = cv2.imread(str(KHO / job["path"]))
    if im is None or not Path(job["mask"]).exists():
        return job["key"], {}
    mk = np.asarray(Image.open(job["mask"])) > 0
    soi = job["soi"] or 69.3
    Bd = K94.ban_do(im, mk, soi)
    a, b, c = Bd["jxx"][mk].sum(), Bd["jyy"][mk].sum(), Bd["jxy"][mk].sum()
    g_toan = 0.5 * np.degrees(np.arctan2(2 * c, a - b)) + 90
    H, W = mk.shape

    def do(x, y, w, h):
        x0, y0, x1, y1 = int(x + CO * w), int(y + CO * h), int(x + (1 - CO) * w), int(y + (1 - CO) * h)
        if x1 - x0 < 3 or y1 - y0 < 3:
            x0, y0, x1, y1 = int(x), int(y), int(x + w), int(y + h)
        m = np.zeros_like(mk)
        m[max(0, y0):max(0, y1), max(0, x0):max(0, x1)] = True
        m &= mk
        f = DD._vung_do(Bd, m, soi, g_toan)
        return None if f is None else {k: f[k] for k in DB}
    # nền chung: N_NEN cửa sổ cỡ trung vị box, tâm trong dải, ≥ 90 % trong dải
    ww = int(np.median([b[2] for _, b in job["boxes"]])) if job["boxes"] else int(soi)
    hh = int(np.median([b[3] for _, b in job["boxes"]])) if job["boxes"] else int(soi)
    rng = np.random.default_rng(20261113 + int(hashlib.md5(job["key"].encode()).hexdigest()[:6], 16) % 1000)
    ys, xs = np.nonzero(mk)
    nen = []
    for i in rng.permutation(len(ys))[:4000]:
        if len(nen) >= N_NEN:
            break
        bx0, by0 = int(xs[i] - ww / 2), int(ys[i] - hh / 2)
        if bx0 < 0 or by0 < 0 or bx0 + ww > W or by0 + hh > H or mk[by0:by0 + hh, bx0:bx0 + ww].mean() < 0.9:
            continue
        f = do(bx0, by0, ww, hh)
        if f:
            nen.append(f)
    out = {}
    for bid, b in job["boxes"]:
        f = do(*b)
        out[bid] = {k: z_hoa(None if f is None else f[k], [n[k] for n in nen]) for k in DB}
    return job["key"], out


# ============================================================ phần chạy
def _nap(p, ten):
    sp = importlib.util.spec_from_file_location(ten, p)
    m = importlib.util.module_from_spec(sp)
    sys.path.insert(0, str(Path(p).parent))
    sys.modules[ten] = m
    sp.loader.exec_module(m)
    return m


def _iou(a, b):
    ix = max(0.0, min(a[0] + a[2], b[0] + b[2]) - max(a[0], b[0]))
    iy = max(0.0, min(a[1] + a[3], b[1] + b[3]) - max(a[1], b[1]))
    u = a[2] * a[3] + b[2] * b[3] - ix * iy
    return ix * iy / u if u > 0 else 0.0


def nap_bo(G6, X8, tv, cf, bang, tap):
    anh, refs, bd, _G, raw, mdir, seeds, no = G6.nap_tap(tap)
    masks = {a["ma"]: G6._mask_gian(mdir / f"{a['ma']}.png", cf["loc_dai_cap_k_px"]) for a in anh}
    khe = {a["ma"]: G6._khe(a, cf, bang, mdir)[0] for a in anh}
    soi = {m: (k / cf["gop_vet_dai"]["khe_soi"] if k else None) for m, k in khe.items()}
    pdir = (ROOT / "runs/ALN-EXP-066/pixel") if tap == "pilot" else (ROOT / "runs/ALN-EXP-108/pixel_q4")
    vet = {a["ma"]: (json.loads((pdir / f"{a['ma']}.json").read_text(encoding="utf-8")).get("vet") or []) if (pdir / f"{a['ma']}.json").exists() else []
           for a in anh}
    hang, rfs, jobs = [], {}, []
    for s in seeds:
        R = raw(s)
        for a in anh:
            m = a["ma"]
            tho = [{"id": f"{tap}_s{s}_{m}_R{i}", "box": list(b["box"]), "score": float(b["score"])} for i, b in enumerate(R.get(m, []))]
            keep = []                                           # NMS IoU 0,5 theo điểm RF (Hạng 1)
            for b in sorted(tho, key=lambda b: -b["score"]):
                if all(_iou(b["box"], k["box"]) < 0.5 for k in keep):
                    keep.append(b)
            rfs[(s, m)] = keep
            jobs.append({"key": f"{tap}_s{s}_{m}", "path": a["path"], "mask": str(mdir / f"{m}.png"), "soi": soi[m],
                         "boxes": [(b["id"], b["box"]) for b in keep]})
            for b in keep:
                bx = b["box"]
                y = int(any(_iou(bx, r["box"]) >= 0.3 for r in refs[m]))
                chi_bd = (not y) and any(tv.tam_trong(tuple(bx), tuple(q), *no) for q in bd.get(m, []))
                hang.append({"tap": tap, "seed": s, "ma": m, "video": a["video"], "path": a["path"], "id": b["id"], "box": bx, "y": y,
                             "hoc": not chi_bd, "co_vet": bool(refs[m]), **dac_trung_a(bx, b["score"], vet[m], soi[m])})
    assert len({r["id"] for r in hang}) == len(hang), "ID box trùng — dừng"
    # B — cache theo tập
    fB = RUNS / f"B_{tap}.json"
    if fB.exists():
        B = json.loads(fB.read_text(encoding="utf-8"))
    else:
        B = {}
        with ProcessPoolExecutor(max_workers=6) as ex:
            for key, out in ex.map(_do_b_anh, jobs):
                B.update(out)
                print("B", key, len(out), flush=True)
        RUNS.mkdir(parents=True, exist_ok=True)
        fB.write_text(json.dumps(B), encoding="utf-8")
    for r in hang:
        r.update(B.get(r["id"]) or {k: 0.0 for k in DB})
    # C — nhúng DINOv2
    fC = RUNS / f"C_{tap}.npy"
    if fC.exists():
        E = np.load(fC)
    else:
        L = _nap(next((ROOT / "experiments").glob("ALN-EXP-048_*/lr.py")), "lr048")
        thu_tu = sorted(range(len(hang)), key=lambda i: hang[i]["path"])
        Es = L._nhung_dino([(str(KHO / hang[i]["path"]), hang[i]["box"]) for i in thu_tu])
        E = np.zeros_like(Es)
        E[thu_tu] = Es
        np.save(fC, E)
    E = E / np.linalg.norm(E, axis=1, keepdims=True)
    return {"anh": anh, "refs": refs, "bd": bd, "no": no, "seeds": seeds, "masks": masks, "khe": khe, "rfs": rfs, "hang": hang, "E": E}


def _X(rows, nhom, c_diem):
    M = []
    for r in rows:
        v = []
        if "A" in nhom:
            v += [r[k] for k in DA]
        if "B" in nhom:
            v += [r[k] for k in DB]
        if "C" in nhom:
            v += [c_diem[r["id"]]]
        M.append(v)
    return np.asarray(M, dtype=float)


def cham_diem(D, idx_hoc, idx_cham, bo, E_kho=None, y_kho=None):
    """→ {id: điểm} cho box idx_cham; mô hình + kho kNN học trên idx_hoc (khác video)."""
    from sklearn.ensemble import HistGradientBoostingClassifier
    from sklearn.linear_model import LogisticRegression
    from sklearn.pipeline import make_pipeline
    from sklearn.preprocessing import StandardScaler
    H = D["hang"]
    if bo == "X0":
        return {H[i]["id"]: H[i]["rf"] for i in idx_cham}
    nhom = BO[bo]
    hoc = [i for i in idx_hoc if H[i]["hoc"]]
    c = {}
    if "C" in nhom:
        Ek = D["E"][hoc] if E_kho is None else E_kho
        yk = np.array([H[i]["y"] for i in hoc]) if y_kho is None else y_kho
        # điểm kNN cho box học: kho bỏ chính video của box (tránh tự thấy mình)
        vid = np.array([H[i]["video"] for i in hoc])
        for v in set(vid.tolist()):
            sel = vid == v
            sc = knn_diem(D["E"][np.array(hoc)[sel]], D["E"][np.array(hoc)[~sel]], np.array([H[i]["y"] for i in hoc])[~sel])
            for i, x in zip(np.array(hoc)[sel], sc):
                c[H[i]["id"]] = float(x)
        sc = knn_diem(D["E"][idx_cham], Ek, yk)
        for i, x in zip(idx_cham, sc):
            c[H[i]["id"]] = float(x)
    Xh = _X([H[i] for i in hoc], nhom, c)
    yh = np.array([H[i]["y"] for i in hoc])
    md = (make_pipeline(StandardScaler(), LogisticRegression(C=1.0, max_iter=3000)) if bo.startswith("L")
          else HistGradientBoostingClassifier(max_iter=100, random_state=0))
    md.fit(Xh, yh)
    p = md.predict_proba(_X([H[i] for i in idx_cham], nhom, c))[:, 1]
    return {H[i]["id"]: float(v) for i, v in zip(idx_cham, p)}, md


def _cd(*a, **k):
    r = cham_diem(*a, **k)
    return r[0] if isinstance(r, tuple) else r


def main():
    from sklearn.metrics import roc_auc_score
    X82 = _nap(next((ROOT / "experiments").glob("ALN-EXP-082_*/gop_moi.py")), "x082")
    G6 = X82._mod("ALN-EXP-046_*/g.py", "g046")
    X8 = _nap(next((ROOT / "experiments").glob("ALN-EXP-108_*/xh108.py")), "xh108")
    from autoline import score
    from autoline import tim_vung as tv
    cf, cf_sha = G6._cau_hinh()
    assert cf["rf"]["nms"] == "iou" and cf["gpt"]["bat"] is False, "stage1_nhap.yaml không phải Hạng 1"
    bang = G6._bang_soi(cf)
    P = nap_bo(G6, X8, tv, cf, bang, "pilot")
    H = P["hang"]
    vids = sorted({a["video"] for a in P["anh"]})
    anh_v = {v: [a["ma"] for a in P["anh"] if a["video"] == v] for v in vids}
    idx_v = {v: [i for i, r in enumerate(H) if r["video"] == v] for v in vids}
    CH = [(b, g, K) for b in BO for g in GATE]
    goc = ("X0", "G1", K)
    out = {"cau_hinh_sha": cf_sha, "cau_hinh": [X8._ten(c) for c in CH], "video": vids, "so_box_pilot": len(H)}
    # điểm OOF một tầng
    oof = {b: {} for b in BO}
    he_so = {}
    for v in vids:
        hoc = [i for u in vids if u != v for i in idx_v[u]]
        for b in BO:
            oof[b].update(_cd(P, hoc, idx_v[v], b))
    hh = [r for r in H if r["hoc"]]
    yy = np.array([r["y"] for r in hh])
    out["auc_pilot_oof"] = {b: round(float(roc_auc_score(yy, [oof[b][r["id"]] for r in hh])), 4) for b in BO}
    out["prec7_pilot_oof"] = {b: round(prec_at_k(H, oof[b]), 4) for b in BO}
    # KTC bootstrap theo video cho precision@7 LABC − X0
    rng = np.random.default_rng(273)
    ds = []
    for _ in range(2000):
        vv = rng.choice(vids, len(vids), replace=True)
        rows = [dict(H[i], seed=(H[i]["seed"], n)) for n, v in enumerate(vv) for i in idx_v[v]]
        rows = [dict(r, ma=(r["ma"], r["seed"])) for r in rows]
        a1 = prec_at_k(rows, {r["id"]: oof["LABC"][r["id"]] for r in rows})
        a0 = prec_at_k(rows, {r["id"]: oof["X0"][r["id"]] for r in rows})
        if not np.isnan(a1 - a0):
            ds.append(a1 - a0)
    out["prec7_LABC_tru_X0_ktc95"] = [round(float(np.percentile(ds, 2.5)), 4), round(float(np.percentile(ds, 97.5)), 4)]
    out["dong_gop"] = {"B": round(out["prec7_pilot_oof"]["LAB"] - out["prec7_pilot_oof"]["LA"], 4),
                       "C": round(out["prec7_pilot_oof"]["LAC"] - out["prec7_pilot_oof"]["LA"], 4)}
    print("AUC", out["auc_pilot_oof"], "| prec@7", out["prec7_pilot_oof"], "| KTC LABC−X0", out["prec7_LABC_tru_X0_ktc95"], flush=True)
    tat = [a["ma"] for a in P["anh"]]
    per_oof = {X8._ten(c): X8.danh_gia_anh(G6, X82, score, tv, P, oof, c, tat) for c in CH + [(b, g, k) for b in BO for g in GATE for k in K_PHU]}
    out["pilot_oof_mot_tang"] = {k: X8.chi_so(v, tat, P["seeds"]) for k, v in per_oof.items()}
    g0 = out["pilot_oof_mot_tang"][X8._ten(goc)]
    print("kiểm gốc pilot R", g0["R"], "thao tác", g0["thao_tac_anh"], flush=True)
    assert abs(g0["R"] - 0.421) <= 0.01 and abs(g0["thao_tac_anh"] - 3.39) <= 0.02, "gốc lệch EXP-092 — dừng"
    # bỏ-1-video lồng nhau
    luot, ngoai, ngoai_goc = [], {s: Counter() for s in P["seeds"]}, {s: Counter() for s in P["seeds"]}
    for v in vids:
        trv = [u for u in vids if u != v]
        trong = {b: {} for b in BO}
        for u in trv:
            hoc = [i for w in trv if w != u for i in idx_v[w]]
            for b in BO:
                trong[b].update(_cd(P, hoc, idx_v[u], b))
        anh_tr = [m for u in trv for m in anh_v[u]]
        bangv = {X8._ten(c): X8.chi_so(X8.danh_gia_anh(G6, X82, score, tv, P, trong, c, anh_tr), anh_tr, P["seeds"]) for c in CH}
        k = X8.chon(bangv, X8._ten(goc))
        c = next(x for x in CH if X8._ten(x) == k)
        per = X8.danh_gia_anh(G6, X82, score, tv, P, oof, c, anh_v[v])
        pg = per_oof[X8._ten(goc)]
        for s in P["seeds"]:
            for m in anh_v[v]:
                ngoai[s] += per[s][m]
                ngoai_goc[s] += pg[s][m]
        luot.append({"video_giu": v, "chon": k})
        print("lượt", v, "chọn", k, flush=True)
    n = len(tat)

    def _tong(ct):
        d = X8.chi_so({s: {"_": ct[s]} for s in P["seeds"]}, ["_"], P["seeds"])
        tb = lambda kk: float(np.mean([ct[s].get(kk, 0) for s in P["seeds"]]))  # noqa: E731
        d["box_anh"] = round(tb("box") / n, 2)
        d["thao_tac_anh"] = round((tb("keo") + tb("xoa") + tb("ve_them")) / n, 3)
        d["thao_tac_w_anh"] = round((tb("keo") + tb("xoa") + 2 * tb("ve_them")) / n, 3)
        return d
    out["lovo"] = {"luot": luot, "dem_chon": dict(Counter(x["chon"] for x in luot)), "ngoai_mau_chon": _tong(ngoai), "ngoai_mau_goc": _tong(ngoai_goc)}
    k_vh = X8.chon({X8._ten(c): out["pilot_oof_mot_tang"][X8._ten(c)] for c in CH}, X8._ten(goc))
    out["chon_van_hanh"] = k_vh
    print("ngoài mẫu: chọn", out["lovo"]["ngoai_mau_chon"], "| gốc", out["lovo"]["ngoai_mau_goc"], flush=True)
    # hệ số LABC (học trên cả pilot)
    _, md = cham_diem(P, list(range(len(H))), [0], "LABC")
    out["he_so_LABC"] = {k: round(float(v), 3) for k, v in zip(list(DA) + list(DB) + ["knn"], md[-1].coef_[0])}
    # Q4 — chẩn đoán: học + kho trên cả pilot
    Q = nap_bo(G6, X8, tv, cf, bang, "q4")
    QH = Q["hang"]
    QE = Q["E"]
    tat_P = list(range(len(H)))
    hocP = [i for i in tat_P if H[i]["hoc"]]
    dq = {}
    for b in BO:
        if b == "X0":
            dq[b] = {r["id"]: r["rf"] for r in QH}
            continue
        PQ = {"hang": H + QH, "E": np.vstack([P["E"], QE])}
        idx_q = list(range(len(H), len(H) + len(QH)))
        dq[b] = _cd(PQ, tat_P, idx_q, b, E_kho=P["E"][hocP], y_kho=np.array([H[i]["y"] for i in hocP]))
    hq = [r for r in QH if r["hoc"]]
    yq = np.array([r["y"] for r in hq])
    out["auc_q4"] = {b: round(float(roc_auc_score(yq, [dq[b][r["id"]] for r in hq])), 4) for b in BO}
    out["prec7_q4"] = {b: round(prec_at_k(QH, dq[b]), 4) for b in BO}
    tq = [a["ma"] for a in Q["anh"]]
    out["q4"] = {X8._ten(c): X8.chi_so(X8.danh_gia_anh(G6, X82, score, tv, Q, dq, c, tq), tq, Q["seeds"]) for c in CH}
    gm, gq = out["lovo"]["ngoai_mau_goc"], out["q4"][X8._ten(goc)]
    mm, mq = out["lovo"]["ngoai_mau_chon"], out["q4"][k_vh]
    dr, dt = mm["R"] - gm["R"], mm["thao_tac_anh"] - gm["thao_tac_anh"]
    q_ok = mq["R"] >= gq["R"] - 1e-9 and mq["thao_tac_anh"] - gq["thao_tac_anh"] <= 0.2 + 1e-9
    out["ket_luan"] = "ĐẠT" if (dr >= 0.05 - 1e-9 and dt <= 0.1 + 1e-9 and q_ok) else ("MỘT PHẦN" if (dr >= 0.05 - 1e-9 and dt <= 0.8 + 1e-9) else "KHÔNG ĐẠT")
    print("Q4 AUC", out["auc_q4"], "prec@7", out["prec7_q4"], "| gốc", gq, "| chọn", k_vh, mq, flush=True)
    print("KẾT LUẬN:", out["ket_luan"], flush=True)
    (HERE / "ket_qua.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    with open(HERE / "dac_trung_box.csv", "w", encoding="utf-8-sig", newline="") as f:
        cols = ["tap", "seed", "ma", "video", "id", "y", "hoc", *DA, *DB, *[b for b in BO if b != "X0"]]
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        for rows, dd in ((H, oof), (QH, dq)):
            for r in rows:
                w.writerow({k: (round(r[k], 4) if isinstance(r[k], float) else r[k]) for k in cols[:7 + len(DA) + len(DB)]}
                           | {b: round(dd[b][r["id"]], 4) for b in BO if b != "X0"})


if __name__ == "__main__":
    main()
