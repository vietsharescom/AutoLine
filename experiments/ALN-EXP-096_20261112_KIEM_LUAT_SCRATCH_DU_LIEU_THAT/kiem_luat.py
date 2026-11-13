"""ALN-EXP-096 — kiểm luật scratch trên dữ liệu thật nhiều lớp (README §3). → ket_qua.json + figs/ket_qua.png
    python experiments/ALN-EXP-096_20261112_KIEM_LUAT_SCRATCH_DU_LIEU_THAT/kiem_luat.py
"""
import json, sys
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent; ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "scripts")); sys.path.insert(0, str(ROOT / "experiments/ALN-EXP-067_20261110_DAC_TINH_VET_TRONG_BOX_CHUYEN_GIA"))
F = ["ti_sang", "L_p90", "nham", "canh", "lech_huong", "b"]
CH = {"ti_sang": ">", "L_p90": ">", "nham": ">", "canh": ">", "lech_huong": ">", "b": "<"}
NHOM = {"A_sang": ["ti_sang", "L_p90"], "B_nham": ["nham", "canh"], "C_huong": ["lech_huong"], "D_mau": ["b"]}
LOP7 = ["long scratch", "deposit", "crushed", "welded strand", "spaced strand", "bent strand", "broken strand"]


def tat_ca_goc():
    """Góc trục cho MỌI mask chuyên gia Hydro 7 lớp (không lấy mẫu)."""
    import goc_truc_vet as G
    import numpy as _np
    K = []
    rng_bak = _np.random.default_rng
    for k in G_ds_full():
        K.append(k)
    with ProcessPoolExecutor(max_workers=8) as ex:
        return [r for r in ex.map(G.do, K, chunksize=8) if r]


def G_ds_full():
    import ast
    from pycocotools import mask as MU
    HY = ROOT / "data/raw/cableinspect_ad"
    for cap in (1, 2, 3):
        d = json.loads((HY / f"cable_{cap}.json").read_text(encoding="utf-8")); cat = {c["id"]: c["name"] for c in d["categories"]}
        im = {i["id"]: i["file_name"] for i in d["images"]}
        at = lambda a: a["attributes"] if isinstance(a["attributes"], dict) else ast.literal_eval(a["attributes"])  # noqa: E731
        box = {(im[a["image_id"]], at(a).get("anomaly_id"), cat[a["category_id"]]): [float(v) for v in a["bbox"]] for a in d["annotations"]}
        s = json.loads((HY / f"cable_{cap}_seg.json").read_text(encoding="utf-8")); ims = {str(i["id"]): i["file_name"] for i in s["images"]}
        for a in s["annotations"]:
            lop = cat[int(a["category_id"])]; an = at(a).get("anomaly_id"); f = ims[str(a["image_id"])]
            if (f, an, lop) not in box:
                continue
            sg = a["segmentation"] if isinstance(a["segmentation"], dict) else ast.literal_eval(a["segmentation"])
            r = MU.frPyObjects(sg, *sg["size"]) if isinstance(sg["counts"], list) else sg
            yield {"lop": lop, "vet": f"C{cap}_{an}", "path": str(HY / f), "box": box[(f, an, lop)], "rle": r}


def z_hoa(recs, key):
    nv = defaultdict(lambda: defaultdict(list))
    for r in recs:
        for w in r.get("nen", []):
            for m in F:
                if w.get(m) is not None:
                    nv[r["video"]][m].append(w[m])
    C = {v: {m: (np.median(x), max(np.median(np.abs(np.asarray(x) - np.median(x))), 0.5 * np.std(x), 1e-6)) for m, x in d.items() if len(x) >= 10} for v, d in nv.items()}
    V, N = [], []
    for r in recs:
        c = C.get(r["video"], {})
        if all(m in c for m in F):
            if r.get(key) and all(r[key].get(m) is not None for m in F):
                V.append(r | {"z": {m: (r[key][m] - c[m][0]) / c[m][1] for m in F}})
            for w in r.get("nen", []):
                if all(w.get(m) is not None for m in F):
                    N.append({"cap": r["vet"][:2] if r["bo"] == "Hydro" else "LV", "z": {m: (w[m] - c[m][0]) / c[m][1] for m in F}})
    return V, N


def vuot(z, m, t):
    return z[m] > t[m] if CH[m] == ">" else z[m] < t[m]


def nhom_dat(z, t):
    return {g: any(vuot(z, m, t) for m in ms) for g, ms in NHOM.items()}


