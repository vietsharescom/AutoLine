"""ALN-EXP-135 v1.0 (QĐ 328) — M04: hai video LineVue khác mã có quay cùng đoạn cáp vật lý không.

README §3: dải cáp pixel (mọi ảnh cùng một cách) → DINOv2-small + dHash 16×16 → mẫu P1 / P2a / N1 / N2,
chia video THRESHOLD_DEV ↔ LOCKED_Q3_VALIDATION → khoá nguong.json → Q3 → 102 cặp video → trang Andy ≤ 40 cặp.
Chạy: python scripts/run_exp.py ALN-EXP-135 -- python experiments/ALN-EXP-135_20261115_CUNG_DOAN_CAP_GIUA_VIDEO/cung_doan.py --buoc <dac_trung|nguong|q3|cap_that|trang|tat>
0 USD · không train · không đọc nhãn.
"""
import argparse
import csv
import hashlib
import html
import itertools
import json
import random
import sys
from collections import defaultdict
from pathlib import Path

import cv2
import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parents[2]
EXP = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "scripts"))
sys.path.insert(0, str(ROOT / "src"))
import v31_kiem_may as K  # noqa: E402

RUN = ROOT / "runs/ALN-EXP-135"
SEED = 135
P1_GAP, N2_GAP = 12, 5000
N_MAU, N_MAU_VIDEO = 300, 30
TOPK_THU = (5, 10, 20)
DHASH_MAX = 20
H_SIFT = 720
VAI = {"inspection_14": "GOLD_V1_LIMITED", "inspection_09": "EFFORT_PILOT"}


# ------------------------------------------------------------------ dữ liệu
def anh():
    rows = []
    for r in K.manifest():
        v = r["video"] or "old_old_defect_folder"
        rows.append({"sha": r["sha256"], "path": r["path"], "video": v, "frame": int(r["frame"]) if r["frame"] else None})
    return rows


def cap(v):
    if v.startswith("old_video_1"):
        return "C"
    if v.startswith("old_video"):
        return "B"
    if v == "old_old_defect_folder":
        return "UNKNOWN"
    if v == "inspection_14":
        return "A_PROVISIONAL"
    return "A"


def dai_cat(path):
    xam = np.asarray(Image.open(K.RAW_LV / path).convert("L"))
    r = K.dai_pixel(xam)
    x0, x1 = r[1] if r else (0, xam.shape[1])
    return xam[:, x0:x1], (x0, x1)


def dhash_bits(img, n=16):
    a = np.asarray(Image.fromarray(img).resize((n + 1, n), Image.BILINEAR), dtype=np.int16)
    return (a[:, 1:] > a[:, :-1]).flatten()


def tang_cuong(img, rng):
    """P2a: giả lập lượt quay khác ngày (README §2.3)."""
    a = img.astype(np.float32) / 255.0
    a = np.clip(a * rng.uniform(0.7, 1.3), 0, 1) ** rng.uniform(0.7, 1.4)
    s = rng.uniform(0, 2)
    if s > 0.2:
        a = cv2.GaussianBlur(a, (0, 0), s)
    h, w = a.shape
    sc, ang = rng.uniform(0.85, 1.15), rng.uniform(-5, 5)
    M = cv2.getRotationMatrix2D((w / 2, h / 2), ang, sc)
    M[1, 2] += rng.uniform(-0.2, 0.2) * h
    a = cv2.warpAffine(a, M, (w, h), borderMode=cv2.BORDER_REFLECT)
    return (a * 255).astype(np.uint8)


