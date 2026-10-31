"""ALN-FID-001 v1.1 — chia gold Hydro 5-fold theo cum, khung sach K1, vung dem tam, tep khoa sha256.
Khong co holdout Hydro (QD 25). Thuat toan S1 + repair + K1 = split_sim.py ALN-EXP-012; phai tai lap dung phep chia ung vien.
Chay: python -m autoline.split.hydro --config configs/projects/autoline.project.yaml [--khoa]
Khong co --khoa: chi kiem, khong ghi tep. Kiem that bai: khong ghi tep."""
import argparse
import collections
import csv
import hashlib
import json
import random
import re
from pathlib import Path

import numpy as np
import yaml

NAME = re.compile(r"(C\d+_[AB]\d+)_frame_(\d+)")
CAP = (1, 2, 3)
ROOT = Path(__file__).resolve().parents[3]


class SplitError(Exception):
    """Mot kiem toan ven that bai: khong duoc ghi tep."""


class GroupKeyError(ValueError):
    """Cap / anomaly_id khong dung duoc khoa nhom: bao loi, khong tu sua. data.DataError ke thua de mot kieu loi o phia data."""


def group_key(cap, anomaly_id):
    """Khoa nhom duy nhat `C{cap}:{anomaly_id}`, chung cho split va data (FID-005 §3.1). Cap "1" / "01" / 1 -> mot khoa; cap la, thieu anomaly_id -> loi."""
    try:
        n = int(cap) if not isinstance(cap, bool) else None
    except (TypeError, ValueError):
        n = None
    if n not in CAP or not anomaly_id or not isinstance(anomaly_id, str):
        raise GroupKeyError(f"khoa nhom loi: cap {cap!r}, anomaly_id {anomaly_id!r}")
    return f"C{n}:{anomaly_id}"


def load(raw):
    """-> frames[fn] = (video, so khung, cap, mat, luot) · boxes = [{fn, g, lop}]"""
    frames, boxes = {}, []
    for c in CAP:
        d = json.load(open(Path(raw) / f"cable_{c}.json", encoding="utf-8"))
        cat = {x["id"]: x["name"] for x in d["categories"]}
        name = {}
        for im in d["images"]:
            m = NAME.search(im["file_name"])
            name[im["id"]] = im["file_name"]
            v = m.group(1)
            frames[im["file_name"]] = (v, int(m.group(2)), c, v[4], v[5:])
        for a in d["annotations"]:
            boxes.append({"fn": name[a["image_id"]], "g": (c, a["attributes"]["anomaly_id"]), "lop": cat[a["category_id"]]})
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
    cap = {c: [0] * k for c in CAP}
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


def thieu_lop(prof, a, k, cls, m):
    return sum(max(0, m - x) for v in tally(prof, a, k, cls)[0].values() for x in v)


def repair(prof, a, k, cls, m, w, rng, steps=20000):
    L = np.array([[p["lop"][c] for c in cls] for p in prof])
    C = np.array([[p["cap"][c] for c in CAP] for p in prof])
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


def s1(prof, k, cls, w, m, seed, n):
    rng = random.Random(seed)
    tot = {c: sum(p["lop"][c] for p in prof) for c in cls}
    best, ba = None, None
    for _ in range(n):
        order = sorted(range(len(prof)), key=lambda i: (-sum(p for p in prof[i]["lop"].values()), rng.random()))
        load_ = [collections.Counter() for _ in range(k)]
        a = [0] * len(prof)
        for i in order:
            f = min(range(k), key=lambda j: (sum(load_[j][c] / tot[c] * (prof[i]["lop"][c] > 0) for c in cls), sum(load_[j].values()), rng.random()))
            a[i] = f
            load_[f].update(prof[i]["lop"])
        s = (thieu_lop(prof, a, k, cls, m), score_d(prof, a, k, cls, w))
        if best is None or s < best:
            best, ba = s, a
    return repair(prof, ba, k, cls, m, w, rng)


def video_index(frames, boxes):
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


