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


if __name__ == "__main__":
    {"lo": ghi_lo, "do": do, "lo_full": ghi_lo_full, "do_full": do_full}[sys.argv[1]]()
