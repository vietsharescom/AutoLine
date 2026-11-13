"""ALN-EXP-108 v0.1 (QĐ 271) — W5b lớp xếp hạng lại box RF trước NMS / top-7 của Hạng 1. CPU, 0 USD, không GPT, không train RF.

    python scripts/run_exp.py ALN-EXP-108 -- python experiments/ALN-EXP-108_20261113_LOP_XEP_HANG_BOX_RF/xh108.py

Phần thuần (dac_trung · ap_cau_hinh · diem_x1) có test: tests/test_exp108.py.
X0 = điểm RF · X1 = P1 pixel (hoà → RF) · X2 = logistic 7 đặc trưng · X3 = HistGradientBoosting 7 đặc trưng.
G1 = gate cả ảnh theo điểm RF 0,3 (như nay) · G0 = không gate · k = 7 (phụ: 5 / 10).
"""
import importlib.util
import json
import sys
from collections import Counter
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "experiments/ALN-EXP-065_20261109_KHAO_SAT_TINH_HUONG_BE_MAT"))
RUNS = ROOT / "runs" / "ALN-EXP-108"
BO = ("X0", "X1", "X2", "X3")
GATE = ("G1", "G0")
K_CHINH = 7
K_PHU = (5, 10)
DT = ("rf", "p1", "p2", "p3", "dai_soi", "rong_soi", "ti_le_canh")


# ============================================================ phần thuần
def _trong(pt, b):
    return b[0] <= pt[0] <= b[0] + b[2] and b[1] <= pt[1] <= b[1] + b[3]


def dac_trung(box, score, vet, soi):
    """7 đặc trưng (khoá §3.2). vet = danh sách vết pixel v3 (tam_xy · ti_le_tuong_phan · z_tb); soi = bề rộng sợi px."""
    vv = [v for v in vet if _trong(v["tam_xy"], box)]
    p1 = max((v["ti_le_tuong_phan"] for v in vv), default=0.0)
    p2 = max((abs(v["z_tb"]) for v in vv), default=0.0)
    w, h = box[2], box[3]
    s = soi or 1.0
    return {"rf": float(score), "p1": float(p1), "p2": float(p2), "p3": len(vv), "dai_soi": max(w, h) / s, "rong_soi": min(w, h) / s,
            "ti_le_canh": max(w, h) / max(min(w, h), 1e-6)}


def diem_x1(d):
    return d["p1"] + 1e-3 * d["rf"]


def ap_cau_hinh(G6, rf, diem_moi, gate, k, mask=None, khe=None, iom=0.5):
    """rf = [{id, box, score}] (score RF gốc) · diem_moi = {id: điểm sắp} · gate G1 = theo RF 0,3 / G0 = không.
    → box cuối xywh (chuỗi Hạng 1 với điểm sắp mới; toạ độ không đổi)."""
    if gate == "G1" and (not rf or max(b["score"] for b in rf) < 0.3):
        return []
    rf2 = [{"id": b["id"], "box": list(b["box"]), "score": float(diem_moi[b["id"]])} for b in rf]
    t = G6.truy_vet_anh([], rf2, {"gate": None, "iom": iom, "top_k": k}, mask=mask, khe_px=khe, nms="iou", u2="iou")
    return [f["final_xywh"] for f in t["final"]]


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


def _do_pixel(V3, tap, anh, mdir, soi):
    from PIL import Image
    out = (ROOT / "runs/ALN-EXP-066/pixel") if tap == "pilot" else (RUNS / "pixel_q4")
    out.mkdir(parents=True, exist_ok=True)
    vet = {}
    for a in anh:
        m = a["ma"]
        fj = out / f"{m}.json"
        if fj.exists():
            k = json.loads(fj.read_text(encoding="utf-8"))
        elif tap == "pilot":
            raise SystemExit(f"thiếu pixel pilot EXP-066 {m} — dừng (README §2: dùng lại)")
        else:
            if soi[m] is None or not (mdir / f"{m}.png").exists():
                vet[m] = []
                continue
            mk = np.asarray(Image.open(mdir / f"{m}.png")) > 0
            k = V3.do(m, {"path": a["path"], "box": None, "soi": soi[m]}, mask=mk, out=out, ve_hinh=False)
            print("pixel", tap, m, "vết", len(k["vet"]) if k else 0, flush=True)
        vet[m] = (k or {}).get("vet") or []
    return vet


