"""ALN-EXP-070 (QĐ 225 / 227 / 228) — đợt 3 lớp HÌNH DẠNG: đặc trưng hình học đường khe / sợi trong box chuyên gia Hydro.

python hinh_hoc_khe.py --lop "bent strand" | crushed | "spaced strand" | "broken strand" | --tat_ca  [--thu N] [--tien_trinh 4]
→ runs/ALN-EXP-070/eda.json (EDA trước khi đo, QĐ 227) · runs/ALN-EXP-070/khung/<key>.json (từng khung, chạy lại bỏ qua)
  · runs/ALN-EXP-070/ket_qua.json · figs/tam_kiem_<lop>.png · figs/auc.png

Chuẩn bị khung = EXP-067 (do_vet_box.hydro / chuan_bi): ≤ 3 khung / anomaly_id (seed 20261110), mask dải cáp theo màu nền xanh,
CHUYỂN VỊ để cáp dọc, sợi 33 px (TẠM). Phương án A (không GPU): dò khe theo hàng `nen_theo_soi_v2.tim_khe` trên ảnh xám đã lấp nền
ngoài mask bằng trung bình hàng trong mask → điểm khe (y, x, nhãn đường).

Đoạn khe: mỗi đường khe cắt thành đoạn 2 sợi theo hàng; đoạn ≥ 5 điểm → khớp x = a·y + b → góc θ = atan(a) (độ).
Hướng xoắn CHUẨN θ0 = trung vị góc các đoạn có trung điểm NGOÀI mọi box (nới 0,5 sợi) cùng khung.
Khoảng khe chuẩn kc0 = trung vị khoảng cách 2 điểm khe liền nhau trên cùng hàng, ngoài mọi box (px).
Vùng đo R = box nới 1 sợi (cắt theo khung bao mask). Đối chứng: 3 cửa sổ cùng cỡ R, trong khung bao mask, không chạm box nào
(nới 0,5 sợi), cùng khung, chọn ngẫu nhiên (rng = SEED + crc32(key việc) → chạy thử / chạy đủ cho cùng kết quả).

Đặc trưng (vùng R hoặc cửa sổ đối chứng):
  G1 góc lệch (độ)   = max |θ_đoạn − θ0| trên các đoạn có trung điểm trong R.
  G2 độ cong (lần)   = max trên mỗi đường khe (phần trong R, ≥ 1 sợi hàng) của  max|x − (a·y + b)| / (số hàng của phần đó).
  G3 khe rộng (lần)  = p90 khoảng cách 2 khe liền nhau trên cùng hàng trong R ÷ kc0.
  G4 đáy khe tối (lần) = trung vị độ tối đáy khe trong R ÷ trung vị cùng chỉ số ngoài box; độ tối đáy = (trung bình hàng trong mask
                       − G[y, x]) ÷ trung bình hàng trong mask.
  G5 độ đều (CV)     = độ lệch chuẩn ÷ trung bình của "khoảng khe lớn nhất mỗi hàng" dọc R (spaced: rộng ĐỀU → thấp; crushed: cục bộ → cao).
  G6 bề rộng sợi (lần) = trung vị khoảng cách 2 khe liền nhau trên hàng trong R ÷ kc0.
  G7 khe đứt (0–1)   = 1 − trung bình(số khe trên hàng ÷ số khe kỳ vọng), số kỳ vọng = bề rộng mask hàng ÷ kc0; cắt [0, 1].
  G7b phình (lần)    = trung vị bề rộng mask các hàng trong R ÷ trung vị bề rộng mask cả khung (sợi lòi / bung ra ngoài).
  G8 mật độ khe (lần) = số đường khe khác nhau cắt R ÷ (số hàng R ÷ sợi) ÷ cùng chỉ số trên cả khung.
Không dò được: R có < 3 hàng có điểm khe → "khong_do_duoc".
Thống kê theo VẾT (anomaly_id; trung vị các khung), AUC lớp ↔ sợi lành (cặp vết ↔ đối chứng của chính vết đó) và 6 cặp lớp ↔ lớp,
bootstrap theo vết 2.000 lần. Chỉ mô tả + AUC, KHÔNG chốt ngưỡng (gold Hydro chưa chia, ALN-025). CPU, 0 USD, không train.
"""
import argparse
import json
import sys
from collections import defaultdict
from itertools import combinations
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
E65 = ROOT / "experiments/ALN-EXP-065_20261109_KHAO_SAT_TINH_HUONG_BE_MAT"
E67 = ROOT / "experiments/ALN-EXP-067_20261110_DAC_TINH_VET_TRONG_BOX_CHUYEN_GIA"
sys.path.insert(0, str(E65))
sys.path.insert(0, str(E67))
import nen_theo_soi_v2 as V2  # noqa: E402

