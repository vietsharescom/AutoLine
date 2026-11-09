"""ALN-EXP-048 (ALN-209, QĐ 192 / 193) — lọc rác nháp máy trên B3 không gộp. 0 USD, không GPU, không GPT.

    python scripts/run_exp.py ALN-EXP-048 -- python experiments/ALN-EXP-048_20261108_LOC_RAC/lr.py --buoc chay

Phần thuần (dac_trung · gan_nhan · chon_nguong · ap_loc · oof_theo_video) có test: tests/test_loc_rac.py.
"""
import argparse
import json
import math
import sys
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "src"))
RUNS = ROOT / "runs" / "ALN-EXP-048"
TEN_DAC_TRUNG = ("la_gpt", "diem_rf", "log_rong_soi", "log_cao_soi", "log_dt_soi2", "ti_le_dai_rong", "so_box_chong", "kc_bien_soi")
MAT_TOI_DA = 0.05             # README §2: ≤ 5 % box có vết dev bị lọc (chọn tay)
CO_VET = ("thuoc_thieu", "vet_dung", "hinh_hoc", "co_vet_khac")


# ============================================================ phần thuần
def dac_trung(box, nguon, diem, soi, cac_box, kc_bien_px):
    w, h = max(box[2], 1e-3), max(box[3], 1e-3)
    chong = sum(1 for b in cac_box if b is not box and list(b) != list(box)
                and min(b[0] + b[2], box[0] + w) > max(b[0], box[0]) and min(b[1] + b[3], box[1] + h) > max(b[1], box[1]))
    return [1.0 if nguon == "gpt" else 0.0, float(diem or 0.0), math.log(w / soi), math.log(h / soi), math.log(w * h / soi ** 2),
            max(w, h) / min(w, h), float(chong), (kc_bien_px / soi) if kc_bien_px is not None else 0.0]


def gan_nhan(nhan_yeu, nhan_andy):
    """Andy ghi đè nhãn yếu; bat_dinh → None (bỏ khỏi học)."""
    if nhan_andy == "bat_dinh":
        return None
    if nhan_andy == "rac_that":
        return 0
    if nhan_andy in CO_VET:
        return 1
    return nhan_yeu


def chon_nguong(p, y, mat_toi_da=MAT_TOI_DA):
    """t lớn nhất trên các giá trị p sao cho tỉ lệ dương có p < t ≤ mat_toi_da."""
    p, y = np.asarray(p, float), np.asarray(y, int)
    duong = p[y == 1]
    if duong.size == 0:
        return 0.0
    tot = 0.0
    for t in np.unique(np.r_[0.0, p]):
        if (duong < t).sum() / duong.size <= mat_toi_da:
            tot = max(tot, float(t))
    return tot


def ap_loc(U, P, t):
    giu = {m: [b for b, p in zip(U[m], P[m]) if p >= t] for m in U}
    bo = {m: [b for b, p in zip(U[m], P[m]) if p < t] for m in U}
    return giu, bo


def _mo_hinh():
    from sklearn.linear_model import LogisticRegression
    from sklearn.pipeline import make_pipeline
    from sklearn.preprocessing import StandardScaler
    return make_pipeline(StandardScaler(), LogisticRegression(class_weight="balanced", max_iter=1000))


def oof_theo_video(X, y, vid):
    """Xác suất có vết out-of-fold: mỗi video dự đoán bằng mô hình học trên các video còn lại."""
    X, y, vid = np.asarray(X, float), np.asarray(y, int), np.asarray(vid)
    p = np.zeros(len(y))
    for v in np.unique(vid):
        te = vid == v
        tr = ~te
        if len(np.unique(y[tr])) < 2:
            p[te] = y[tr].mean() if tr.any() else 0.5
            continue
        m = _mo_hinh().fit(X[tr], y[tr])
        p[te] = m.predict_proba(X[te])[:, 1]
    return p


# ============================================================ phần nạp / chạy
def _mod(glob, ten):
    import importlib.util
    sp = importlib.util.spec_from_file_location(ten, next((ROOT / "experiments").glob(glob)))
    m = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)
    return m


def _w(p, o):
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(o, ensure_ascii=False, indent=1), encoding="utf-8")


def _kc_bien(mask, b):
    from scipy import ndimage as ndi
    if mask is None:
        return None
    if "_dt" not in _kc_bien.__dict__ or _kc_bien._id is not id(mask):
        _kc_bien._dt, _kc_bien._id = ndi.distance_transform_edt(np.pad(mask, 1))[1:-1, 1:-1], id(mask)
    y, x = int(round(b[1] + b[3] / 2)), int(round(b[0] + b[2] / 2))
    if 0 <= y < mask.shape[0] and 0 <= x < mask.shape[1]:
        return float(_kc_bien._dt[y, x])
    return 0.0


