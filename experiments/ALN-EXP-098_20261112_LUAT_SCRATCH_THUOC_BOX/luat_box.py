"""ALN-EXP-098 (README §3, QĐ 264) — luật scratch theo THƯỚC BOX: ngưỡng đặt trên box Hydro → áp nguyên cho box Andy vẽ LineVue.
B1  đo box LineVue Andy vẽ (pilot bỏ P17 / P19 · E2 · L01 · Q4; KHÔNG E3) bằng thước EXP-095 (lõi box 70 % ∩ dải cáp, 6 cửa sổ nền cùng ảnh)
    → runs/ALN-EXP-098/do_lv.json (cache)
B2  Hydro: trường `vung` (lõi box) runs/ALN-278/<lớp>_hydro_day_du.json, z so nền cùng video.
B3  ngưỡng: ">" = p95 nền · "<" = p5 nền · cổng dài / rộng box = p15 box scratch Hydro (giữ ≥ 85 %).
    Luật: cổng + tầng 1 (nhám HOẶC cạnh) + tầng 2 (b*) → SCRATCH · cổng + tầng 1 → BÁO · còn lại KHÔNG.
B4  kiểm Hydro bỏ-1-cáp (ghi kèm) · LineVue 4 bộ (kết luận) · so luật mask hiện hành (CHUNG BANG_CHINH, không cổng) trên cùng box LineVue.
    python experiments/ALN-EXP-098_20261112_LUAT_SCRATCH_THUOC_BOX/luat_box.py
"""
import json, sys
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent; ROOT = HERE.parents[1]
for p in ("src", "experiments/ALN-EXP-095_20261112_BAN_DO_DAC_TRUNG_DEPOSIT_HYDRO", "experiments/ALN-EXP-094_20261112_BAN_DO_DAC_TRUNG_DEPOSIT_LV",
          "experiments/ALN-EXP-067_20261110_DAC_TINH_VET_TRONG_BOX_CHUYEN_GIA", "experiments/ALN-EXP-065_20261109_KHAO_SAT_TINH_HUONG_BE_MAT"):
    sys.path.insert(0, str(ROOT / p))
RUN = ROOT / "runs/ALN-EXP-098"; RUN.mkdir(parents=True, exist_ok=True)
KHO = ROOT / "data/raw/linevue"
LOP7 = ["long scratch", "deposit", "crushed", "welded strand", "spaced strand", "bent strand", "broken strand"]
T1, T2 = ["nham", "canh"], ["b"]
CH = {"nham": ">", "canh": ">", "b": "<"}
BO = [("pilot", "runs/ALN-044/pilot/danh_sach.json", "anh", "runs/ALN-176/cvat/pilot_t11_khoa_20261105_qd138.json"),
      ("E2", "runs/ALN-135/e2_e3_danh_sach.json", "e2", "runs/ALN-176/cvat/e2_khoa_20261105_qd138.json"),
      ("L01", "runs/STAGE1/lo_L01/danh_sach.json", "anh", "runs/ALN-176/cvat/stage1_L01_khoa_20261105_qd138.json"),
      ("Q4", "runs/ALN-EXP-032/lo_quyet_dinh.json", "anh", "runs/ALN-176/cvat/q4_exp032_khoa_20261105_qd138.json")]
LOAI_PILOT = {"P17", "P19"}   # QĐ 114 cùng cụm gold E3


def _r(p):
    return json.loads((ROOT / p).read_text(encoding="utf-8"))


def ds_lv():
    K = []
    for bo, ds, khoa, nhan in BO:
        L = _r(ds)[khoa]; N = _r(nhan)["anh"]
        ma = {}
        for i, a in enumerate(L, 1):
            m = a.get("ma") or (f"L01-{i:02d}" if bo == "L01" else f"Q{i:02d}")
            ma[m] = a
        assert set(N) <= set(ma), (bo, sorted(set(N) - set(ma))[:5])
        for m, v in N.items():
            if bo == "pilot" and m in LOAI_PILOT:
                continue
            bs = v.get("box", []) if isinstance(v, dict) else v
            if not bs:
                continue
            a = ma[m]
            boxes = [{"box": b["bbox"], "vet": f"{bo}:{m}:{j}", "lop": b["lop"]} for j, b in enumerate(bs)]
            K.append({"bo": "LineVue", "path": str(KHO / a["path"]), "tep": a["path"], "cap": None, "video": a.get("run") or a.get("video"),
                      "soi_csv": None, "boxes": boxes, "dich": [b | {"seg": None} for b in boxes], "_bo": bo})
    return K