def nap_bo(G6, X82, tv, cf, bang, V3, tap):
    anh, refs, bd, _G, raw, mdir, seeds, no = G6.nap_tap(tap)
    masks = {a["ma"]: G6._mask_gian(mdir / f"{a['ma']}.png", cf["loc_dai_cap_k_px"]) for a in anh}
    khe = {a["ma"]: G6._khe(a, cf, bang, mdir)[0] for a in anh}
    soi = {m: (k / cf["gop_vet_dai"]["khe_soi"] if k else None) for m, k in khe.items()}
    vet = _do_pixel(V3, tap, anh, mdir, soi)
    hang = []                                               # mọi box RF thô × seed — ID duy nhất (kiểm cuối hàm)
    rfs = {}
    for s in seeds:
        R = raw(s)
        for a in anh:
            m = a["ma"]
            # ID phải duy nhất trên cả bộ (lượt chạy 205811z trùng ID giữa ảnh → điểm lấy nhầm box ảnh khác; bỏ, chạy lại)
            rf = [{"id": f"{tap}_s{s}_{m}_R{i}", "box": list(b["box"]), "score": float(b["score"])} for i, b in enumerate(R.get(m, []))]
            rfs[(s, m)] = rf
            for b in rf:
                bx = tuple(b["box"])
                tr = any(tv.tam_trong(bx, tuple(r["box"]), *no) or _iou(bx, r["box"]) >= 0.3 for r in refs[m])
                chi_bd = (not tr) and any(tv.tam_trong(bx, tuple(q), *no) for q in bd.get(m, []))
                d = dac_trung(b["box"], b["score"], vet[m], soi[m])
                hang.append({"seed": s, "ma": m, "video": a["video"], "id": b["id"], "y": int(tr), "hoc": not chi_bd, **d})
    assert len({r["id"] for r in hang}) == len(hang), "ID box trùng — dừng"
    return {"anh": anh, "refs": refs, "bd": bd, "no": no, "seeds": seeds, "masks": masks, "khe": khe, "rfs": rfs, "hang": hang}


def _X(rows):
    return np.array([[r[k] for k in DT] for r in rows], dtype=float)


def _hoc(rows, bo):
    from sklearn.ensemble import HistGradientBoostingClassifier
    from sklearn.linear_model import LogisticRegression
    from sklearn.pipeline import make_pipeline
    from sklearn.preprocessing import StandardScaler
    rows = [r for r in rows if r["hoc"]]
    y = np.array([r["y"] for r in rows])
    if len(set(y)) < 2:
        return None
    md = make_pipeline(StandardScaler(), LogisticRegression(C=1.0, max_iter=2000)) if bo == "X2" else HistGradientBoostingClassifier(max_iter=100, random_state=0)
    return md.fit(_X(rows), y)


def cham_diem(rows_hoc, rows_cham, bo):
    """→ {id: điểm} cho rows_cham theo bộ bo, mô hình học trên rows_hoc."""
    if bo == "X0":
        return {r["id"]: r["rf"] for r in rows_cham}
    if bo == "X1":
        return {r["id"]: diem_x1(r) for r in rows_cham}
    md = _hoc(rows_hoc, bo)
    if md is None or not rows_cham:
        return {r["id"]: r["rf"] for r in rows_cham}
    p = md.predict_proba(_X(rows_cham))[:, 1]
    return {r["id"]: float(v) for r, v in zip(rows_cham, p)}


def danh_gia_anh(G6, X82, score, tv, D, diem, cau_hinh, anh_chon):
    """→ {seed: {ảnh: Counter}} cho 1 cấu hình (bo, gate, k) với bảng điểm diem[(bo)][id]."""
    bo, gate, k = cau_hinh
    out = {s: {} for s in D["seeds"]}
    for s in D["seeds"]:
        for m in anh_chon:
            rf = D["rfs"][(s, m)]
            ub = ap_cau_hinh(G6, rf, {b["id"]: diem[bo][b["id"]] for b in rf}, gate, k, mask=D["masks"][m], khe=D["khe"][m])
            c, _ = X82.cham(ub, D["refs"][m], D["bd"][m], D["no"], score, tv, 0.3)
            c["box"] = len(ub)
            out[s][m] = c
    return out


