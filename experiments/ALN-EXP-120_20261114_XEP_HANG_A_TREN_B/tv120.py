"""ALN-EXP-120 v1.0 (QĐ 312, Andy Tin #1590 "duyệt EXP-120") — xếp 7 box hiện trước trên cấu hình B: điểm RF ↔ điểm A / A₁.
CPU, 0 USD, không GPT, không train detector. Dùng lại box RF + đặc trưng nhóm A + cache của EXP-106 (`xh106.nap_bo`).

    python experiments/ALN-EXP-120_20261114_XEP_HANG_A_TREN_B/tv120.py

Kho box mỗi ảnh = box RF sau NMS IoU 0,5 theo điểm RF (cố định, như B). Xếp hạng chỉ đổi THỨ TỰ: truy_vet_anh(iom None — không NMS lại,
gate None, gộp dài tắt, lọc tâm trong dải cáp) với điểm mới → top-k. Hạng vết = hạng box đúng TỐT NHẤT (IoU ≥ 0,3) trong danh sách
đã lọc dải cáp. Phần thuần (ghep_1_1 · nhan_a1 · thu_tu) có test: tests/test_exp120.py.
"""
import json
import sys
from collections import Counter
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "src"))
for _g in ("ALN-EXP-104_*", "ALN-EXP-106_*"):
    sys.path.insert(0, str(next((ROOT / "experiments").glob(_g))))
RUNS = ROOT / "runs" / "ALN-EXP-120"
KS = (7, 10, 15, 30)
B_RF_PILOT = {"R": 0.5263, "thao_tac_anh": 6.043}           # EXP-119 B (k 7)
NH = [(1, 7, "1–7"), (8, 15, "8–15"), (16, 30, "16–30"), (31, 50, "31–50"), (51, 10 ** 9, "> 50")]


# ============================================================ phần thuần
def _iou(a, b):
    ix = max(0.0, min(a[0] + a[2], b[0] + b[2]) - max(a[0], b[0]))
    iy = max(0.0, min(a[1] + a[3], b[1] + b[3]) - max(a[1], b[1]))
    u = a[2] * a[3] + b[2] * b[3] - ix * iy
    return ix * iy / u if u > 0 else 0.0


def ghep_1_1(boxes, vets, thr=0.3):
    """Ghép 1–1 toàn ảnh (như score._assign, FID-005 §3.2): W = N + IoU nếu IoU ≥ thr, ngược lại 0; N = min(P, G) + 1 →
    nhiều cặp hợp lệ nhất trước, cùng số cặp thì tổng IoU lớn hơn. → {chỉ số box: chỉ số vết}."""
    from scipy.optimize import linear_sum_assignment
    if not boxes or not vets:
        return {}
    M = np.array([[_iou(b, v) for v in vets] for b in boxes])
    N = min(len(boxes), len(vets)) + 1
    W = np.where(M >= thr - 1e-9, N + M, 0.0)
    r, c = linear_sum_assignment(-W)
    return {int(i): int(j) for i, j in zip(r, c) if W[i, j] > 0}


def nhan_a1(boxes, vets, thr=0.3):
    """A₁: box ghép 1–1 → 1 · box IoU ≥ thr với vết nhưng không được ghép → None (UNCERTAIN) · còn lại → 0."""
    g = ghep_1_1(boxes, vets, thr)
    out = []
    for i, b in enumerate(boxes):
        if i in g:
            out.append(1)
        elif any(_iou(b, v) >= thr for v in vets):
            out.append(None)
        else:
            out.append(0)
    return out


def thu_tu(ids, diem):
    """Sắp giảm theo điểm; hoà phá theo id (bất biến thứ tự đầu vào)."""
    return sorted(ids, key=lambda i: (-diem[i], i))


def nhom_hang(h):
    return "không có box" if h is None else next(t for a, b, t in NH if a <= h <= b)


# ============================================================ phần chạy
def _nap(p, ten):
    import importlib.util
    sp = importlib.util.spec_from_file_location(ten, p)
    m = importlib.util.module_from_spec(sp)
    sys.path.insert(0, str(Path(p).parent))
    sys.modules[ten] = m
    sp.loader.exec_module(m)
    return m


