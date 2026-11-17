"""ALN-EXP-140 v0.4 (QĐ 365, Andy Tin #2043) — đo lại vết: box = nháp B KHÔNG cổng (QĐ 311) chạy trên 120 ảnh mốc ·
vết = mask SAM 3 (crop_zoom P1, như EXP-099 / 139) trong box, lọc theo mask dải cáp → bề rộng / diện tích / dài (sợi).
Bước:  lo   — ghi lô `runs/STAGE1/lo_X140M` (danh_sach.json + sha) từ 120 ảnh mốc (không qua `chon`: đây là ảnh đã chọn sẵn)
       rồi chạy `python scripts/stage1_lo.py nhap --lo X140M` (dải cáp Qwen + SAM 3 → RF → NMS IoU → top 7, không cổng)
       do   — SAM 3 trong từng box nháp → đo → so 4 nhóm Andy (NẶNG · NHẸ · CHẤP NHẬN · SẠCH)
    python experiments/ALN-EXP-140_…/do_vet_v4.py lo | do
"""
import hashlib
import json
import sys
from pathlib import Path

import cv2
import numpy as np
from scipy import ndimage as ndi

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
for p in ("src", str(HERE.relative_to(ROOT)), "experiments/ALN-EXP-138_20261115_GOI_LOP_KHOI_PIXEL_LV", "experiments/ALN-EXP-099_20261112_SAM3_MASK_TU_BOX",
          "experiments/ALN-EXP-139_20261116_DO_BAM_PIXEL_THEO_LOP"):
    sys.path.insert(0, str(ROOT / p))
from autoline import bam_pixel as B  # noqa: E402

KHO = ROOT / "data/raw/linevue"
OUT = ROOT / "runs/ALN-EXP-140"
CM = OUT / "chon_muc"
LO = "X140M"
LO_DIR = ROOT / "runs/STAGE1" / f"lo_{LO}"
NHOM = {"nang": "NẶNG", "nhe": "NHẸ", "vet_chap_nhan": "CHẤP NHẬN", "sach": "SẠCH"}


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def ghi_lo():
    ds = json.loads((CM / "danh_sach.json").read_text(encoding="utf-8"))["anh"]
    anh = [{"ma": f"{LO}-{a['ma']}", "stem": a["stem"], "path": a["path"], "sha256": a["sha256"], "run": a["video"], "frame": 0,
            "thu_muc": a["thu_muc"], "muc_ma": a["ma"]} for a in ds]
    LO_DIR.mkdir(parents=True, exist_ok=True)
    p = LO_DIR / "danh_sach.json"
    p.write_text(json.dumps({"loai": "ALN-EXP-140 v0.4 — 120 ảnh mốc Andy xếp mức (không qua chon)", "lo": LO, "n": len(anh), "anh": anh},
                            ensure_ascii=False, indent=1), encoding="utf-8")
    (LO_DIR / "danh_sach.sha256").write_text(f"{sha(p)}  danh_sach.json\n", encoding="utf-8")
    print("lô", LO, len(anh), "ảnh →", p)


def auc(p, n):
    p, n = np.asarray(p, float), np.asarray(n, float)
    if not len(p) or not len(n):
        return None
    return float(((p[:, None] > n[None, :]).sum() + 0.5 * (p[:, None] == n[None, :]).sum()) / (len(p) * len(n)))


def do_vet(m, soi, L=None, cap=None):
    """Mask vết → thành phần: diện tích · rộng trung vị · rộng p90 (2·d − 1 trên skeleton) · dài skeleton (sợi) ·
    ΔL* = L* trung bình vết − trung vị L* vành cáp quanh vết (1 sợi) — âm = tối (độ "sâu" nhìn thấy), dương = sáng (Andy Tin #2044)."""
    lab, n = ndi.label(m, structure=np.ones((3, 3)))
    sls = ndi.find_objects(lab)
    out = []
    for i in range(1, n + 1):
        c = np.pad(lab[sls[i - 1]] == i, 2)
        dL = None
        if L is not None:
            mi = lab == i
            vanh = ndi.binary_dilation(mi, iterations=max(2, int(soi))) & ~m & (cap if cap is not None else True)
            if vanh.sum() > 30:
                dL = float(L[mi].mean() - np.median(L[vanh]))
        sk = B.skeleton(c)
        d = ndi.distance_transform_edt(c)[sk]
        w = (2 * d - 1) if d.size else np.array([1.0])
        out.append({"dt": float(c.sum()) / soi ** 2, "rong": float(np.median(w)) / soi, "rong_p90": float(np.percentile(w, 90)) / soi,
                    "dai": float(sk.sum()) / soi, "dL": dL})
    return out