class Dino:
    def __init__(self):
        import torch
        from transformers import AutoModel
        self.t = torch
        self.dev = "cuda" if torch.cuda.is_available() else "cpu"
        self.m = AutoModel.from_pretrained(str(ROOT / "models/dinov2_small")).eval().to(self.dev)
        self.mean = np.array([0.485, 0.456, 0.406], np.float32)
        self.std = np.array([0.229, 0.224, 0.225], np.float32)

    def __call__(self, imgs):
        x = []
        for g in imgs:
            a = cv2.resize(g, (224, 896), interpolation=cv2.INTER_AREA).astype(np.float32) / 255.0
            a = (np.stack([a] * 3, -1) - self.mean) / self.std
            x.append(a.transpose(2, 0, 1))
        with self.t.no_grad():
            o = self.m(pixel_values=self.t.tensor(np.stack(x)).to(self.dev)).last_hidden_state
        e = self.t.cat([o[:, 0], o[:, 1:].mean(1)], 1).cpu().numpy()
        return e / np.linalg.norm(e, axis=1, keepdims=True)


_sift = cv2.SIFT_create(nfeatures=2000)
_bf = cv2.BFMatcher(cv2.NORM_L2)


def _kp(img):
    s = H_SIFT / img.shape[0]
    g = cv2.resize(img, (max(16, int(img.shape[1] * s)), H_SIFT))
    return g, _sift.detectAndCompute(g, None)


def sift_inlier(a, b, tra_hinh=False):
    ga, (ka, da) = _kp(a)
    gb, (kb, db) = _kp(b)
    if da is None or db is None or len(ka) < 8 or len(kb) < 8:
        return (0, 0, None) if tra_hinh else (0, 0)
    good = [m for m, n in (p for p in _bf.knnMatch(da, db, k=2) if len(p) == 2) if m.distance < 0.75 * n.distance]
    # [sửa lỗi lượt 1, 15/11] khớp 1–1: mỗi điểm ảnh b chỉ giữ match tốt nhất (tránh nhiều điểm đổ về 1 điểm)
    tot = {}
    for m in good:
        if m.trainIdx not in tot or m.distance < tot[m.trainIdx].distance:
            tot[m.trainIdx] = m
    good = list(tot.values())
    if len(good) < 4:
        return (0, len(good), None) if tra_hinh else (0, len(good))
    pa = np.float32([ka[m.queryIdx].pt for m in good])
    pb = np.float32([kb[m.trainIdx].pt for m in good])
    M, inl = cv2.estimateAffinePartial2D(pa, pb, method=cv2.RANSAC, ransacReprojThreshold=5.0)
    n_in = int(inl.sum()) if inl is not None else 0
    if M is not None:  # [sửa lỗi lượt 1] loại phép biến đổi suy biến: co 0,7–1,4 · xoay ≤ 15°
        sc, ang = float(np.hypot(M[0, 0], M[1, 0])), float(np.degrees(np.arctan2(M[1, 0], M[0, 0])))
        if not (0.7 <= sc <= 1.4 and abs(ang) <= 15):
            n_in = 0
    if not tra_hinh:
        return n_in, len(good)
    keep = [g for g, i in zip(good, inl.ravel() if inl is not None else []) if i] if n_in else []
    vis = cv2.drawMatches(ga, ka, gb, kb, keep[:80], None, flags=cv2.DrawMatchesFlags_NOT_DRAW_SINGLE_POINTS)
    return n_in, len(good), vis