LOP = ["bent strand", "crushed", "spaced strand", "broken strand"]
GS = ["G1", "G1_p90", "G2", "G3", "G4", "G5", "G6", "G7", "G7b", "G8"]
SEED = 20261110
OUT = ROOT / "runs/ALN-EXP-070"
FIG = HERE / "figs"
N_DC = 3


# ---------------------------------------------------------------- khe
def lap_nen(G, mk):
    """Ảnh xám, ngoài mask = trung bình hàng trong mask (tránh mép cáp ↔ nền thành 'khe')."""
    G = G.astype(np.float32).copy()
    for y in range(G.shape[0]):
        m = mk[y]
        G[y, ~m] = float(G[y, m].mean()) if m.any() else float(G[y].mean())
    return G


def do_khe(G, mk, soi):
    """→ dict: diem (N×3: y, x, nhãn) · rows_mean (trung bình hàng trong mask) · width (bề rộng mask theo hàng) hoặc None."""
    r = V2.tim_khe(lap_nen(G, mk), soi)
    if r is None:
        return None
    khe_x, _, _ = r
    pts = [(y, x, i) for y, L in khe_x.items() for x, i in L if mk[y, min(x, mk.shape[1] - 1)]]
    if not pts:
        return None
    rows_mean = np.array([G[y, mk[y]].mean() if mk[y].any() else np.nan for y in range(G.shape[0])], np.float32)
    return {"diem": np.array(pts, np.int64), "rows_mean": rows_mean, "width": mk.sum(1).astype(np.float32)}


def doan(diem, soi):
    """Cắt mỗi đường khe thành đoạn 2 sợi → list (y_giữa, x_giữa, góc độ)."""
    out = []
    for i in np.unique(diem[:, 2]):
        p = diem[diem[:, 2] == i]
        p = p[np.argsort(p[:, 0])]
        L = max(5, int(2 * soi))
        for s in range(0, len(p), L):
            q = p[s:s + L]
            if len(q) < 5 or np.ptp(q[:, 0]) < 3:
                continue
            a = np.polyfit(q[:, 0], q[:, 1], 1)[0]
            out.append((float(q[:, 0].mean()), float(q[:, 1].mean()), float(np.degrees(np.arctan(a)))))
    return out


def trong(y, x, R):
    x0, y0, w, h = R
    return x0 <= x <= x0 + w and y0 <= y <= y0 + h


def khoang_hang(diem, R=None):
    """Khoảng cách 2 khe liền nhau trên cùng hàng (trong R nếu có) → dict hàng → mảng khoảng."""
    out = defaultdict(list)
    if R is not None:
        x0, y0, w, h = R
        diem = diem[(diem[:, 0] >= y0) & (diem[:, 0] <= y0 + h) & (diem[:, 1] >= x0) & (diem[:, 1] <= x0 + w)]
    for y in np.unique(diem[:, 0]):
        xs = np.sort(diem[diem[:, 0] == y][:, 1])
        if len(xs) >= 2:
            out[int(y)] = np.diff(xs).astype(np.float32)
    return out


