"""ALN-EXP-056 (QĐ 206) — U2 loại box RF trúng vết: (A) phân loại 52 ca · (B) biến thể U2 (có sẵn trong truy_vet_anh) ± bỏ GPT độc quyền (G1).
OFFLINE CPU, 0 USD, không gọi GPT, không train.

    python scripts/run_exp.py ALN-EXP-056 -- python experiments/ALN-EXP-056_20261109_SUA_U2_GIU_RF_DUNG/u2.py --buoc tat_ca

Nhánh (khoá trước): U0 hiện hành (IoMin) · Ur = "u2r" (RF ≥ 0,5 chứa mảnh GPT nhỏ hơn → bỏ mảnh GPT) · Ui = U2 theo IoU 0,5 (chứa ≠ trùng) ·
U0+G1 · Ur+G1 · Ui+G1. Chọn trên OOF pilot (luật QĐ 205) → Q4 một lần. Phần thuần (quan_he) có test: tests/test_sua_u2.py.
"""
import argparse
import importlib.util
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "src"))
NHANH = {"U0": ("iomin", False), "Ur": ("u2r", False), "Ui": ("iou", False), "U0+G1": ("iomin", True), "Ur+G1": ("u2r", True), "Ui+G1": ("iou", True)}


# ============================================================ phần thuần
def quan_he(rf, chan):
    """Quan hệ box RF bị loại với box chặn (xywh): 'rf_trong_chan' · 'chan_trong_rf' · 'giao' (IoMin dùng diện tích nhỏ hơn)."""
    ix = max(0.0, min(rf[0] + rf[2], chan[0] + chan[2]) - max(rf[0], chan[0]))
    iy = max(0.0, min(rf[1] + rf[3], chan[1] + chan[3]) - max(rf[1], chan[1]))
    i = ix * iy
    a_rf, a_c = rf[2] * rf[3], chan[2] * chan[3]
    if a_rf <= a_c and a_rf > 0 and i / a_rf >= 0.8:
        return "rf_trong_chan"
    if a_c < a_rf and a_c > 0 and i / a_c >= 0.8:
        return "chan_trong_rf"
    return "giao"


# ============================================================ chạy
def _mod(glob, ten):
    sp = importlib.util.spec_from_file_location(ten, next((ROOT / "experiments").glob(glob)))
    m = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)
    return m


def _xywh(xyxy):
    return [xyxy[0], xyxy[1], xyxy[2] - xyxy[0], xyxy[3] - xyxy[1]]