def chay_luat(tr_v, tr_n, te_v, te_n, dr_min=2):
    t = {m: float(np.percentile([n["z"][m] for n in tr_n], 95 if CH[m] == ">" else 5)) for m in F}
    sc = [v for v in tr_v if v["lop"] == "long scratch"]
    w = {}
    for g in NHOM:
        ps = np.mean([nhom_dat(v["z"], t)[g] for v in sc]); pn = np.mean([nhom_dat(n["z"], t)[g] for n in tr_n])
        w[g] = float(np.log(max(ps, 1e-3) / max(pn, 1e-3)))
    G = lambda v: v.get("goc") is not None and v["goc"] >= 10 and v.get("dr", 0) >= dr_min  # noqa: E731
    diem = lambda z: sum(w[g] for g, ok in nhom_dat(z, t).items() if ok)  # noqa: E731
    # T_cao trên tập đặt ngưỡng: nhỏ nhất sao P(tự nhận) ≥ 0,90
    cand = sorted({round(diem(v["z"]), 3) for v in tr_v if G(v)})
    T_cao = next((c for c in cand if (lambda s: s and np.mean([v["lop"] == "long scratch" for v in s]) >= 0.9)([v for v in tr_v if G(v) and diem(v["z"]) >= c])), cand[-1] if cand else 99)
    T_thap = max(w.values())

    def a(v, z, co_goc=True):
        nd = nhom_dat(z, t); t1 = (not co_goc or G(v)) and nd["B_nham"]; n2 = sum(nd[g] for g in ("A_sang", "C_huong", "D_mau"))
        return "tu_nhan" if t1 and n2 >= 1 else ("bao" if t1 else "bo")

    def b(v, z, co_goc=True):
        if co_goc and not G(v):
            return "bo"
        s = diem(z); return "tu_nhan" if s >= T_cao else ("bao" if s >= T_thap else "bo")

    def c(v, z, co_goc=True):
        nham_canh = vuot(z, "nham", t) and vuot(z, "canh", t); t1 = (not co_goc or G(v)) and nham_canh
        n2 = sum(nhom_dat(z, t)[g] for g in ("A_sang", "C_huong", "D_mau"))
        return "tu_nhan" if t1 and n2 >= 1 else ("bao" if t1 else "bo")
    out = {"nguong": t, "trong_so": w, "T_cao": T_cao, "T_thap": T_thap}
    for ten, L in (("a_hien_tai", a), ("b_goc_thang_diem", b), ("c_ca_3", c)):
        kq = [(v, L(v, v["z"])) for v in te_v]
        sc_te = [k for v, k in kq if v["lop"] == "long scratch"]; tn = [v for v, k in kq if k == "tu_nhan"]
        P = float(np.mean([v["lop"] == "long scratch" for v in tn])) if tn else float("nan")
        R_tn = float(np.mean([k == "tu_nhan" for k in sc_te])) if sc_te else float("nan")
        R_all = float(np.mean([k in ("tu_nhan", "bao") for k in sc_te])) if sc_te else float("nan")
        lop_khac = {l: (float(np.mean([k == "tu_nhan" for v, k in kq if v["lop"] == l])), float(np.mean([k == "bao" for v, k in kq if v["lop"] == l])), sum(1 for v, _ in kq if v["lop"] == l))
                    for l in LOP7 if l != "long scratch" and any(v["lop"] == l for v, _ in kq)}
        nen = [L({}, n["z"], co_goc=False) for n in te_n]   # cửa sổ nền: không có góc → chỉ phần bề mặt
        vt = defaultdict(list)
        for v, k in kq:
            if v["lop"] == "long scratch":
                vt[v["vet"]].append(k)
        out[ten] = {"P_tu_nhan": P, "R_tu_nhan": R_tn, "R_tu_nhan_bao": R_all, "n_scratch": len(sc_te), "n_tu_nhan": len(tn),
                    "vet_R_tu_nhan_bao": float(np.mean([np.mean([k in ("tu_nhan", "bao") for k in x]) >= 0.5 for x in vt.values()])) if vt else float("nan"),
                    "lop_khac_tu_nhan_bao": lop_khac, "nen_be_mat_tu_nhan": float(np.mean([k == "tu_nhan" for k in nen])), "nen_be_mat_bao": float(np.mean([k == "bao" for k in nen]))}
    return out