def chuan_khung(kh, boxes, soi):
    """θ0 + kc0 + đáy khe chuẩn + mật độ khe chuẩn, tính NGOÀI mọi box (nới 0,5 sợi)."""
    p = 0.5 * soi
    nb = [[b[0] - p, b[1] - p, b[2] + 2 * p, b[3] + 2 * p] for b in boxes]
    d = kh["diem"]
    ngoai = np.array([not any(trong(y, x, B) for B in nb) for y, x, _ in d], bool) if len(d) else np.zeros(0, bool)
    seg = [s for s in doan(d, soi) if not any(trong(s[0], s[1], B) for B in nb)]
    th0 = float(np.median([s[2] for s in seg])) if seg else float(np.median([s[2] for s in doan(d, soi)] or [0.0]))
    dn = d[ngoai] if ngoai.any() else d
    kk = np.concatenate(list(khoang_hang(dn).values()) or [np.array([soi])])
    kk = kk[(kk > 0.5 * soi) & (kk < 3 * soi)] if (kk > 0.5 * soi).any() else kk
    kc0 = float(np.median(kk)) if len(kk) else float(soi)
    rm = kh["rows_mean"]
    day = (rm[dn[:, 0]] - kh["G"][dn[:, 0], dn[:, 1]]) / np.maximum(rm[dn[:, 0]], 1)
    H = kh["G"].shape[0]
    mat = len(np.unique(d[:, 2])) / max(1.0, H / soi)
    return {"th0": th0, "kc0": kc0, "day0": float(np.median(day)) if len(day) else np.nan, "mat0": mat,
            "w0": float(np.median(kh["width"][kh["width"] > 0]))}


def dac_trung(kh, R, ch, soi):
    """G1–G8 trên vùng R = [x, y, w, h] (toạ độ ảnh đã chuyển vị). None nếu không dò được khe."""
    x0, y0, w, h = R
    d = kh["diem"]
    m = (d[:, 0] >= y0) & (d[:, 0] <= y0 + h) & (d[:, 1] >= x0) & (d[:, 1] <= x0 + w)
    dR = d[m]
    if len(np.unique(dR[:, 0])) < 3:
        return None
    f = {}
    seg = [s for s in doan(dR, soi)]
    f["G1"] = float(max(abs(s[2] - ch["th0"]) for s in seg)) if seg else 0.0
    # QC Claude chính: max nhạy điểm khe lạc (đối chứng lành tới 15–17°) → báo thêm p90 (phụ; README giữ max làm số chính)
    f["G1_p90"] = float(np.percentile([abs(s[2] - ch["th0"]) for s in seg], 90)) if seg else 0.0
    g2 = 0.0
    for i in np.unique(dR[:, 2]):
        q = dR[dR[:, 2] == i]
        if np.ptp(q[:, 0]) >= soi and len(q) >= 5:
            a, b = np.polyfit(q[:, 0], q[:, 1], 1)
            g2 = max(g2, float(np.abs(q[:, 1] - (a * q[:, 0] + b)).max() / max(1, np.ptp(q[:, 0]))))
    f["G2"] = g2
    kh_r = khoang_hang(d, R)
    allg = np.concatenate(list(kh_r.values())) if kh_r else np.array([])
    allg = allg[allg > 0.3 * ch["kc0"]] if len(allg) else allg
    f["G3"] = float(np.percentile(allg, 90) / ch["kc0"]) if len(allg) else np.nan
    f["G6"] = float(np.median(allg) / ch["kc0"]) if len(allg) else np.nan
    mx = np.array([v.max() for v in kh_r.values()]) if kh_r else np.array([])
    f["G5"] = float(mx.std() / mx.mean()) if len(mx) >= 3 and mx.mean() > 0 else np.nan
    rm = kh["rows_mean"]
    day = (rm[dR[:, 0]] - kh["G"][dR[:, 0], dR[:, 1]]) / np.maximum(rm[dR[:, 0]], 1)
    f["G4"] = float(np.median(day) / ch["day0"]) if ch["day0"] and np.isfinite(ch["day0"]) and ch["day0"] != 0 else np.nan
    ys = np.arange(max(0, int(y0)), min(kh["G"].shape[0], int(y0 + h) + 1))
    wid = kh["width"][ys]
    cnt = np.array([((dR[:, 0] == y)).sum() for y in ys], np.float32)
    ky = np.maximum(np.minimum(wid, w) / ch["kc0"], 1)
    f["G7"] = float(np.clip(1 - np.mean(np.minimum(cnt / ky, 1.5)), 0, 1))
    f["G7b"] = float(np.median(wid[wid > 0]) / ch["w0"]) if (wid > 0).any() and ch["w0"] else np.nan
    f["G8"] = float(len(np.unique(dR[:, 2])) / max(1.0, h / soi) / max(ch["mat0"], 1e-6))
    return f


