"""ALN-EXP-011 — đo dịch chuyển dọc cáp giữa các khung LineVue (README v0.2 APPROVED §3), CPU, chỉ đọc data/raw.
  python experiments/ALN-EXP-011_20261029_LV_TRUNG_NOI_DUNG/dich_chuyen.py --config experiments/ALN-EXP-011_20261029_LV_TRUNG_NOI_DUNG/config.yaml [--limit N]
Phương pháp: (1) che điểm ảnh đứng yên theo thời gian từng video (độ lệch tuyệt đối trung vị giữa khung liền nhau < ngưỡng);
(2) tương quan pha (cv2.phaseCorrelate, cửa sổ Hanning) trên ảnh xám thu nhỏ, điểm bị che thay bằng trung bình phần động;
(3) trục cáp = hướng dịch trung vị của video; cộng dồn dịch dọc trục; khung bị đánh dấu trùng khi đoạn của nó đã được khung giữ phủ ≥ X.
Ghép thất bại (đỉnh < ngưỡng) hoặc cách > 30 khung → bắt đầu chuỗi mới, khung được GIỮ (nghi ngờ thì giữ).
Ảnh kiểm mắt T5 là ảnh khách → ghi ngoài git: runs/ALN-EXP-011/kiem_mat/ (NFR-002)."""
import argparse
import csv
import importlib.util
import json
import re
from collections import Counter, defaultdict
from pathlib import Path

import cv2
import numpy as np
import yaml

EXP = Path(__file__).resolve().parent
ROOT = EXP.parents[1]
_s = importlib.util.spec_from_file_location("eda0", next((ROOT / "experiments").glob("ALN-EXP-000_*")) / "eda0.py")
E0 = importlib.util.module_from_spec(_s)
_s.loader.exec_module(E0)
HY_NAME = re.compile(r"(C\d+_[AB]\d+)_frame_(\d+)\.png$")


def doc_xam(p, cut=None):
    img = cv2.imdecode(np.frombuffer(Path(p).read_bytes(), np.uint8), cv2.IMREAD_COLOR)
    if cut is not None:
        img = img[:cut]
    return cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)


def thu(g, k):
    return cv2.resize(g, None, fx=k, fy=k, interpolation=cv2.INTER_AREA).astype(np.float32)


def mat_na(paths, k, nguong, n_max, rng, cut=None):
    """1 = điểm động (dùng để ghép), 0 = đứng yên (che). Ước trên tối đa n_max cặp liền nhau."""
    idx = np.arange(len(paths) - 1)
    if len(idx) > n_max:
        idx = np.sort(rng.choice(idx, n_max, replace=False))
    d = [np.abs(thu(doc_xam(paths[i], cut), k) - thu(doc_xam(paths[i + 1], cut), k)) for i in idx]
    return (np.median(d, axis=0) >= nguong).astype(np.float32) if d else None


def ghep(a, b, m):
    """-> (dx, dy, dinh) trên ảnh thu nhỏ; phần bị che thay bằng trung bình phần động để không tạo cạnh giả."""
    if m is None or m.sum() < 0.05 * m.size:
        return 0.0, 0.0, 0.0
    a2, b2 = a.copy(), b.copy()
    a2[m == 0], b2[m == 0] = a[m == 1].mean(), b[m == 1].mean()
    win = cv2.createHanningWindow((a.shape[1], a.shape[0]), cv2.CV_32F)
    (dx, dy), r = cv2.phaseCorrelate(a2, b2, win)
    return dx, dy, r


