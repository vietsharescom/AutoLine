"""ALN-EXP-055 (QĐ 206) — lọc box GPT "độc quyền" (không có RF đỡ) có điều kiện. OFFLINE CPU, 0 USD, không gọi GPT, không train.

    python scripts/run_exp.py ALN-EXP-055 -- python experiments/ALN-EXP-055_20261109_LOC_GPT_DOC_QUYEN/gq.py --buoc tat_ca

Nhánh (khoá trước): G0 hiện hành · G1 bỏ mọi GPT độc quyền · G2a giữ nếu có RF yếu (0,01–0,1) đỡ · G2b giữ nếu dài / rộng ≥ 3 ·
G2c giữ nếu tâm cách mép dải cáp ≥ 0,5 sợi · G2d giữ nếu (G2a hoặc G2b). Chọn trên OOF pilot (luật QĐ 205), Q4 một lần (+ G4 = nhánh chọn + RF ≥ 0,10).
Phần thuần (phan_loai_gpt · tin_hieu · giu_doc_quyen) có test: tests/test_loc_gpt_doc_quyen.py.
"""
import argparse
import importlib.util
import json
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "src"))
RF_DO = 0.10          # RF "đỡ" = điểm ≥ 0,10 (như EXP-054C)
IOU_DO = 0.10
NHANH = ("G0", "G1", "G2a", "G2b", "G2c", "G2d")


# ============================================================ phần thuần
def _iou(a, b):
    ix = max(0.0, min(a[0] + a[2], b[0] + b[2]) - max(a[0], b[0]))
    iy = max(0.0, min(a[1] + a[3], b[1] + b[3]) - max(a[1], b[1]))
    i = ix * iy
    u = a[2] * a[3] + b[2] * b[3] - i
    return i / u if u > 0 else 0.0


def phan_loai_gpt(g, rf_raw, rf_do=RF_DO, iou_do=IOU_DO):
    """'co_ho_tro' nếu có box RF điểm ≥ rf_do giao IoU ≥ iou_do; ngược lại 'doc_quyen'."""
    return "co_ho_tro" if any(r["score"] >= rf_do and _iou(g, r["box"]) >= iou_do for r in rf_raw) else "doc_quyen"


def tin_hieu(g, rf_raw, soi, kc_bien_px, rf_do=RF_DO, iou_do=IOU_DO):
    s1 = any(r["score"] < rf_do and _iou(g, r["box"]) >= iou_do for r in rf_raw)
    s2 = max(g[2], g[3]) / max(1e-3, min(g[2], g[3])) >= 3.0
    s3 = kc_bien_px is not None and soi > 0 and kc_bien_px / soi >= 0.5
    return {"s1_rf_yeu": s1, "s2_dai": s2, "s3_giua_cap": s3}


def giu_doc_quyen(nhanh, th):
    if nhanh == "G0":
        return True
    if nhanh == "G1":
        return False
    return {"G2a": th["s1_rf_yeu"], "G2b": th["s2_dai"], "G2c": th["s3_giua_cap"], "G2d": th["s1_rf_yeu"] or th["s2_dai"]}[nhanh]


# ============================================================ chạy
def _mod(glob, ten):
    sp = importlib.util.spec_from_file_location(ten, next((ROOT / "experiments").glob(glob)))
    m = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)
    return m


def _loc_G(G, R, nhanh, soi, kc):
    """G theo ảnh sau khi lọc GPT độc quyền theo nhánh; đếm số GPT độc quyền / bị bỏ."""
    out, dem = {}, defaultdict(int)
    for m, gs in G.items():
        rf_raw = R.get(m, [])
        giu = []
        for g in gs:
            if phan_loai_gpt(list(g), rf_raw) == "co_ho_tro":
                giu.append(g)
                continue
            dem["doc_quyen"] += 1
            if giu_doc_quyen(nhanh, tin_hieu(list(g), rf_raw, soi.get(m, 0), kc(m, list(g)))):
                giu.append(g)
            else:
                dem["bo"] += 1
        out[m] = giu
    return out, dict(dem)