def _dung(G6, tap, cf, bang):
    """B3 không gộp cho mọi seed của tập → {seed: {ma: [(box_xywh, nguon, diem)]}} + bối cảnh chấm."""
    anh, refs, bd, G, raw_f, mdir, seeds, no = G6.nap_tap(tap)
    rcf = {"gate": cf["rf"]["gate"], "iom": cf["rf"]["iom"], "top_k": cf["rf"]["top_k"]}
    masks = {a["ma"]: G6._mask_gian(mdir / f"{a['ma']}.png", cf["loc_dai_cap_k_px"]) for a in anh}
    soi = {a["ma"]: (G6._khe(a, cf, bang, mdir)[0] or 0) / cf["gop_vet_dai"]["khe_soi"] for a in anh}
    out = {}
    for s in seeds:
        raw = raw_f(s)
        out[s] = {}
        for a in anh:
            m = a["ma"]
            gp = [{"id": f"G{i}", "box": list(b)} for i, b in enumerate(G.get(m, []))]
            rf = [{"id": f"R{i}", "box": list(b["box"]), "score": b["score"]} for i, b in enumerate(raw.get(m, []))]
            sc = {x["id"]: x["score"] for x in rf}
            t = G6.truy_vet_anh(gp, rf, rcf, mask=masks[m], khe_px=None, nms="iou", u2="iou")
            out[s][m] = [(tuple(f["final_xywh"]), "gpt" if f["merge_parent_ids"][0].startswith("G") else "rf", sc.get(f["merge_parent_ids"][0]))
                         for f in t["final"]]
    return anh, refs, no, masks, soi, seeds, out