def do_cap(pairs, k, masks, thr, cut_of=lambda v: None):
    """pairs: [(video, nhom, fa, fb, pa, pb)] -> list dict, dịch đã nhân về độ phân giải gốc."""
    out, cache = [], {}

    def g(p, v):
        if p not in cache:
            cache.clear() if len(cache) > 64 else None
            full = doc_xam(p, cut_of(v))
            cache[p] = (thu(full, k), E0.dhash(full))
        return cache[p]
    for v, nhom, fa, fb, pa, pb in pairs:
        (a, ha), (b, hb) = g(pa, v), g(pb, v)
        dx, dy, r = ghep(a, b, masks.get(v))
        out.append({"video": v, "nhom": nhom, "khung_a": fa, "khung_b": fb, "cach": fb - fa, "dx": dx / k, "dy": dy / k, "dinh": r,
                    "dhash": bin(ha ^ hb).count("1"), "ghep_duoc": r >= thr, "a": str(pa), "b": str(pb), "W": a.shape[1] / k, "H": a.shape[0] / k})
    return out


def truc(rows):
    """Trục cáp từng video = hướng dịch trung vị (theo |dx| vs |dy|) trên cặp ghép được; dọc = thành phần dọc trục, dấu theo hướng chạy."""
    by = defaultdict(list)
    for r in rows:
        if r["ghep_duoc"]:
            by[r["video"]].append(r)
    ax = {}
    for v, rs in by.items():
        x = np.median([abs(r["dx"]) for r in rs])
        y = np.median([abs(r["dy"]) for r in rs])
        a = "x" if x >= y else "y"
        s = np.sign(np.median([r["d" + a] for r in rs])) or 1.0
        ax[v] = (a, s)
    for r in rows:
        a, s = ax.get(r["video"], ("x", 1.0))
        r["truc"], r["doc"], r["L"] = a, s * r["d" + a], r["W"] if a == "x" else r["H"]
    return rows


# ------------------------------------------------------------------ dữ liệu
def linevue(cfg, rng, limit):
    rows, _ = E0.linevue_index(ROOT / cfg["data"]["linevue"])
    by = defaultdict(list)
    for r in rows:
        if r["video"] != "old_defect_folder":
            by[(r["video"], r["co"])].append(r)
    pairs = []
    for (v, co), rs in sorted(by.items()):
        rs.sort(key=lambda r: (r["frame"], r["path"].name))
        for x, y in zip(rs, rs[1:]):
            if 0 < y["frame"] - x["frame"] <= cfg["T2"]["cach_toi_da"]:
                pairs.append((v, co, x["frame"], y["frame"], x["path"], y["path"]))
    if limit:
        pairs = [pairs[i] for i in sorted(rng.choice(len(pairs), min(limit, len(pairs)), replace=False))]
    seq = {v: [x["path"] for x in sorted((r for (vv, _), rr in by.items() if vv == v for r in rr), key=lambda r: r["frame"])] for v in {k[0] for k in by}}
    return pairs, seq