# ---------------------------------------------------------------- một việc (khung × vết)
def mot_viec(arg):
    i, k, lop = arg
    import cv2
    import do_vet_box as D
    key = f"{k['tep'].replace('/', '_').replace('.png', '')}__{k['vet'].replace(':', '_')}"
    fj = OUT / "khung" / f"{key}.json"
    if fj.exists():
        return json.loads(fj.read_text(encoding="utf-8"))
    import zlib
    rng = np.random.default_rng(SEED + zlib.crc32(key.encode()))   # theo key → chạy thử / chạy đủ cho cùng cửa sổ đối chứng
    r = D.chuan_bi(k, OUT)
    if r is None:
        res = {"key": key, "loi": "khong_mask"}
    else:
        im, mk, soi, boxes, _ = r
        G = im.astype(np.float32).mean(2)
        kh = do_khe(G, mk, soi)
        if kh is None:
            res = {"key": key, "loi": "khong_khe_ca_khung"}
        else:
            kh["G"] = G
            bx = [b["box"] for b in boxes]
            ch = chuan_khung(kh, bx, soi)
            xs = np.nonzero(mk.any(0))[0]
            X0, X1 = int(xs.min()), int(xs.max())
            Hh = G.shape[0]
            res = {"key": key, "tep": k["tep"], "vet": k["vet"], "lop": lop, "soi": soi, "chuan": ch,
                   "so_box_moi_lop": {l: sum(1 for b in boxes if b["lop"] == l) for l in sorted({b["lop"] for b in boxes})}, "box": []}
            for b in boxes:
                if b["lop"] != lop or b["vet"] != k["vet"]:
                    continue
                x, y, w, h = b["box"]
                R = [max(X0, x - soi), max(0, y - soi), 0, 0]
                R[2] = min(X1, x + w + soi) - R[0]
                R[3] = min(Hh - 1, y + h + soi) - R[1]
                f = dac_trung(kh, R, ch, soi) if R[2] > 2 and R[3] > 2 else None
                o = {"box": [round(v, 1) for v in b["box"]], "R": [round(v, 1) for v in R], "muc": b["muc"], "f": f}
                # đối chứng: 3 cửa sổ cùng cỡ R, trong khung bao mask, không chạm box nào (nới 0,5 sợi)
                p = 0.5 * soi
                nb = [[q[0] - p, q[1] - p, q[2] + 2 * p, q[3] + 2 * p] for q in bx]
                dc = []
                for _ in range(80):
                    if len(dc) >= N_DC:
                        break
                    ww, hh = min(R[2], X1 - X0), R[3]
                    cx = rng.uniform(X0, max(X0 + 1, X1 - ww))
                    cy = rng.uniform(0, max(1, Hh - hh))
                    W2 = [cx, cy, ww, hh]
                    if any(not (W2[0] + W2[2] < B[0] or B[0] + B[2] < W2[0] or W2[1] + W2[3] < B[1] or B[1] + B[3] < W2[1]) for B in nb):
                        continue
                    g = dac_trung(kh, W2, ch, soi)
                    if g:
                        dc.append(g)
                o["doi_chung"] = dc
                res["box"].append(o)
            # điểm khe trong vùng box (để vẽ tấm kiểm)
            res["diem_khe_R"] = [[int(y), int(x)] for y, x, _ in kh["diem"]
                                 if any(trong(y, x, ob["R"]) for ob in res["box"])][:4000]
            res["anh_chuyen_vi"] = True
    fj.parent.mkdir(parents=True, exist_ok=True)
    fj.write_text(json.dumps(res, ensure_ascii=False), encoding="utf-8")
    print(i, lop, k["tep"][-30:], res.get("loi", "ok"), flush=True)
    return res