# ------------------------------------------------------------------ bước 0a: đặc trưng mọi ảnh
def dac_trung():
    RUN.mkdir(parents=True, exist_ok=True)
    A = anh()
    dino = Dino()
    emb, dh, band, lin = [], [], [], []
    for i in range(0, len(A), 16):
        lo = A[i:i + 16]
        crops = []
        for r in lo:
            c, xb = dai_cat(r["path"])
            crops.append(c)
            band.append(xb)
            dh.append(dhash_bits(c))
            if r["video"] in VAI:
                lin.append({"tep_dan_xuat": "runs/ALN-EXP-135/dac_trung.npz", "goc_sha256": r["sha"], "video": r["video"],
                            "split_role_goc": VAI[r["video"]], "transform": "dai_pixel+resize224x896+dinov2_small+dhash16",
                            "dung_cho": "M04 cung doan cap — KHONG train / tune / prompt / RAG"})
        emb.append(dino(crops))
        if i % 320 == 0:
            print(f"  dac_trung {i}/{len(A)}")
    np.savez_compressed(RUN / "dac_trung.npz", sha=np.array([r["sha"] for r in A]), emb=np.concatenate(emb),
                        dhash=np.array(dh, dtype=bool), band=np.array(band))
    with open(RUN / "lineage.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(lin[0]))
        w.writeheader()
        w.writerows(lin)
    print(f"dac_trung: {len(A)} ảnh · lineage {len(lin)} dòng (_09 / _14)")


def nap():
    A = anh()
    z = np.load(RUN / "dac_trung.npz")
    idx = {s: i for i, s in enumerate(z["sha"])}
    assert all(r["sha"] in idx for r in A)
    return A, z, idx


# ------------------------------------------------------------------ bước 0b: mẫu + khoá ngưỡng
def chia_video(A):
    rng = random.Random(SEED)
    vids = sorted({r["video"] for r in A if r["video"] not in VAI and r["video"] != "old_old_defect_folder"})
    nhom = {}
    for loai in ("A", "B", "C"):
        vs = [v for v in vids if cap(v) == loai]
        rng.shuffle(vs)
        k = (len(vs) + 1) // 2
        for j, v in enumerate(vs):
            nhom[v] = "DEV" if j < k else "VAL"
    return nhom


def mau(A, nhom):
    rng = random.Random(SEED)
    byv = defaultdict(list)
    for r in A:
        if r["frame"] is not None:
            byv[r["video"]].append(r)
    out = {g: {"P1": [], "N1": [], "N2": []} for g in ("DEV", "VAL")}
    for v, g in nhom.items():
        fs = sorted(byv[v], key=lambda r: r["frame"])
        p1 = [(a["sha"], b["sha"]) for a, b in itertools.combinations(fs, 2) if 0 < b["frame"] - a["frame"] <= P1_GAP]
        n2 = [(a["sha"], b["sha"]) for a, b in itertools.combinations(fs, 2) if abs(b["frame"] - a["frame"]) >= N2_GAP]
        rng.shuffle(p1)
        rng.shuffle(n2)
        out[g]["P1"] += [(v, v, a, b) for a, b in p1[:N_MAU_VIDEO]]
        out[g]["N2"] += [(v, v, a, b) for a, b in n2[:N_MAU_VIDEO]]
    for g in ("DEV", "VAL"):
        vs = [v for v in nhom if nhom[v] == g]
        cross = [(x, y) for x, y in itertools.combinations(vs, 2) if cap(x) != cap(y)]
        for _ in range(N_MAU * 3):
            if not cross or len(out[g]["N1"]) >= N_MAU:
                break
            x, y = rng.choice(cross)
            out[g]["N1"].append((x, y, rng.choice(byv[x])["sha"], rng.choice(byv[y])["sha"]))
        for k in ("P1", "N2"):
            rng.shuffle(out[g][k])
            out[g][k] = out[g][k][:N_MAU]
    return out


def do_cap(A, z, idx, cap_list, aug=False, seed=0):
    """Mỗi cặp: cosine · dHash · n_in SIFT (P2a: ảnh b tăng cường; cosine b tính lại)."""
    path = {r["sha"]: r["path"] for r in A}
    rng = np.random.default_rng(SEED + seed)
    dino = Dino() if aug else None
    kq = []
    for va, vb, a, b in cap_list:
        ia, ib = idx[a], idx[b]
        ca, _ = dai_cat(path[a])
        cb, _ = dai_cat(path[b])
        if aug:
            cb = tang_cuong(cb, rng)
            eb = dino([cb])[0]
            hb = dhash_bits(cb)
        else:
            eb, hb = z["emb"][ib], z["dhash"][ib]
        n_in, n_m = sift_inlier(ca, cb)
        kq.append({"va": va, "vb": vb, "a": a, "b": b, "cos": float(z["emb"][ia] @ eb),
                   "dhash": int((z["dhash"][ia] != hb).sum()), "n_in": n_in, "n_match": n_m, "eb": eb if aug else None})
    return kq


def _sha_obj(o):
    return hashlib.sha256(json.dumps(o, sort_keys=True, ensure_ascii=False).encode()).hexdigest()


def nguong():
    A, z, idx = nap()
    nhom = chia_video(A)
    M = mau(A, nhom)
    cache = {}
    for g in ("DEV", "VAL"):
        for k in ("P1", "N1", "N2"):
            cache[f"{g}_{k}"] = do_cap(A, z, idx, M[g][k])
            print(f"  {g} {k}: {len(cache[f'{g}_{k}'])} cặp")
        cache[f"{g}_P2a"] = do_cap(A, z, idx, M[g]["P1"], aug=True, seed=1 if g == "DEV" else 2)
        print(f"  {g} P2a: {len(cache[f'{g}_P2a'])} cặp")
    d = cache
    t1 = float(np.percentile([x["cos"] for x in d["DEV_N2"]], 99.5))
    t2c = float(np.percentile([x["n_in"] for x in d["DEV_P2a"]], 5))
    t2t = float(np.percentile([x["n_in"] for x in d["DEV_N2"]], 99.5))
    cfg = {"seed": SEED, "P1_GAP": P1_GAP, "N2_GAP": N2_GAP, "N_MAU": N_MAU, "DHASH_MAX": DHASH_MAX, "H_SIFT": H_SIFT,
           "dai": "v31_kiem_may.dai_pixel", "dino": "dinov2_small 224x896 CLS+mean", "sift": "v2: khop 1-1 + co 0,7-1,4 + xoay <= 15"}
    out = {"tau1_cos": round(t1, 4), "tau2_cao": t2c, "tau2_thap": t2t, "tau2_tach": t2c > t2t,
           "nhom_video": nhom, "cau_hinh": cfg, "sha_cau_hinh": _sha_obj(cfg),
           "sha_mau": _sha_obj({k: [(x["a"], x["b"]) for x in v] for k, v in d.items()}),
           "so_mau": {k: len(v) for k, v in d.items()}}
    (EXP / "nguong.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    np.save(RUN / "mau_do.npy", {k: [{kk: vv for kk, vv in x.items()} for x in v] for k, v in d.items()}, allow_pickle=True)
    print(json.dumps({k: out[k] for k in ("tau1_cos", "tau2_cao", "tau2_thap", "tau2_tach", "so_mau")}, ensure_ascii=False))


def doc_nguong():
    p = EXP / "nguong.json"
    if not p.exists():
        sys.exit("CHẶN (README §3.1): chưa có nguong.json — chạy --buoc nguong trước")
    n = json.loads(p.read_text(encoding="utf-8"))
    cfg = {"seed": SEED, "P1_GAP": P1_GAP, "N2_GAP": N2_GAP, "N_MAU": N_MAU, "DHASH_MAX": DHASH_MAX, "H_SIFT": H_SIFT,
           "dai": "v31_kiem_may.dai_pixel", "dino": "dinov2_small 224x896 CLS+mean", "sift": "v2: khop 1-1 + co 0,7-1,4 + xoay <= 15"}
    if _sha_obj(cfg) != n["sha_cau_hinh"]:
        sys.exit("CHẶN (README §3.1): cấu hình đổi sau khi khoá ngưỡng (sha lệch)")
    return n


# ------------------------------------------------------------------ Q3 trên VALIDATION
def q3():
    n = doc_nguong()
    A, z, idx = nap()
    d = np.load(RUN / "mau_do.npy", allow_pickle=True).item()
    byv = defaultdict(list)
    for r in A:
        byv[r["video"]].append(idx[r["sha"]])
    vA = [v for v, g in n["nhom_video"].items() if g == "VAL" and cap(v) == "A"]
    rng = random.Random(SEED)
    # candidate_recall@K: ảnh b tăng cường xếp hạng giữa mọi khung của 1 video A khác (VAL) + chính nó
    rec = {k: [] for k in TOPK_THU}
    for x in d["VAL_P2a"]:
        ia = idx[x["a"]]
        khac = [v for v in vA if v != x["va"]] or [v for v in byv if cap(v) == "A" and v != x["va"] and v not in VAI]
        dv = rng.choice(khac)
        cs = z["emb"][byv[dv]] @ z["emb"][ia]
        hang = int((cs > x["cos"]).sum()) + 1
        for k in TOPK_THU:
            rec[k].append((x["va"], hang <= k or x["dhash"] <= DHASH_MAX))
    cr = {k: float(np.mean([t for _, t in v])) for k, v in rec.items()}
    K_chon = 5 if (1 - cr[5]) <= 0.10 or cr[20] - cr[5] < 0.05 else 20

    def boot(lst):
        vids = sorted({v for v, _ in lst})
        g = defaultdict(list)
        for v, t in lst:
            g[v].append(t)
        r = np.random.default_rng(SEED)
        bs = []
        for _ in range(1000):
            s = r.choice(vids, len(vids))
            vals = [t for v in s for t in g[v]]
            bs.append(np.mean(vals))
        return float(np.mean([t for _, t in lst])), float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5)), len(vids)

    def bat(x, k):  # dương / âm bị coi là "khớp mạnh" ở tầng 1 + 2
        return x["n_in"] >= n["tau2_cao"]
    rec_k = {(x["va"], x["a"], x["b"]): ok for (va, ok), x in zip(rec[K_chon], d["VAL_P2a"])}
    p2 = [(x["va"], rec_k[(x["va"], x["a"], x["b"])] and bat(x, K_chon)) for x in d["VAL_P2a"]]
    n2 = [(x["va"], x["cos"] >= n["tau1_cos"] and bat(x, K_chon)) for x in d["VAL_N2"]]
    p1 = [(x["va"], bat(x, K_chon)) for x in d["VAL_P1"]]
    n1 = [(x["va"], bat(x, K_chon)) for x in d["VAL_N1"]]
    R, FP = boot(p2), boot(n2)
    du_video = R[3] >= 4 and FP[3] >= 4
    if not n["tau2_tach"] or not du_video:
        kq = "INCONCLUSIVE"
    elif R[0] >= 0.95 and FP[0] <= 0.01 and R[1] >= 0.85 and FP[2] <= 0.05:
        kq = "PASS_PROXY"  # chưa có P2 thật (P2b / P2c chỉ có sau tầng 3)
    else:
        kq = "FAIL"
    out = {"Q3": kq, "K_chon": K_chon, "candidate_recall": cr,
           "recall_P2a": R, "fp_N2": FP, "phu_P1": boot(p1), "phu_N1": boot(n1) if n1 else None,
           "ghi_chu": "(giá trị, KTC 2,5 %, KTC 97,5 %, số video) — bootstrap theo video 1.000 lần; PASS thật cần P2b/P2c sau tầng 3"}
    (EXP / "q3.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(out, ensure_ascii=False, indent=1))
    ve_phan_bo(d, n)


def ve_phan_bo(d, n):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    (EXP / "figs").mkdir(exist_ok=True)
    fig, ax = plt.subplots(1, 2, figsize=(12, 4))
    for k, c in (("P1", "#2a7"), ("P2a", "#27c"), ("N1", "#999"), ("N2", "#d33")):
        xs = [x["cos"] for x in d[f"DEV_{k}"] + d[f"VAL_{k}"]]
        ys = [x["n_in"] for x in d[f"DEV_{k}"] + d[f"VAL_{k}"]]
        ax[0].hist(xs, bins=40, alpha=0.5, label=f"{k} (n={len(xs)})", color=c)
        ax[1].hist(np.log10(np.array(ys) + 1), bins=40, alpha=0.5, label=k, color=c)
    ax[0].axvline(n["tau1_cos"], color="k", ls="--", label=f"τ1={n['tau1_cos']}")
    ax[1].axvline(np.log10(n["tau2_cao"] + 1), color="#27c", ls="--", label=f"τ2_cao={n['tau2_cao']:.0f}")
    ax[1].axvline(np.log10(n["tau2_thap"] + 1), color="#d33", ls="--", label=f"τ2_thap={n['tau2_thap']:.0f}")
    ax[0].set_title("Cosine DINOv2 dải cáp")
    ax[1].set_title("SIFT inlier (log10 n+1)")
    for a in ax:
        a.legend(fontsize=8)
    fig.tight_layout()
    fig.savefig(EXP / "figs/phan_bo_mau.png", dpi=110)


# ------------------------------------------------------------------ 102 cặp video thật
def danh_sach_cap(vids):
    A_chac = sorted(v for v in vids if cap(v) == "A")  # 11 + _09
    cs = set(itertools.combinations(A_chac, 2))
    cs |= {tuple(sorted(("inspection_14", v))) for v in vids if v != "inspection_14"}
    cs |= set(itertools.combinations(sorted(v for v in vids if cap(v) == "B"), 2))
    cs |= {tuple(sorted(("old_old_defect_folder", v))) for v in vids if v != "old_old_defect_folder"}
    return sorted(cs)


def cap_that():
    n = doc_nguong()
    q = json.loads((EXP / "q3.json").read_text(encoding="utf-8"))
    A, z, idx = nap()
    path = {r["sha"]: r["path"] for r in A}
    byv = defaultdict(list)
    for r in A:
        byv[r["video"]].append(r["sha"])
    pairs = danh_sach_cap(sorted(byv))
    K_ = q["K_chon"]
    ung, bang = [], []
    for va, vb in pairs:
        ia = np.array([idx[s] for s in byv[va]])
        ib = np.array([idx[s] for s in byv[vb]])
        C = z["emb"][ia] @ z["emb"][ib].T
        Hd = (z["dhash"][ia][:, None, :] != z["dhash"][ib][None, :, :]).sum(-1)
        flat = np.argsort(-C, axis=None)[:K_]
        cand = {tuple(np.unravel_index(f, C.shape)) for f in flat}
        cand |= {tuple(p) for p in np.argwhere(Hd <= DHASH_MAX)[:50]}
        best = {"n_in": 0, "cos": float(C.max())}
        for i, j in cand:
            a, b = byv[va][i], byv[vb][j]
            ca, _ = dai_cat(path[a])
            cb, _ = dai_cat(path[b])
            n_in, n_m = sift_inlier(ca, cb)
            rec = {"va": va, "vb": vb, "a": a, "b": b, "cos": round(float(C[i, j]), 4), "dhash": int(Hd[i, j]),
                   "n_in": n_in, "n_match": n_m}
            if rec["cos"] >= n["tau1_cos"] or n_in > n["tau2_thap"]:
                ung.append(rec)
            if n_in > best["n_in"]:
                best = {"n_in": n_in, "cos": rec["cos"]}
        so_ung = sum(1 for u in ung if u["va"] == va and u["vb"] == vb)
        mạnh = any(u["n_in"] >= n["tau2_cao"] for u in ung if u["va"] == va and u["vb"] == vb)
        if so_ung:
            tt = "POSSIBLE_MATCH"  # chờ Andy (MATCHED chỉ khi Andy xác nhận)
        elif q["Q3"] in ("PASS", "PASS_PROXY"):
            tt = "NO_MATCH_EVIDENCE"
        else:
            tt = "UNKNOWN"
        bang.append({"video_a": va, "video_b": vb, "cap_a": cap(va), "cap_b": cap(vb), "so_cap_khung_xet": len(cand),
                     "so_ung_vien": so_ung, "ung_vien_manh_n_in_ge_tau2cao": mạnh, "cos_max": round(best["cos"], 4),
                     "n_in_max": best["n_in"], "trang_thai_may": tt, "andy": ""})
        print(f"  {va} ↔ {vb}: ứng viên {so_ung} · n_in max {best['n_in']} · {tt}")
    with open(EXP / "ket_qua_cap_video.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(bang[0]))
        w.writeheader()
        w.writerows(bang)
    json.dump(ung, open(RUN / "ung_vien.json", "w", encoding="utf-8"), ensure_ascii=False)
    print(f"cap_that: {len(bang)} cặp video · {len(ung)} cặp khung ứng viên · "
          f"{sum(b['trang_thai_may'] == 'POSSIBLE_MATCH' for b in bang)} POSSIBLE")


# ------------------------------------------------------------------ trang tầng 3 (≤ 40 cặp)
def trang():
    n = doc_nguong()
    A, z, idx = nap()
    path = {r["sha"]: r["path"] for r in A}
    ung = json.load(open(RUN / "ung_vien.json", encoding="utf-8"))
    uu = lambda u: (0 if "inspection_14" in (u["va"], u["vb"]) else 1 if "inspection_09" in (u["va"], u["vb"]) else 2, -u["n_in"])
    chon, dem = [], defaultdict(int)
    for u in sorted(ung, key=uu):
        k = (u["va"], u["vb"])
        if dem[k] >= 3 or len(chon) >= 36:
            continue
        chon.append(u)
        dem[k] += 1
    yeu = [u for u in sorted(ung, key=lambda u: -u["cos"]) if u["n_in"] <= n["tau2_thap"] and u not in chon][:4]
    chon += yeu[: 40 - len(chon)]
    out = RUN / "trang"
    (out / "img").mkdir(parents=True, exist_ok=True)
    the = []
    for i, u in enumerate(chon):
        ca, _ = dai_cat(path[u["a"]])
        cb, _ = dai_cat(path[u["b"]])
        n_in, n_m, vis = sift_inlier(ca, cb, tra_hinh=True)
        ten = f"c{i:02d}.jpg"
        if vis is not None:
            cv2.imwrite(str(out / "img" / ten), vis, [cv2.IMWRITE_JPEG_QUALITY, 80])
        the.append(f"""<div class=c id=c{i}><h3>#{i + 1} · {html.escape(u['va'])} ↔ {html.escape(u['vb'])}</h3>
<p>{html.escape(Path(path[u['a']]).name)} ↔ {html.escape(Path(path[u['b']]).name)}<br>cosine {u['cos']} · dHash {u['dhash']} · SIFT match {n_m} · inlier {n_in} ({(n_in / max(n_m, 1)):.0%})</p>
<img src="img/{ten}" loading=lazy>
<p><label><input type=radio name=q{i} value=cung> cùng đoạn</label> <label><input type=radio name=q{i} value=khac> khác đoạn</label> <label><input type=radio name=q{i} value=khong_chac> không chắc</label></p></div>""")
    meta = json.dumps([{k: u[k] for k in ("va", "vb", "a", "b", "cos", "dhash", "n_in")} for u in chon])
    (out / "index.html").write_text(f"""<!doctype html><meta charset=utf-8><title>EXP-135 tầng 3</title>
<style>body{{font-family:sans-serif;max-width:1400px;margin:auto;padding:16px}}.c{{border:1px solid #ccc;margin:12px 0;padding:8px}}img{{max-width:100%}}</style>
<h1>ALN-EXP-135 — Andy xác nhận cùng / khác đoạn cáp ({len(chon)} cặp khung)</h1>
<p>Chỉ hỏi quan hệ vật lý (cùng đoạn cáp?), không phải nhãn lỗi. Bấm "Tải kết quả" → lưu <b>andy_tang3.json</b> vào {out}.</p>
{''.join(the)}<button onclick="t()">Tải kết quả</button>
<script>const M={meta};function t(){{const r=M.map((m,i)=>{{const e=document.querySelector('input[name=q'+i+']:checked');return Object.assign({{}},m,{{andy:e?e.value:''}})}});
const a=document.createElement('a');a.href=URL.createObjectURL(new Blob([JSON.stringify(r,null,1)],{{type:'application/json'}}));a.download='andy_tang3.json';a.click()}}</script>""", encoding="utf-8")
    print(f"trang: {len(chon)} cặp → {out / 'index.html'}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--buoc", choices=["dac_trung", "nguong", "q3", "cap_that", "trang", "tat"], required=True)
    b = ap.parse_args().buoc
    for s, f in (("dac_trung", dac_trung), ("nguong", nguong), ("q3", q3), ("cap_that", cap_that), ("trang", trang)):
        if b in (s, "tat"):
            f()