def hydro(cfg, rng, limit):
    root = ROOT / cfg["data"]["hydro"]
    by = defaultdict(list)
    for p in sorted(root.glob("Cable_*/images/*/*.png")):
        m = HY_NAME.search(p.name)
        by[m.group(1)].append((int(m.group(2)), p))
    cand = []
    for v, fs in by.items():
        fs.sort()
        cand += [(v, "hydro", a, b, pa, pb) for (a, pa), (b, pb) in zip(fs, fs[1:]) if b - a == cfg["T1"]["cach_khung"]]
    n = min(limit or cfg["T1"]["so_cap"], len(cand))
    pairs = [cand[i] for i in sorted(rng.choice(len(cand), n, replace=False))]
    cut = {}
    for v in {p[0] for p in pairs}:
        cs = [E0.mask_green(cv2.imdecode(np.frombuffer(p.read_bytes(), np.uint8), cv2.IMREAD_COLOR)).shape[0] for _, p in by[v][::max(1, len(by[v]) // 10)]]
        cut[v] = min(cs)
    return pairs, {v: [p for _, p in sorted(by[v])] for v in cut}, cut


# ------------------------------------------------------------------ chỉ tiêu
def ti_le(xs):
    return round(sum(xs) / len(xs), 4) if xs else None


def bo_ba(rows, cfg, k, masks):
    """T3: bộ ba liền nhau a→b→c cùng video + nhóm, cả 2 cặp ghép được; đo thêm a→c."""
    by = defaultdict(list)
    for r in rows:
        by[(r["video"], r["nhom"])].append(r)
    out = []
    for key, rs in by.items():
        rs.sort(key=lambda r: r["khung_a"])
        for p, q in zip(rs, rs[1:]):
            if p["khung_b"] != q["khung_a"] or not (p["ghep_duoc"] and q["ghep_duoc"]):
                continue
            a, c = thu(doc_xam(p["a"]), k), thu(doc_xam(q["b"]), k)
            dx, dy, rr = ghep(a, c, masks.get(key[0]))
            d_ac = (dx if p["truc"] == "x" else dy) / k * np.sign(p["doc"] / (p["dx"] if p["truc"] == "x" else p["dy"]) if (p["dx"] if p["truc"] == "x" else p["dy"]) else 1)
            tong = p["doc"] + q["doc"]
            sai = abs(d_ac - tong) / max(abs(d_ac), 1.0)
            out.append({"video": key[0], "nhom": key[1], "a": p["khung_a"], "b": p["khung_b"], "c": q["khung_b"], "doc_ab": p["doc"], "doc_bc": q["doc"],
                        "doc_ac": d_ac, "dinh_ac": rr, "ghep_ac": rr >= cfg["dinh_toi_thieu"], "sai_lech": sai,
                        "dat": rr >= cfg["dinh_toi_thieu"] and sai <= cfg["T3"]["sai_lech_toi_da"]})
    return out


def giam_khung(rows, seq_n, X):
    """T6: chuỗi theo video + nhóm; mỗi chuỗi một trục toạ độ; ghép thất bại → chuỗi mới, khung giữ."""
    by = defaultdict(list)
    for r in rows:
        by[(r["video"], r["nhom"])].append(r)
    res, cap_trung = {}, []
    for key, rs in sorted(by.items()):
        rs.sort(key=lambda r: r["khung_a"])
        giu, bo, kept, pos = [rs[0]["khung_a"]], [], [], 0.0
        L = rs[0]["L"]
        kept = [(0.0, rs[0]["khung_a"])]
        for r in rs:
            if not r["ghep_duoc"]:
                pos, kept = 0.0, [(0.0, r["khung_b"])]
                giu.append(r["khung_b"])
                continue
            pos += r["doc"]
            lo, hi = pos, pos + L
            cov = np.zeros(1000)
            xs = np.linspace(lo, hi, 1000)
            best, bv = None, 0.0
            for p0, f in kept:
                m = (xs >= p0) & (xs <= p0 + L)
                cov = np.maximum(cov, m)
                if m.mean() > bv:
                    best, bv = f, m.mean()
            if cov.mean() >= X:
                bo.append(r["khung_b"])
                cap_trung.append({"video": key[0], "nhom": key[1], "giu": best, "bo": r["khung_b"], "phu": round(float(cov.mean()), 3)})
            else:
                giu.append(r["khung_b"])
                kept.append((pos, r["khung_b"]))
        res[f"{key[0]}|{key[1]}"] = {"khung": len(giu) + len(bo), "giu": len(giu), "bo": len(bo)}
    return res, cap_trung


def anh_cap(pa, pb, nhan, out):
    a = cv2.imdecode(np.frombuffer(Path(pa).read_bytes(), np.uint8), cv2.IMREAD_COLOR)
    b = cv2.imdecode(np.frombuffer(Path(pb).read_bytes(), np.uint8), cv2.IMREAD_COLOR)
    h = 360
    a, b = [cv2.resize(x, (int(x.shape[1] * h / x.shape[0]), h)) for x in (a, b)]
    im = np.hstack([a, np.full((h, 12, 3), 255, np.uint8), b])
    cv2.putText(im, nhan, (8, 24), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 255), 2)
    out.parent.mkdir(parents=True, exist_ok=True)
    cv2.imencode(".jpg", im)[1].tofile(str(out))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", required=True)
    ap.add_argument("--limit", type=int, default=0)
    args = ap.parse_args()
    cfg = yaml.safe_load(Path(args.config).read_text(encoding="utf-8"))
    rng = np.random.default_rng(cfg["seed"])
    k, thr = cfg["thu_nho"], cfg["dinh_toi_thieu"]
    dry = args.limit > 0
    res = ROOT / "runs/ALN-EXP-011" / ("dry" if dry else "") if dry else EXP / "results"
    km = ROOT / "runs/ALN-EXP-011" / ("dry/kiem_mat" if dry else "kiem_mat")
    res.mkdir(parents=True, exist_ok=True)
    kq = {}

    # T1 Hydro
    hp, hseq, cut = hydro(cfg, rng, args.limit)
    hm = {v: mat_na(s, k, cfg["che"]["nguong_dong_bat_dong"], cfg["che"]["so_khung_toi_da_uoc"], rng, cut[v]) for v, s in hseq.items()}
    hr = truc(do_cap(hp, k, hm, thr, cut_of=lambda v: cut[v]))
    ok = [r for r in hr if r["ghep_duoc"]]
    med = float(np.median([abs(r["doc"]) for r in ok])) if ok else None
    lo, hi = cfg["T1"]["dich_khoang_px"]
    t1 = {"cap": len(hr), "ghep_duoc": ti_le([r["ghep_duoc"] for r in hr]), "dich_doc_trung_vi_px": med,
          "dat": bool(med is not None and lo <= med <= hi and ti_le([r["ghep_duoc"] for r in hr]) >= cfg["T1"]["ti_le_ghep_toi_thieu"])}
    kq["T1"] = t1
    print("T1", t1, flush=True)

    # LineVue
    lp, lseq = linevue(cfg, rng, args.limit)
    lm = {v: mat_na(s, k, cfg["che"]["nguong_dong_bat_dong"], cfg["che"]["so_khung_toi_da_uoc"], rng) for v, s in lseq.items()}
    lr = truc(do_cap(lp, k, lm, thr))
    kq["T2"] = {"cap": len(lr), "ti_le": ti_le([r["ghep_duoc"] for r in lr]),
                "anomaly": ti_le([r["ghep_duoc"] for r in lr if r["nhom"] == "anomaly"]), "good": ti_le([r["ghep_duoc"] for r in lr if r["nhom"] == "good"]),
                "theo_video": {v: ti_le([r["ghep_duoc"] for r in lr if r["video"] == v]) for v in sorted({r["video"] for r in lr})}}
    kq["T2"]["dat"] = (kq["T2"]["ti_le"] or 0) >= cfg["T2"]["ti_le_ghep_toi_thieu"]
    b3 = bo_ba(lr, cfg, k, lm)
    kq["T3"] = {"bo_ba": len(b3), "ti_le_dat": ti_le([b["dat"] for b in b3])}
    kq["T3"]["dat"] = (kq["T3"]["ti_le_dat"] or 0) >= cfg["T3"]["ti_le_toi_thieu"]
    t4 = [r for r in lr if r["ghep_duoc"]]
    bam = [abs(r["doc"]) < cfg["T4"]["dx_gan_0_px"] and r["dhash"] > cfg["T4"]["dhash_khac"] for r in t4]
    kq["T4"] = {"cap_ghep_duoc": len(t4), "ti_le_nghi_bam": ti_le(bam), "dat": (ti_le(bam) or 0) <= cfg["T4"]["ti_le_toi_da"]}
    kq["T6"] = {}
    trung_80 = []
    for X in cfg["T6"]["phu_X"]:
        g, ct = giam_khung(lr, None, X)
        tong = Counter()
        for key, x in g.items():
            tong[key.split("|")[1] + "_khung"] += x["khung"]
            tong[key.split("|")[1] + "_bo"] += x["bo"]
        kq["T6"][f"X={X:.2f}"] = {"tong": dict(tong), "theo_video_nhom": g}
        if X == min(cfg["T6"]["phu_X"]):
            trung_80 = ct
    print("T2", {k_: kq["T2"][k_] for k_ in ("cap", "ti_le", "anomaly", "good", "dat")}, "T3", kq["T3"], "T4", kq["T4"], flush=True)

    # T5 ảnh kiểm mắt (ngoài git) + bảng Andy điền
    rr = np.random.default_rng(cfg["seed"] + 5)
    path_of = {(r["video"], r["nhom"], r["khung_b"]): r["b"] for r in lr} | {(r["video"], r["nhom"], r["khung_a"]): r["a"] for r in lr}
    chon_t = [trung_80[i] for i in rr.choice(len(trung_80), min(cfg["T5"]["so_trung"], len(trung_80)), replace=False)] if trung_80 else []
    bo_set = {(c["video"], c["nhom"], c["bo"]) for c in trung_80}
    khong = [r for r in lr if r["ghep_duoc"] and (r["video"], r["nhom"], r["khung_b"]) not in bo_set]
    chon_k = [khong[i] for i in rr.choice(len(khong), min(cfg["T5"]["so_khong_trung"], len(khong)), replace=False)] if khong else []
    mau = [("trung", path_of[(c["video"], c["nhom"], c["giu"])], path_of[(c["video"], c["nhom"], c["bo"])], c["phu"]) for c in chon_t] + \
          [("khong_trung", r["a"], r["b"], None) for r in chon_k]
    rr.shuffle(mau)
    with open(res / "kiem_mat.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["ma", "may_noi", "phu", "andy_cung_doan_cap (C / K)"])
        for i, (loai, a, b, phu) in enumerate(mau, 1):
            anh_cap(a, b, f"K{i:02d}", km / f"K{i:02d}.jpg")
            w.writerow([f"K{i:02d}", loai, phu, ""])
    (km / "_nguon.json").write_text(json.dumps([{"ma": f"K{i:02d}", "a": a, "b": b} for i, (_, a, b, _) in enumerate(mau, 1)], ensure_ascii=False, indent=1), encoding="utf-8")
    kq["T5"] = {"so_cap": len(mau), "trung": len(chon_t), "khong_trung": len(chon_k), "trang_thai": "CHỜ ANDY chấm (runs/ALN-EXP-011/kiem_mat)"}

    keys = ["video", "nhom", "khung_a", "khung_b", "cach", "dx", "dy", "doc", "truc", "dinh", "dhash", "ghep_duoc"]
    for name, rows in (("cap_dich_chuyen.csv", lr), ("hydro_t1.csv", hr)):
        with open(res / name, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, keys, extrasaction="ignore")
            w.writeheader()
            w.writerows({**r, **{x: round(r[x], 3) for x in ("dx", "dy", "doc", "dinh")}} for r in rows)
    with open(res / "bo_ba.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, list(b3[0]) if b3 else ["video"])
        w.writeheader()
        w.writerows(b3)
    (res / "giam_khung.json").write_text(json.dumps(kq["T6"], ensure_ascii=False, indent=1), encoding="utf-8")
    (res / "tong_hop.json").write_text(json.dumps({k_: v for k_, v in kq.items() if k_ != "T6"} | {"T6_tong": {x: kq["T6"][x]["tong"] for x in kq["T6"]}},
                                                  ensure_ascii=False, indent=1, default=float), encoding="utf-8")
    print("T6", {x: kq["T6"][x]["tong"] for x in kq["T6"]}, "T5", kq["T5"], flush=True)


if __name__ == "__main__":
    main()