def assign_clean(vid, box_fn, state, fold_g):
    """K1: vet gan nhat cung video theo so khung goc; bang nhau → fold nho hon. UNKNOWN khong gan."""
    out = {}
    for fr in vid.values():
        marks = [(f, min(fold_g[g] for g in box_fn[fn])) for f, fn in fr if fn in box_fn]
        if not marks:
            continue
        for f, fn in fr:
            if state[fn] == "CONFIRMED_CLEAN":
                d, fo = min((abs(f - m), x) for m, x in marks)
                out[fn] = (fo, "gan_nhat" if len({x for m, x in marks if abs(f - m) == d}) == 1 else "gan_nhat_tie_fold_nho")
    return out


def roles(box_fn, clean, fold_g):
    role = {fn: min(fold_g[g] for g in gs) for fn, gs in box_fn.items()}
    role.update({fn: x[0] for fn, x in clean.items()})
    return role


def buffer_drop(vid, role, k, t, fps):
    """drop[e] = cac khung vai khac e nam trong ±t giay quanh moi khung vai e, cung video. Chi danh dau, khong xoa."""
    drop = [set() for _ in range(k)]
    for fr in vid.values():
        for e in range(k):
            ev = [f for f, fn in fr if role.get(fn) == e]
            if not ev:
                continue
            arr = np.array(ev)
            for f, fn in fr:
                if fn in role and role[fn] != e and np.abs(arr - f).min() / fps <= t:
                    drop[e].add(fn)
    return drop


def audit(frames, cl, box_fn, fold_g, role, state, vid, drop, k, t, fps, sha_tep=None):
    """6 kiem FID-001 §3.7. Co vi pham → SplitError, khong ghi tep."""
    v = {}
    v["nhom"] = [g for gs in cl for g in gs if fold_g.get(g) not in range(k)]
    v["khung"] = [fn for fn, gs in box_fn.items() if len({fold_g[g] for g in gs}) != 1]
    v["cum"] = [gs for gs in cl if len({fold_g[g] for g in gs}) != 1]
    v["du"] = [fn for fn in frames if fn not in state or (fn not in role and state[fn] != "UNKNOWN_OR_UNOBSERVABLE") or (fn in role and state[fn] == "UNKNOWN_OR_UNOBSERVABLE")]
    v["sha"] = []
    if sha_tep:
        seen = {}
        for fn, s in sha_tep.items():
            if fn in role:
                if s in seen and role[seen[s]] != role[fn]:
                    v["sha"].append((seen[s], fn))
                seen.setdefault(s, fn)
    v["vung_dem"] = []
    for fr in vid.values():
        for e in range(k):
            ev = [f for f, fn in fr if role.get(fn) == e]
            if ev:
                arr = np.array(ev)
                v["vung_dem"] += [fn for f, fn in fr if fn in role and role[fn] != e and fn not in drop[e] and np.abs(arr - f).min() / fps <= t]
    bad = {x: len(y) for x, y in v.items() if y}
    if bad:
        raise SplitError(f"kiem toan ven that bai: {bad}")
    return {x: 0 for x in v}


