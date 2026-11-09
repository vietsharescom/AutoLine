"""ALN-EXP-053 (QĐ 204) — chẩn đoán OFFLINE (không train, không GPU): (A) phát lại pipeline với gate / ngưỡng box khác nhau trên dự đoán đã lưu
của 4 model + đếm vết mất theo bước; (B) audit hình học 12 box `vet_chua_ve` so 76 box Andy vẽ.

    python scripts/run_exp.py ALN-EXP-053 -- python experiments/ALN-EXP-053_20261109_CHAN_DOAN_GATE_12BOX/cd.py --buoc tat_ca

Q4 = tập chấm → kết quả quét CHỈ để chẩn đoán, KHÔNG chọn gate trên Q4. Phần thuần (loc_diem · ty_le_qua_gate · vi_tri_ngoai) có test: tests/test_chan_doan_gate.py.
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
R199 = ROOT / "runs" / "ALN-199"
GATES = (0.1, 0.15, 0.2, 0.25, 0.3, 0.35, 0.4, 0.5)
NGUONG_BOX = (0.05, 0.1, 0.2, 0.3, 0.4)
BUOC = ("raw_input", "iom_topk", "u2", "mask", "final")


# ============================================================ phần thuần
def loc_diem(rf, nguong):
    """Chỉ giữ box RF điểm ≥ ngưỡng (biến thể chẩn đoán — pipeline hiện hành KHÔNG có bước này)."""
    return [b for b in rf if b["score"] >= nguong]


def ty_le_qua_gate(max_diem, gate):
    """Tỉ lệ ảnh có box RF điểm cao nhất ≥ gate (gate hiện hành tính theo ẢNH)."""
    x = [m for m in max_diem if m is not None]
    return sum(m >= gate for m in x) / len(x) if x else 0.0


def vi_tri_ngoai(v, lo, hi):
    return "duoi" if v < lo else ("tren" if v > hi else "trong")


# ============================================================ chạy
def _mod(glob, ten):
    sp = importlib.util.spec_from_file_location(ten, next((ROOT / "experiments").glob(glob)))
    m = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)
    return m


def _doc(p):
    return lambda s: json.loads((p / f"p33_hydro1_s{s}.json").read_text(encoding="utf-8"))


def buoc_gate():
    G6 = _mod("ALN-EXP-046_*/g.py", "g046")
    cf, cf_sha = G6._cau_hinh()
    T, gv = G6._tp()
    bang = G6._bang_soi(cf)
    anh, refs, bd, G, raw_cu, mdir, seeds, no = G6.nap_tap("q4")
    ds, ref = T.nap_q4()
    crops = {r["ma"]: r["crop_xyxy"] for r in T._r(T.Q4 / "dai_cap" / "dai_cap.json")["anh"]}
    masks = {a["ma"]: G6._mask_gian(mdir / f"{a['ma']}.png", cf["loc_dai_cap_k_px"]) for a in anh}
    khe = {a["ma"]: G6._khe(a, cf, bang, mdir)[0] for a in anh}
    raws = {"p23": raw_cu, "p33": _doc(R199 / "q4" / "preds"), "p33ak": _doc(R199 / "am_kho" / "q4" / "preds"),
            "p23ak": _doc(R199 / "khong_l01" / "q4" / "preds")}
    base = {"gate": cf["rf"]["gate"], "iom": cf["rf"]["iom"], "top_k": cf["rf"]["top_k"]}
    rr_by = {}
    for a in ds:
        _, rr, _, _ = T.E1._anh_lv(a, ref, None)
        rr_by[a["ma"]] = [{"id": x["id"], "box": list(x["box"])} for x in rr]
    quet, mat, gate_anh = defaultdict(list), defaultdict(lambda: defaultdict(list)), defaultdict(list)
    for mo, f in raws.items():
        for s in (0, 1, 2):
            R = f(s)
            gate_anh[mo].append(round(ty_le_qua_gate([max((b["score"] for b in R.get(a["ma"], [])), default=None) for a in anh], base["gate"]), 4))
            bien = [("gate", g, dict(base, gate=g), None) for g in GATES] + [("box", t, base, t) for t in NGUONG_BOX]
            for loai, v, rcf, nb in bien:
                for nh, dung_gpt in (("chi_rf", False), ("B0", True)):
                    U, so_buoc = {}, defaultdict(lambda: [0, 0])
                    for a in anh:
                        m = a["ma"]
                        gp = [{"id": f"G{i}", "box": list(b)} for i, b in enumerate(G.get(m, []))] if dung_gpt else []
                        rf = [{"id": f"R{i}", "box": list(b["box"]), "score": b["score"]} for i, b in enumerate(R.get(m, []))]
                        if nb is not None:
                            rf = loc_diem(rf, nb)
                        t = G6.truy_vet_anh(gp, rf, rcf, mask=masks[m], khe_px=khe[m])
                        U[m] = [tuple(x["final_xywh"]) for x in t["final"]]
                        if nh == "B0" and loai == "gate" and v == base["gate"]:          # vết mất theo bước — chỉ ở cấu hình hiện hành
                            for bu in BUOC:
                                bx = U[m] if bu == "final" else t["buoc"].get(bu, [])
                                b = G6.bieu_dien(bx, rr_by[m], no)
                                so_buoc[bu][0] += len(b["iou"])
                                so_buoc[bu][1] += len(b["tam"])
                    d = gv.danh_gia(T, ds, ref, crops, U)
                    quet[f"{mo}|{nh}|{loai}={v}"].append({"seed": s, **{k: d[k] for k in ("P03", "R03", "R_tam", "box_anh", "thao_tac_anh", "xoa_anh", "ve_them_anh")}})
                    if so_buoc:
                        mat[mo]["theo_buoc"].append({bu: so_buoc[bu] for bu in BUOC})
    tom = {k: {x: round(float(np.mean([r[x] for r in L])), 4) for x in L[0] if x != "seed"} for k, L in quet.items()}
    so_vet = sum(len(v) for v in rr_by.values())
    buoc_tb = {mo: {bu: [round(float(np.mean([r[bu][0] for r in v["theo_buoc"]])), 2), round(float(np.mean([r[bu][1] for r in v["theo_buoc"]])), 2)]
                    for bu in BUOC} for mo, v in mat.items()}
    out = {"loai": "ALN-EXP-053 (A) — quét gate (theo ảnh) + ngưỡng theo box trên dự đoán đã lưu; Q4 thước cũ; CHỈ chẩn đoán",
           "cau_hinh_sha": cf_sha, "cau_hinh_goc": base, "so_vet_q4": so_vet, "ti_le_anh_qua_gate_0_3": dict(gate_anh),
           "vet_bieu_dien_theo_buoc_B0": buoc_tb, "tom": tom, "chi_tiet": dict(quet)}
    (HERE / "ket_qua_gate.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps({"ti_le_anh_qua_gate_0_3": out["ti_le_anh_qua_gate_0_3"], "vet_theo_buoc": buoc_tb, "so_vet": so_vet}, ensure_ascii=False, indent=1))


def buoc_box12():
    G6 = _mod("ALN-EXP-046_*/g.py", "g046")
    S0 = _mod("ALN-EXP-027_*/s0.py", "s0")
    cf, _ = G6._cau_hinh()
    bang = G6._bang_soi(cf)
    anh, *_r, mdir, seeds, no = G6.nap_tap("pilot")
    soi = {a["ma"]: (G6._khe(a, cf, bang, mdir)[0] or 0) / cf["gop_vet_dai"]["khe_soi"] for a in anh}
    d = S0.nap()
    them = G6._them_audit().get("pilot", {})

    def dac(b, s):
        w, h = b[2], b[3]
        return {"ngan_soi": round(min(w, h) / s, 3), "dai_soi": round(max(w, h) / s, 3), "dai_rong": round(max(w, h) / max(1e-3, min(w, h)), 2),
                "ngan_px": round(min(w, h), 1)}
    andy = [dac(b["bbox"], soi[m]) for m, x in d["p_ref"].items() if m not in ("P17", "P19") and soi.get(m) for b in x["box"]]
    may = [{"ma": m, "box": b, **dac(b, soi[m])} for m, bs in them.items() if soi.get(m) for b in bs]
    nguong = {k: (float(np.percentile([x[k] for x in andy], 5)), float(np.percentile([x[k] for x in andy], 95))) for k in ("ngan_soi", "dai_soi", "dai_rong")}
    for x in may:
        x["ngoai"] = {k: vi_tri_ngoai(x[k], *nguong[k]) for k in nguong}
        x["nhom"] = "dung_quy_uoc" if all(v == "trong" for v in x["ngoai"].values()) else "can_xem"
    tv = {k: {"andy_trung_vi": round(float(np.median([x[k] for x in andy])), 3), "may_trung_vi": round(float(np.median([x[k] for x in may])), 3),
              "andy_p5_p95": [round(v, 3) for v in nguong[k]]} for k in ("ngan_soi", "dai_soi", "dai_rong")}
    out = {"loai": "ALN-EXP-053 (B) — audit hình học 12 box vet_chua_ve (máy, Andy xác nhận có vết) so 76 box Andy vẽ, chuẩn hoá theo bề rộng sợi",
           "so_andy": len(andy), "so_may": len(may), "so_sanh": tv, "box_may": may,
           "dem_nhom": {g: sum(x["nhom"] == g for x in may) for g in ("dung_quy_uoc", "can_xem")}}
    (HERE / "ket_qua_box12.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps({k: out[k] for k in ("so_andy", "so_may", "so_sanh", "dem_nhom")}, ensure_ascii=False, indent=1))


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--buoc", required=True, choices=("gate", "box12", "tat_ca"))
    a = ap.parse_args(argv)
    for b in (("box12", "gate") if a.buoc == "tat_ca" else (a.buoc,)):
        globals()[f"buoc_{b}"]()


if __name__ == "__main__":
    main()
