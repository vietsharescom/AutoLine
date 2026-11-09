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


# ---- vòng 2 (§2b v1.1, QĐ 197)
IOU_CHONG_YEU = 0.1          # §2b: nhãn yếu "rác" chồng vết (IoU ≥ 0,1) → bỏ khỏi học
MO_RONG = 0.25               # §2b: crop mở rộng 25 % mỗi cạnh
CO_DINO = 224


def chia_giu_video(vid_hoc, vid_cham):
    """[(v, mask_hoc, mask_cham)] — mỗi video chung v: học trên video ≠ v, chấm phía chấm của v. Video chỉ ở phía học luôn ở phía học."""
    vh, vc = np.asarray(vid_hoc), np.asarray(vid_cham)
    return [(v, vh != v, vc == v) for v in sorted(set(vh.tolist()) & set(vc.tolist()))]


def bo_yeu_chong(y, nguon, box, vet, nguong=IOU_CHONG_YEU):
    from autoline import score
    if y is None:
        return None
    if y == 0 and nguon == "yeu" and any(score.iou(tuple(box), tuple(v)) >= nguong for v in vet):
        return None
    return y


def crop_mo_rong(box, W, H, ti_le=MO_RONG):
    x, y, w, h = box
    dx, dy = w * ti_le, h * ti_le
    x0, y0 = max(0, int(math.floor(x - dx))), max(0, int(math.floor(y - dy)))
    x1, y1 = min(W, int(math.ceil(x + w + dx))), min(H, int(math.ceil(y + h + dy)))
    if x1 <= x0:
        x0, x1 = (x0, x0 + 1) if x0 < W else (W - 1, W)
    if y1 <= y0:
        y0, y1 = (y0, y0 + 1) if y0 < H else (H - 1, H)
    return x0, y0, x1, y1


def _mo_hinh_v2(loai):
    from sklearn.neighbors import KNeighborsClassifier
    from sklearn.pipeline import make_pipeline
    from sklearn.preprocessing import Normalizer
    if loai == "knn":
        return make_pipeline(Normalizer(), KNeighborsClassifier(n_neighbors=5))      # cos ≈ euclid trên vector chuẩn hoá
    return _mo_hinh()


def _du_doan(m, X):
    p = m.predict_proba(X)
    return p[:, list(m.classes_).index(1)] if 1 in m.classes_ else np.zeros(len(X))


def oof_v2(X, y, vid, loai):
    X, y, vid = np.asarray(X, float), np.asarray(y, int), np.asarray(vid)
    p = np.zeros(len(y))
    for v in np.unique(vid):
        te, tr = vid == v, vid != v
        if len(np.unique(y[tr])) < 2:
            p[te] = y[tr].mean() if tr.any() else 0.5
            continue
        p[te] = _du_doan(_mo_hinh_v2(loai).fit(X[tr], y[tr]), X[te])
    return p


def hoc_mot_fold(Xh, yh, vh, Xc, loai):
    """Ngưỡng chọn out-of-fold CHỈ trong phần học (≤ 5 % box có vết bị lọc) → mô hình học trên toàn phần học → xác suất phía chấm."""
    Xh, yh = np.asarray(Xh, float), np.asarray(yh, int)
    t = chon_nguong(oof_v2(Xh, yh, vh, loai), yh)
    m = _mo_hinh_v2(loai).fit(Xh, yh)
    return t, _du_doan(m, np.asarray(Xc, float))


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


def _nhung_dino(muc):
    """muc = [(path, box_xywh)] → ma trận CLS DINOv2-small (như EXP-032 tp.py dòng 376–387) + crop mở rộng."""
    import torch
    from PIL import Image
    from transformers import AutoModel
    dev = "cuda" if torch.cuda.is_available() else "cpu"
    dv = AutoModel.from_pretrained(str(ROOT / "models/dinov2_small")).eval().to(dev)
    mu, sd = torch.tensor([0.485, 0.456, 0.406]).view(3, 1, 1), torch.tensor([0.229, 0.224, 0.225]).view(3, 1, 1)
    cache, out = {}, []
    for p, b in muc:
        if p not in cache:
            cache = {p: Image.open(p).convert("RGB")}
        im = cache[p]
        o = im.crop(crop_mo_rong(b, *im.size)).resize((CO_DINO, CO_DINO))
        t = (torch.tensor(np.asarray(o), dtype=torch.float32).permute(2, 0, 1) / 255 - mu) / sd
        with torch.no_grad():
            out.append(dv(pixel_values=t[None].to(dev)).last_hidden_state[0, 0].float().cpu().numpy())
    return np.stack(out)


