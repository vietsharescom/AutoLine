"""ALN-EXP-063 bước chấm (CPU) — README §2.4: (A) điểm RF trên vết · (B) C0b đầu ra detector · (C) B0 / S3 · (D) Δ ghép cặp cụm video.
So `moi` (nhãn QĐ 138 + 12 vết) với `p23` (nhãn cũ) — OOF pilot 3 seed (tập chính) + Q4 3 seed (chẩn đoán)."""
import importlib.util
import json
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "src"))
NGUONG = (0.01, 0.05, 0.10, 0.20, 0.30)
SEEDS = (0, 1, 2)


def _mod(glob, ten):
    sp = importlib.util.spec_from_file_location(ten, next((ROOT / "experiments").glob(glob)))
    m = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)
    return m


def _r(p):
    return json.loads(Path(p).read_text(encoding="utf-8"))


def cham():
    T63 = _mod("ALN-EXP-063_*/t63.py", "t63")
    RS = _mod("ALN-EXP-062_*/rs.py", "rs062")
    G6 = _mod("ALN-EXP-046_*/g.py", "g046")
    A = _mod("ALN-EXP-021_*/a.py", "a021")
    cf, cf_sha = G6._cau_hinh()
    T, gv = G6._tp()
    bang = G6._bang_soi(cf)
    rcf = {"gate": cf["rf"]["gate"], "iom": cf["rf"]["iom"], "top_k": cf["rf"]["top_k"]}
    _, ref_cu_all, _ = A.nap()
    ket = {"cau_hinh_sha": cf_sha, "du_lieu": _r(T63.RUNS / "du_lieu.json"),
           "train": {p.parent.name: _r(p) for p in sorted((T63.RUNS / "models").glob("*/train_info.json"))}}

    def lop_cu(m, box):
        hit = [b["lop"] for b in ref_cu_all.get(m, {}).get("box", []) if all(abs(u - v) < 0.6 for u, v in zip(b["bbox"], box))]
        return hit[0] if hit else "?"

    def chay(tap):
        anh, refs, bd, G, _, mdir, _, no = G6.nap_tap(tap)
        if tap == "pilot":
            ds, ref, crops, _, _ = T.nap_pilot()
            raw = {"p23": lambda s: T63.pred_oof("p23cu", s), "moi": lambda s: T63.pred_oof("moi", s)}
        else:
            ds, ref = T.nap_q4()
            crops = {r["ma"]: r["crop_xyxy"] for r in T._r(T.Q4 / "dai_cap" / "dai_cap.json")["anh"]}
            raw = {"p23": lambda s: T._r(T.Q4 / "preds" / f"p23_hydro1_s{s}.json"), "moi": lambda s: _r(T63.RUNS / "q4" / "preds" / f"moi_s{s}_full.json")}
        masks = {a["ma"]: G6._mask_gian(mdir / f"{a['ma']}.png", cf["loc_dai_cap_k_px"]) for a in anh}
        khe = {a["ma"]: G6._khe(a, cf, bang, mdir)[0] for a in anh}
        vid = {a["ma"]: a["video"] for a in anh}
        lop138 = RS._lop138(tap, refs)
        bang_kq, per_anh, diem = defaultdict(list), defaultdict(dict), defaultdict(dict)
        for mo, f in raw.items():
            for s in SEEDS:
                try:
                    R = f(s)
                except FileNotFoundError:
                    continue
                for a in anh:                                   # (A) điểm RF trên từng vết
                    for r in refs[a["ma"]]:
                        diem[(a["ma"], r["id"])][(mo, s)] = T63.diem_vet(r["box"], R.get(a["ma"], []))
                cfgs = {f"C0b@{t:.2f}": None for t in NGUONG}
                cfgs.update({"B0": (None, "iomin"), "S3": (0.10, "u2r")})
                for ten, v in cfgs.items():
                    U = {}
                    for a in anh:
                        m = a["ma"]
                        rf = [{"id": f"R{i}", "box": list(b["box"]), "score": b["score"]} for i, b in enumerate(R.get(m, []))]
                        if v is None:
                            t = float(ten.split("@")[1])
                            U[m] = [tuple(b["box"]) for b in rf if b["score"] >= t]
                        else:
                            nb, u2 = v
                            gp = [{"id": f"G{i}", "box": list(b)} for i, b in enumerate(G.get(m, []))]
                            rff = [b for b in rf if b["score"] >= nb] if nb else rf
                            U[m] = [tuple(x["final_xywh"]) for x in G6.truy_vet_anh(gp, rff, rcf, mask=masks[m], khe_px=khe[m], u2=u2)["final"]]
                    d = gv.danh_gia(T, ds, ref, crops, U)
                    bang_kq[f"{mo}|{ten}"].append({"seed": s, **{x: d[x] for x in ("P03", "R03", "P05", "R05", "R_tam", "box_anh", "thao_tac_anh", "xoa_anh", "ve_them_anh")}})
                    per_anh[f"{mo}|{ten}"][s] = {a["ma"]: gv.thao_tac(T, [a], ref, {a["ma"]: U[a["ma"]]})["thao_tac_anh"] for a in ds}
        # (D) Δ thao tác moi − p23 ghép cặp theo ảnh, cụm video
        d_tt = {}
        for ten in {k.split("|", 1)[1] for k in per_anh}:
            row = []
            for s in SEEDS:
                a_, b_ = per_anh.get(f"moi|{ten}", {}).get(s), per_anh.get(f"p23|{ten}", {}).get(s)
                if a_ is None or b_ is None:
                    continue
                dv = defaultdict(lambda: [0.0, 0])
                for m in a_:
                    dv[vid[m]][0] += a_[m] - b_[m]
                    dv[vid[m]][1] += 1
                tb, ktc = G6._bootstrap_video({x: tuple(y) for x, y in dv.items()})
                row.append({"seed": s, "tb": tb, "ktc95_video": ktc})
            d_tt[ten] = row
        # (A) tổng hợp điểm vết: theo lớp QĐ 138 · lớp cũ · nhóm "vết yếu p23" (điểm p23 TB < 0,10)
        nhom = defaultdict(lambda: defaultdict(list))
        for (m, vid_), dd in diem.items():
            p = [dd[("p23", s)] for s in SEEDS if ("p23", s) in dd and ("moi", s) in dd]
            q = [dd[("moi", s)] for s in SEEDS if ("p23", s) in dd and ("moi", s) in dd]
            if not p:
                continue
            box = next(r["box"] for r in refs[m] if r["id"] == vid_)
            keys = [f"lop138={lop138[(m, vid_)]}", f"lop_cu={lop_cu(m, box) if tap == 'pilot' else '?'}", "tat_ca"]
            if np.mean(p) < 0.10:
                keys.append("vet_yeu_p23")
            for k in keys:
                nhom[k]["p23"].append(float(np.mean(p)))
                nhom[k]["moi"].append(float(np.mean(q)))
                nhom[k]["video"].append(vid[m])
        diem_tom = {}
        for k, v in nhom.items():
            dlt = np.array(v["moi"]) - np.array(v["p23"])
            dv = defaultdict(lambda: [0.0, 0])
            for x, vv in zip(dlt, v["video"]):
                dv[vv][0] += x
                dv[vv][1] += 1
            tb, ktc = G6._bootstrap_video({x: tuple(y) for x, y in dv.items()})
            diem_tom[k] = {"so_vet": len(dlt), "diem_p23_tb": round(float(np.mean(v["p23"])), 4), "diem_moi_tb": round(float(np.mean(v["moi"])), 4),
                           "delta_tb": tb, "ktc95_video": ktc, "vet_tang": int((dlt > 0.01).sum()), "vet_giam": int((dlt < -0.01).sum()),
                           "vet_qua_0_10_moi": int((np.array(v["moi"]) >= 0.10).sum()), "vet_qua_0_10_p23": int((np.array(v["p23"]) >= 0.10).sum())}
        tom = {k: {x: round(float(np.mean([r[x] for r in L])), 4) for x in L[0] if x != "seed"} | {"so_seed": len(L)} for k, L in bang_kq.items()}
        seed_chung = {r["seed"] for k, L in bang_kq.items() if k.startswith("p23|") for r in L}
        tom_ghep = {k: {x: round(float(np.mean([r[x] for r in L if r["seed"] in seed_chung])), 4) for x in L[0] if x != "seed"}
                    | {"seeds": sorted(r["seed"] for r in L if r["seed"] in seed_chung)} for k, L in bang_kq.items()}
        return {"so_anh": len(anh), "so_vet": sum(len(v) for v in refs.values()), "tom": tom, "tom_ghep_seed_chung": tom_ghep,
                "delta_thao_tac_moi_vs_p23": d_tt, "diem_vet": diem_tom,
                "chi_tiet": dict(bang_kq)}

    ket["pilot"] = chay("pilot")
    ket["q4"] = chay("q4")
    (HERE / "ket_qua.json").write_text(json.dumps(ket, ensure_ascii=False, indent=1, default=str), encoding="utf-8")
    print(json.dumps({t: {"diem_vet": ket[t]["diem_vet"], "tom": {k: {x: v[x] for x in ("thao_tac_anh", "P03", "R03", "R_tam", "seeds")} for k, v in ket[t]["tom_ghep_seed_chung"].items()},
                          "delta": ket[t]["delta_thao_tac_moi_vs_p23"]} for t in ("pilot", "q4")}, ensure_ascii=False, indent=1))