# ---------------------------------------------------------------- tổng hợp
def auc(p, n):
    p, n = np.asarray(p, float), np.asarray(n, float)
    p, n = p[np.isfinite(p)], n[np.isfinite(n)]
    if len(p) < 3 or len(n) < 3:
        return None
    return float((p[:, None] > n[None, :]).mean() + 0.5 * (p[:, None] == n[None, :]).mean())


def theo_vet(res):
    V = defaultdict(lambda: {"f": defaultdict(list), "n": defaultdict(list), "lop": None, "muc": None, "khong": 0, "tong": 0})
    for r in res:
        for b in r.get("box", []):
            v = V[(r["vet"], r["lop"])]   # QC: khoá (vết, lớp) — anomaly_id Hydro có thể mang nhiều lớp (37 / 193)
            v["lop"], v["muc"] = r["lop"], b["muc"]
            v["tong"] += 1
            if b["f"] is None:
                v["khong"] += 1
                continue
            for g in GS:
                if b["f"].get(g) is not None and np.isfinite(b["f"][g]):
                    v["f"][g].append(b["f"][g])
            for w in b["doi_chung"]:
                for g in GS:
                    if w.get(g) is not None and np.isfinite(w[g]):
                        v["n"][g].append(w[g])
    out = {}
    for (vid, _l), v in V.items():
        out[f"{vid}|{_l}"] = {"lop": v["lop"], "muc": v["muc"], "box_khong_do": v["khong"], "box": v["tong"],
                    "f": {g: float(np.median(x)) for g, x in v["f"].items()}, "n": {g: float(np.median(x)) for g, x in v["n"].items()}}
    return out


def manh(a, lo, hi):
    """AUC theo chiều mạnh: (chiều, độ mạnh, cận dưới cùng chiều)."""
    return (1, a, lo) if a >= 0.5 else (-1, 1 - a, 1 - hi)