def buoc_chay():
    from autoline import score
    G6 = _mod("ALN-EXP-046_*/g.py", "g046")
    cf, cf_sha = G6._cau_hinh()
    T, gv = G6._tp()
    bang = G6._bang_soi(cf)
    them = G6._them_audit()
    audit = {x["id_noi"]: x for x in json.loads((ROOT / "runs/ALN-EXP-046/audit_nguon_046a.json").read_text(encoding="utf-8"))}
    o045 = json.loads((ROOT / "runs/ALN-EXP-045/o.json").read_text(encoding="utf-8"))
    o_box = {x["id_noi"]: x for x in o045["o_luot1"]}
    # ---- học trên pilot
    anh, refs, no, masks, soi, seeds, B = _dung(G6, "pilot", cf, bang)
    ds, ref, crops, _, _ = T.nap_pilot()
    ref_a = G6.thuoc_audit(ref, them.get("pilot", {}))
    vid = {a["ma"]: a["video"] for a in anh}
    andy = defaultdict(list)
    for idn, x in audit.items():
        if x["nhom"] in ("A", "B") and idn in o_box:
            andy[o_box[idn]["ma"]].append((o_box[idn]["box"], x["nhan"]))
    X, Y, V, nguon_nhan = [], [], [], Counter()
    for s in seeds:
        for a in ds:
            m = a["ma"]
            _, rr, _, _ = T.E1._anh_lv(a, ref_a, None)
            rr = [{"id": r["id"], "box": list(r["box"])} for r in rr]
            bx = [b for b, _, _ in B[s][m]]
            bd = G6.bieu_dien(bx, rr, no)
            thu_tu = sorted(range(len(bx)), key=lambda i: tuple(round(v, 6) for v in bx[i]))
            khop = {thu_tu[int(p[1:])] for p, _ in bd["cap_iou"] + bd["cap_tam"]}
            for i, (b, ng, dm) in enumerate(B[s][m]):
                na = next((nh for ob, nh in andy.get(m, []) if score.iou(tuple(ob), tuple(b)) >= 0.5), None)
                y = gan_nhan(1 if i in khop else 0, na)
                nguon_nhan["andy" if na else "yeu"] += 1
                if y is None:
                    continue
                X.append(dac_trung(b, ng, dm, soi[m], bx, _kc_bien(masks[m], b)))
                Y.append(y)
                V.append(vid[m])
    X, Y, V = np.array(X), np.array(Y), np.array(V)
    p_oof = oof_theo_video(X, Y, V)
    t = chon_nguong(p_oof, Y)
    mh = _mo_hinh().fit(X, Y)
    hoc = {"so_box": int(len(Y)), "co_vet": int(Y.sum()), "rac": int((Y == 0).sum()), "nguon_nhan": dict(nguon_nhan), "video": int(len(np.unique(V))),
           "nguong": round(t, 4), "oof_duong_bi_loc": round(float(((p_oof < t) & (Y == 1)).sum() / max(1, Y.sum())), 4),
           "oof_rac_bi_loc": round(float(((p_oof < t) & (Y == 0)).sum() / max(1, (Y == 0).sum())), 4),
           "he_so": dict(zip(TEN_DAC_TRUNG, [round(float(c), 3) for c in mh[-1].coef_[0]]))}
    # ---- đánh giá Q4 (không học trên Q4)
    anh_q, refs_q, no_q, masks_q, soi_q, seeds_q, Bq = _dung(G6, "q4", cf, bang)
    ds_q, ref_q = T.nap_q4()
    crops_q = {r["ma"]: r["crop_xyxy"] for r in T._r(T.Q4 / "dai_cap" / "dai_cap.json")["anh"]}
    vid_q = {a["ma"]: a["video"] for a in anh_q}
    bang_kq = {}
    for tt, rf_ in (("cu", ref_q), ("cu_audit", G6.thuoc_audit(ref_q, them.get("q4", {})))):
        rows = defaultdict(list)
        for s in seeds_q:
            U_b3 = {m: [b for b, _, _ in Bq[s][m]] for m in Bq[s]}
            P = {m: [float(p) for p in mh.predict_proba(np.array([dac_trung(b, ng, dm, soi_q[m], U_b3[m], _kc_bien(masks_q[m], b))
                                                                   for b, ng, dm in Bq[s][m]]))[:, 1]] if Bq[s][m] else [] for m in Bq[s]}
            U_loc, U_bo = ap_loc(U_b3, P, t)
            for ten, U in (("B3_khong_gop", U_b3), ("B3_khong_gop_loc", U_loc)):
                d = gv.danh_gia(T, ds_q, rf_, crops_q, U)
                rows[ten].append({k: d[k] for k in ("P03", "R03", "R_tam", "box_anh", "thao_tac_anh", "xoa_anh", "ve_them_anh")})
            # defect thật bị lọc mất + ảnh xấu đi + theo video
            mat_iou = mat_tam = bat_iou = bat_tam = xau = 0
            dv = defaultdict(lambda: [0.0, 0])
            for a in ds_q:
                m = a["ma"]
                _, rr, _, _ = T.E1._anh_lv(a, rf_, None)
                rr = [{"id": r["id"], "box": list(r["box"])} for r in rr]
                b1, b2 = G6.bieu_dien(U_b3[m], rr, no_q), G6.bieu_dien(U_loc[m], rr, no_q)
                bat_iou, bat_tam = bat_iou + len(b1["iou"]), bat_tam + len(b1["tam"])
                mi, mt = len(set(b1["iou"]) - set(b2["iou"])), len(set(b1["tam"]) - set(b2["tam"]))
                mat_iou, mat_tam = mat_iou + mi, mat_tam + mt
                t1 = gv.thao_tac(T, [a], rf_, {m: U_b3[m]})["thao_tac_anh"]
                t2 = gv.thao_tac(T, [a], rf_, {m: U_loc[m]})["thao_tac_anh"]
                xau += (t2 > t1) or mi > 0 or mt > 0
                dv[vid_q[m]][0] += t2 - t1
                dv[vid_q[m]][1] += 1
            tb, ktc = G6._bootstrap_video({k: tuple(v) for k, v in dv.items()})
            theo_video = {k: round(v[0] / v[1], 3) for k, v in dv.items()}
            rows["loc"].append({"seed": s, "box_bi_loc": sum(len(v) for v in U_bo.values()), "vet_bat_B3kg_iou": bat_iou, "vet_bat_B3kg_tam": bat_tam,
                                "vet_bi_loc_mat_iou": mat_iou, "vet_bi_loc_mat_tam": mat_tam, "anh_xau_di": xau,
                                "chenh_thao_tac_vs_B3kg": tb, "ktc95_video": ktc, "theo_video": theo_video})
        bang_kq[tt] = dict(rows)
    tom = {}
    for tt, rows in bang_kq.items():
        for ten in ("B3_khong_gop", "B3_khong_gop_loc"):
            tom[f"{tt}|{ten}"] = {k: round(float(np.mean([r[k] for r in rows[ten]])), 4) for k in rows[ten][0]}
        L = rows["loc"]
        tom[f"{tt}|loc"] = {k: round(float(np.mean([r[k] for r in L])), 3) for k in ("box_bi_loc", "vet_bat_B3kg_iou", "vet_bat_B3kg_tam",
                                                                                      "vet_bi_loc_mat_iou", "vet_bi_loc_mat_tam", "anh_xau_di")}
        tom[f"{tt}|loc"]["ti_le_mat_iou"] = round(sum(r["vet_bi_loc_mat_iou"] for r in L) / max(1, sum(r["vet_bat_B3kg_iou"] for r in L)), 3)
        tom[f"{tt}|loc"]["ti_le_mat_tam"] = round(sum(r["vet_bi_loc_mat_tam"] for r in L) / max(1, sum(r["vet_bat_B3kg_tam"] for r in L)), 3)
        tom[f"{tt}|loc"]["chenh_thao_tac_theo_seed"] = [r["chenh_thao_tac_vs_B3kg"] for r in L]
        tom[f"{tt}|loc"]["ktc95_theo_seed"] = [r["ktc95_video"] for r in L]
    out = {"loai": "ALN-EXP-048 — lọc rác trên B3 không gộp; học pilot (Andy ghi đè + nhãn yếu thước), đánh giá Q4 (không học); thước cũ → chỉ hướng",
           "cau_hinh_sha": cf_sha, "hoc": hoc, "tom": tom, "chi_tiet": bang_kq}
    _w(HERE / "ket_qua.json", out)
    print(json.dumps({"hoc": hoc, "tom": tom}, ensure_ascii=False, indent=1))


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--buoc", required=True, choices=("chay",))
    ap.parse_args(argv)
    buoc_chay()


if __name__ == "__main__":
    main()
