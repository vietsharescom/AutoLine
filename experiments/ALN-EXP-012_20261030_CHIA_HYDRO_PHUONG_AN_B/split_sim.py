"""ALN-EXP-012 — bo kiem ro + mo phong chia Hydro phuong an B (README v1.0 APPROVED, QD 31). Chi doc data/raw; khong model; khong khoa phep chia.
Phan A phan tang · B khung sach · C vung dem · D gan trung · E dai xanh · F toan ven · G do lai dieu kien anh (CA-007).
Thu kho: --limit-groups 20 (ghi runs/ALN-EXP-012/dry/, khong tinh). Chinh thuc: ghi results/."""
import argparse
import collections
import csv
import hashlib
import json
import random
import re
import statistics as st
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

import cv2
import numpy as np
import yaml

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "src"))
from autoline.leak_guard import sha256_bytes, sha256_file  # noqa: E402

NAME = re.compile(r"(C\d+_[AB]\d+)_frame_(\d+)")
RARE = ("bent strand", "welded strand", "long scratch")


def load(raw, limit=None):
    frames, boxes = {}, []                       # frames[fn] = (video, so khung, cap, mat, luot)
    for c in (1, 2, 3):
        d = json.load(open(raw / f"cable_{c}.json", encoding="utf-8"))
        cat = {x["id"]: x["name"] for x in d["categories"]}
        name = {}
        for im in d["images"]:
            m = NAME.search(im["file_name"])
            name[im["id"]] = im["file_name"]
            v = m.group(1)
            frames[im["file_name"]] = (v, int(m.group(2)), c, v[4], v[5:])
        for a in d["annotations"]:
            at = a["attributes"]
            boxes.append({"fn": name[a["image_id"]], "g": (c, at["anomaly_id"]), "lop": cat[a["category_id"]], "muc": at["gradation"], "bbox": a["bbox"]})
    if limit:
        keep = set(sorted({b["g"] for b in boxes})[:limit])
        boxes = [b for b in boxes if b["g"] in keep]
    return frames, boxes


def clusters_of(boxes):
    groups = sorted({b["g"] for b in boxes})
    par = {g: g for g in groups}

    def find(x):
        while par[x] != x:
            par[x] = par[par[x]]
            x = par[x]
        return x
    by_fn = collections.defaultdict(set)
    for b in boxes:
        by_fn[b["fn"]].add(b["g"])
    for gs in by_fn.values():
        gs = sorted(gs)
        for g in gs[1:]:
            par[find(g)] = find(gs[0])
    cl = collections.defaultdict(list)
    for g in groups:
        cl[find(g)].append(g)
    return sorted(cl.values()), by_fn


def profile(cl, boxes):
    pairs = {(b["g"], b["lop"]) for b in boxes}
    cls = sorted({p[1] for p in pairs})
    out = []
    for gs in cl:
        s = set(gs)
        c = collections.Counter(k for g, k in pairs if g in s)
        out.append({"lop": c, "cap": collections.Counter(g[0] for g in gs), "n": len(gs)})
    return out, cls


def tally(prof, a, k, cls):
    lop = {c: [0] * k for c in cls}
    cap = {c: [0] * k for c in (1, 2, 3)}
    n = [0] * k
    for p, f in zip(prof, a):
        n[f] += p["n"]
        for c, v in p["lop"].items():
            lop[c][f] += v
        for c, v in p["cap"].items():
            cap[c][f] += v
    return lop, cap, n


def score_d(prof, a, k, cls, w):
    lop, cap, _ = tally(prof, a, k, cls)
    return sum(max(v) - min(v) for v in lop.values()) + w * sum(max(v) - min(v) for v in cap.values())


def t3_short(prof, a, k, cls, m):
    return sum(max(0, m - x) for v in tally(prof, a, k, cls)[0].values() for x in v)


def repair(prof, a, k, cls, m, w, rng, steps=20000):
    """T3 la rang buoc cung: di chuyen cum toi khi het thieu, sau do giam D. Khong doi seed, khong noi. Ap nhu nhau cho S1, S2."""
    L = np.array([[p["lop"][c] for c in cls] for p in prof])
    C = np.array([[p["cap"][c] for c in (1, 2, 3)] for p in prof])
    Fl, Fc = np.zeros((k, len(cls)), int), np.zeros((k, 3), int)
    for i, f in enumerate(a):
        Fl[f] += L[i]
        Fc[f] += C[i]

    def sc():
        return int(np.maximum(0, m - Fl).sum()), float((Fl.max(0) - Fl.min(0)).sum() + w * (Fc.max(0) - Fc.min(0)).sum())
    best = sc()
    for _ in range(steps):
        i, f = rng.randrange(len(a)), rng.randrange(k)
        old = a[i]
        if f == old:
            continue
        Fl[old] -= L[i]; Fl[f] += L[i]; Fc[old] -= C[i]; Fc[f] += C[i]  # noqa: E702
        cur = sc()
        if cur <= best:
            best, a[i] = cur, f
        else:
            Fl[old] += L[i]; Fl[f] -= L[i]; Fc[old] += C[i]; Fc[f] -= C[i]  # noqa: E702
    return a


