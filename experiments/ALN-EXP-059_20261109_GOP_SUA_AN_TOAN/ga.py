"""ALN-EXP-059 (QĐ 207) — gộp 2 sửa hậu xử lý an toàn: S1 RF ≥ 0,10 (EXP-054) · S2 U2 "u2r" (EXP-056) · S3 = S1 + S2. OFFLINE CPU, 0 USD, không GPT.

    python scripts/run_exp.py ALN-EXP-059 -- python experiments/ALN-EXP-059_20261109_GOP_SUA_AN_TOAN/ga.py --buoc tat_ca

Không chọn nhánh (ứng viên S3 khoá trước); báo cả OOF pilot và Q4. Thêm: thao tác / ảnh tách ảnh "good" / có lỗi · gộp nhầm (box chứa tâm ≥ 2 vết).
Phần thuần (trung_binh_theo_loai) có test: tests/test_gop_sua_an_toan.py.
"""
import argparse
import importlib.util
import json
import sys
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "src"))
NHANH = {"B0": (None, "iomin"), "S1": (0.10, "iomin"), "S2": (None, "u2r"), "S3": (0.10, "u2r")}


def trung_binh_theo_loai(gia_tri, loai):
    """gia_tri = {ma: số} · loai = {ma: 'good' | 'anomaly'} → {loai: trung bình}."""
    agg = defaultdict(list)
    for m, v in gia_tri.items():
        agg[loai[m]].append(v)
    return {k: round(sum(v) / len(v), 4) for k, v in agg.items()}


def _mod(glob, ten):
    sp = importlib.util.spec_from_file_location(ten, next((ROOT / "experiments").glob(glob)))
    m = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)
    return m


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

    def chay(tap):
        anh, refs, bd, G, raw_f, mdir, seeds, no = G6.nap_tap(tap)
        if tap == "pilot":
            ds, ref, crops, _, _ = T.nap_pilot()
        else:
            ds, ref = T.nap_q4()
            crops = {r["ma"]: r["crop_xyxy"] for r in T._r(T.Q4 / "dai_cap" / "dai_cap.json")["anh"]}
        masks = {a["ma"]: G6._mask_gian(mdir / f"{a['ma']}.png", cf["loc_dai_cap_k_px"]) for a in anh}
        khe = {a["ma"]: G6._khe(a, cf, bang, mdir)[0] for a in anh}
        vid = {a["ma"]: a["video"] for a in anh}
        loai = {a["ma"]: ("good" if a["path"].startswith("good") else "anomaly") for a in anh}
        ref_d = {"cu": ref, "cu_audit": G6.thuoc_audit(ref, them.get(tap, {}))}
        kq = {tt: defaultdict(list) for tt in ref_d}
        ktc = defaultdict(list)
        for s in seeds:
            R = raw_f(s)
            U = {}
            for k, (nb, u2) in NHANH.items():
                U[k] = {}
                for a in anh:
                    m = a["ma"]
                    gp = [{"id": f"G{i}", "box": list(b)} for i, b in enumerate(G.get(m, []))]
                    rf = [{"id": f"R{i}", "box": list(b["box"]), "score": b["score"]} for i, b in enumerate(R.get(m, []))]
                    if nb is not None:
                        rf = [b for b in rf if b["score"] >= nb]
                    U[k][m] = [tuple(x["final_xywh"]) for x in G6.truy_vet_anh(gp, rf, rcf, mask=masks[m], khe_px=khe[m], u2=u2)["final"]]
            for tt, rf_ in ref_d.items():
                for k, Uk in U.items():
                    tt_anh = {a["ma"]: gv.thao_tac(T, [a], rf_, {a["ma"]: Uk[a["ma"]]})["thao_tac_anh"] for a in ds}
                    gop = 0
                    for a in ds:
                        _, rr, _, _ = T.E1._anh_lv(a, rf_, None)
                        gop += G6.bieu_dien(Uk[a["ma"]], [{"id": r["id"], "box": list(r["box"])} for r in rr], no)["nhieu_1"]
                    tl = trung_binh_theo_loai(tt_anh, loai)
                    kq[tt][k].append({"seed": s, **PN._bang(G6, T, gv, ds, rf_, crops, Uk, no), **GQ._vet_mat(G6, T, ds, rf_, Uk, U["B0"], no),
                                      "thao_tac_good": tl.get("good"), "thao_tac_anomaly": tl.get("anomaly"), "gop_nham_box": gop,
                                      **{f"rac_anh_{lo}": v["rac_anh"] for lo, v in GQ._rac_theo_loai(G6, T, ds, rf_, Uk, no, loai).items()}})
                    if tt == "cu" and k != "B0":
                        ktc[k].append(PN._ktc(G6, T, gv, ds, rf_, Uk, U["B0"], vid)[1])
        return {"tom": {tt: {k: PN._tb(L) for k, L in q.items()} for tt, q in kq.items()}, "ktc_thao_tac_vs_B0": dict(ktc),
                "chi_tiet": {tt: dict(q) for tt, q in kq.items()}}

    ket["pilot"] = chay("pilot")
    ket["q4"] = chay("q4")
    ket["q4"]["luu_y"] = "Q4 đã bị xem ở EXP-053–056 → xác nhận định hướng"
    for tap in ("pilot", "q4"):
        b0, s3 = ket[tap]["tom"]["cu"]["B0"], ket[tap]["tom"]["cu"]["S3"]
        dat = s3["R_tam"] >= b0["R_tam"] - 0.02 and s3["R03"] >= b0["R03"] - 0.02 and s3["P03"] > b0["P03"] and s3["thao_tac_anh"] < b0["thao_tac_anh"]
        ket[tap]["xep_loai_S3"] = PN.xep_loai(dat, ket[tap]["ktc_thao_tac_vs_B0"]["S3"])
    (HERE / "ket_qua.json").write_text(json.dumps(ket, ensure_ascii=False, indent=1, default=str), encoding="utf-8")
    keys = ("P03", "R03", "R_tam", "P05", "R05", "thao_tac_anh", "thao_tac_good", "thao_tac_anomaly", "rac_anh_good", "rac_anh_anomaly", "vet_mat_iou", "vet_mat_tam", "gop_nham_box")
    print(json.dumps({tap: {"xep_loai_S3": ket[tap]["xep_loai_S3"], "ktc": ket[tap]["ktc_thao_tac_vs_B0"],
                            "tom": {k: {x: v.get(x) for x in keys} for k, v in ket[tap]["tom"]["cu"].items()}} for tap in ("pilot", "q4")},
                     ensure_ascii=False, indent=1, default=str))


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--buoc", required=True, choices=("tat_ca",))
    ap.parse_args(argv)
    buoc_tat_ca()


if __name__ == "__main__":
    main()