def _rac_theo_loai(G6, T, ds, rf_, U, no, loai):
    agg = defaultdict(lambda: [0, 0, 0])            # anh, box, fp
    for a in ds:
        _, rr, _, _ = T.E1._anh_lv(a, rf_, None)
        rr = [{"id": r["id"], "box": list(r["box"])} for r in rr]
        b = G6.bieu_dien(U[a["ma"]], rr, no)
        g = agg[loai[a["ma"]]]
        g[0] += 1
        g[1] += len(U[a["ma"]])
        g[2] += len(U[a["ma"]]) - len(b["cap_iou"])
    return {k: {"anh": v[0], "box_anh": round(v[1] / v[0], 3), "rac_anh": round(v[2] / v[0], 3)} for k, v in agg.items()}


def _vet_mat(G6, T, ds, rf_, U1, U0, no):
    iou = tam = 0
    for a in ds:
        _, rr, _, _ = T.E1._anh_lv(a, rf_, None)
        rr = [{"id": r["id"], "box": list(r["box"])} for r in rr]
        b0, b1 = G6.bieu_dien(U0[a["ma"]], rr, no), G6.bieu_dien(U1[a["ma"]], rr, no)
        iou += len(set(b0["iou"]) - set(b1["iou"]))
        tam += len(set(b0["tam"]) - set(b1["tam"]))
    return {"vet_mat_iou": iou, "vet_mat_tam": tam}


def _bo(G6, T, gv, PN, anh, ds, ref_d, crops, G, raw_f, seeds, masks, khe, soi, kc, no, rcf, vid, nhanh_list, them_rf=None):
    loai = {a["ma"]: ("good" if a["path"].startswith("good") else "anomaly") for a in anh}
    ma = [a["ma"] for a in anh]
    kq = {tt: defaultdict(list) for tt in ref_d}
    ktc = defaultdict(list)
    for s in seeds:
        R = raw_f(s)
        U = {}
        for nh in nhanh_list:
            ten, nb = (nh, None) if not isinstance(nh, tuple) else nh
            Gn, dem = _loc_G(G, R, ten, soi, kc)
            U[str(nh)] = (PN._pipe(G6, Gn, R, masks, khe, ma, rcf, nguong=nb), dem)
        for tt, rf_ in ref_d.items():
            U0 = U["G0"][0]
            for k, (Uk, dem) in U.items():
                row = {"seed": s, **PN._bang(G6, T, gv, ds, rf_, crops, Uk, no), **{f"gpt_{x}": v for x, v in dem.items()},
                       **_vet_mat(G6, T, ds, rf_, Uk, U0, no)}
                for lo, v in _rac_theo_loai(G6, T, ds, rf_, Uk, no, loai).items():
                    row[f"rac_anh_{lo}"] = v["rac_anh"]
                kq[tt][k].append(row)
                if tt == "cu" and k != "G0":
                    ktc[k].append(PN._ktc(G6, T, gv, ds, rf_, Uk, U0, vid)[1])
    tom = {tt: {k: PN._tb(L) for k, L in q.items()} for tt, q in kq.items()}
    return tom, dict(ktc), {tt: dict(q) for tt, q in kq.items()}