def s1(prof, k, cls, w, m, seed, n, raw=None):
    rng = random.Random(seed)
    tot = {c: sum(p["lop"][c] for p in prof) for c in cls}
    best, ba = None, None
    for _ in range(n):
        order = sorted(range(len(prof)), key=lambda i: (-sum(p for p in prof[i]["lop"].values()), rng.random()))
        load = [collections.Counter() for _ in range(k)]
        a = [0] * len(prof)
        for i in order:
            f = min(range(k), key=lambda j: (sum(load[j][c] / tot[c] * (prof[i]["lop"][c] > 0) for c in cls), sum(load[j].values()), rng.random()))
            a[i] = f
            load[f].update(prof[i]["lop"])
        s = (t3_short(prof, a, k, cls, m), score_d(prof, a, k, cls, w))
        if best is None or s < best:
            best, ba = s, a
    if raw is not None:
        raw.append(score_d(prof, ba, k, cls, w))
    return repair(prof, ba, k, cls, m, w, rng)


def s2(prof, k, cls, w, m, seed, raw=None):
    """Iterative stratification tren cum: lop con it nhat truoc, gan vao fold con thieu lop do nhieu nhat."""
    rng = random.Random(seed)
    need = {c: [sum(p["lop"][c] for p in prof) / k] * k for c in cls}
    a, left = [None] * len(prof), set(range(len(prof)))
    while left:
        rem = {c: sum(prof[i]["lop"][c] for i in left) for c in cls}
        c = min((x for x in cls if rem[x] > 0), key=lambda x: (rem[x], x), default=None)
        pool = [i for i in left if c is None or prof[i]["lop"][c] > 0]
        i = max(pool, key=lambda j: (prof[j]["lop"][c] if c else 0, rng.random()))
        f = max(range(k), key=lambda j: (need[c][j] if c else 0, rng.random()))
        a[i] = f
        left.discard(i)
        for x, v in prof[i]["lop"].items():
            need[x][f] -= v
    if raw is not None:
        raw.append(score_d(prof, a, k, cls, w))
    return repair(prof, a, k, cls, m, w, rng)


def video_index(frames, boxes, fold_of):
    vid = collections.defaultdict(list)
    for fn, (v, f, *_x) in frames.items():
        vid[v].append((f, fn))
    box_fn = collections.defaultdict(set)
    span = collections.defaultdict(lambda: [10**9, -1])
    for b in boxes:
        v, f, *_x = frames[b["fn"]]
        box_fn[b["fn"]].add(b["g"])
        s = span[(v, b["g"])]
        s[0], s[1] = min(s[0], f), max(s[1], f)
    state = {}
    for fn, (v, f, *_x) in frames.items():
        if fn in box_fn:
            state[fn] = "DEFECT_PRESENT"
        elif any(a <= f <= b for (vv, _g), (a, b) in span.items() if vv == v):
            state[fn] = "UNKNOWN_OR_UNOBSERVABLE"
        else:
            state[fn] = "CONFIRMED_CLEAN"
    return {v: sorted(x) for v, x in vid.items()}, box_fn, state


def assign_clean(vid, box_fn, state, fold_g, how):
    """-> {fn: (fold, ly_do)}. K1 vet gan nhat · K2 doan sach lien nhau. Khong gan UNKNOWN."""
    out = {}
    for v, fr in vid.items():
        marks = [(f, min(fold_g[g] for g in box_fn[fn])) for f, fn in fr if fn in box_fn]
        if not marks:
            continue
        if how == "K1":
            for f, fn in fr:
                if state[fn] == "CONFIRMED_CLEAN":
                    d, fo = min((abs(f - m), x) for m, x in marks)
                    out[fn] = (fo, "gan_nhat" if len({x for m, x in marks if abs(f - m) == d}) == 1 else "gan_nhat_tie_fold_nho")
            continue
        run = []
        for f, fn in fr + [(None, None)]:
            if fn is not None and state[fn] == "CONFIRMED_CLEAN":
                run.append((f, fn))
                continue
            if run:
                L = [m for m in marks if m[0] < run[0][0]]
                R = [m for m in marks if m[0] > run[-1][0]]
                lf, rf = (L[-1] if L else None), (R[0] if R else None)
                mid = (run[0][0] + run[-1][0]) / 2   # giua DOAN sach (README Phan B), khong phai giua hai vet: khac K1 khi doan bi UNKNOWN cat
                for ff, nn in run:
                    if lf and rf and lf[1] != rf[1]:
                        fo = lf[1] if ff < mid else rf[1] if ff > mid else min(lf[1], rf[1])
                        out[nn] = (fo, "chia_giua")
                    else:
                        out[nn] = ((lf or rf)[1], "cung_fold" if lf and rf else "bien_video")
                run = []
    return out


def exposure(clean, vid, box_fn, frames, fold_g, fps):
    """CLEAN_TO_SCORED_EXPOSURE: khoang thoi gian nho nhat toi khung co box cua nhom khac vai, cung video."""
    rows = []
    for fn, (fo, _r) in clean.items():
        v, f, *_x = frames[fn]
        o = [(abs(f - ff) / fps, nn) for ff, nn in vid[v] if nn in box_fn and min(fold_g[g] for g in box_fn[nn]) != fo]
        rows.append({"fn": fn, "video": v, "fold": fo, "s": min(x for x, _n in o) if o else None, "toi": min(o)[1] if o else None})
    return rows