def _do(k):
    """Dải cáp: mask SAM kho EXP-065; không có → cột năng lượng gradient ≥ 40 % đỉnh (scripts/cat_anh_lv_track.dai_cap_bang_van)."""
    import cv2
    import quet_nau_do as Q
    import do_dac_trung as DD
    sys.path.insert(0, str(ROOT / "scripts"))
    import cat_anh_lv_track as CT
    goc = Q.mask_sam

    def mask(rel):
        m = goc(rel)
        if m is not None:
            return m
        im = cv2.imread(k["path"]); x0, x1 = CT.dai_cap_bang_van(im)
        r = np.zeros(im.shape[:2], bool); r[:, x0:x1 + 1] = True
        return r
    Q.mask_sam = mask
    return k["_bo"], DD.do_khung(k)


def do_lv():
    p = RUN / "do_lv.json"
    if p.exists():
        return json.loads(p.read_text(encoding="utf-8"))
    K = ds_lv(); print("LineVue:", len(K), "ảnh ·", sum(len(k["dich"]) for k in K), "box", flush=True)
    with ProcessPoolExecutor(max_workers=6) as ex:
        R = [{"bo_nhan": b} | v for b, r in ex.map(_do, K, chunksize=2) if r for v in r["vet"]]
    p.write_text(json.dumps(R, ensure_ascii=False), encoding="utf-8")
    return R


def z_hoa(recs, ms):
    nv = defaultdict(lambda: defaultdict(list))
    for r in recs:
        for w in r.get("nen", []):
            for m in ms:
                if w.get(m) is not None:
                    nv[r["video"]][m].append(w[m])
    C = {v: {m: (np.median(x), max(np.median(np.abs(np.asarray(x) - np.median(x))), 0.5 * np.std(x), 1e-6)) for m, x in d.items() if len(x) >= 10} for v, d in nv.items()}
    V, N = [], []
    for r in recs:
        c = C.get(r["video"], {})
        if not all(m in c for m in ms):
            continue
        f = r["vung"]
        if all(f.get(m) is not None for m in ms):
            V.append({"lop": r["lop"], "cap": r["vet"][:2], "bo": r.get("bo_nhan"), "dr": f["dai_rong_box"], "z": {m: (f[m] - c[m][0]) / c[m][1] for m in ms}})
        for w in r.get("nen", []):
            if all(w.get(m) is not None for m in ms):
                N.append({"cap": r["vet"][:2], "bo": r.get("bo_nhan"), "z": {m: (w[m] - c[m][0]) / c[m][1] for m in ms}})
    return V, N


def dat_nguong(V, N):
    t = {m: float(np.percentile([n["z"][m] for n in N], 95 if CH[m] == ">" else 5)) for m in T1 + T2}
    t["dr"] = float(np.percentile([v["dr"] for v in V if v["lop"] == "long scratch"], 15))
    return t


def luat(v, t, co_cong=True):
    vu = lambda m: v["z"][m] > t[m] if CH[m] == ">" else v["z"][m] < t[m]  # noqa: E731
    cong = (not co_cong) or v.get("dr", 0) >= t["dr"]
    a1 = cong and any(vu(m) for m in T1); a2 = any(vu(m) for m in T2)
    return "SCRATCH" if a1 and a2 else ("BAO" if a1 else "KHONG")