def main():
    D = json.loads((ROOT / "runs/ALN-EXP-095/do.json").read_text(encoding="utf-8"))["vet"]
    S = json.loads((ROOT / "runs/ALN-278/long_scratch_hydro_day_du.json").read_text(encoding="utf-8"))
    H = [r for r in D if r["bo"] == "Hydro" and r["lop"] != "long scratch"] + S
    for r in H:
        r["vet"] = r["vet"].replace(":", "_"); r["anh_ten"] = Path(r["anh"]).name
    print("tính góc mọi mask 7 lớp …", flush=True)
    goc = {(g["anh"], g["vet"], g["lop"]): g for g in tat_ca_goc()}
    for r in H:
        g = goc.get((r["anh_ten"], r["vet"], r["lop"]))
        r["goc"], r["dr"] = (g["lech"], g["dai_rong"]) if g else (None, 0)
    V, N = z_hoa(H, "seg")
    print("Hydro box có mask + đủ chỉ tiêu:", len(V), {l: sum(v["lop"] == l for v in V) for l in LOP7}, "· nền", len(N), flush=True)
    DR = float(sys.argv[sys.argv.index("--dr") + 1]) if "--dr" in sys.argv else 2.0
    KQ = {"hydro_bo_1_cap": {}, "dr_min": DR}
    for cap in ("C1", "C2", "C3"):
        tr_v = [v for v in V if v["vet"][:2] != cap]; te_v = [v for v in V if v["vet"][:2] == cap]
        tr_n = [n for n in N if n["cap"] != cap]; te_n = [n for n in N if n["cap"] == cap]
        KQ["hydro_bo_1_cap"][cap] = chay_luat(tr_v, tr_n, te_v, te_n, DR)
    tb = {}
    for luat in ("a_hien_tai", "b_goc_thang_diem", "c_ca_3"):
        x = [KQ["hydro_bo_1_cap"][c][luat] for c in ("C1", "C2", "C3")]
        tb[luat] = {k: float(np.nanmean([y[k] for y in x])) for k in ("P_tu_nhan", "R_tu_nhan", "R_tu_nhan_bao", "vet_R_tu_nhan_bao", "nen_be_mat_tu_nhan", "nen_be_mat_bao")}
        p, r = tb[luat]["P_tu_nhan"], tb[luat]["R_tu_nhan_bao"]; tb[luat]["F1"] = 2 * p * r / (p + r) if p + r else 0
        tb[luat]["ket_luan"] = "ĐẠT" if p >= 0.9 and r >= 0.85 else ("MỘT PHẦN" if p >= 0.75 and r >= 0.70 else "KHÔNG ĐẠT")
    KQ["trung_binh_3_cap"] = tb
    # LineVue: chỉ bề mặt, đo trên box GPT
    L = [r for r in D if r["bo"] == "LineVue" and r["lop"] in ("deposit", "abrasion", "welded strand")]
    LS = [r | {"lop": "long scratch", "vung": r["vung_box"]} for r in json.loads((ROOT / "runs/ALN-278/cung_thuoc_scratch.json").read_text(encoding="utf-8"))["linevue"] if r.get("vung_box")]
    VL, NL = z_hoa(L + LS, "vung")
    tL = {m: float(np.percentile([n["z"][m] for n in NL], 95 if CH[m] == ">" else 5)) for m in F}
    lv = {}
    for l in ("long scratch", "deposit", "abrasion", "welded strand"):
        x = [v for v in VL if v["lop"] == l]
        lv[l] = {"n": len(x), "B_nham": float(np.mean([nhom_dat(v["z"], tL)["B_nham"] for v in x])) if x else None,
                 "B_va_D": float(np.mean([nhom_dat(v["z"], tL)["B_nham"] and nhom_dat(v["z"], tL)["D_mau"] for v in x])) if x else None}
    lv["nen"] = {"n": len(NL), "B_nham": float(np.mean([nhom_dat(n["z"], tL)["B_nham"] for n in NL])),
                 "B_va_D": float(np.mean([nhom_dat(n["z"], tL)["B_nham"] and nhom_dat(n["z"], tL)["D_mau"] for n in NL]))}
    KQ["linevue_box_be_mat"] = lv
    (HERE / f"ket_qua_dr{int(DR)}.json").write_text(json.dumps(KQ, ensure_ascii=False, indent=1, default=float), encoding="utf-8")
    print(json.dumps(tb, ensure_ascii=False, indent=1))
    for cap in ("C1", "C2", "C3"):
        for luat in ("a_hien_tai", "b_goc_thang_diem", "c_ca_3"):
            k = KQ["hydro_bo_1_cap"][cap][luat]
            print(cap, luat, "P", round(k["P_tu_nhan"], 2), "R_tn", round(k["R_tu_nhan"], 2), "R_tn+bao", round(k["R_tu_nhan_bao"], 2), "lớp khác (tự nhận, báo):",
                  {l[:8]: (round(a, 2), round(b, 2)) for l, (a, b, n) in k["lop_khac_tu_nhan_bao"].items()}, "nền", round(k["nen_be_mat_tu_nhan"], 3))
        print(cap, "trọng số", {g: round(x, 2) for g, x in KQ["hydro_bo_1_cap"][cap]["trong_so"].items()}, "T_cao", KQ["hydro_bo_1_cap"][cap]["T_cao"])
    print("LineVue box:", lv)


if __name__ == "__main__":
    main()