def buffer_cost(vid, box_fn, frames, boxes, fold_g, clean, k, t, fps, unit, scope="toan_bo"):
    """Moi fold cham: bo khung train trong ±t quanh vung cham, cung video.
    scope toan_bo = moi khung vai e (box + sach) · chi_box = chi khung co box. Khung ke = khung train con lai cach khung cham <= 3 khung goc."""
    rows = []
    pairs_all = {(b["g"], b["lop"]) for b in boxes}
    fb, nb = collections.defaultdict(set), collections.Counter()
    for b in boxes:
        fb[b["fn"]].add((b["g"], b["lop"]))
        nb[b["fn"]] += 1
    role = {fn: min(fold_g[g] for g in gs) for fn, gs in box_fn.items()}
    role.update({fn: x[0] for fn, x in clean.items()})
    cls = sorted({p[1] for p in pairs_all})
    for e in range(k):
        lost_img, lost_box, left_pairs, near_img, n_eval, kc, vids = 0, 0, set(), 0, 0, [], set()
        for v, fr in vid.items():
            pos = {fn: i for i, (_f, fn) in enumerate(fr)}
            ev = [(f, fn) for f, fn in fr if role.get(fn) == e and (scope == "toan_bo" or fn in box_fn)]
            evf = np.array([f for f, _ in ev]) if ev else None
            evi = np.array([pos[fn] for _f, fn in ev]) if ev else None
            tr_kept = []
            for f, fn in fr:
                if fn not in role or role[fn] == e:
                    continue
                drop = False
                if ev:
                    drop = (np.abs(evf - f).min() / fps <= t) if unit == "s" else (np.abs(evi - pos[fn]).min() <= t)
                if drop:
                    lost_img += 1
                    lost_box += nb[fn]
                    vids.add(v)
                else:
                    tr_kept.append(f)
                    left_pairs |= fb.get(fn, set())
            if ev:
                n_eval += len(ev)
                if tr_kept:
                    arr = np.array(tr_kept)
                    mins = [int(np.abs(arr - f).min()) for f in evf]
                    near_img += sum(x <= 3 for x in mins)
                    kc += mins
        tr_pairs = {p for p in pairs_all if fold_g[p[0]] != e}
        lost = tr_pairs - left_pairs
        by = collections.Counter(p[1] for p in lost)
        totc = collections.Counter(p[1] for p in tr_pairs)
        left_g = collections.Counter(p[1] for p in left_pairs)
        rows.append({"fold": e, "anh_mat": lost_img, "box_mat": lost_box, "cap_mat": len(lost), "cap_mat_max_ti_le_lop": round(max((by[c] / totc[c] for c in totc), default=0), 3),
                     "cap_mat_theo_lop": dict(by), "nhom_con_theo_lop": {c: left_g[c] for c in cls}, "video_anh_huong": len(vids), "anh_cham": n_eval,
                     "pct_anh_cham_con_khung_ke": round(100 * near_img / max(1, n_eval), 1), "kc_khung_goc_tv_p5": [int(np.median(kc)), int(np.percentile(kc, 5))] if kc else None})
    return rows