def do():
    import goi_lop_khoi as K
    from autoline import mask_obb as M              # Sam3Seg + xu_ly (crop_zoom P1, như EXP-099 / 139 chay_may)
    from PIL import Image
    muc = json.loads((CM / "chon_muc_ket_qua.json").read_text(encoding="utf-8"))["muc"]
    ds = json.loads((LO_DIR / "danh_sach.json").read_text(encoding="utf-8"))["anh"]
    nh = json.loads((LO_DIR / "nhap.json").read_text(encoding="utf-8"))
    theo = {}
    for b in nh["box"]:
        theo.setdefault(b["frame"], []).append(b)
    seg = M.Sam3Seg(ROOT / "models" / "sam3")
    anh = []
    for a in ds:
        p = KHO / a["path"]
        if sha(p) != a["sha256"]:
            raise SystemExit(f"[EXP-140] sha lệch {a['path']}")
        soi = K.soi_px(a["run"])
        im = Image.open(p).convert("RGB")
        W, H = im.size
        q = LO_DIR / "dai_cap" / "mask" / f"{a['ma']}.png"
        cap = (cv2.imread(str(q), cv2.IMREAD_GRAYSCALE) > 0) if q.exists() else np.ones((H, W), bool)
        bs = theo.get(a["ma"], [])
        hop = np.zeros((H, W), bool)
        if bs:
            dx = [{"id": str(i), "xyxy": tuple(b["points"])} for i, b in enumerate(bs)]
            _, masks = M.xu_ly(np.asarray(im), dx, "crop_zoom", "P1", {"s_min": 256, "k_le": 1.2}, seg)
            for d in dx:
                hop |= masks[d["id"]].astype(bool)
        hop &= cap
        Lm = cv2.cvtColor(np.asarray(im)[:, :, ::-1], cv2.COLOR_BGR2LAB)[:, :, 0].astype(np.float32) * 100 / 255
        vet = [v for v in do_vet(hop, soi, Lm, cap) if v["dt"] >= 0.02]
        r = {"ma": a["muc_ma"], "muc": muc.get(a["muc_ma"]), "thu_muc": a["thu_muc"], "video": a["run"], "n_box": len(bs), "n_vet": len(vet),
             "rong_max": max([v["rong"] for v in vet], default=0.0), "rong_p90_max": max([v["rong_p90"] for v in vet], default=0.0),
             "dt_max": max([v["dt"] for v in vet], default=0.0), "dt_tong": sum(v["dt"] for v in vet), "dai_max": max([v["dai"] for v in vet], default=0.0),
             "toi_max": max([-v["dL"] for v in vet if v["dL"] is not None], default=0.0),
             "sang_max": max([v["dL"] for v in vet if v["dL"] is not None], default=0.0),
             "vet": vet}
        anh.append(r)
        print(f"  {r['ma']} {r['muc']:13s} box {len(bs)} vết {len(vet):2d} rộng max {r['rong_max']:.2f} p90 {r['rong_p90_max']:.2f} "
              f"dt max {r['dt_max']:.2f} tổng {r['dt_tong']:.2f}", flush=True)
    nang = [r for r in anh if r["muc"] == "nang"]
    chap = [r for r in anh if r["muc"] in ("vet_chap_nhan", "sach")]
    nhe = [r for r in anh if r["muc"] == "nhe"]
    bang = {}
    for k, luat in (("rong_p90_max", "A"), ("rong_max", "A"), ("dt_max", "A"), ("dai_max", "A"), ("toi_max", "D"), ("sang_max", "D"), ("dt_tong", "B"), ("n_vet", "C")):
        p_, n_ = [r[k] for r in nang], [r[k] for r in chap]
        best = None
        for t in sorted(set(p_ + n_)):
            tp, fp = sum(v >= t for v in p_), sum(v >= t for v in n_)
            j = tp / len(p_) - fp / len(n_)
            if best is None or j > best["youden"]:
                best = {"nguong": t, "bat_nang": f"{tp}/{len(p_)}", "nham_chap_nhan": f"{fp}/{len(n_)}", "youden": round(j, 3),
                        "nhe_vuot": f"{sum(r[k] >= t for r in nhe)}/{len(nhe)}"}
        bang[k] = {"luat": luat, "auc_nang_vs_chap": auc(p_, n_), "auc_nhe_vs_chap": auc([r[k] for r in nhe], n_),
                   "p50": {g: float(np.median([r[k] for r in anh if r["muc"] == g] or [np.nan])) for g in NHOM}, "nguong_youden": best}
    kq = {"exp": "ALN-EXP-140 v0.4", "nhap_sha256": sha(LO_DIR / "nhap.json"), "do_sha256": sha(__file__), "bang": bang, "anh": anh}
    (OUT / "ket_qua_v4.json").write_text(json.dumps(kq, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps({k: {"auc": v["auc_nang_vs_chap"], **v["nguong_youden"]} for k, v in bang.items()}, ensure_ascii=False, indent=1))
    ve(anh, bang)


def ve(anh, bang):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    ks = ["rong_p90_max", "dt_max", "dt_tong", "n_vet"]
    ten = {"rong_p90_max": "Bề rộng vết dày nhất (p90, sợi)", "dt_max": "Diện tích vết lớn nhất (sợi²)", "dt_tong": "Tổng diện tích vết (sợi²)",
           "n_vet": "Số vết"}
    mau = {"nang": "#c62828", "nhe": "#ef8a17", "vet_chap_nhan": "#2e7d32", "sach": "#1565c0"}
    fig, ax = plt.subplots(1, 4, figsize=(15, 3.8))
    rng = np.random.default_rng(140)
    for a_, k in zip(ax, ks):
        for i, g in enumerate(NHOM):
            v = [r[k] for r in anh if r["muc"] == g]
            a_.scatter(i + rng.uniform(-0.18, 0.18, len(v)), v, s=14, color=mau[g], alpha=0.8)
        t = (bang[k]["nguong_youden"] or {}).get("nguong")
        if t is not None:
            a_.axhline(t, ls="--", color="k", lw=0.8)
        a_.set_title(f"{ten[k]}\nAUC NẶNG↔chấp nhận {bang[k]['auc_nang_vs_chap']:.2f}", fontsize=9)
        a_.set_xticks(range(4))
        a_.set_xticklabels(list(NHOM.values()), fontsize=8)
    fig.suptitle("EXP-140 v0.4 — vết = mask SAM 3 trong box nháp B (không cổng) · nét đứt = ngưỡng Youden", fontsize=10)
    fig.tight_layout()
    fig.savefig(HERE / "figs" / "nguong_theo_muc_v4.png", dpi=120)



# ---- bước 3 README §2: kiểm ngưỡng trên toàn bộ ảnh đại diện còn lại theo thư mục khách (Andy Tin #2050 "tiếp")
LO_F = "X140F"
LO_F_DIR = ROOT / "runs/STAGE1" / f"lo_{LO_F}"
RONG_P90, DT_TONG = 0.35, 3.6


def ghi_lo_full():
    """Ứng viên giống trang_chon_muc (loại chặn rò + Stage 0 lượt 1) trừ 120 ảnh mốc + ảnh lô X113V2."""
    import trang_chon_muc as TC
    import csv as _csv
    import yaml as _y
    from autoline import leak_guard as G
    reg = _y.safe_load((ROOT / "configs/gold_registry.yaml").read_text(encoding="utf-8"))
    R = G.load_registry()
    cam = R["gold"] | {v["video"] for v in reg["quarantined_videos"]}
    lock = G.gold_lock(R)
    man = {Path(t["path"]).stem: t for t in json.loads((KHO / "manifest_sha256.json").read_text(encoding="utf-8"))["tep"]}
    bo = {a["stem"] for a in json.loads((CM / "danh_sach.json").read_text(encoding="utf-8"))["anh"]}
    for lo in ("lo_X113V1", "lo_X113V2"):
        f = ROOT / "runs/STAGE1" / lo / "danh_sach.json"
        if f.exists():
            bo |= {a["stem"] for a in json.loads(f.read_text(encoding="utf-8"))["anh"]}
    anh = []
    for x in _csv.DictReader(open(TC.CHI_MUC, encoding="utf-8-sig")):
        if x["la_dai_dien (đã chép)"] != "1":
            continue
        stem = Path(x["anh"]).stem
        t = man.get(stem)
        if t is None or stem in bo or any(v in stem for v in cam) or G.gold_hit(lock, stem, sha=t["sha256"]):
            continue
        anh.append({"ma": f"{LO_F}-{len(anh) + 1:04d}", "stem": stem, "path": t["path"], "sha256": t["sha256"], "run": x["video"], "frame": 0,
                    "thu_muc": x["thu_muc_goc"]})
    LO_F_DIR.mkdir(parents=True, exist_ok=True)
    p = LO_F_DIR / "danh_sach.json"
    p.write_text(json.dumps({"loai": "ALN-EXP-140 bước 3 — kiểm ngưỡng toàn bộ ảnh đại diện còn lại (không qua chon)", "lo": LO_F,
                             "n": len(anh), "anh": anh}, ensure_ascii=False, indent=1), encoding="utf-8")
    (LO_F_DIR / "danh_sach.sha256").write_text(f"{sha(p)}  danh_sach.json" + chr(10), encoding="utf-8")
    from collections import Counter
    print("lô", LO_F, len(anh), "ảnh", Counter(a["thu_muc"] for a in anh))


def do_full():
    import goi_lop_khoi as K
    from autoline import mask_obb as M
    from PIL import Image
    ds = json.loads((LO_F_DIR / "danh_sach.json").read_text(encoding="utf-8"))["anh"]
    nh = json.loads((LO_F_DIR / "nhap.json").read_text(encoding="utf-8"))
    theo = {}
    for b in nh["box"]:
        theo.setdefault(b["frame"], []).append(b)
    seg = M.Sam3Seg(ROOT / "models" / "sam3")
    anh = []
    for j, a in enumerate(ds):
        p = KHO / a["path"]
        soi = K.soi_px(a["run"])
        im = Image.open(p).convert("RGB")
        W, H = im.size
        q = LO_F_DIR / "dai_cap" / "mask" / f"{a['ma']}.png"
        cap = (cv2.imread(str(q), cv2.IMREAD_GRAYSCALE) > 0) if q.exists() else np.ones((H, W), bool)
        bs = theo.get(a["ma"], [])
        r90s, tong = [], 0.0
        if bs:
            dx = [{"id": str(i), "xyxy": tuple(b["points"])} for i, b in enumerate(bs)]
            _, masks = M.xu_ly(np.asarray(im), dx, "crop_zoom", "P1", {"s_min": 256, "k_le": 1.2}, seg)
            for d in dx:
                vet = [v for v in do_vet(masks[d["id"]].astype(bool) & cap, soi) if v["dt"] >= 0.02]
                r90s.append(max([v["rong_p90"] for v in vet], default=0.0))
                tong += sum(v["dt"] for v in vet)
        r90 = max(r90s, default=0.0)
        anh.append({"ma": a["ma"], "thu_muc": a["thu_muc"], "video": a["run"], "n_box": len(bs), "rong_p90_max": r90, "dt_tong": tong,
                    "n_box_nghi_nang": sum(v >= RONG_P90 for v in r90s), "anh_nghi_nang": bool(tong >= DT_TONG or r90 >= RONG_P90)})
        if (j + 1) % 50 == 0:
            print(f"  {j + 1} / {len(ds)}", flush=True)
    from collections import Counter, defaultdict
    kq = {}
    for f in ("anomaly", "good"):
        rs = [r for r in anh if r["thu_muc"] == f]
        kq[f] = {"n": len(rs), "anh_nghi_nang": sum(r["anh_nghi_nang"] for r in rs), "ti_le": sum(r["anh_nghi_nang"] for r in rs) / max(len(rs), 1),
                 "box": sum(r["n_box"] for r in rs), "box_nghi_nang": sum(r["n_box_nghi_nang"] for r in rs)}
    theo_v = defaultdict(lambda: Counter())
    for r in anh:
        theo_v[r["video"]][(r["thu_muc"], r["anh_nghi_nang"])] += 1
    a_ = [r["dt_tong"] for r in anh if r["thu_muc"] == "anomaly"]
    g_ = [r["dt_tong"] for r in anh if r["thu_muc"] == "good"]
    a2 = [r["rong_p90_max"] for r in anh if r["thu_muc"] == "anomaly"]
    g2 = [r["rong_p90_max"] for r in anh if r["thu_muc"] == "good"]
    out = {"exp": "ALN-EXP-140 bước 3", "nguong": {"rong_p90": RONG_P90, "dt_tong": DT_TONG}, "theo_thu_muc": kq,
           "auc_anomaly_vs_good": {"dt_tong": auc(a_, g_), "rong_p90_max": auc(a2, g2)},
           "theo_video": {v: {f"{k[0]}|{'nghi' if k[1] else 'khong'}": n for k, n in c.items()} for v, c in theo_v.items()},
           "nhap_sha256": sha(LO_F_DIR / "nhap.json"), "anh": anh}
    (OUT / "kiem_full.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps({k: v for k, v in out.items() if k not in ("anh", "theo_video")}, ensure_ascii=False, indent=1))


# ---- v0.5 (QĐ 367): đo TỪNG VẾT + lớp máy (goi_lop_full) trên lô X140F → vet_full.xlsx / vet_full.json; phân tích sàn good / trần anomaly theo lớp
TS = ["rong_p90", "rong", "dt", "dai", "toi", "sang"]
TS_V5 = TS + ["toi_p10", "d_L_p90", "d_nham", "d_canh", "d_ti_sang", "d_C", "d_coh"]
DAC = ["rong_p90", "rong", "dt", "dai", "d_L_tb", "d_L_p10", "d_L_p90", "d_ti_toi", "d_ti_sang", "d_a", "d_b", "d_C", "d_nham", "d_canh",
       "d_coh", "v_coh", "v_lech_huong", "d_cham", "d_dai_toi", "d_rong_dai"]


def do_full_v5(lo=LO_F):
    import goi_lop_full as GL
    import goi_lop_khoi as K
    import khao_sat_v04 as K94
    import do_dac_trung as E95
    MK = OUT / ("mask_v5" if lo == LO_F else f"mask_v5_{lo}")
    from autoline import mask_obb as M
    from PIL import Image
    lo_dir = ROOT / "runs/STAGE1" / f"lo_{lo}"
    ds = json.loads((lo_dir / "danh_sach.json").read_text(encoding="utf-8"))["anh"]
    nh = json.loads((lo_dir / "nhap.json").read_text(encoding="utf-8"))
    theo = {}
    for b in nh["box"]:
        theo.setdefault(b["frame"], []).append(b)
    seg = M.Sam3Seg(ROOT / "models" / "sam3")
    rows, items, n_anh = [], [], {}
    for j, a in enumerate(ds):
        p = KHO / a["path"]
        if sha(p) != a["sha256"]:
            raise SystemExit(f"[EXP-140] sha lệch {a['path']}")
        soi = K.soi_px(a["run"])
        im = Image.open(p).convert("RGB")
        W, H = im.size
        q = lo_dir / "dai_cap" / "mask" / f"{a['ma']}.png"
        co_cap = q.exists()
        cap = (cv2.imread(str(q), cv2.IMREAD_GRAYSCALE) > 0) if co_cap else np.ones((H, W), bool)
        bs = theo.get(a["ma"], [])
        n_anh[a["ma"]] = {"ma": a["ma"], "stem": a["stem"], "thu_muc": a["thu_muc"], "video": a["run"], "n_box": len(bs)}
        if not bs:
            continue
        arr = np.asarray(im)
        Lm = cv2.cvtColor(arr[:, :, ::-1], cv2.COLOR_BGR2LAB)[:, :, 0].astype(np.float32) * 100 / 255
        dx = [{"id": str(i), "xyxy": tuple(b["points"])} for i, b in enumerate(bs)]
        _, masks = M.xu_ly(arr, dx, "crop_zoom", "P1", {"s_min": 256, "k_le": 1.2}, seg)
        bx = []
        # Andy Tin #2079: đủ đặc tính Sổ (độ sáng · màu · tensor cấu trúc · nhám · cạnh …) cho TỪNG VẾT = vết − vành 1 sợi quanh vết
        Bd = K94.ban_do(arr[:, :, ::-1].copy(), cap, soi)
        ja, jb, jc = Bd["jxx"][cap].sum(), Bd["jyy"][cap].sum(), Bd["jxy"][cap].sum()
        g_toan = 0.5 * np.degrees(np.arctan2(2 * jc, ja - jb)) + 90
        hop_all = np.zeros((H, W), bool)
        for i in range(len(bs)):
            hop_all |= masks[str(i)].astype(bool)
        nhan = np.zeros((H, W), np.uint16)
        for i, b in enumerate(bs):
            x0, y0, x1, y1 = b["points"]
            bid = f"{a['ma']}#{i}"
            bx.append({"id": bid, "bbox": [x0, y0, x1 - x0, y1 - y0]})
            mb = masks[str(i)].astype(bool) & cap
            lab, n = ndi.label(mb, structure=np.ones((3, 3)))
            k = 0
            for c in range(1, n + 1):
                mi = lab == c
                v = do_vet(mi, soi, Lm, cap)
                if not v or v[0]["dt"] < 0.02:
                    continue
                v = v[0]
                vanh = ndi.binary_dilation(mi, iterations=max(2, int(soi))) & cap & ~hop_all
                fv, fr = E95._vung_do(Bd, mi, soi, g_toan), E95._vung_do(Bd, vanh, soi, g_toan)
                dac = {}
                if fv is not None:
                    dac.update({f"v_{q}": round(float(z), 4) for q, z in fv.items()})
                    if fr is not None:
                        dac.update({f"d_{q}": round(float(fv[q] - fr[q]), 4) for q in fv})
                nhan[mi & (nhan == 0)] = len(rows) + 1
                rows.append({"ma": a["ma"], "stem": a["stem"], "thu_muc": a["thu_muc"], "video": a["run"], "box": bid, "vet": k,
                             "rong_p90": v["rong_p90"], "rong": v["rong"], "dt": v["dt"], "dai": v["dai"],
                             "toi": max(0.0, -(v["dL"] or 0.0)), "sang": max(0.0, v["dL"] or 0.0), "co_mask_cap": co_cap,
                             "cx": float(np.nonzero(mi)[1].mean()), "cy": float(np.nonzero(mi)[0].mean()), **dac})
                k += 1
        MK.mkdir(parents=True, exist_ok=True)
        np.savez_compressed(MK / f"{a['ma']}.npz", nhan=nhan)      # nhãn vết (giá trị = chỉ số dòng + 1) — đo thêm đặc tính sau không cần SAM 3 lại
        items.append((str(p), arr[:, :, ::-1].copy(), bx, cap if co_cap else None, soi))
        if (j + 1) % 50 == 0:
            print(f"  {j + 1} / {len(ds)} ảnh · {len(rows)} vết", flush=True)
    print("gọi lớp", sum(len(i[2]) for i in items), "box …", flush=True)
    lop = GL.du_doan(items)
    for r in rows:
        c = lop.get(r["box"])
        r["lop"], r["xs"] = (c[0], round(c[1], 3)) if c else ("KHONG_DO", 0.0)
    out = {"exp": "ALN-EXP-140 v0.5", "lo": lo, "nhap_sha256": sha(lo_dir / "nhap.json"), "do_sha256": sha(__file__),
           "model_lop_sha256": sha(GL.MODEL), "anh": list(n_anh.values()), "vet": rows}
    ten = "vet_full" if lo == LO_F else f"vet_{lo}"
    (OUT / f"{ten}.json").write_text(json.dumps(out, ensure_ascii=False), encoding="utf-8")
    import pandas as pd
    pd.DataFrame(rows).to_excel(OUT / f"{ten}.xlsx", index=False)
    print("vết:", len(rows), "→", OUT / f"{ten}.json")


def phan_tich_v5():
    from collections import Counter, defaultdict
    d = json.loads((OUT / "vet_full.json").read_text(encoding="utf-8"))
    rows, anh = d["vet"], d["anh"]
    for r in rows:                                   # Tin #2079: thêm đặc tính Sổ (vết − vành) làm thông số ngưỡng; tối = −d_L_p10
        r["toi_p10"] = -(r.get("d_L_p10") or 0.0)
        for q in ("d_L_p90", "d_nham", "d_canh", "d_ti_sang", "d_C", "d_coh"):
            r[q] = r.get(q) or 0.0
    TS = TS_V5
    rng = np.random.default_rng(140)
    lops = ["LONG_SCRATCH", "DEPOSIT", "ABRASION", "TAT_CA"]
    kq = {"n_anh": dict(Counter(a["thu_muc"] for a in anh)),
          "n_vet": {f"{k[0]}|{k[1]}": n for k, n in Counter((r["thu_muc"], r["lop"]) for r in rows).items()}, "lop": {}}
    for L in lops:
        R = [r for r in rows if L == "TAT_CA" or r["lop"] == L]
        g = [r for r in R if r["thu_muc"] == "good"]
        vid_g = len({r["video"] for r in g})
        o = {"n_vet_good": len(g), "n_video_good": vid_g, "n_vet_anomaly": sum(r["thu_muc"] == "anomaly" for r in R),
             "du_luat": len(g) >= 30 and vid_g >= 5, "ts": {}}
        for t in TS:
            gv = [r[t] for r in g]
            mx = defaultdict(float)
            for r in R:
                mx[r["ma"]] = max(mx[r["ma"]], r[t])
            A = [a for a in anh if a["thu_muc"] == "anomaly"]; G = [a for a in anh if a["thu_muc"] == "good"]
            pa, pg = [mx.get(a["ma"], 0.0) for a in A], [mx.get(a["ma"], 0.0) for a in G]
            san = {f"p{q}": float(np.percentile(gv, q)) for q in (90, 95, 99)} if gv else {}
            tran = {f"p{q}": float(np.percentile([x for x in pa if x > 0] or [0], q)) for q in (5, 10, 50)}
            # KTC AUC theo video
            va = defaultdict(list)
            for a, x in zip(A, pa):
                va[a["video"]].append(("a", x))
            for a, x in zip(G, pg):
                va[a["video"]].append(("g", x))
            V = list(va); bs = []
            for _ in range(1000):
                s = [z for v in rng.choice(V, len(V)) for z in va[v]]
                a_, g_ = [x for k, x in s if k == "a"], [x for k, x in s if k == "g"]
                if a_ and g_:
                    bs.append(auc(a_, g_))
            # QĐ 368 (Andy Tin #2077): ngưỡng CHÍNH = mức để ĐẠI ĐA SỐ ảnh good không còn vết vượt = p90 vết lớn nhất / ảnh good
            san_anh = {f"p{q}": float(np.percentile(pg, q)) for q in (80, 90, 95)} if pg else {}
            T = san_anh.get("p90")
            o["ts"][t] = {"nguong_chinh_p90_anh_good": T, "san_anh_good": san_anh, "san_good": san, "tran_anomaly_max_anh": tran,
                          "auc_anh": auc(pa, pg),
                          "ktc": [float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5))] if bs else None,
                          "bat_anomaly": f"{sum(x > T for x in pa)}/{len(pa)}" if T is not None else None,
                          "nham_good": f"{sum(x > T for x in pg)}/{len(pg)}" if T is not None else None}
        best = max(o["ts"].items(), key=lambda kv: kv[1]["auc_anh"] or 0)
        a_ = best[1]["auc_anh"] or 0
        o["tot_nhat"] = best[0]
        # QĐ 368: luôn có ngưỡng (theo good); AUC chỉ quyết cách dùng — ẩn (≥ 0,85) · xếp hạng (0,70–0,85) · chỉ ghi chú, người xem đủ (< 0,70)
        o["luat"] = ("KHÔNG ĐỦ MẪU → dùng ngưỡng TAT_CA" if not o["du_luat"] else "ẨN" if a_ >= 0.85 else "XẾP HẠNG" if a_ >= 0.70
                     else "NGƯỠNG GOOD — chỉ ghi chú (anomaly không tách)")
        kq["lop"][L] = o
        print(f"{L:13s} good {o['n_vet_good']:5d} vết / {vid_g} video · tốt nhất {best[0]} AUC {a_:.2f} {best[1]['ktc']} · "
              f"ngưỡng p90 ảnh good {best[1]['nguong_chinh_p90_anh_good'] or float('nan'):.2f} · bắt {best[1]['bat_anomaly']} · nhầm {best[1]['nham_good']} → {o['luat']}")
    # Tin #2079: KHOẢNG đặc tính của vết trong good (p5 / p25 / p50 / p75 / p95) ↔ anomaly, mỗi lớp × mỗi đặc tính Sổ
    kh = []
    for L in lops:
        R = [r for r in rows if L == "TAT_CA" or r["lop"] == L]
        for q in DAC:
            for f in ("good", "anomaly"):
                v = [r[q] for r in R if r["thu_muc"] == f and r.get(q) is not None]
                if v:
                    kh.append({"lop": L, "dac_tinh": q, "thu_muc": f, "n_vet": len(v),
                               **{f"p{p}": round(float(np.percentile(v, p)), 4) for p in (5, 25, 50, 75, 95)}})
    kq["khoang_dac_tinh"] = kh
    (OUT / "ket_qua_v5.json").write_text(json.dumps(kq, ensure_ascii=False, indent=1), encoding="utf-8")
    import pandas as pd
    with pd.ExcelWriter(OUT / "nguong_v5.xlsx") as w:
        pd.DataFrame([{"lop": L, "ts": t, "nguong_p90_anh_good": o["nguong_chinh_p90_anh_good"], **{f"anh_{k}": v for k, v in o["san_anh_good"].items()},
                       **{f"vet_{k}": v for k, v in o["san_good"].items()}, "auc_anh": o["auc_anh"], "ktc": str(o["ktc"]),
                       "bat_anomaly": o["bat_anomaly"], "nham_good": o["nham_good"], "luat_lop": kq["lop"][L]["luat"]}
                      for L in lops for t, o in kq["lop"][L]["ts"].items()]).to_excel(w, sheet_name="nguong", index=False)
        pd.DataFrame(kh).to_excel(w, sheet_name="khoang_dac_tinh", index=False)
    print("bảng:", OUT / "nguong_v5.xlsx")