def thong_ke(V, rng):
    ket = {"lop": {}, "cap": {}}
    for lop in LOP:
        L = [v for v in V.values() if v["lop"] == lop]
        if not L:
            continue
        nb = sum(v["box"] for v in L)
        nk = sum(v["box_khong_do"] for v in L)
        s = {"n_vet": len(L), "box": nb, "box_khong_do": nk, "ti_le_khong_do": round(nk / max(1, nb), 3), "mo_ta": {}, "auc_vs_lanh": {}}
        for g in GS:
            x = np.array([v["f"][g] for v in L if g in v["f"]])
            if len(x):
                s["mo_ta"][g] = {q: round(float(np.percentile(x, p)), 3) for q, p in (("min", 0), ("p10", 10), ("trung_vi", 50), ("p90", 90), ("max", 100))} | {"n": len(x)}
            P = [(v["f"][g], v["n"][g]) for v in L if g in v["f"] and g in v["n"]]
            if len(P) < 3:
                continue
            a = auc([p for p, _ in P], [n for _, n in P])
            bs = [b for b in (auc(*zip(*[P[i] for i in rng.integers(len(P), size=len(P))])) for _ in range(2000)) if b is not None]
            if a is None or not bs:
                continue
            lo, hi = float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5))
            ch, m, lo_c = manh(a, lo, hi)
            s["auc_vs_lanh"][g] = {"auc": round(a, 3), "ktc95": [round(lo, 3), round(hi, 3)], "n": len(P),
                                   "chieu": "lớp > lành" if ch > 0 else "lớp < lành",
                                   "ket_luan": "ĐẶC TRƯNG LỚP" if m >= 0.70 and lo_c > 0.60 else "chưa"}
        s["ket_luan"] = ("KHÔNG ĐO ĐƯỢC" if s["ti_le_khong_do"] > 0.30 else
                         "ĐẶC TRƯNG LỚP" if any(v["ket_luan"] == "ĐẶC TRƯNG LỚP" for v in s["auc_vs_lanh"].values()) else "CHƯA TÁCH")
        ket["lop"][lop] = s
    for A, B in combinations(LOP, 2):
        LA = [v for v in V.values() if v["lop"] == A]
        LB = [v for v in V.values() if v["lop"] == B]
        if not LA or not LB:
            continue
        c = {}
        for g in GS:
            pa = [v["f"][g] for v in LA if g in v["f"]]
            pb = [v["f"][g] for v in LB if g in v["f"]]
            a = auc(pa, pb)
            if a is None:
                continue
            bs = []
            for _ in range(2000):
                b = auc([pa[i] for i in rng.integers(len(pa), size=len(pa))], [pb[i] for i in rng.integers(len(pb), size=len(pb))])
                if b is not None:
                    bs.append(b)
            lo, hi = float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5))
            ch, m, lo_c = manh(a, lo, hi)
            c[g] = {"auc": round(a, 3), "ktc95": [round(lo, 3), round(hi, 3)], "n": [len(pa), len(pb)],
                    "chieu": f"{A} > {B}" if ch > 0 else f"{A} < {B}", "tach": m >= 0.75 and lo_c > 0.65}
        ket["cap"][f"{A} ↔ {B}"] = {"g": c, "ket_luan": "TÁCH CẶP" if any(x["tach"] for x in c.values()) else "CHƯA TÁCH"}
    return ket


# ---------------------------------------------------------------- hình
def ve(res, ket):
    import cv2
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import do_vet_box as D
    FIG.mkdir(parents=True, exist_ok=True)
    for lop in LOP:
        L = [(r, b) for r in res if r.get("lop") == lop for b in r.get("box", [])]
        if not L:
            continue
        L = [L[i] for i in np.linspace(0, len(L) - 1, min(20, len(L))).astype(int)]
        f, ax = plt.subplots(4, 5, figsize=(17, 15))
        for a, (r, b) in zip(ax.ravel(), L):
            im = cv2.imread(str(D.HY / r["tep"]))
            im = cv2.cvtColor(np.ascontiguousarray(im.transpose(1, 0, 2)), cv2.COLOR_BGR2RGB)
            x0, y0, w, h = [int(v) for v in b["R"]]
            a.imshow(im[max(0, y0):y0 + h, max(0, x0):x0 + w])
            bx, by, bw, bh = b["box"]
            a.add_patch(plt.Rectangle((bx - x0, by - y0), bw, bh, fill=False, ec="deepskyblue", lw=1.2))
            pts = np.array([p for p in r.get("diem_khe_R", []) if x0 <= p[1] <= x0 + w and y0 <= p[0] <= y0 + h])
            if len(pts):
                a.scatter(pts[:, 1] - x0, pts[:, 0] - y0, s=1, c="red")
            ff = b["f"] or {}
            a.set_title(f"{r['vet']} {b['muc'] or ''}\nG1 {ff.get('G1', np.nan):.0f}° · G2 {ff.get('G2', np.nan):.2f} · G3 {ff.get('G3', np.nan):.2f}", fontsize=8)
            a.set_xticks([]); a.set_yticks([])
        for a in ax.ravel()[len(L):]:
            a.axis("off")
        f.suptitle(f"EXP-070 {lop} — XANH = box chuyên gia · ĐỎ = điểm khe máy dò (cáp đã xoay dọc). Không đỏ = không dò được khe", fontsize=12)
        f.tight_layout()
        f.savefig(FIG / f"tam_kiem_{lop.replace(' ', '_')}.png", dpi=75)
        plt.close(f)
    lops = [l for l in LOP if l in ket["lop"]]
    if lops:
        M = np.full((len(lops), len(GS)), np.nan)
        for i, l in enumerate(lops):
            for j, g in enumerate(GS):
                v = ket["lop"][l]["auc_vs_lanh"].get(g)
                if v:
                    M[i, j] = v["auc"]
        f, ax = plt.subplots(figsize=(10, 3 + 0.4 * len(lops)))
        im = ax.imshow(M, cmap="RdBu_r", vmin=0, vmax=1)
        ax.set_xticks(range(len(GS))); ax.set_xticklabels(GS); ax.set_yticks(range(len(lops))); ax.set_yticklabels(lops)
        for i in range(len(lops)):
            for j in range(len(GS)):
                if np.isfinite(M[i, j]):
                    ax.text(j, i, f"{M[i, j]:.2f}", ha="center", va="center", fontsize=8)
        f.colorbar(im)
        ax.set_title("EXP-070 — AUC lớp ↔ sợi lành (0,5 = không tách; xa 0,5 = tách)", fontsize=10)
        f.tight_layout()
        f.savefig(FIG / "auc.png", dpi=90)
        plt.close(f)