def chi_so(per, anh_chon, seeds):
    L = []
    for s in seeds:
        c = Counter()
        for a in anh_chon:
            c += per[s][a]
        L.append(c)
    tb = lambda k: float(np.mean([x.get(k, 0) for x in L]))  # noqa: E731
    n = max(len(anh_chon), 1)
    tp, fp, vet = tb("TP"), tb("keo") + tb("xoa"), tb("vet")
    P, R = tp / max(tp + fp, 1e-9), tp / max(vet, 1e-9)
    return {"TP": round(tp, 2), "FP": round(fp, 2), "vet": round(vet, 2), "P": round(P, 4), "R": round(R, 4), "F1": round(2 * P * R / max(P + R, 1e-9), 4),
            "box_anh": round(tb("box") / n, 2), "thao_tac_anh": round((tb("keo") + tb("xoa") + tb("ve_them")) / n, 3),
            "thao_tac_w_anh": round((tb("keo") + tb("xoa") + 2 * tb("ve_them")) / n, 3)}


def chon(bang, goc):
    r0 = bang[goc]["R"]
    hop = [k for k, v in bang.items() if v["R"] >= r0 - 1e-9]
    tmin = min(bang[k]["thao_tac_anh"] for k in hop)
    gan = [k for k in hop if bang[k]["thao_tac_anh"] <= tmin + 0.05]
    return sorted(gan, key=lambda k: (-bang[k]["R"], bang[k]["thao_tac_anh"], k))[0]


def _ten(c):
    return f"{c[0]}_{c[1]}_k{c[2]}"