def ve_v5():
    """Hình báo cáo v0.5: mỗi lớp 1 hàng × 3 thông số (rộng p90 · diện tích · dài): phân bố vết good (xanh) ↔ vết lớn nhất / ảnh anomaly (đỏ), nét đứt = sàn p95."""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from collections import defaultdict
    d = json.loads((OUT / "vet_full.json").read_text(encoding="utf-8"))
    kq = json.loads((OUT / "ket_qua_v5.json").read_text(encoding="utf-8"))
    rows = d["vet"]
    lops = ["LONG_SCRATCH", "DEPOSIT", "ABRASION", "TAT_CA"]
    ts = [("rong_p90", "Bề rộng p90 (sợi)"), ("dt", "Diện tích (sợi²)"), ("dai", "Dài (sợi)")]
    fig, ax = plt.subplots(len(lops), len(ts), figsize=(13, 11))
    for i, L in enumerate(lops):
        R = [r for r in rows if L == "TAT_CA" or r["lop"] == L]
        for j, (t, ten) in enumerate(ts):
            a = ax[i, j]
            mx, mg = defaultdict(float), defaultdict(float)
            for r in R:
                dd = mx if r["thu_muc"] == "anomaly" else mg
                dd[r["ma"]] = max(dd[r["ma"]], r[t])
            g = [mg.get(a["ma"], 0.0) for a in d["anh"] if a["thu_muc"] == "good"]
            hi = max([*g, *mx.values(), 1e-3])
            bins = np.linspace(0, np.percentile([*g, *mx.values()] or [1], 99), 40)
            a.hist(g, bins=bins, density=True, alpha=0.55, color="#2e7d32", label=f"max / ảnh good (n {len(g)})")
            a.hist(list(mx.values()), bins=bins, density=True, alpha=0.55, color="#c62828", label=f"max / ảnh anomaly (n {len(mx)})")
            o = kq["lop"][L]["ts"][t]
            p95 = o["nguong_chinh_p90_anh_good"]
            if p95 is not None:
                a.axvline(p95, ls="--", color="k", lw=0.9)
            a.set_title(f"{L} · {ten}\nAUC ảnh {o['auc_anh'] or 0:.2f} · ngưỡng p90 ảnh good {p95 if p95 is None else round(p95, 2)}", fontsize=8)
            a.tick_params(labelsize=7)
            if i == 0 and j == 0:
                a.legend(fontsize=7)
            _ = hi
    fig.suptitle("EXP-140 v0.5 — ngưỡng vết theo lớp (lô X140F): xanh = vết lớn nhất mỗi ảnh good · đỏ = vết lớn nhất mỗi ảnh anomaly · nét đứt = ngưỡng p90 ảnh good (QĐ 368)",
                 fontsize=9)
    fig.tight_layout()
    fig.savefig(HERE / "figs" / "nguong_theo_lop_v5.png", dpi=110)
    print("hình:", HERE / "figs" / "nguong_theo_lop_v5.png")