def buoc_tat_ca():
    PN = _mod("ALN-EXP-054_*/pn.py", "pn054")
    LR = _mod("ALN-EXP-048_*/lr.py", "lr048")
    G6 = _mod("ALN-EXP-046_*/g.py", "g046")
    cf, cf_sha = G6._cau_hinh()
    T, gv = G6._tp()
    bang = G6._bang_soi(cf)
    them = G6._them_audit()
    rcf = {"gate": cf["rf"]["gate"], "iom": cf["rf"]["iom"], "top_k": cf["rf"]["top_k"]}
    ket = {"cau_hinh_sha": cf_sha, "nhanh": NHANH}

    def ngu_canh(tap):
        anh, refs, bd, G, raw_f, mdir, seeds, no = G6.nap_tap(tap)
        masks = {a["ma"]: G6._mask_gian(mdir / f"{a['ma']}.png", cf["loc_dai_cap_k_px"]) for a in anh}
        khe = {a["ma"]: G6._khe(a, cf, bang, mdir)[0] for a in anh}
        soi = {m: (k or 0) / cf["gop_vet_dai"]["khe_soi"] for m, k in khe.items()}
        return anh, G, raw_f, seeds, no, masks, khe, soi, {a["ma"]: a["video"] for a in anh}

    # ---- chọn trên OOF pilot
    anh, G, raw_f, seeds, no, masks, khe, soi, vid = ngu_canh("pilot")
    ds, ref, crops, _, _ = T.nap_pilot()
    kc = lambda m, b: LR._kc_bien(masks[m], b)  # noqa: E731
    tom_p, ktc_p, ct_p = _bo(G6, T, gv, PN, anh, ds, {"cu": ref, "cu_audit": G6.thuoc_audit(ref, them.get("pilot", {}))},
                              crops, G, raw_f, seeds, masks, khe, soi, kc, no, rcf, vid, NHANH)
    chon = PN.chon_nguong_box(tom_p["cu"]["G0"], {k: tom_p["cu"][k] for k in NHANH if k != "G0"})
    ket["pilot"] = {"tom": tom_p, "ktc_thao_tac_vs_G0": ktc_p, "nhanh_chon": chon,
                    "xep_loai": PN.xep_loai(chon is not None, ktc_p.get(chon, [])) if chon else "KHÔNG ĐẠT (không nhánh nào qua luật)", "chi_tiet": ct_p}
    # ---- Q4 một lần: G0 · G1 (trần) · nhánh chọn · G4 = nhánh chọn + RF ≥ 0,10
    anh_q, G_q, raw_q, seeds_q, no_q, masks_q, khe_q, soi_q, vid_q = ngu_canh("q4")
    ds_q, ref_q = T.nap_q4()
    crops_q = {r["ma"]: r["crop_xyxy"] for r in T._r(T.Q4 / "dai_cap" / "dai_cap.json")["anh"]}
    kc_q = lambda m, b: LR._kc_bien(masks_q[m], b)  # noqa: E731
    ds_list = ["G0", "G1"] + ([chon, (chon, 0.10)] if chon else [])
    tom_q, ktc_q, ct_q = _bo(G6, T, gv, PN, anh_q, ds_q, {"cu": ref_q, "cu_audit": G6.thuoc_audit(ref_q, them.get("q4", {}))},
                              crops_q, G_q, raw_q, seeds_q, masks_q, khe_q, soi_q, kc_q, no_q, rcf, vid_q, ds_list)
    ket["q4"] = {"luu_y": "Q4 đã bị xem ở EXP-053 / 054 → xác nhận định hướng", "tom": tom_q, "ktc_thao_tac_vs_G0": ktc_q, "chi_tiet": ct_q}
    (HERE / "ket_qua.json").write_text(json.dumps(ket, ensure_ascii=False, indent=1, default=str), encoding="utf-8")
    keys = ("P03", "R03", "R_tam", "thao_tac_anh", "box_anh", "rac_anh_good", "rac_anh_anomaly", "vet_mat_iou", "vet_mat_tam", "gpt_doc_quyen", "gpt_bo")
    print(json.dumps({"chon": chon, "xep_loai": ket["pilot"]["xep_loai"], "ktc_pilot": ktc_p,
                      "pilot_cu": {k: {x: v.get(x) for x in keys} for k, v in tom_p["cu"].items()},
                      "q4_cu": {k: {x: v.get(x) for x in keys} for k, v in tom_q["cu"].items()}, "ktc_q4": ktc_q}, ensure_ascii=False, indent=1, default=str))


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--buoc", required=True, choices=("tat_ca",))
    ap.parse_args(argv)
    buoc_tat_ca()


if __name__ == "__main__":
    main()