def buoc_tat_ca():
    PN = _mod("ALN-EXP-054_*/pn.py", "pn054")
    GQ = _mod("ALN-EXP-055_*/gq.py", "gq055")
    G6 = _mod("ALN-EXP-046_*/g.py", "g046")
    cf, cf_sha = G6._cau_hinh()
    T, gv = G6._tp()
    bang = G6._bang_soi(cf)
    them = G6._them_audit()
    rcf = {"gate": cf["rf"]["gate"], "iom": cf["rf"]["iom"], "top_k": cf["rf"]["top_k"]}
    ket = {"cau_hinh_sha": cf_sha, "nhanh": {k: list(v) for k, v in NHANH.items()}}

    def ngu_canh(tap):
        anh, refs, bd, G, raw_f, mdir, seeds, no = G6.nap_tap(tap)
        masks = {a["ma"]: G6._mask_gian(mdir / f"{a['ma']}.png", cf["loc_dai_cap_k_px"]) for a in anh}
        khe = {a["ma"]: G6._khe(a, cf, bang, mdir)[0] for a in anh}
        return anh, G, raw_f, seeds, no, masks, khe, {a["ma"]: a["video"] for a in anh}

    def chay(anh, G, R, masks, khe, u2, g1):
        Gx = GQ._loc_G(G, R, "G1", {}, lambda m, b: None)[0] if g1 else G
        out, tv = {}, {}
        for a in anh:
            m = a["ma"]
            gp = [{"id": f"G{i}", "box": list(b)} for i, b in enumerate(Gx.get(m, []))]
            rf = [{"id": f"R{i}", "box": list(b["box"]), "score": b["score"]} for i, b in enumerate(R.get(m, []))]
            t = G6.truy_vet_anh(gp, rf, rcf, mask=masks[m], khe_px=khe[m], u2=u2)
            out[m], tv[m] = [tuple(x["final_xywh"]) for x in t["final"]], t
        return out, tv

    def danh_gia(anh, ds, ref_d, crops, G, raw_f, seeds, masks, khe, no, vid, nhanh):
        loai = {a["ma"]: ("good" if a["path"].startswith("good") else "anomaly") for a in anh}
        kq = {tt: defaultdict(list) for tt in ref_d}
        ktc = defaultdict(list)
        phan_loai = Counter()
        for s in seeds:
            R = raw_f(s)
            U = {k: chay(anh, G, R, masks, khe, *NHANH[k]) for k in nhanh}
            # (A) phân loại RF trúng vết bị U2 loại — ở U0
            if "U0" in U:
                rf_cu = ref_d["cu_audit"]
                for a in ds:
                    m = a["ma"]
                    _, rr, _, _ = T.E1._anh_lv(a, rf_cu, None)
                    rr = [{"id": r["id"], "box": list(r["box"])} for r in rr]
                    t = U["U0"][1][m]
                    by_id = {b["source_box_id"]: b for b in t["box"]}
                    fin = U["U0"][0][m]
                    b_fin = G6.bieu_dien(fin, rr, no)
                    con_iou, con_tam = set(b_fin["iou"]), set(b_fin["tam"])
                    for b in t["box"]:
                        if b["source"] != "rf" or not (b.get("drop_reason") or "").startswith("u2"):
                            continue
                        bb = _xywh(b["raw_xyxy"])
                        vet = [r for r in rr if G6._iou(bb, r["box"]) >= 0.3]
                        if not vet:
                            continue
                        chan = by_id.get(b.get("matched_source_box"))
                        qh = quan_he(bb, _xywh(chan["raw_xyxy"])) if chan else "khong_ro"
                        nguon_chan = chan["source"] if chan else "?"
                        con = any(v["id"] in con_tam for v in vet)
                        phan_loai[f"{nguon_chan}|{qh}|{'con_dai_dien_tam' if con else 'MAT_VET'}"] += 1
            for tt, rf_ in ref_d.items():
                U0 = U["U0"][0]
                for k, (Uk, _) in U.items():
                    row = {"seed": s, **PN._bang(G6, T, gv, ds, rf_, crops, Uk, no), **GQ._vet_mat(G6, T, ds, rf_, Uk, U0, no)}
                    for lo, v in GQ._rac_theo_loai(G6, T, ds, rf_, Uk, no, loai).items():
                        row[f"rac_anh_{lo}"] = v["rac_anh"]
                    kq[tt][k].append(row)
                    if tt == "cu" and k != "U0":
                        ktc[k].append(PN._ktc(G6, T, gv, ds, rf_, Uk, U0, vid)[1])
        return {tt: {k: PN._tb(L) for k, L in q.items()} for tt, q in kq.items()}, dict(ktc), dict(phan_loai)

    anh, G, raw_f, seeds, no, masks, khe, vid = ngu_canh("pilot")
    ds, ref, crops, _, _ = T.nap_pilot()
    tom_p, ktc_p, pl = danh_gia(anh, ds, {"cu": ref, "cu_audit": G6.thuoc_audit(ref, them.get("pilot", {}))}, crops, G, raw_f, seeds, masks, khe, no, vid, list(NHANH))
    chon = PN.chon_nguong_box(tom_p["cu"]["U0"], {k: tom_p["cu"][k] for k in NHANH if k != "U0"})
    ket["A_phan_loai_RF_trung_vet_bi_U2_loai_pilot_2seed"] = pl
    ket["pilot"] = {"tom": tom_p, "ktc_thao_tac_vs_U0": ktc_p, "nhanh_chon": chon,
                    "xep_loai": PN.xep_loai(chon is not None, ktc_p.get(chon, [])) if chon else "KHÔNG ĐẠT (không nhánh nào qua luật)"}
    anh_q, G_q, raw_q, seeds_q, no_q, masks_q, khe_q, vid_q = ngu_canh("q4")
    ds_q, ref_q = T.nap_q4()
    crops_q = {r["ma"]: r["crop_xyxy"] for r in T._r(T.Q4 / "dai_cap" / "dai_cap.json")["anh"]}
    nh_q = ["U0", "U0+G1"] + ([chon] if chon and chon not in ("U0", "U0+G1") else [])
    tom_q, ktc_q, _ = danh_gia(anh_q, ds_q, {"cu": ref_q, "cu_audit": G6.thuoc_audit(ref_q, them.get("q4", {}))}, crops_q, G_q, raw_q, seeds_q, masks_q, khe_q, no_q, vid_q, nh_q)
    ket["q4"] = {"luu_y": "Q4 đã bị xem ở EXP-053 / 054 / 055 → xác nhận định hướng", "tom": tom_q, "ktc_thao_tac_vs_U0": ktc_q}
    (HERE / "ket_qua.json").write_text(json.dumps(ket, ensure_ascii=False, indent=1, default=str), encoding="utf-8")
    keys = ("P03", "R03", "R_tam", "thao_tac_anh", "box_anh", "rac_anh_good", "rac_anh_anomaly", "vet_mat_iou", "vet_mat_tam")
    print(json.dumps({"A": pl, "chon": chon, "xep_loai": ket["pilot"]["xep_loai"], "ktc_p": ktc_p,
                      "pilot": {k: {x: v.get(x) for x in keys} for k, v in tom_p["cu"].items()},
                      "q4": {k: {x: v.get(x) for x in keys} for k, v in tom_q["cu"].items()}, "ktc_q": ktc_q}, ensure_ascii=False, indent=1, default=str))


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--buoc", required=True, choices=("tat_ca",))
    ap.parse_args(argv)
    buoc_tat_ca()


if __name__ == "__main__":
    main()