def main():
    from sklearn.metrics import roc_auc_score
    X82 = _nap(next((ROOT / "experiments").glob("ALN-EXP-082_*/gop_moi.py")), "x082")
    G6 = X82._mod("ALN-EXP-046_*/g.py", "g046")
    import nen_theo_soi_v3 as V3
    from autoline import score
    from autoline import tim_vung as tv
    cf, cf_sha = G6._cau_hinh()
    assert cf["rf"]["nms"] == "iou" and cf["gpt"]["bat"] is False, "stage1_nhap.yaml không phải Hạng 1"
    bang = G6._bang_soi(cf)
    P = nap_bo(G6, X82, tv, cf, bang, V3, "pilot")
    vids = sorted({a["video"] for a in P["anh"]})
    anh_v = {v: [a["ma"] for a in P["anh"] if a["video"] == v] for v in vids}
    CH = [(b, g, K_CHINH) for b in BO for g in GATE]
    goc = ("X0", "G1", K_CHINH)
    out = {"cau_hinh_sha": cf_sha, "cau_hinh": [_ten(c) for c in CH], "video": vids}
    # điểm OOF một tầng (bỏ 1 video) cho mọi box pilot
    oof = {b: {} for b in BO}
    for v in vids:
        hoc = [r for r in P["hang"] if r["video"] != v]
        te = [r for r in P["hang"] if r["video"] == v]
        for b in BO:
            oof[b].update(cham_diem(hoc, te, b))
    # AUC xếp hạng trúng / rác (OOF, box học được)
    hh = [r for r in P["hang"] if r["hoc"]]
    y = np.array([r["y"] for r in hh])
    out["auc_pilot_oof"] = {b: round(float(roc_auc_score(y, [oof[b][r["id"]] for r in hh])), 4) for b in BO}
    print("AUC pilot OOF", out["auc_pilot_oof"], flush=True)
    tat = [a["ma"] for a in P["anh"]]
    per_oof = {_ten(c): danh_gia_anh(G6, X82, score, tv, P, oof, c, tat) for c in CH + [(b, g, k) for b in BO for g in GATE for k in K_PHU]}
    out["pilot_oof_mot_tang"] = {k: chi_so(v, tat, P["seeds"]) for k, v in per_oof.items()}
    g0 = out["pilot_oof_mot_tang"][_ten(goc)]
    print("kiểm gốc pilot R", g0["R"], "thao tác", g0["thao_tac_anh"], flush=True)
    assert abs(g0["R"] - 0.421) <= 0.01 and abs(g0["thao_tac_anh"] - 3.39) <= 0.02, "gốc lệch EXP-092 — dừng"
    # bỏ-1-video lồng nhau
    luot, ngoai = [], {s: Counter() for s in P["seeds"]}
    ngoai_goc = {s: Counter() for s in P["seeds"]}
    for v in vids:
        trv = [u for u in vids if u != v]
        trong = {b: {} for b in BO}
        for u in trv:
            hoc = [r for r in P["hang"] if r["video"] not in (u, v)]
            te = [r for r in P["hang"] if r["video"] == u]
            for b in BO:
                trong[b].update(cham_diem(hoc, te, b))
        anh_tr = [m for u in trv for m in anh_v[u]]
        bangv = {_ten(c): chi_so(danh_gia_anh(G6, X82, score, tv, P, trong, c, anh_tr), anh_tr, P["seeds"]) for c in CH}
        k = chon(bangv, _ten(goc))
        c = next(x for x in CH if _ten(x) == k)
        per = danh_gia_anh(G6, X82, score, tv, P, oof, c, anh_v[v])
        pg = per_oof[_ten(goc)]
        for s in P["seeds"]:
            for m in anh_v[v]:
                ngoai[s] += per[s][m]
                ngoai_goc[s] += pg[s][m]
        luot.append({"video_giu": v, "chon": k})
        print("lượt", v, "chọn", k, flush=True)
    n = len(tat)

    def _tong(ct):
        d = chi_so({s: {"_": ct[s]} for s in P["seeds"]}, ["_"], P["seeds"])
        tb = lambda kk: float(np.mean([ct[s].get(kk, 0) for s in P["seeds"]]))  # noqa: E731
        d["box_anh"] = round(tb("box") / n, 2)
        d["thao_tac_anh"] = round((tb("keo") + tb("xoa") + tb("ve_them")) / n, 3)
        d["thao_tac_w_anh"] = round((tb("keo") + tb("xoa") + 2 * tb("ve_them")) / n, 3)
        return d
    out["lovo"] = {"luot": luot, "dem_chon": dict(Counter(x["chon"] for x in luot)), "ngoai_mau_chon": _tong(ngoai), "ngoai_mau_goc": _tong(ngoai_goc)}
    k_vh = chon({_ten(c): out["pilot_oof_mot_tang"][_ten(c)] for c in CH}, _ten(goc))
    out["chon_van_hanh"] = k_vh
    print("ngoài mẫu: chọn", out["lovo"]["ngoai_mau_chon"], "| gốc", out["lovo"]["ngoai_mau_goc"], flush=True)
    # Q4 — chẩn đoán một lần: học trên cả pilot
    Q = nap_bo(G6, X82, tv, cf, bang, V3, "q4")
    dq = {b: cham_diem(P["hang"], Q["hang"], b) for b in BO}
    hq = [r for r in Q["hang"] if r["hoc"]]
    yq = np.array([r["y"] for r in hq])
    out["auc_q4"] = {b: round(float(roc_auc_score(yq, [dq[b][r["id"]] for r in hq])), 4) for b in BO}
    tq = [a["ma"] for a in Q["anh"]]
    out["q4"] = {_ten(c): chi_so(danh_gia_anh(G6, X82, score, tv, Q, dq, c, tq), tq, Q["seeds"]) for c in CH}
    md2 = _hoc(P["hang"], "X2")
    out["he_so_logistic_chuan_hoa"] = {k: round(float(v), 3) for k, v in zip(DT, md2[-1].coef_[0])}
    gm, gq = out["lovo"]["ngoai_mau_goc"], out["q4"][_ten(goc)]
    mm, mq = out["lovo"]["ngoai_mau_chon"], out["q4"][k_vh]
    dr, dt = mm["R"] - gm["R"], mm["thao_tac_anh"] - gm["thao_tac_anh"]
    q_ok = mq["R"] >= gq["R"] - 1e-9 and mq["thao_tac_anh"] - gq["thao_tac_anh"] <= 0.2 + 1e-9
    out["ket_luan"] = "ĐẠT" if (dr >= 0.05 - 1e-9 and dt <= 0.1 + 1e-9 and q_ok) else ("MỘT PHẦN" if (dr >= 0.05 - 1e-9 and dt <= 0.8 + 1e-9) else "KHÔNG ĐẠT")
    print("AUC Q4", out["auc_q4"], "| Q4 gốc", gq, "| Q4 chọn", k_vh, mq, flush=True)
    print("KẾT LUẬN:", out["ket_luan"], flush=True)
    RUNS.mkdir(parents=True, exist_ok=True)
    (HERE / "ket_qua.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    import csv
    with open(HERE / "dac_trung_box.csv", "w", encoding="utf-8-sig", newline="") as f:
        cols = ["tap", "seed", "ma", "video", "id", "y", "hoc", *DT, "X1", "X2", "X3"]
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        for tap, D, dd in (("pilot", P, oof), ("q4", Q, dq)):
            for r in D["hang"]:
                w.writerow({"tap": tap, **{k: r[k] for k in ("seed", "ma", "video", "id", "y", "hoc")}, **{k: round(r[k], 4) for k in DT},
                            **{b: round(dd[b][r["id"]], 4) for b in ("X1", "X2", "X3")}})


if __name__ == "__main__":
    main()