def ap_lo1():
    """README §2b bước 4: áp sàn p95 theo lớp lên Stage 0 lô 1 (Andy duyệt, verify_v1) — box Andy GIỮ rơi dưới ngưỡng bao nhiêu.
    Cần: `do_full_v5 X113V1` (→ vet_X113V1.json) + ket_qua_v5.json. Lớp box = lớp Andy (nếu đổi) / lớp máy trang duyệt; thiếu sàn lớp → TAT_CA."""
    from collections import Counter
    kq5 = json.loads((OUT / "ket_qua_v5.json").read_text(encoding="utf-8"))
    vet = json.loads((OUT / "vet_X113V1.json").read_text(encoding="utf-8"))["vet"]
    nh = json.loads((ROOT / "runs/STAGE1/lo_X113V1/nhap.json").read_text(encoding="utf-8"))
    vf = json.loads((ROOT / "runs/ALN-EXP-113/verify_v1/verify_ket_qua.json").read_text(encoding="utf-8"))["roi"]
    theo = {}
    for b in nh["box"]:
        theo.setdefault(b["frame"], []).append(b)
    mx = {}
    for r in vet:
        r["toi_p10"] = -(r.get("d_L_p10") or 0.0)
        m = mx.setdefault(r["box"], {t: 0.0 for t in TS_V5})
        for t in TS_V5:
            m[t] = max(m[t], r.get(t) or 0.0)
    out = []
    for ma, v in vf.items():
        for d in v["de_xuat"]:
            if not d.get("qd"):
                continue
            x, y, w, h = d["box_may"]
            i = next((k for k, b in enumerate(theo.get(ma, [])) if abs(b["points"][0] - x) < 1 and abs(b["points"][1] - y) < 1
                      and abs(b["points"][2] - x - w) < 1), None)
            lop = d.get("lop") or d["lop_may"]
            o = kq5["lop"].get(lop) if (kq5["lop"].get(lop) or {}).get("du_luat") else kq5["lop"]["TAT_CA"]
            t = o["tot_nhat"]
            nguong = o["ts"][t]["nguong_chinh_p90_anh_good"]
            so = (mx.get(f"{ma}#{i}") or {}).get(t, 0.0) if i is not None else None
            out.append({"id": d["id"], "qd": d["qd"], "lop": lop, "ts": t, "nguong": nguong, "so": so,
                        "duoi_nguong": so is not None and nguong is not None and so <= nguong})
    c = Counter((r["qd"], r["duoi_nguong"]) for r in out)
    kq = {"n": len(out), "khong_ghep": sum(r["so"] is None for r in out),
          "giu_duoi_nguong": c[("giu", True)], "giu_tren": c[("giu", False)], "bo_duoi_nguong": sum(v for (q, dn), v in c.items() if q != "giu" and dn),
          "bo_tren": sum(v for (q, dn), v in c.items() if q != "giu" and not dn), "box": out}
    (OUT / "ap_lo1_v5.json").write_text(json.dumps(kq, ensure_ascii=False, indent=1), encoding="utf-8")
    print({k: v for k, v in kq.items() if k != "box"})


if __name__ == "__main__":
    f = {"lo": ghi_lo, "do": do, "lo_full": ghi_lo_full, "do_full": do_full, "do_full_v5": do_full_v5, "phan_tich_v5": phan_tich_v5,
         "ap_lo1": ap_lo1, "ve_v5": ve_v5}[sys.argv[1]]
    f(*sys.argv[2:])