def gan_nhan(D, refs, them_audit):
    """Thêm nhãn A / A₁ (thước gốc) + A_cl / A1_cl (thước + audit) vào D['hang'] (theo từng seed × ảnh)."""
    by = {}
    for i, r in enumerate(D["hang"]):
        by.setdefault((r["seed"], r["ma"]), []).append(i)
    for (s, m), idx in by.items():
        boxes = [D["hang"][i]["box"] for i in idx]
        for tt, vets in (("", [x["box"] for x in refs[m]]), ("_cl", [x["box"] for x in refs[m]] + [list(b) for b in them_audit.get(m, [])])):
            a1 = nhan_a1(boxes, vets)
            for i, y1 in zip(idx, a1):
                r = D["hang"][i]
                ya = int(any(_iou(r["box"], v) >= 0.3 for v in vets))
                r["yA" + tt] = ya if (ya or r["hoc"]) else None              # box chỉ trong bat_dinh → UNCERTAIN
                r["yA1" + tt] = y1 if (y1 is not None and (y1 or r["hoc"])) else None


def diem_lovo(D, nhan, video_of_row):
    """Logistic A (StandardScaler + LR C = 1) bỏ-1-video → điểm OOF mỗi box + hệ số mỗi lượt + đếm nhãn."""
    import xh106 as X6
    from sklearn.linear_model import LogisticRegression
    from sklearn.pipeline import make_pipeline
    from sklearn.preprocessing import StandardScaler
    H = D["hang"]
    X = np.array([[r[k] for k in X6.DA] for r in H], dtype=float)
    n_nan = int(np.isnan(X).sum())
    X = np.nan_to_num(X, nan=0.0)
    vids = sorted(set(video_of_row))
    diem, luot = {}, []
    for v in vids:
        te = [i for i, x in enumerate(video_of_row) if x == v]
        tr = [i for i, x in enumerate(video_of_row) if x != v and H[i][nhan] is not None]
        y = np.array([H[i][nhan] for i in tr])
        md = make_pipeline(StandardScaler(), LogisticRegression(C=1.0, max_iter=3000)).fit(X[tr], y)
        for i, p in zip(te, md.predict_proba(X[te])[:, 1]):
            diem[H[i]["id"]] = float(p)
        lr = md[-1]
        luot.append({"video_giu": v, "duong": int(y.sum()), "am": int((y == 0).sum()),
                     "uncertain": int(sum(1 for i, x in enumerate(video_of_row) if x != v and H[i][nhan] is None)),
                     "he_so": dict(zip(X6.DA, [round(float(c), 3) for c in lr.coef_[0]])), "intercept": round(float(lr.intercept_[0]), 3),
                     "hoi_tu": bool(lr.n_iter_[0] < 3000)})
    return diem, luot, n_nan


def diem_full(Dp, Dq, nhan):
    """Q4: học cả pilot, chấm Q4 một lần."""
    import xh106 as X6
    from sklearn.linear_model import LogisticRegression
    from sklearn.pipeline import make_pipeline
    from sklearn.preprocessing import StandardScaler
    tr = [r for r in Dp["hang"] if r[nhan] is not None]
    md = make_pipeline(StandardScaler(), LogisticRegression(C=1.0, max_iter=3000)).fit(
        np.nan_to_num(np.array([[r[k] for k in X6.DA] for r in tr], dtype=float)), np.array([r[nhan] for r in tr]))
    Xq = np.nan_to_num(np.array([[r[k] for k in X6.DA] for r in Dq["hang"]], dtype=float))
    return {r["id"]: float(p) for r, p in zip(Dq["hang"], md.predict_proba(Xq)[:, 1])}


def danh_gia(G6, X82, score, tv, D, refs_dung, diem_bo, k):
    """→ {bộ: {seed: {ảnh: Counter}}} chấm top-k (cấu hình B) + hạng vết đúng tốt nhất."""
    res, hang = {b: {s: {} for s in D["seeds"]} for b in diem_bo}, {b: [] for b in diem_bo}
    by = {}
    for r in D["hang"]:
        by.setdefault((r["seed"], r["ma"]), []).append(r)
    for (s, m), rs in by.items():
        mk = D["masks"][m]
        for b, diem in diem_bo.items():
            rf2 = [{"id": r["id"], "box": list(r["box"]), "score": diem[r["id"]]} for r in rs]
            t = G6.truy_vet_anh([], rf2, {"gate": None, "iom": None, "top_k": k}, mask=mk, khe_px=None, nms="iou", u2="iou")
            ub = [f["final_xywh"] for f in t["final"]]
            c, _ = X82.cham(ub, refs_dung[m], D["bd"][m], D["no"], score, tv, 0.3)
            c["box"] = len(ub)
            res[b][s][m] = c
            if k == 7:                                                         # hạng: danh sách đã lọc dải cáp, sắp theo điểm bộ
                ds = [r for r in thu_tu([r["id"] for r in rs], diem)]
                rid = {r["id"]: r for r in rs}
                ds = [rid[i]["box"] for i in ds if mk is None or _tam(rid[i]["box"], mk)]
                for v in refs_dung[m]:
                    h = next((j + 1 for j, bx in enumerate(ds) if _iou(bx, v["box"]) >= 0.3), None)
                    hang[b].append({"seed": s, "ma": m, "vet": v["id"], "hang": h})
    return res, hang