def _hinh_vet_mat(mat, path_of, out_png):
    """Lưới crop các vết thật bị lọc mất (§2b điều kiện 5)."""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from PIL import Image
    if not mat:
        return None
    n = min(len(mat), 24)
    c = min(6, n)
    r = (n + c - 1) // c
    fig, ax = plt.subplots(r, c, figsize=(2.2 * c, 2.6 * r), squeeze=False)
    for k in range(r * c):
        a = ax[k // c][k % c]
        a.axis("off")
        if k < n:
            x = mat[k]
            im = Image.open(path_of[x["ma"]]).convert("RGB")
            a.imshow(im.crop(crop_mo_rong(x["box"], *im.size, 0.6)))
            a.set_title(f"{x['nhanh']} s{x['seed']} {x['ma']}\n{x['lop']} ({x['phep']})", fontsize=7)
    fig.suptitle("ALN-EXP-048 vòng 2 — vết thước bị bộ lọc làm mất (Q4, thước cũ)", fontsize=9)
    fig.tight_layout()
    out_png.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_png, dpi=110)
    plt.close(fig)
    return str(out_png.relative_to(ROOT))


def buoc_v2():
    """§2b v1.1 (QĐ 197): N0 không lọc · N1 hình học + điểm · N2 DINOv2 (+ hình học) — giữ-lại-1-video trên video chung pilot ∩ Q4."""
    from autoline import score
    G6 = _mod("ALN-EXP-046_*/g.py", "g046")
    cf, cf_sha = G6._cau_hinh()
    T, gv = G6._tp()
    bang = G6._bang_soi(cf)
    them = G6._them_audit()
    audit = {x["id_noi"]: x for x in json.loads((ROOT / "runs/ALN-EXP-046/audit_nguon_046a.json").read_text(encoding="utf-8"))}
    o_box = {x["id_noi"]: x for x in json.loads((ROOT / "runs/ALN-EXP-045/o.json").read_text(encoding="utf-8"))["o_luot1"]}
    RAW = ROOT / T.E1.CFG["lv"]["anh"]
    # ---- phía học: pilot
    anh, refs, no, masks, soi, seeds, B = _dung(G6, "pilot", cf, bang)
    ds, ref, crops, _, _ = T.nap_pilot()
    ref_a = G6.thuoc_audit(ref, them.get("pilot", {}))
    vid = {a["ma"]: a["video"] for a in anh}
    path = {a["ma"]: RAW / a["path"] for a in ds}
    andy = defaultdict(list)
    for idn, x in audit.items():
        if x["nhom"] in ("A", "B") and idn in o_box:
            andy[o_box[idn]["ma"]].append((o_box[idn]["box"], x["nhan"]))
    H = []
    for s in seeds:
        for a in ds:
            m = a["ma"]
            _, rr, _, _ = T.E1._anh_lv(a, ref_a, None)
            rr = [{"id": r["id"], "box": list(r["box"])} for r in rr]
            bx = [b for b, _, _ in B[s][m]]
            bd = G6.bieu_dien(bx, rr, no)
            thu_tu = sorted(range(len(bx)), key=lambda i: tuple(round(v, 6) for v in bx[i]))
            khop = {thu_tu[int(p[1:])] for p, _ in bd["cap_iou"] + bd["cap_tam"]}
            vet = [r["box"] for r in rr]
            for i, (b, ng, dm) in enumerate(B[s][m]):
                na = next((nh for ob, nh in andy.get(m, []) if score.iou(tuple(ob), tuple(b)) >= 0.5), None)
                y = gan_nhan(1 if i in khop else 0, na)
                src = "andy" if na else "yeu"
                H.append({"ma": m, "video": vid[m], "box": b, "f": dac_trung(b, ng, dm, soi[m], bx, _kc_bien(masks[m], b)),
                          "y_andy": y if src == "andy" else None, "y_andy_yeu": bo_yeu_chong(y, src, b, vet)})
    # ---- phía chấm: Q4
    anh_q, refs_q, no_q, masks_q, soi_q, seeds_q, Bq = _dung(G6, "q4", cf, bang)
    ds_q, ref_q = T.nap_q4()
    crops_q = {r["ma"]: r["crop_xyxy"] for r in T._r(T.Q4 / "dai_cap" / "dai_cap.json")["anh"]}
    vid_q = {a["ma"]: a["video"] for a in anh_q}
    path_q = {a["ma"]: RAW / a["path"] for a in ds_q}
    Q = []
    for s in seeds_q:
        for m in Bq[s]:
            U = [b for b, _, _ in Bq[s][m]]
            for i, (b, ng, dm) in enumerate(Bq[s][m]):
                Q.append({"seed": s, "ma": m, "i": i, "video": vid_q[m], "box": b, "f": dac_trung(b, ng, dm, soi_q[m], U, _kc_bien(masks_q[m], b))})
    t0 = __import__("time").time()
    Eh = _nhung_dino([(str(path[x["ma"]]), x["box"]) for x in H])
    Eq = _nhung_dino([(str(path_q[x["ma"]]), x["box"]) for x in Q])
    giay_dino = round(__import__("time").time() - t0, 1)
    Fh, Fq = np.array([x["f"] for x in H]), np.array([x["f"] for x in Q])
    DAC = {"N1": (Fh, Fq, "logistic"), "N2_logistic": (np.hstack([Eh, Fh]), np.hstack([Eq, Fq]), "logistic"), "N2_knn": (Eh, Eq, "knn")}
    vh_all, vq_all = np.array([x["video"] for x in H]), np.array([x["video"] for x in Q])
    ket = {"hoc": {"so_box_pilot": len(H), "video_pilot": len(set(vh_all.tolist())), "so_box_q4": len(Q),
                   "video_chung": sorted(set(vh_all.tolist()) & set(vq_all.tolist())), "giay_dino": giay_dino}, "bo_nhan": {}}
    vet_mat_all = []
    for bn in ("y_andy", "y_andy_yeu"):
        ok = np.array([x[bn] is not None for x in H])
        yh, vh = np.array([x[bn] if x[bn] is not None else -1 for x in H])[ok], vh_all[ok]
        # chọn biến thể N2 TRƯỚC, theo out-of-fold pilot (không nhìn Q4): % rác bị lọc ở ngưỡng ≤ 5 % vết
        chon = {}
        for k in ("N2_logistic", "N2_knn"):
            p = oof_v2(DAC[k][0][ok], yh, vh, DAC[k][2])
            t = chon_nguong(p, yh)
            chon[k] = {"rac_bi_loc_oof": round(float(((p < t) & (yh == 0)).sum() / max(1, (yh == 0).sum())), 4),
                       "vet_bi_loc_oof": round(float(((p < t) & (yh == 1)).sum() / max(1, (yh == 1).sum())), 4)}
        n2 = max(("N2_logistic", "N2_knn"), key=lambda k: chon[k]["rac_bi_loc_oof"])
        P = {}
        for nh, k in (("N1", "N1"), ("N2", n2)):
            Xh, Xq, loai = DAC[k]
            Xh = Xh[ok]
            pq, tq = np.full(len(Q), 1.0), {}
            for v, hoc, cham in chia_giu_video(vh, vq_all):
                t, p = hoc_mot_fold(Xh[hoc], yh[hoc], vh[hoc], Xq[cham], loai)
                pq[cham] = (p >= t).astype(float)          # 1 = giữ, 0 = lọc
                tq[v] = round(float(t), 4)
            P[nh] = (pq, tq)
        ds_by = {a["ma"]: a for a in ds_q}
        bang_kq = {}
        for tt, rf_ in (("cu", ref_q), ("cu_audit", G6.thuoc_audit(ref_q, them.get("q4", {})))):
            rows = defaultdict(list)
            for s in seeds_q:
                U0 = {m: [b for b, _, _ in Bq[s][m]] for m in Bq[s]}
                Us = {"N0": U0}
                for nh in ("N1", "N2"):
                    giu = defaultdict(list)
                    for x, g in zip(Q, P[nh][0]):
                        if x["seed"] == s and g:
                            giu[x["ma"]].append(x["box"])
                    Us[nh] = {m: giu.get(m, []) for m in U0}
                for nh, U in Us.items():
                    d = gv.danh_gia(T, ds_q, rf_, crops_q, U)
                    rows[nh].append({k: d[k] for k in ("P03", "R03", "P05", "R05", "R_tam", "box_anh", "thao_tac_anh", "xoa_anh", "ve_them_anh")})
                for nh in ("N1", "N2"):
                    mat_lop, mi_t, mt_t, bi, bt, xau = Counter(), 0, 0, 0, 0, 0
                    rac_loc = rac = vet_loc = vet_n = 0
                    dv0, dv1 = defaultdict(lambda: [0.0, 0]), defaultdict(lambda: [0.0, 0])
                    for m in U0:
                        a = ds_by[m]
                        _, rr, _, _ = T.E1._anh_lv(a, rf_, None)
                        lop = {r["id"]: r.get("lop") or "vet_chua_ve" for r in rr}
                        rr = [{"id": r["id"], "box": list(r["box"])} for r in rr]
                        b1, b2 = G6.bieu_dien(U0[m], rr, no_q), G6.bieu_dien(Us[nh][m], rr, no_q)
                        bi, bt = bi + len(b1["iou"]), bt + len(b1["tam"])
                        for phep in ("iou", "tam"):
                            for g in sorted(set(b1[phep]) - set(b2[phep])):
                                mat_lop[(lop[g], phep)] += 1
                                if tt == "cu":
                                    vet_mat_all.append({"bo_nhan": bn, "nhanh": nh, "seed": s, "ma": m, "lop": lop[g], "phep": phep,
                                                        "box": next(r["box"] for r in rr if r["id"] == g)})
                        mi, mt = len(set(b1["iou"]) - set(b2["iou"])), len(set(b1["tam"]) - set(b2["tam"]))
                        mi_t, mt_t = mi_t + mi, mt_t + mt
                        thu_tu = sorted(range(len(U0[m])), key=lambda i: tuple(round(v, 6) for v in U0[m][i]))
                        khop = {thu_tu[int(p[1:])] for p, _ in b1["cap_iou"] + b1["cap_tam"]}
                        giu_m = {tuple(b) for b in Us[nh][m]}
                        for i, b in enumerate(U0[m]):
                            loc = tuple(b) not in giu_m
                            if i in khop:
                                vet_n, vet_loc = vet_n + 1, vet_loc + loc
                            else:
                                rac, rac_loc = rac + 1, rac_loc + loc
                        t0_ = gv.thao_tac(T, [a], rf_, {m: U0[m]})["thao_tac_anh"]
                        t1_ = gv.thao_tac(T, [a], rf_, {m: Us[nh][m]})["thao_tac_anh"]
                        tN1 = gv.thao_tac(T, [a], rf_, {m: Us["N1"][m]})["thao_tac_anh"]
                        xau += (t1_ > t0_) or mi > 0 or mt > 0
                        dv0[vid_q[m]][0] += t1_ - t0_
                        dv0[vid_q[m]][1] += 1
                        dv1[vid_q[m]][0] += t1_ - tN1
                        dv1[vid_q[m]][1] += 1
                    tb0, k0 = G6._bootstrap_video({k: tuple(v) for k, v in dv0.items()})
                    tb1, k1 = G6._bootstrap_video({k: tuple(v) for k, v in dv1.items()})
                    rows[f"loc_{nh}"].append({"seed": s, "vet_bat_N0_iou": bi, "vet_bat_N0_tam": bt, "mat_iou": mi_t, "mat_tam": mt_t,
                                              "mat_theo_lop": {f"{k[0]}|{k[1]}": v for k, v in sorted(mat_lop.items())},
                                              "ti_le_rac_bi_loc": round(rac_loc / max(1, rac), 4), "ti_le_vet_bi_loc": round(vet_loc / max(1, vet_n), 4),
                                              "anh_xau_di": xau, "chenh_vs_N0": tb0, "ktc_vs_N0": k0, "chenh_vs_N1": tb1, "ktc_vs_N1": k1,
                                              "theo_video_vs_N0": {k: round(v[0] / v[1], 3) for k, v in dv0.items()}})
            bang_kq[tt] = dict(rows)
        tom = {}
        for tt, rows in bang_kq.items():
            for nh in ("N0", "N1", "N2"):
                tom[f"{tt}|{nh}"] = {k: round(float(np.mean([r[k] for r in rows[nh]])), 4) for k in rows[nh][0]}
            for nh in ("N1", "N2"):
                L_ = rows[f"loc_{nh}"]
                tom[f"{tt}|loc_{nh}"] = {
                    "ti_le_mat_iou": round(sum(r["mat_iou"] for r in L_) / max(1, sum(r["vet_bat_N0_iou"] for r in L_)), 4),
                    "ti_le_mat_tam": round(sum(r["mat_tam"] for r in L_) / max(1, sum(r["vet_bat_N0_tam"] for r in L_)), 4),
                    "mat_iou_tong_3_seed": sum(r["mat_iou"] for r in L_), "mat_tam_tong_3_seed": sum(r["mat_tam"] for r in L_),
                    "ti_le_rac_bi_loc": round(float(np.mean([r["ti_le_rac_bi_loc"] for r in L_])), 4),
                    "ti_le_vet_bi_loc": round(float(np.mean([r["ti_le_vet_bi_loc"] for r in L_])), 4),
                    "anh_xau_di_tb": round(float(np.mean([r["anh_xau_di"] for r in L_])), 2),
                    "chenh_vs_N0_theo_seed": [r["chenh_vs_N0"] for r in L_], "ktc_vs_N0_theo_seed": [r["ktc_vs_N0"] for r in L_],
                    "chenh_vs_N1_theo_seed": [r["chenh_vs_N1"] for r in L_], "ktc_vs_N1_theo_seed": [r["ktc_vs_N1"] for r in L_],
                    "mat_theo_lop_tong": dict(sum((Counter(r["mat_theo_lop"]) for r in L_), Counter()))}
        ket["bo_nhan"][bn] = {"so_box_hoc": int(ok.sum()), "co_vet": int((yh == 1).sum()), "rac": int((yh == 0).sum()),
                              "chon_N2": n2, "chon_N2_oof": chon, "nguong_theo_fold": {nh: P[nh][1] for nh in P}, "tom": tom, "chi_tiet": bang_kq}
    ket["hinh_vet_mat"] = _hinh_vet_mat([x for x in vet_mat_all if x["bo_nhan"] == "y_andy_yeu" and x["nhanh"] == "N2"],
                                        {**path_q}, HERE / "figs" / "v2_vet_bi_loc_N2.png")
    ket["vet_mat"] = vet_mat_all
    out = {"loai": "ALN-EXP-048 vòng 2 (§2b v1.1, QĐ 197) — N0 / N1 / N2 trên B3 không gộp, giữ-lại-1-video (pilot học · Q4 chấm); thước cũ → chỉ hướng",
           "cau_hinh_sha": cf_sha, **ket}
    _w(HERE / "ket_qua_v2.json", out)
    print(json.dumps({"hoc": ket["hoc"], **{bn: {"chon_N2": v["chon_N2"], "chon_N2_oof": v["chon_N2_oof"], "tom_cu": {k: x for k, x in v["tom"].items() if k.startswith("cu|")}}
                                            for bn, v in ket["bo_nhan"].items()}}, ensure_ascii=False, indent=1))


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--buoc", required=True, choices=("chay", "v2"))
    a = ap.parse_args(argv)
    buoc_chay() if a.buoc == "chay" else buoc_v2()


if __name__ == "__main__":
    main()