def part_img(raw, frames, boxes, cfg, limit):
    """E dai xanh · T9 vung cap (mat na khong xanh, CA-007) · G do net · D hash trong vung cap."""
    bb = collections.defaultdict(list)
    for b in boxes:
        bb[b["fn"]].append(b["bbox"])
    res = {}
    names = sorted(frames)
    if limit:                                    # lay deu, khong lay dau danh sach (dau danh sach chi co cap 1)
        names = names[::max(1, len(names) // limit)][:limit]
    for fn in names:
        im = cv2.imdecode(np.fromfile(str(raw / fn), np.uint8), cv2.IMREAD_COLOR)
        h = im.shape[0]
        B, G, R = [im[:, :, i].astype(int) for i in range(3)]
        solid = (np.abs(B - 0) < 12) & (np.abs(G - 128) < 12) & (np.abs(R - 0) < 12)
        rows = solid.mean(axis=1) > 0.95
        top = h
        while top > 0 and rows[top - 1]:
            top -= 1
        green = (G > R + 12) & (G > B + 12)
        nong = (~green)[:top].mean(axis=1) > 0.5
        run, bestr, s = 0, (0, 0), 0
        for i, x in enumerate(list(nong) + [False]):
            if x:
                s = i if run == 0 else s
                run += 1
            else:
                if run > bestr[1] - bestr[0]:
                    bestr = (s, s + run)
                run = 0
        a, b = bestr
        c = im[a:b] if b > a else None
        ok = c is not None and 120 <= b - a <= 700
        r = {"dai_cao": h - top, "a": a, "b": b, "roi_ok": bool(ok), "pixel_sha": sha256_bytes(im.tobytes())}
        if ok:
            g = cv2.cvtColor(c, cv2.COLOR_BGR2GRAY)
            r["net"] = round(float(cv2.Laplacian(g, cv2.CV_64F, ksize=3).var()), 1)
            r["sang"] = round(float(g.mean()), 1)
            dc = cv2.dct(cv2.resize(g, (32, 32), interpolation=cv2.INTER_AREA).astype(np.float32))[:8, :8]
            r["nho"] = cv2.resize(g, (320, 80), interpolation=cv2.INTER_AREA)
            r["phash"] = int("".join("1" if x else "0" for x in (dc > np.median(dc)).ravel()), 2)
        r["tam_trong"] = [bool(a <= y + hh / 2 <= b) for _x, y, _w, hh in bb.get(fn, [])]
        r["box_cham_dai"] = sum(1 for _x, y, _w, hh in bb.get(fn, []) if y + hh >= top)
        r["vi_tri_box"] = [round((y + hh / 2 - a) / max(1, b - a), 4) for _x, y, _w, hh in bb.get(fn, [])]
        r["day_box"] = max((y + hh for _x, y, _w, hh in bb.get(fn, [])), default=0)
        res[fn] = r
    return res


def ssim_aligned(p, q):
    """SSIM sau can chinh tinh tien bang phase correlation (anh nho 320x80). Chi de sap thu tu xem tay, khong co nguong."""
    a, b = p.astype(np.float32), q.astype(np.float32)
    (dx, dy), _ = cv2.phaseCorrelate(a, b)
    b = cv2.warpAffine(b, np.float32([[1, 0, -dx], [0, 1, -dy]]), (a.shape[1], a.shape[0]), borderMode=cv2.BORDER_REFLECT)
    k, c1, c2 = (11, 11), 6.5025, 58.5225
    ma, mb = cv2.GaussianBlur(a, k, 1.5), cv2.GaussianBlur(b, k, 1.5)
    va, vb = cv2.GaussianBlur(a * a, k, 1.5) - ma * ma, cv2.GaussianBlur(b * b, k, 1.5) - mb * mb
    cab = cv2.GaussianBlur(a * b, k, 1.5) - ma * mb
    return round(float((((2 * ma * mb + c1) * (2 * cab + c2)) / ((ma * ma + mb * mb + c1) * (va + vb + c2))).mean()), 4)


def near_dups(img, frames, role, cfg, fps):
    """Moi cap khac vai trong ROI. Khong co nguong SSIM trong README: cap khong ke = UNRESOLVED cho toi khi xem tay (T7)."""
    ids = [fn for fn, r in img.items() if "phash" in r]
    h = np.array([img[fn]["phash"] for fn in ids], dtype=np.uint64)
    pc = np.array([bin(i).count("1") for i in range(65536)], dtype=np.uint8)
    cnt = collections.Counter()
    cand = []
    top = max(cfg["gan_trung"]["bao_nguong"])
    for i in range(len(ids) - 1):
        x = h[i + 1:] ^ h[i]
        d = pc[(x & np.uint64(0xFFFF)).astype(int)] + pc[((x >> np.uint64(16)) & np.uint64(0xFFFF)).astype(int)] + pc[((x >> np.uint64(32)) & np.uint64(0xFFFF)).astype(int)] + pc[(x >> np.uint64(48)).astype(int)]
        for j in np.where(d <= top)[0]:
            a, b = ids[i], ids[i + 1 + j]
            if role.get(a) is None or role.get(b) is None or role[a] == role[b]:
                continue
            dd = int(d[j])
            for t in cfg["gan_trung"]["bao_nguong"]:
                cnt[t] += dd <= t
            if dd <= cfg["gan_trung"]["hamming_toi_da"]:
                va, fa, *_ = frames[a]
                vb, fb, *_ = frames[b]
                kind = "SAME_VIDEO_ADJACENT" if va == vb and abs(fa - fb) / fps <= 0.5 else "UNRESOLVED"
                cand.append({"a": a, "b": b, "video_a": va, "video_b": vb, "hamming": dd, "loai": kind})
    return dict(cnt), cand


def integrity(frames, boxes, cl, by_fn, fold_g, state, clean, sha_tep, img):
    """Phan F. Vai cua anh doc tu bang anh (role), khong doc fold_g truc tiep cho R01-R03. Khong anh nao bi bo khoi mau so."""
    role = {fn: {fold_g[g] for g in gs} for fn, gs in by_fn.items()}
    for fn, (fo, _r) in clean.items():
        role[fn] = {fo}
    v = collections.Counter()
    theo = collections.defaultdict(set)
    for b in boxes:
        theo[b["g"]] |= role[b["fn"]]
    v["R01_nhom_nhieu_vai"] = sum(len(x) > 1 for x in theo.values())
    luot, mat = collections.defaultdict(set), collections.defaultdict(set)
    for b in boxes:
        _v, _f, _c, m, l = frames[b["fn"]]
        luot[b["g"], l] |= role[b["fn"]]
        mat[b["g"], m] |= role[b["fn"]]
    g_l, g_m = collections.defaultdict(set), collections.defaultdict(set)
    for (g, _l), x in luot.items():
        g_l[g] |= x
    for (g, _m), x in mat.items():
        g_m[g] |= x
    v["R02_vet_tach_luot"] = sum(len(x) > 1 for x in g_l.values())
    v["R03_vet_tach_mat"] = sum(len(x) > 1 for x in g_m.values())
    v["R04_anh_chung_nhieu_vai"] = sum(len(x) > 1 for x in role.values())
    v["R04_cum_nhieu_vai"] = sum(len({fold_g[g] for g in gs}) > 1 for gs in cl)
    ro = collections.defaultdict(set)
    for fn, x in role.items():
        ro[sha_tep.get(fn)] |= x
    v["L06_anh_thieu_nguon"] = sum(fn not in sha_tep for fn in frames)
    v["L07_sha_tep_khac_vai"] = sum(len(x) > 1 for k, x in ro.items() if k)
    rp = collections.defaultdict(set)
    for fn, x in role.items():
        if fn in img:
            rp[img[fn]["pixel_sha"]] |= x
    v["L07_pixel_khac_vai"] = sum(len(x) > 1 for x in rp.values())
    v["L12_nhom_khong_fold"] = sum(b["g"] not in fold_g for b in boxes)
    v["L12_fold_ngoai_mien"] = sum(f not in range(5) for f in fold_g.values())
    v["L13_am_khong_confirmed"] = sum(state[fn] != "CONFIRMED_CLEAN" for fn in clean)
    return {x: v[x] for x in sorted(v)}


def chk(ten, status, checked, viol, ev, ctx, lim=""):
    return {"kiem": ten, "status": status, "checked_count": checked, "violation_count": viol, "evidence_path": ev, **ctx, "limitations": (lim + " " + ctx["_lim"]).strip()}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", default=str(HERE / "config.yaml"))
    ap.add_argument("--limit-groups", type=int)
    ap.add_argument("--limit-images", type=int)
    A = ap.parse_args()
    cfg = yaml.safe_load(open(A.config, encoding="utf-8"))
    raw = ROOT / cfg["data"]["hydro"]
    dry = bool(A.limit_groups or A.limit_images)
    out = ROOT / "runs/ALN-EXP-012/dry" if dry else HERE / "results"
    out.mkdir(parents=True, exist_ok=True)
    (ROOT / "runs/ALN-EXP-012").mkdir(parents=True, exist_ok=True)
    frames, boxes = load(raw, A.limit_groups)
    cl, by_fn = clusters_of(boxes)
    prof, cls = profile(cl, boxes)
    k, m, w = cfg["chia"]["k"], cfg["chia"]["lop_toi_thieu_moi_fold"], cfg["chia"]["trong_so_cap"]
    n = 5 if A.limit_groups else cfg["chia"]["s1_so_lan"]
    if A.limit_groups:
        m = 0
    man_path = raw / "manifest_sha256.json"
    man = json.load(open(man_path, encoding="utf-8"))
    sha_tep = {x["path"]: x["sha256"] for x in man["tep"]}
    duoi = collections.Counter(Path(x["path"]).suffix.lower() for x in man["tep"])
    ctx = {"input_manifest_sha256": sha256_file(man_path), "config_sha256": sha256_file(A.config), "code_sha256": sha256_file(__file__),
           "code_version": subprocess.run(["git", "-C", str(ROOT), "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip(),
           "timestamp": datetime.now(timezone.utc).isoformat(timespec="seconds"),
           "_lim": "Khong kiem duoc tuong quan vat ly doc cap (R07 NOT_AVAILABLE) va muc doc lap that cua 114 cum (R10)."}
    res = {"T1": {"khung": len(frames), "khung_co_box": len(by_fn), "box": len(boxes), "nhom": len({b["g"] for b in boxes}),
                  "cap": len({(b["g"], b["lop"]) for b in boxes}), "cum": len(cl), "tep_kho": dict(duoi), "khung_ngoai_kho": sum(fn not in sha_tep for fn in frames)}}
    res["T1"]["dat"] = all(res["T1"][x] == cfg["doi_chieu"][y] for x, y in (("khung", "khung"), ("khung_co_box", "khung_co_box"), ("box", "box"), ("nhom", "nhom"), ("cap", "cap_nhom_lop"), ("cum", "cum")))
    lo, hi = cfg["seed_do"]
    seeds = list(range(lo, hi + 1))[:3 if dry else None]
    D, D0 = {"S1": [], "S2": []}, {"S1": [], "S2": []}
    all_a = {}
    for s in seeds:
        all_a[("S1", s)] = s1(prof, k, cls, w, m, s, n, D0["S1"])
        all_a[("S2", s)] = s2(prof, k, cls, w, m, s, D0["S2"])
        for x in D:
            D[x].append(score_d(prof, all_a[(x, s)], k, cls, w))
        print("seed", s, D["S1"][-1], D["S2"][-1], flush=True)
    d1, d2 = st.mean(D["S1"]), st.mean(D["S2"])
    chon = "S2" if d1 > 0 and (d1 - d2) / d1 >= cfg["chia"]["hon_nhau_toi_thieu"] else "S1"
    res["T4"] = {"chon": chon, "D_tb": [round(d1, 2), round(d2, 2)], "D_trung_vi": [st.median(D["S1"]), st.median(D["S2"])], "D_max": [max(D["S1"]), max(D["S2"])],
                 "seed_S2_thang": sum(b < a for a, b in zip(D["S1"], D["S2"])), "chenh_tung_seed": [round(a - b, 1) for a, b in zip(D["S1"], D["S2"])],
                 "D_truoc_sua_T3_tb": [round(st.mean(D0["S1"]), 2), round(st.mean(D0["S2"]), 2)], "T3_dat_moi_seed": {x: sum(t3_short(prof, all_a[(x, s)], k, cls, cfg["chia"]["lop_toi_thieu_moi_fold"]) == 0 for s in seeds) for x in D}}
    mk = (lambda s: s1(prof, k, cls, w, m, s, n)) if chon == "S1" else (lambda s: s2(prof, k, cls, w, m, s))
    for s in [cfg["seed"]] + cfg["seed_phu"]:
        all_a[(chon, s)] = mk(s)
    a = all_a[(chon, cfg["seed"])]
    lop, cap, ng = tally(prof, a, k, cls)
    res["T3"] = {"fold_x_lop": lop, "dat": all(min(v) >= cfg["chia"]["lop_toi_thieu_moi_fold"] for v in lop.values())}
    res["fold_x_cap"], res["nhom_moi_fold"] = {str(c): v for c, v in cap.items()}, ng
    res["fold_lech_1_5"] = [round(x / max(1, sum(ng)) - 1 / k, 4) for x in ng]
    muc = collections.defaultdict(lambda: [0] * k)
    fold_g = {g: f for gs, f in zip(cl, a) for g in gs}
    for g, md in {(b["g"], b["muc"]) for b in boxes}:
        muc[md][fold_g[g]] += 1
    res["fold_x_muc"] = dict(muc)
    res["lop_hiem_maxmin_20_seed"] = {c: [max(tally(prof, all_a[(chon, s)], k, cls)[0][c]) - min(tally(prof, all_a[(chon, s)], k, cls)[0][c]) for s in seeds] for c in RARE if c in cls}
    vid, box_fn, state = video_index(frames, boxes, fold_g)
    res["trang_thai_khung"] = dict(collections.Counter(state.values()))
    fps = cfg["fps_goc"]
    n_clean = res["trang_thai_khung"].get("CONFIRMED_CLEAN", 0)
    kq = {}
    for how in cfg["khung_sach"]["phuong_an"]:
        c = assign_clean(vid, box_fn, state, fold_g, how)
        ex = exposure(c, vid, box_fn, frames, fold_g, fps)
        d = [x["s"] for x in ex if x["s"] is not None]
        tam = [x for x in ex if x["s"] is not None and x["s"] <= cfg["vung_dem"]["co_tam_s"]]
        kq[how] = {"giu": len(c), "giu_ti_le": round(len(c) / max(1, n_clean), 4), "unknown_trong_am": sum(state[f] != "CONFIRMED_CLEAN" for f in c), "co_exposure_le_co_tam": len(tam),
                   "co_exposure": len(d), "kc_s_min_tv_p95": [round(min(d), 2), round(st.median(d), 2), round(sorted(d)[int(.95 * len(d))], 2)] if d else None,
                   "theo_video": dict(collections.Counter(x["video"] for x in tam)), "theo_fold": dict(collections.Counter(x["fold"] for x in tam)),
                   "cap": len({(x["fn"], x["toi"]) for x in tam}), "theo_lop": dict(collections.Counter(b["lop"] for x in tam for b in boxes if b["fn"] == x["toi"])), "ly_do": dict(collections.Counter(v[1] for v in c.values()))}
    res["T5"] = kq
    ks = cfg["khung_sach"]["phuong_an"]
    c1, c2 = assign_clean(vid, box_fn, state, fold_g, ks[0]), assign_clean(vid, box_fn, state, fold_g, ks[1])
    res["T5"]["k1_khac_k2_anh"] = sum(c1[f][0] != c2[f][0] for f in c1)
    chon_k = min(ks, key=lambda x: (kq[x]["co_exposure_le_co_tam"], -kq[x]["giu"]))
    e = [kq[x]["co_exposure_le_co_tam"] for x in ks]
    if max(e) and abs(e[0] - e[1]) / max(e) < 0.05:
        chon_k = max(ks, key=lambda x: kq[x]["giu"])
    res["T5"]["chon"] = chon_k
    res["T5"]["canh_bao_giu"] = kq[chon_k]["giu_ti_le"] < cfg["khung_sach"]["canh_bao_giu_duoi"]
    res["T5"]["khung_loai_video_khong_vet"] = n_clean - kq[chon_k]["giu"]
    clean = assign_clean(vid, box_fn, state, fold_g, chon_k)
    tt = cfg["vung_dem"]["thoi_gian_s"]
    res["T6"] = {"thoi_gian": {str(t): buffer_cost(vid, box_fn, frames, boxes, fold_g, clean, k, t, fps, "s") for t in tt},
                 "thoi_gian_chi_box": {str(t): buffer_cost(vid, box_fn, frames, boxes, fold_g, clean, k, t, fps, "s", "chi_box") for t in tt},
                 "so_anh": {str(t): buffer_cost(vid, box_fn, frames, boxes, fold_g, clean, k, t, fps, "anh") for t in cfg["vung_dem"]["doi_chieu_so_anh"]}}
    co = str(cfg["vung_dem"]["co_tam_s"])
    res["T6"]["co_tam_s"] = cfg["vung_dem"]["co_tam_s"]
    res["T6"]["canh_bao"] = {sc: max(r["cap_mat_max_ti_le_lop"] for r in res["T6"][sc][co]) > cfg["vung_dem"]["canh_bao_mat_cap"] for sc in ("thoi_gian", "thoi_gian_chi_box")}
    img = part_img(raw, frames, boxes, cfg, A.limit_images)
    print("anh xong", len(img), flush=True)
    res["E"] = {"anh": len(img), "co_dai": sum(r["dai_cao"] > 0 for r in img.values()), "cao_tv": st.median(r["dai_cao"] for r in img.values()),
                "cao_khac": collections.Counter(r["dai_cao"] for r in img.values()).most_common(5), "box_cham_dai": sum(r["box_cham_dai"] for r in img.values())}
    t9 = {}
    for c in (1, 2, 3):
        rr = [(fn, r) for fn, r in img.items() if frames[fn][2] == c]
        tam = [x for _f, r in rr for x in r["tam_trong"]]
        t9[str(c)] = {"anh": len(rr), "do_duoc": round(sum(r["roi_ok"] for _f, r in rr) / max(1, len(rr)), 4), "tam_box_trong": round(sum(tam) / max(1, len(tam)), 4), "box": len(tam)}
    t9_ok = all(v["do_duoc"] >= cfg["vung_cap"]["do_duoc_toi_thieu"] and v["tam_box_trong"] >= cfg["vung_cap"]["tam_box_trong_vung_toi_thieu"] for v in t9.values())
    res["T9"] = {"theo_cap": t9, "dat": t9_ok, "roi_hong": [fn for fn, r in img.items() if not r["roi_ok"]][:50]}
    gg = collections.defaultdict(list)
    for fn, r in img.items():
        if r["roi_ok"]:
            gg[f"cap{frames[fn][2]}_luot{frames[fn][4]}"].append(r)
    res["G"] = {"dung_duoc": t9_ok, "theo_cap_luot": {x: {"anh": len(v), "net_tv": st.median(y["net"] for y in v), "sang_tv": st.median(y["sang"] for y in v), "rong_tv": st.median(y["b"] - y["a"] for y in v)} for x, v in sorted(gg.items())}}
    vt = collections.defaultdict(lambda: collections.defaultdict(list))
    for b in boxes:
        r = img.get(b["fn"])
        if r and r["roi_ok"]:
            f = frames[b["fn"]]
            vt[b["g"]][f[3], f[4]].append((b["bbox"][1] + b["bbox"][3] / 2 - r["a"]) / max(1, r["b"] - r["a"]))
    giua, trong = [], []
    for g, x in vt.items():
        med = {kk: st.median(v) for kk, v in x.items()}
        trong += [abs(u - w_) for v in x.values() for u, w_ in zip(v, v[1:])]
        giua += [abs(med[p] - med[q]) for p in med for q in med if p < q and p[0] == q[0]]
    res["G"]["R02_lech_vi_tri_tv"] = {"giua_luot": round(st.median(giua), 3) if giua else None, "trong_luot": round(st.median(trong), 3) if trong else None, "cap_giua": len(giua), "cap_trong": len(trong)}
    role = {fn: min(fold_g[g] for g in gs) for fn, gs in box_fn.items()}
    role.update({fn: x[0] for fn, x in clean.items()})
    cnt, cand = near_dups(img, frames, role, cfg, fps)
    for c in cand:
        if c["loai"] == "UNRESOLVED":
            c["ssim_can_chinh"] = ssim_aligned(img[c["a"]]["nho"], img[c["b"]]["nho"])
    res["T7"] = {"ung_vien_theo_nguong": {str(t): v for t, v in sorted(cnt.items())}, "theo_loai": dict(collections.Counter(c["loai"] for c in cand)), "anh_da_hash": sum("phash" in r for r in img.values()), "anh_khong_co_vai": sum(fn not in role for fn in img)}
    print("gan trung xong", res["T7"], flush=True)
    F = {}
    for key, aa in all_a.items():
        fg = {g: f for gs, f in zip(cl, aa) for g in gs}
        cc = assign_clean(vid, box_fn, state, fg, chon_k)
        F[f"{key[0]}_{key[1]}"] = integrity(frames, boxes, cl, by_fn, fg, state, cc, sha_tep, img)
    tv = sum(sum(v.values()) for v in F.values())
    res["T2"] = {"so_phep_chia": len(F), "theo_README_24": 1 + len(seeds) + len(cfg["seed_phu"]), "tong_vi_pham": tv, "dat": tv == 0, "muc": sorted(next(iter(F.values()))), "chi_tiet_ung_vien": F[f"{chon}_{cfg['seed']}"], "phep_vi_pham": {x: {u: w_ for u, w_ in v.items() if w_} for x, v in F.items() if sum(v.values())}}
    on_d = {}
    for s in seeds:
        fg = {g: f for gs, f in zip(cl, all_a[(chon, s)]) for g in gs}
        cc = assign_clean(vid, box_fn, state, fg, chon_k)
        rr = buffer_cost(vid, box_fn, frames, boxes, fg, cc, k, cfg["vung_dem"]["co_tam_s"], fps, "s")
        on_d[s] = {"cap_mat": sum(r["cap_mat"] for r in rr), "max_ti_le": max(r["cap_mat_max_ti_le_lop"] for r in rr), "pct_ke_tb": round(st.mean(r["pct_anh_cham_con_khung_ke"] for r in rr), 1)}
    res["T6"]["on_dinh_20_seed"] = on_d
    rng = random.Random(cfg["seed"])
    tang = collections.defaultdict(list)
    for fn, r in img.items():
        f = frames[fn]
        tang[f[2], f[3], f[4]].append((-r["day_box"], r["dai_cao"] != res["E"]["cao_tv"], rng.random(), fn))
    mau, keys = [], sorted(tang)
    so = cfg["dai_xanh"]["xem_tay"]
    i = 0
    while len(mau) < so and any(tang[x] for x in keys):
        x = keys[i % len(keys)]
        i += 1
        if tang[x]:
            tang[x].sort()
            d_, lech, _r, fn = tang[x].pop(0)
            mau.append({"fn": fn, "tang": f"cap{x[0]}_{x[1]}_{x[2]}", "ly_do": "box_gan_day" if d_ else "dai_lech" if lech else "ngau_nhien", "day_box": -d_, "dai_cao": img[fn]["dai_cao"]})
    tam = {g: f"{g[0]}:{g[1]}" for g in fold_g}
    with open(out / "bang_anh.csv", "w", encoding="utf-8", newline="") as fp:
        cw = csv.writer(fp)
        cw.writerow(["image_id", "video", "so_khung", "nhom_nguon", "fold", "clean_status", "clean_basis", "assignment_reason", "dai_cao", "roi_a", "roi_b", "ROI_UNRELIABLE", "net", "sang"])
        for fn in sorted(frames):
            f, r = frames[fn], img.get(fn, {})
            basis = "dataset_nominal" if state[fn] == "CONFIRMED_CLEAN" else ""
            why = clean[fn][1] if fn in clean else "co_box" if fn in box_fn else "unknown_khong_gan" if state[fn] != "CONFIRMED_CLEAN" else "video_khong_vet_loai"
            fo = clean[fn][0] if fn in clean else min(fold_g[g] for g in box_fn[fn]) if fn in box_fn else ""
            cw.writerow([fn, f[0], f[1], "|".join(sorted(tam[g] for g in box_fn.get(fn, ()))), fo, state[fn], basis, why, r.get("dai_cao", ""), r.get("a", ""), r.get("b", ""), not r.get("roi_ok", False), r.get("net", ""), r.get("sang", "")])
    (out / "mau_dai_xanh_60.json").write_text(json.dumps(mau, ensure_ascii=False, indent=0), encoding="utf-8")
    (out / "ung_vien_gan_trung.json").write_text(json.dumps(cand, ensure_ascii=False, indent=0), encoding="utf-8")
    (out / "phep_chia_ung_vien.json").write_text(json.dumps({"seed": cfg["seed"], "thuat_toan": chon, "khung_sach": chon_k, "fold_cum": [{"nhom": [f"C{g[0]}:{g[1]}" for g in gs], "fold": f} for gs, f in zip(cl, a)]}, ensure_ascii=False, indent=0), encoding="utf-8")
    un = res["T7"]["theo_loai"].get("UNRESOLVED", 0)
    res["kiem"] = [chk("T1", "PASS" if res["T1"]["dat"] else "FAIL", res["T1"]["khung"], 0 if res["T1"]["dat"] else 1, "ket_qua_exp012.json#T1", ctx),
                   chk("T2", "PASS" if tv == 0 else "FAIL", len(F), tv, "ket_qua_exp012.json#T2", ctx),
                   chk("T3", "PASS" if res["T3"]["dat"] else "FAIL", len(cls) * k, sum(min(v) < cfg["chia"]["lop_toi_thieu_moi_fold"] for v in lop.values()), "ket_qua_exp012.json#T3", ctx),
                   chk("T4", "PASS", len(seeds), 0, "ket_qua_exp012.json#T4", ctx, f"chon {chon}"),
                   chk("T5a", "PASS" if kq[chon_k]["unknown_trong_am"] == 0 else "FAIL", kq[chon_k]["giu"], kq[chon_k]["unknown_trong_am"], "bang_anh.csv", ctx),
                   chk("T7", "INCONCLUSIVE" if un else "PASS", res["T7"]["anh_da_hash"], un, "ung_vien_gan_trung.json", ctx, "Hash chi sinh ung vien, khong chung minh khong sot. UNRESOLVED cho xem tay."),
                   chk("T8", "INCONCLUSIVE", so, 0, "mau_dai_xanh_60.json", ctx, "Cho Claude xem + Andy xac nhan; chi la khong phat hien trong mau da xem."),
                   chk("T9", "PASS" if t9_ok else "FAIL", len(img), 0 if t9_ok else 1, "ket_qua_exp012.json#T9", ctx),
                   chk("R07", "NOT_AVAILABLE", 0, 0, "", ctx), chk("R24_pretrain", "NOT_APPLICABLE", 0, 0, "", ctx, "Khong co model trong EXP nay.")]
    for c in res["kiem"]:
        c.pop("_lim")
    res["ket_luan_tam"] = "FAIL" if any(c["status"] == "FAIL" for c in res["kiem"]) else "INCONCLUSIVE" if any(c["status"] == "INCONCLUSIVE" for c in res["kiem"]) else "PASS"
    res["limitations"] = ctx["_lim"] + " Khong co ket luan LEAK_FREE."
    (out / "ket_qua_exp012.json").write_text(json.dumps(res, ensure_ascii=False, indent=1, default=str), encoding="utf-8")
    print(json.dumps({x: res[x] for x in ("T1", "T3", "T4", "T9", "T7", "E", "G", "ket_luan_tam")}, ensure_ascii=False, default=str)[:3500])
    print(json.dumps({"T2": {x: res["T2"][x] for x in ("so_phep_chia", "tong_vi_pham", "dat", "phep_vi_pham")}, "trang_thai": res["trang_thai_khung"], "T5": {h: {u: kq[h][u] for u in ("giu", "unknown_trong_am", "co_exposure_le_co_tam", "kc_s_min_tv_p95")} for h in ks}, "T5_khac": res["T5"]["k1_khac_k2_anh"], "T6": res["T6"]["canh_bao"], "on_dinh": list(on_d.items())[:2]}, ensure_ascii=False, default=str))

if __name__ == "__main__":
    main()