def _tam(b, mk):
    y, x = int(round(b[1] + b[3] / 2)), int(round(b[0] + b[2] / 2))
    return 0 <= y < mk.shape[0] and 0 <= x < mk.shape[1] and bool(mk[y, x])


def bootstrap(res, b0, b1, video_of, seeds, key, n=2000, seed=20261114):
    """KTC 95 % của (b1 − b0) theo `key` / ảnh, lấy mẫu lại theo video."""
    vids = sorted(set(video_of.values()))
    rng = np.random.default_rng(seed)
    per = {v: [a for a, x in video_of.items() if x == v] for v in vids}

    def gia(bo, anh):
        tb = np.mean([sum(res[bo][s][a].get(key, 0) for a in anh) for s in seeds])
        return tb / max(len(anh), 1)
    out = []
    for _ in range(n):
        anh = [a for v in rng.choice(vids, len(vids)) for a in per[v]]
        out.append(gia(b1, anh) - gia(b0, anh))
    return [round(float(np.percentile(out, 2.5)), 3), round(float(np.percentile(out, 97.5)), 3)]


def main():
    import tv104 as T
    import xh106 as X6
    X82 = T._nap(next((ROOT / "experiments").glob("ALN-EXP-082_*/gop_moi.py")), "x082")
    G6 = X82._mod("ALN-EXP-046_*/g.py", "g046")
    from autoline import score
    from autoline import tim_vung as tv
    cf, cf_sha = G6._cau_hinh()
    assert cf["rf"]["nms"] == "iou" and cf["rf"]["gate"] is None and cf["gop_vet_dai"].get("bat") is False, "stage1_nhap.yaml không phải B (QĐ 311)"
    bang = G6._bang_soi(cf)          # bảng sợi (EXP-044, khoá sha) — chỉ để tính bề rộng sợi cho đặc trưng; gộp dài vẫn tắt
    them = G6._them_audit()
    out = {"cau_hinh_sha": cf_sha, "dac_trung": list(X6.DA)}
    D = {}
    for tap in ("pilot", "q4"):
        D[tap] = X6.nap_bo(G6, None, tv, cf, bang, tap)
        refs_cl = {m: D[tap]["refs"][m] + [{"id": f"AUD{i}", "box": list(b)} for i, b in enumerate(them.get(tap, {}).get(m, []))] for m in D[tap]["refs"]}
        D[tap]["refs_cl"] = refs_cl
        gan_nhan(D[tap], D[tap]["refs"], them.get(tap, {}))
    # điểm
    Hp = D["pilot"]["hang"]
    vid_p = [r["video"] for r in Hp]
    bo_p = {"B-RF": {r["id"]: r["rf"] for r in Hp}}
    luot = {}
    for ten, nhan in (("B-A", "yA"), ("B-A1", "yA1"), ("B-Acl", "yA_cl"), ("B-A1cl", "yA1_cl")):
        bo_p[ten], luot[ten], n_nan = diem_lovo(D["pilot"], nhan, vid_p)
    out["nan_thay_0"] = n_nan
    out["luot"] = luot
    Hq = D["q4"]["hang"]
    bo_q = {"B-RF": {r["id"]: r["rf"] for r in Hq}}
    for ten, nhan in (("B-A", "yA"), ("B-A1", "yA1"), ("B-Acl", "yA_cl"), ("B-A1cl", "yA1_cl")):
        bo_q[ten] = diem_full(D["pilot"], D["q4"], nhan)
    # đếm nhãn
    out["dem_nhan_pilot"] = {n: dict(Counter(str(r[n]) for r in Hp)) for n in ("yA", "yA1", "yA_cl", "yA1_cl")}
    # chấm
    thuoc = {"goc": ("refs", ("B-RF", "B-A", "B-A1")), "audit": ("refs_cl", ("B-RF", "B-Acl", "B-A1cl"))}
    for tap, bo in (("pilot", bo_p), ("q4", bo_q)):
        Dt = D[tap]
        anh = [a["ma"] for a in Dt["anh"]]
        video_of = {a["ma"]: a["video"] for a in Dt["anh"]}
        out[tap] = {}
        for tt, (rk, ten_bo) in thuoc.items():
            out[tap][tt] = {}
            for k in KS:
                res, hang = danh_gia(G6, X82, score, tv, Dt, Dt[rk], {b: bo[b] for b in ten_bo}, k)
                out[tap][tt][f"k{k}"] = {b: T.chi_so(res[b], anh, Dt["seeds"]) for b in ten_bo}
                if k == 7:
                    out[tap][tt]["hang"] = {b: {"n": len(h), **{t: round(sum(nhom_hang(x["hang"]) == t for x in h) / max(len(h), 1), 3)
                                                              for t in [t for _, _, t in NH] + ["không có box"]}} for b, h in hang.items()}
                    out[tap][tt]["ktc_xoa"] = {b: bootstrap(res, "B-RF", b, video_of, Dt["seeds"], "xoa") for b in ten_bo[1:]}
                    out[tap][tt]["ktc_TP"] = {b: bootstrap(res, "B-RF", b, video_of, Dt["seeds"], "TP") for b in ten_bo[1:]}
                    out[tap][tt]["theo_video"] = {b: {v: T.chi_so({s: {a: res[b][s][a] for a in anh if video_of[a] == v} for s in Dt["seeds"]},
                                                                  [a for a in anh if video_of[a] == v], Dt["seeds"])["xoa_anh"]
                                                      for v in sorted(set(video_of.values()))} for b in ten_bo}
                    trung = []
                    for (s, m) in {(r["seed"], r["ma"]) for r in Dt["hang"]}:
                        ids = [r["id"] for r in Dt["hang"] if r["seed"] == s and r["ma"] == m]
                        a0, a1 = set(thu_tu(ids, bo["B-RF"])[:7]), set(thu_tu(ids, bo[ten_bo[1]])[:7])
                        trung.append(len(a0 & a1) / max(len(a0), 1))
                    out[tap][tt]["trung_top7_RF_A"] = round(float(np.mean(trung)), 3)
            print(tap, tt, {b: {x: out[tap][tt]["k7"][b][x] for x in ("R", "P", "xoa_anh", "ve_them_anh", "thao_tac_anh")} for b in ten_bo}, flush=True)
    b0 = out["pilot"]["goc"]["k7"]["B-RF"]
    print("kiểm B-RF pilot:", b0["R"], b0["thao_tac_anh"], "(EXP-119: 0,5263 · 6,043)", flush=True)
    assert abs(b0["R"] - B_RF_PILOT["R"]) <= 0.005 and abs(b0["thao_tac_anh"] - B_RF_PILOT["thao_tac_anh"]) <= 0.02, "B-RF lệch EXP-119 — dừng"
    # kết luận (thước gốc, pilot bỏ-1-video)
    kl = {}
    for b in ("B-A", "B-A1"):
        x = out["pilot"]["goc"]["k7"][b]
        giam = 1 - x["xoa_anh"] / b0["xoa_anh"]
        dR = x["R"] - b0["R"]
        dat = giam >= 0.25 and dR >= -0.02 - 1e-9 and x["ve_them_anh"] <= b0["ve_them_anh"] + 1e-9
        mot_phan = (x["P"] > b0["P"]) and not dat
        kl[b] = {"giam_xoa": round(giam, 3), "dR": round(dR, 4), "dP": round(x["P"] - b0["P"], 4),
                 "ket_luan": "ĐẠT" if dat else ("MỘT PHẦN" if mot_phan else "KHÔNG ĐẠT")}
    out["ket_luan"] = kl
    print("KẾT LUẬN:", kl, flush=True)
    RUNS.mkdir(parents=True, exist_ok=True)
    (HERE / "ket_qua.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    # bảng theo box (pilot)
    import csv
    with open(RUNS / "box.csv", "w", newline="", encoding="utf-8-sig") as fh:
        w = csv.writer(fh)
        w.writerow(["id", "anh", "video", "seed", "rf", *X6.DA, "yA", "yA1", "yA_cl", "yA1_cl", "diem_A", "diem_A1"])
        for r in Hp:
            w.writerow([r["id"], r["ma"], r["video"], r["seed"], r["rf"], *[r[k] for k in X6.DA], r["yA"], r["yA1"], r["yA_cl"], r["yA1_cl"],
                        bo_p["B-A"][r["id"]], bo_p["B-A1"][r["id"]]])


if __name__ == "__main__":
    main()