def sha_lock(fold_cum):
    return hashlib.sha256(json.dumps(fold_cum, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8")).hexdigest()


def kiem_sha(lock):
    """Tep khoa bi sua → SplitError."""
    if sha_lock(lock["fold_cum"]) != lock["sha256"]:
        raise SplitError("sha256 tep khoa khong khop danh sach cum → fold")


def build(frames, boxes, cfg, sha_tep=None, assignment=None):
    cl, _ = clusters_of(boxes)
    prof, cls = profile(cl, boxes)
    k, m, w = cfg["k"], cfg["lop_toi_thieu_moi_fold"], cfg["trong_so_cap"]
    a = assignment if assignment is not None else s1(prof, k, cls, w, m, cfg["seed"], cfg["s1_so_lan"])
    if thieu_lop(prof, a, k, cls, m):
        raise SplitError("co lop duoi so nhom toi thieu moi fold")
    fold_g = {g: f for gs, f in zip(cl, a) for g in gs}
    vid, box_fn, state = video_index(frames, boxes)
    clean = assign_clean(vid, box_fn, state, fold_g)
    role = roles(box_fn, clean, fold_g)
    t, fps = cfg["vung_dem_tam_s"], cfg["fps_goc"]
    drop = buffer_drop(vid, role, k, t, fps)
    kq = audit(frames, cl, box_fn, fold_g, role, state, vid, drop, k, t, fps, sha_tep)
    fold_cum = [{"nhom": [group_key(*g) for g in gs], "fold": f} for gs, f in zip(cl, a)]
    return {"cl": cl, "a": a, "fold_g": fold_g, "state": state, "clean": clean, "role": role, "drop": drop, "box_fn": box_fn, "kiem": kq, "fold_cum": fold_cum, "bang_lop": tally(prof, a, k, cls)[0]}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", required=True)
    ap.add_argument("--khoa", action="store_true")
    A = ap.parse_args()
    full = yaml.safe_load(open(A.config, encoding="utf-8"))
    cfg, raw = full["split_hydro"], ROOT / full["data"]["hydro"]
    frames, boxes = load(raw)
    cl = clusters_of(boxes)[0]
    so = {"khung": len(frames), "khung_co_box": len({b["fn"] for b in boxes}), "box": len(boxes), "nhom": len({b["g"] for b in boxes}), "cap_nhom_lop": len({(b["g"], b["lop"]) for b in boxes}), "cum": len(cl)}
    if so != cfg["doi_chieu"]:
        raise SplitError(f"inventory lech: {so}")
    man = json.load(open(raw / "manifest_sha256.json", encoding="utf-8"))
    sha = {x["path"]: x["sha256"] for x in man["tep"]}
    r = build(frames, boxes, cfg, {fn: sha[fn] for fn in frames if fn in sha})
    uv = json.load(open(ROOT / cfg["phep_chia_ung_vien"], encoding="utf-8"))
    if uv["fold_cum"] != r["fold_cum"]:
        raise SplitError("khong tai lap dung phep chia ung vien EXP-012")
    print("kiem", r["kiem"], "| tai lap ung vien: khop | sha", sha_lock(r["fold_cum"]))
    print("drop moi fold", [len(x) for x in r["drop"]])
    if not A.khoa:
        print("chua co --khoa: khong ghi tep")
        return
    out = ROOT / cfg["thu_muc_ra"]
    out.mkdir(parents=True, exist_ok=True)
    with open(out / "hydro_split_v1.csv", "w", encoding="utf-8", newline="") as fp:
        cw = csv.writer(fp)
        cw.writerow(["tep", "video", "khung", "nhom", "fold", "clean_status", "clean_basis", "assignment_reason"] + [f"drop_f{i}" for i in range(cfg["k"])])
        for fn in sorted(frames):
            v, f, *_x = frames[fn]
            st = r["state"][fn]
            why = r["clean"][fn][1] if fn in r["clean"] else "co_box" if fn in r["box_fn"] else "khong_gan"
            cw.writerow([fn, v, f, "|".join(group_key(*g) for g in sorted(r["box_fn"].get(fn, ()))), r["role"].get(fn, ""), st, "dataset_nominal" if st == "CONFIRMED_CLEAN" else "", why] + [int(fn in d) for d in r["drop"]])
    lock = {"fid": "ALN-FID-001 v1.1", "seed": cfg["seed"], "thuat_toan": "S1", "khung_sach": "K1", "vung_dem_tam_s": cfg["vung_dem_tam_s"], "fold_cum": r["fold_cum"], "sha256": sha_lock(r["fold_cum"]),
            "sha_nhan_nguon": {f"cable_{c}.json": sha.get(f"cable_{c}.json") for c in CAP}, "kiem": r["kiem"], "r08": "ACCEPTED_RISK (QD 35)", "bang_lop": r["bang_lop"]}
    (out / "split_hydro_lock.json").write_text(json.dumps(lock, ensure_ascii=False, indent=0), encoding="utf-8")
    print("da ghi", out)


if __name__ == "__main__":
    main()