# ---------------------------------------------------------------- chính
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--lop", default=None)
    ap.add_argument("--tat_ca", action="store_true")
    ap.add_argument("--thu", type=int, default=0)
    ap.add_argument("--tien_trinh", type=int, default=4)
    a = ap.parse_args()
    import do_vet_box as D
    lops = LOP if a.tat_ca or not a.lop else [a.lop]
    OUT.mkdir(parents=True, exist_ok=True)
    ds = []
    eda = {"lop": {}, "khung_nhieu_lop": 0}
    tep_lop = defaultdict(set)
    for lop in lops:
        L = D.hydro(lop, np.random.default_rng(SEED))
        ds += [(k, lop) for k in L]
        nbox = sum(1 for k in L for b in k["box_tat_ca"] if b["lop"] == lop and b["vet"] == k["vet"])
        eda["lop"][lop] = {"vet": len({k["vet"] for k in L}), "khung_chon": len(L), "box_trong_khung_chon": nbox,
                           "muc": {m: len({k["vet"] for k in L for b in k["box_tat_ca"] if b["vet"] == k["vet"] and b["muc"] == m}) for m in ("light", "important")}}
        for k in L:
            tep_lop[k["tep"]] |= {b["lop"] for b in k["box_tat_ca"]}
    eda["khung_nhieu_lop"] = sum(1 for s in tep_lop.values() if len(s) > 1)
    eda["khung_khac_nhau"] = len(tep_lop)
    eda["ghi_chu"] = "≤ 3 khung / anomaly_id (seed 20261110); 1 việc = (khung, vết) → đo box của đúng vết đó"
    (OUT / "eda.json").write_text(json.dumps(eda, ensure_ascii=False, indent=1), encoding="utf-8")
    print("EDA:", json.dumps(eda, ensure_ascii=False), flush=True)
    if a.thu:
        idx = np.linspace(0, len(ds) - 1, a.thu).astype(int)
        ds = [ds[i] for i in idx]
    viec = [(i, k, lop) for i, (k, lop) in enumerate(ds)]
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(max_workers=a.tien_trinh) as ex:
        res = list(ex.map(mot_viec, viec, chunksize=1))
    V = theo_vet(res)
    ket = thong_ke(V, np.random.default_rng(SEED))
    ket = {"eda": eda, "so_viec": len(viec), "loi": {e: sum(1 for r in res if r.get("loi") == e) for e in {r.get("loi") for r in res} if e},
           "thu": a.thu} | ket
    tep = OUT / ("ket_qua_thu.json" if a.thu else "ket_qua.json")
    tep.write_text(json.dumps(ket | {"vet": V}, ensure_ascii=False, indent=1, default=str), encoding="utf-8")
    print(json.dumps(ket, ensure_ascii=False, indent=1, default=str))
    if not a.thu:
        ve(res, ket)


if __name__ == "__main__":
    main()