def cham(V, N, t, co_cong=True):
    kq = [(v["lop"], luat(v, t, co_cong)) for v in V]
    tn = [l for l, k in kq if k == "SCRATCH"]; sc = [k for l, k in kq if l == "long scratch"]
    khac = defaultdict(lambda: [0, 0])
    for l, k in kq:
        if l != "long scratch":
            khac[l][0] += 1; khac[l][1] += k == "SCRATCH"
    nen = [luat(n | {"dr": 99}, t, co_cong) for n in N]
    return {"P": float(np.mean([l == "long scratch" for l in tn])) if tn else float("nan"), "n_tu_nhan": len(tn),
            "R_tu_nhan": float(np.mean([k == "SCRATCH" for k in sc])) if sc else float("nan"),
            "R_tu_nhan_bao": float(np.mean([k in ("SCRATCH", "BAO") for k in sc])) if sc else float("nan"), "n_scratch": len(sc),
            "lop_khac_goi_scratch": {l: f"{b} / {a}" for l, (a, b) in khac.items()},
            "nen_goi_scratch": float(np.mean([k == "SCRATCH" for k in nen])) if nen else float("nan"), "n_nen": len(nen)}


def main():
    ms = T1 + T2
    H = []
    for l in LOP7:
        p = ROOT / f"runs/ALN-278/{l.replace(' ', '_')}_hydro_day_du.json"
        H += [r for r in json.loads(p.read_text(encoding="utf-8")) if r.get("vung")]
    VH, NH = z_hoa(H, ms)
    t = dat_nguong(VH, NH)
    KQ = {"nguong_box_hydro": t, "n_hydro_box": len(VH), "n_hydro_nen": len(NH)}
    # Hydro bỏ-1-cáp
    KQ["hydro_bo_1_cap"] = {}
    for c in ("C1", "C2", "C3"):
        tc = dat_nguong([v for v in VH if v["cap"] != c], [n for n in NH if n["cap"] != c])
        KQ["hydro_bo_1_cap"][c] = cham([v for v in VH if v["cap"] == c], [n for n in NH if n["cap"] == c], tc)
    # LineVue
    LV = do_lv()
    VL, NL = z_hoa(LV, ms)
    KQ["lv_gop_4_bo"] = cham(VL, NL, t)
    KQ["lv_theo_bo"] = {b: cham([v for v in VL if v["bo"] == b], [n for n in NL if n["bo"] == b], t) for b in ("pilot", "E2", "L01", "Q4")}
    from autoline import tieu_chuan as T
    ng = T.nguong_chung("scratch")
    tm = {m: ng[m][2] for m in ms} | {"dr": 0}
    KQ["lv_luat_mask_hien_hanh"] = cham(VL, NL, tm, co_cong=False)
    KQ["lv_box_khong_cong"] = cham(VL, NL, t, co_cong=False)
    g = KQ["lv_gop_4_bo"]
    KQ["ket_luan"] = ("ĐẠT" if g["P"] >= 0.90 and g["R_tu_nhan_bao"] >= 0.85 else
                      "MỘT PHẦN" if g["P"] >= 0.75 and g["R_tu_nhan_bao"] >= 0.70 else "KHÔNG ĐẠT")
    (HERE / "ket_qua.json").write_text(json.dumps(KQ, ensure_ascii=False, indent=1), encoding="utf-8")
    print("NGƯỠNG box Hydro:", {k: round(v, 2) for k, v in t.items()})
    print("KẾT LUẬN:", KQ["ket_luan"])
    for k in ("lv_gop_4_bo", "lv_box_khong_cong", "lv_luat_mask_hien_hanh"):
        v = KQ[k]; print(f"{k:24s} P {v['P']:.2f} (n {v['n_tu_nhan']}) · R tự nhận {v['R_tu_nhan']:.2f} · R +báo {v['R_tu_nhan_bao']:.2f} (n {v['n_scratch']}) · khác→scratch {v['lop_khac_goi_scratch']} · nền→scratch {v['nen_goi_scratch']:.3f}")
    for b, v in KQ["lv_theo_bo"].items():
        print(f"  {b:6s} P {v['P']:.2f} (n {v['n_tu_nhan']}) R+báo {v['R_tu_nhan_bao']:.2f} (n {v['n_scratch']})")
    for c, v in KQ["hydro_bo_1_cap"].items():
        print(f"  Hydro bỏ {c}: P {v['P']:.2f} R+báo {v['R_tu_nhan_bao']:.2f} · khác→scratch {v['lop_khac_goi_scratch']}")


if __name__ == "__main__":
    main()
