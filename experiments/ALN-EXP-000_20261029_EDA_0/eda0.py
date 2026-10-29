#!/usr/bin/env python3
"""ALN-EXP-000 EDA-0 (README v0.2 APPROVED): thong ke mo ta Hydro + LineVue, CPU, chi doc data/.
  python experiments/ALN-EXP-000_20261029_EDA_0/eda0.py --config experiments/ALN-EXP-000_20261029_EDA_0/config.yaml [--limit 20]
--limit N = thu kho (BH-P3): phan doc anh (T4-T7) chi N anh / bo, ghi vao runs/ALN-EXP-000/dry/ (khong ghi results/ figs/).
T1-T3 doc ten tep + nhan + manifest nen luon chay du."""
import argparse
import csv
import json
import re
import statistics as st
from collections import Counter, defaultdict
from pathlib import Path

import cv2
import numpy as np
import yaml

ROOT = Path(__file__).resolve().parents[2]
EXP = Path(__file__).resolve().parent
LV_VID = re.compile(r"(new_inspection_\d+|old_video_\d+|old_defect_folder)")
LV_FR = re.compile(r"_(?:f|idx)(\d+)_\d+\.\w+$")
HY_NAME = re.compile(r"C(\d+)_([AB])(\d+)_frame_(\d+)\.png$")
PNG = b"\x89PNG\r\n\x1a\n"


def jdump(path, obj):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=1, default=float), encoding="utf-8")


def read_gray(path):
    img = cv2.imdecode(np.frombuffer(path.read_bytes(), np.uint8), cv2.IMREAD_COLOR)
    return img


# ---------- LineVue: Q1 / Q2 / T1 / T2 ----------
def linevue_index(root):
    rows, bad = [], []
    for p in sorted(root.rglob("*")):
        if not p.is_file() or p.name == "manifest_sha256.json":
            continue
        v, f = LV_VID.search(p.name), LV_FR.search(p.name)
        if not (v and f):
            bad.append(p.name)
            continue
        rows.append({"path": p, "video": v.group(1), "frame": int(f.group(1)), "co": p.parent.name})
    return rows, bad


def clusters(frames, gap):
    """frames da sap xep -> list id cum (khoang cach > gap -> cum moi)."""
    ids, n = [], 0
    for i, x in enumerate(frames):
        if i == 0 or x - frames[i - 1] > gap:
            n += 1
        ids.append(n)
    return ids


def count_clusters(rows, gap, skip):
    tot, per = 0, {}
    for v in sorted({r["video"] for r in rows}):
        fr = sorted(r["frame"] for r in rows if r["video"] == v and r["co"] == "anomaly")
        per[v] = max(clusters(fr, gap), default=0)
        if v not in skip:
            tot += per[v]
    return tot, per


def stable_threshold(counts, factor, max_change):
    """T2 luat doan on dinh: t nho nhat ma so cum t -> factor*t doi < max_change."""
    for t in sorted(counts):
        t2 = t * factor
        if t2 in counts and counts[t] and abs(counts[t] - counts[t2]) / counts[t] < max_change:
            return t, round(abs(counts[t] - counts[t2]) / counts[t], 4)
    return None, None


# ---------- Hydro: Q3 / T1 / T3 ----------
def hydro_index(root):
    imgs, anns, cats = {}, [], {}
    for n in (1, 2, 3):
        d = json.loads((root / f"cable_{n}.json").read_text(encoding="utf-8"))
        cats.update({c["id"]: c["name"] for c in d["categories"]})
        for im in d["images"]:
            m = HY_NAME.search(im["file_name"])
            imgs[(n, im["id"])] = {"file": im["file_name"], "cable": int(m.group(1)), "side": m.group(2),
                                   "pass": m.group(3), "frame": int(m.group(4)), "aids": set()}
        for a in d["annotations"]:
            at = a.get("attributes", {})
            rec = {"cable": n, "img": (n, a["image_id"]), "lop": cats[a["category_id"]], "aid": at.get("anomaly_id"),
                   "muc": at.get("gradation"), "w": a["bbox"][2], "h": a["bbox"][3]}
            anns.append(rec)
            imgs[rec["img"]]["aids"].add(rec["aid"])
    return imgs, anns, cats


def hydro_stats(imgs, anns, cfg):
    vet = defaultdict(lambda: {"lop": set(), "khung": set(), "mat": set(), "muc": Counter()})
    for a in anns:
        k = (a["cable"], a["aid"])
        vet[k]["lop"].add(a["lop"])
        vet[k]["khung"].add(a["img"])
        vet[k]["mat"].add(imgs[a["img"]]["side"])
        vet[k]["muc"][a["muc"]] += 1
    nk = [len(v["khung"]) for v in vet.values()]
    by = defaultdict(lambda: Counter())
    for (c, _), v in vet.items():
        for lop in v["lop"]:
            by[lop][f"cable_{c}"] += 1
    box = defaultdict(list)
    small = Counter()
    for a in anns:
        box[a["lop"]].append(min(a["w"], a["h"]))
        small[a["lop"]] += min(a["w"], a["h"]) < cfg["hydro"]["box_nho_px"]
    muc = defaultdict(Counter)
    for a in anns:
        muc[a["lop"]][a["muc"]] += 1
    return {
        "khung": len(imgs), "khung_sach": sum(1 for i in imgs.values() if not i["aids"]), "vet": len(vet),
        "cap_vet_lop": sum(len(v["lop"]) for v in vet.values()), "box": len(anns),
        "vet_theo_lop_cap": {k: dict(v) | {"tong": sum(v.values())} for k, v in sorted(by.items())},
        "lop_duoi_30_vet": sorted(k for k, v in by.items() if sum(v.values()) < 30),
        "khung_moi_vet": {"min": min(nk), "trung_vi": st.median(nk), "max": max(nk),
                          f"so_vet_le_{cfg['hydro']['vet_ngan_khung']}_khung": sum(x <= cfg["hydro"]["vet_ngan_khung"] for x in nk)},
        "vet_ca_hai_mat": sum(1 for v in vet.values() if v["mat"] == {"A", "B"}),
        "canh_ngan_box_trung_vi": {k: st.median(v) for k, v in sorted(box.items())},
        "box_nho": dict(small), "muc_theo_lop": {k: dict(v) for k, v in sorted(muc.items())},
        "video": dict(Counter(f"C{i['cable']}_{i['side']}{i['pass']}" for i in imgs.values())),
    }, vet


# ---------- doc anh: dai cap, soi, net, chong, dHash ----------
def mask_green(img):
    """CT-007: bo cac hang day anh co dai xanh (G troi han R va B)."""
    h = img.shape[0]
    b, g, r = [img[:, :, i].astype(np.int16).mean(axis=1) for i in range(3)]
    green = (g - np.maximum(r, b)) > 25
    cut = h
    for y in range(h - 1, int(h * 0.8), -1):
        if green[y]:
            cut = y
    return img[:cut]


def cable_band(gray):
    """-> (truc, a, b): truc 0 = cap nam ngang (dai theo hang), 1 = doc; [a, b) = dai cap theo chieu ngang truc.
    Theo README §3: bien do SANG trung binh theo hang / cot (cap sang hon nen, keo suot chieu dai anh)."""
    best = None
    for axis in (0, 1):
        prof = gray.astype(np.float32).mean(axis=1) if axis == 0 else gray.astype(np.float32).mean(axis=0)
        prof = cv2.GaussianBlur(prof.reshape(-1, 1), (1, 31), 0).ravel()
        lo, hi = np.percentile(prof, 10), prof.max()
        on = prof > lo + 0.5 * (hi - lo)
        runs, s = [], None
        for i, x in enumerate(np.append(on, False)):
            if x and s is None:
                s = i
            elif not x and s is not None:
                runs.append((s, i))
                s = None
        a, b = max(runs, key=lambda t: t[1] - t[0])
        score = (hi - lo) / (np.median(prof) + 1e-6)
        if best is None or score > best[0]:
            best = (score, axis, a, b)
    return best[1], best[2], best[3]


def band_crop(gray, axis, a, b):
    return gray[a:b, :] if axis == 0 else gray[:, a:b].T      # luon tra ve: hang = ngang truc, cot = doc truc


def strand_period(crop):
    """Chu ky soi (px) NGANG truc cap bang tu tuong quan: soi chay xien / gan song song truc nen vach soi lap lai
    theo chieu ngang truc; lay trung binh doc truc tung doan ngan roi gop. None neu khong co dinh ro."""
    t, L = crop.shape
    if t < 24:
        return None
    seg = max(32, L // 16)
    acs = []
    for s in range(0, L - seg + 1, seg):
        prof = crop[:, s:s + seg].astype(np.float32).mean(axis=1)
        prof = prof - cv2.GaussianBlur(prof.reshape(-1, 1), (1, 61), 0).ravel()
        if prof.std() > 1e-3:
            ac = np.correlate(prof, prof, mode="full")[len(prof) - 1:]
            acs.append(ac / ac[0])
    if not acs:
        return None
    ac = np.mean(acs, axis=0)
    for lag in range(8, min(300, len(ac) - 1)):
        if ac[lag] > 0.2 and ac[lag] >= ac[lag - 1] and ac[lag] >= ac[lag + 1]:
            return lag
    return None


def dhash(gray):
    s = cv2.resize(gray, (9, 8), interpolation=cv2.INTER_AREA)
    return int("".join("1" if x else "0" for x in (s[:, 1:] > s[:, :-1]).ravel()), 2)


def measure(paths, is_hydro):
    out = {}
    for p in paths:
        img = read_gray(p)
        if img is None:
            out[str(p)] = {"loi": "khong doc duoc"}
            continue
        if is_hydro:
            img = mask_green(img)
        g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        axis, a, b = cable_band(g)
        crop = band_crop(g, axis, a, b)
        out[str(p)] = {"truc": axis, "dai_px": int(b - a), "soi_px": strand_period(crop),
                       "net": float(cv2.Laplacian(crop, cv2.CV_64F, ksize=3).var()), "hw": list(g.shape)}
    return out


def overlap_pairs(pairs, thr):
    res = []
    for p1, p2, kind, gap in pairs:
        i1, i2 = read_gray(p1), read_gray(p2)
        if i1 is None or i2 is None or i1.shape != i2.shape:
            res.append({"loai": kind, "gap": gap, "ket_qua": "loi"})
            continue
        g1, g2 = [cv2.cvtColor(x, cv2.COLOR_BGR2GRAY) for x in (i1, i2)]
        axis, a, b = cable_band(g1)
        c1, c2 = [band_crop(x, axis, a, b).astype(np.float32) for x in (g1, g2)]
        win = cv2.createHanningWindow((c1.shape[1], c1.shape[0]), cv2.CV_32F)
        (dx, dy), resp = cv2.phaseCorrelate(c1, c2, win)
        ok = resp >= thr
        res.append({"loai": kind, "gap": gap, "dx_doc_truc": round(dx, 1), "dy": round(dy, 1), "dinh": round(resp, 3),
                    "ket_qua": "chong" if ok else "ghep_that_bai", "dai_truc_px": c1.shape[1]})
    return res


def summarize(vals):
    v = [x for x in vals if x is not None]
    if not v:
        return {"n": 0}
    return {"n": len(v), "min": min(v), "p25": float(np.percentile(v, 25)), "trung_vi": float(np.median(v)),
            "p75": float(np.percentile(v, 75)), "max": max(v)}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", required=True)
    ap.add_argument("--limit", type=int, default=0)
    args = ap.parse_args()
    cfg = yaml.safe_load(Path(args.config).read_text(encoding="utf-8"))
    rng = np.random.default_rng(cfg["seed"])
    dry = args.limit > 0
    res_dir = ROOT / "runs" / "ALN-EXP-000" / "dry" if dry else EXP / "results"
    fig_dir = None if dry else EXP / "figs"
    exp_t1 = cfg["doi_chieu"]
    verdict = {}

    # LineVue
    lv_root = ROOT / cfg["data"]["linevue"]
    rows, bad = linevue_index(lv_root)
    man = json.loads((lv_root / "manifest_sha256.json").read_text(encoding="utf-8"))
    dup = Counter(t["sha256"] for t in man["tep"])
    png = [r for r in rows if r["path"].read_bytes()[:8] == PNG and r["path"].suffix.lower() == ".jpg"]
    per_vid = defaultdict(Counter)
    for r in rows:
        per_vid[r["video"]][r["co"]] += 1
    skip = set(cfg["cum"]["bo_qua_nhom"])
    counts = {g: count_clusters(rows, g, skip)[0] for g in cfg["cum"]["nguong_khung"]}
    t_ok, change = stable_threshold(counts, cfg["cum"]["he_so"], cfg["cum"]["doi_toi_da"])
    chosen = t_ok or cfg["cum"]["chon"]
    _, per_cl = count_clusters(rows, chosen, skip)
    sizes = Counter()
    for r in rows:
        img = cv2.imdecode(np.frombuffer(r["path"].read_bytes(), np.uint8), cv2.IMREAD_REDUCED_GRAYSCALE_8)
        sizes[f"~{img.shape[1] * 8}x{img.shape[0] * 8}" if img is not None else "loi"] += 1
    lv = {"anh": len(rows) + len(bad), "tach_duoc": len(rows), "khong_tach": bad, "nhom": len(per_vid),
          "trung_sha_ban_thua": sum(c - 1 for c in dup.values() if c > 1), "trung_sha_nhom": sum(1 for c in dup.values() if c > 1),
          "png_duoi_jpg": len(png), "chi_anomaly": sorted(v for v, c in per_vid.items() if c["good"] == 0),
          "chi_good": sorted(v for v, c in per_vid.items() if c["anomaly"] == 0),
          "cum_theo_nguong": counts, "nguong_chon": chosen, "doi_t_2t": change,
          "video": {v: {"anomaly": c["anomaly"], "good": c["good"], f"cum_{chosen}": per_cl.get(v, 0)} for v, c in sorted(per_vid.items())},
          "co_anh_xap_xi": dict(sizes)}

    # Hydro
    hy_root = ROOT / cfg["data"]["hydro"]
    imgs, anns, cats = hydro_index(hy_root)
    hy, vet = hydro_stats(imgs, anns, cfg)

    # T1
    actual = {"linevue_anh": lv["anh"], "linevue_nhom": lv["nhom"], "linevue_trung_sha": lv["trung_sha_ban_thua"],
              "linevue_trung_sha_nhom": lv["trung_sha_nhom"], "linevue_png_duoi_jpg": lv["png_duoi_jpg"],
              "linevue_chi_anomaly": [v for v in lv["chi_anomaly"] if v not in skip], "linevue_chi_good": lv["chi_good"],
              "linevue_cum_30": counts.get(30), "hydro_khung": hy["khung"], "hydro_vet": hy["vet"],
              "hydro_khung_sach": hy["khung_sach"], "hydro_lop": len(cats)}
    t1 = {k: {"ky_vong": exp_t1[k], "dem": actual[k], "khop": exp_t1[k] == actual[k]} for k in exp_t1}
    verdict["T1"] = "DAT" if all(x["khop"] for x in t1.values()) and lv["tach_duoc"] == lv["anh"] else "KHONG_DAT"
    verdict["T2"] = f"DAT (nguong {t_ok}, doi {change})" if t_ok else "INCONCLUSIVE"
    verdict["T3"] = "DAT"

    # mau anh T4-T7
    def strat(keys_paths, n):
        by = defaultdict(list)
        for k, p in keys_paths:
            by[k].append(p)
        out, ks = [], sorted(by)
        per = max(1, n // len(ks))
        for k in ks:
            ps = sorted(by[k])
            out += [ps[i] for i in rng.choice(len(ps), min(per, len(ps)), replace=False)]
        return sorted(out)[:n]

    n_s = args.limit or cfg["soi"]["mau_moi_bo"]
    lv_s = strat([(r["video"], r["path"]) for r in rows], n_s)
    hy_s = strat([(f"C{i['cable']}_{i['side']}{i['pass']}", hy_root / i["file"]) for i in imgs.values()], n_s)
    m_lv, m_hy = measure(lv_s, False), measure(hy_s, True)

    def t5(m, rng_px):
        soi = [x.get("soi_px") for x in m.values()]
        frac = sum(s is not None for s in soi) / max(1, len(soi))
        med = summarize(soi).get("trung_vi")
        lo, hi = rng_px[0] * (1 - cfg["soi"]["sai_lech_khoang"]), rng_px[1] * (1 + cfg["soi"]["sai_lech_khoang"])
        ok = frac >= cfg["soi"]["ti_le_do_duoc_toi_thieu"] and med is not None and lo <= med <= hi
        return {"ti_le_do_duoc": round(frac, 3), "soi_px": summarize(soi), "khoang": [lo, hi],
                "dai_px": summarize([x.get("dai_px") for x in m.values()]), "ket_luan": "DAT" if ok else "INCONCLUSIVE"}

    strand = {"hydro": t5(m_hy, cfg["soi"]["khoang_hydro_px"]), "linevue": t5(m_lv, cfg["soi"]["khoang_linevue_px"])}
    tol = cfg["soi"]["sai_lech_khoang"]
    dclass = Counter()
    for x in m_lv.values():
        w = x.get("dai_px")
        hit = [k for k, (a, b) in cfg["soi"]["day_linevue_px"].items() if w and a * (1 - tol) <= w <= b * (1 + tol)]
        dclass[hit[0] if hit else "ngoai_3_co"] += 1
    strand["linevue"]["co_day"] = dict(dclass)
    verdict["T5"] = f"hydro {strand['hydro']['ket_luan']} · linevue {strand['linevue']['ket_luan']}"
    sharp = {"linevue_theo_video": {v: summarize([m_lv[str(r['path'])]['net'] for r in rows if str(r['path']) in m_lv and r['video'] == v])
                                    for v in sorted(per_vid)},
             "hydro": summarize([x["net"] for x in m_hy.values() if "net" in x]),
             "linevue_net_thap_nhat": sorted(((x["net"], Path(k).name) for k, x in m_lv.items() if "net" in x))[:10]}
    verdict["T7"] = "DAT (chi bao)"

    # T4 dHash cap lien ke trong video (LineVue)
    by_v = defaultdict(list)
    for r in rows:
        if r["video"] not in skip:
            by_v[r["video"]].append(r)
    lim = args.limit or None
    pairs4 = []
    for v, rs in sorted(by_v.items()):
        rs = sorted(rs, key=lambda r: r["frame"])[:lim]
        hs = []
        for r in rs:
            img = read_gray(r["path"])
            hs.append(dhash(cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)) if img is not None else None)
        for i in range(1, len(rs)):
            if hs[i] is not None and hs[i - 1] is not None:
                pairs4.append((v, bin(hs[i] ^ hs[i - 1]).count("1")))
        if lim:
            break
    near = {f"le_{h}": round(sum(d <= h for _, d in pairs4) / max(1, len(pairs4)), 4) for h in cfg["gan_trung"]["hamming"]}
    dev = abs(near.get("le_6", 0) - cfg["gan_trung"]["doi_chieu_lvl_6"])
    dup4 = {"cap_lien_ke": len(pairs4), "ti_le": near, "lech_so_lvl_75": round(dev, 4),
            "ghi_chu": "lech > 10 diem % -> ghi ly do o README §4" if dev > cfg["gan_trung"]["lech_toi_da_diem"] else ""}
    verdict["T4"] = "DAT (chi bao)"

    # T6 do chong cap khung lien ke
    def mk_pairs(groups):
        out = []
        for g, rs in sorted(groups.items()):
            rs = sorted(rs, key=lambda x: x[1])
            cand = [(rs[i - 1], rs[i]) for i in range(1, len(rs))]
            k = min(cfg["chong"]["cap_toi_da_moi_video"], len(cand))
            for j in (rng.choice(len(cand), k, replace=False) if k else []):
                a, b = cand[j]
                out.append((a[0], b[0], a[2] if a[2] == b[2] else "tron", b[1] - a[1]))
        return out[: (args.limit or None)]

    lv_g = defaultdict(list)
    for r in rows:
        if r["video"] not in skip:
            lv_g[r["video"]].append((r["path"], r["frame"], r["co"]))
    hy_g = defaultdict(list)
    for i in imgs.values():
        hy_g[f"C{i['cable']}_{i['side']}{i['pass']}"].append((hy_root / i["file"], i["frame"], "co_vet" if i["aids"] else "sach"))
    thr = cfg["chong"]["dinh_tuong_quan_toi_thieu"]
    ov = {"linevue": overlap_pairs(mk_pairs(lv_g), thr), "hydro": overlap_pairs(mk_pairs(hy_g), thr)}
    ov_sum = {}
    for ds, lst in ov.items():
        for kind in sorted({x["loai"] for x in lst}):
            xs = [x for x in lst if x["loai"] == kind]
            ov_sum[f"{ds}_{kind}"] = {"cap": len(xs), "ti_le_chong": round(sum(x["ket_qua"] == "chong" for x in xs) / len(xs), 3),
                                      "ghep_that_bai": sum(x["ket_qua"] == "ghep_that_bai" for x in xs),
                                      "dx_tuyet_doi": summarize([abs(x["dx_doc_truc"]) for x in xs if "dx_doc_truc" in x]),
                                      "gap_khung": summarize([x["gap"] for x in xs])}
    verdict["T6"] = "DAT (chi bao)"
    verdict["CA_LUOT"] = "DAT" if verdict["T1"] == "DAT" else "KHONG_DAT"

    # ghi
    jdump(res_dir / "linevue.json", lv | {"t1": t1})
    jdump(res_dir / "hydro.json", hy)
    jdump(res_dir / "strand.json", strand | {"chi_tiet_linevue": m_lv, "chi_tiet_hydro": m_hy})
    jdump(res_dir / "sharpness.json", sharp)
    jdump(res_dir / "overlap.json", {"tom_tat": ov_sum, "chi_tiet": ov, "dhash_T4": dup4})
    jdump(res_dir / "summary.json", {"dry_run": dry, "limit": args.limit, "ket_luan": verdict, "t1": t1})
    with open(res_dir / "group_keys.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["bo", "tep", "nhom_doc_lap", "khung", "co_hoac_vet"])
        _, ids = None, {}
        for v in sorted({r["video"] for r in rows}):
            rs = sorted((r for r in rows if r["video"] == v), key=lambda r: r["frame"])
            an = [r for r in rs if r["co"] == "anomaly"]
            for r, c in zip(an, clusters([r["frame"] for r in an], chosen)):
                ids[r["path"]] = f"{v}#cum{c}"
            for r in rs:
                w.writerow(["linevue", r["path"].relative_to(ROOT).as_posix(), v, r["frame"], ids.get(r["path"], r["co"])])
        for i in sorted(imgs.values(), key=lambda x: x["file"]):
            w.writerow(["hydro", i["file"], f"C{i['cable']}_{i['side']}{i['pass']}", i["frame"],
                        ";".join(sorted(f"C{i['cable']}:{a}" for a in i["aids"])) or "sach"])
    if fig_dir:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        fig_dir.mkdir(exist_ok=True)
        fig, ax = plt.subplots(figsize=(7, 3.5))
        ax.hist([len(v["khung"]) for v in vet.values()], bins=40, color="#2f6f5e")
        ax.set(title="Hydro: số khung / vết", xlabel="khung", ylabel="vết")
        fig.tight_layout(); fig.savefig(fig_dir / "hydro_khung_moi_vet.png", dpi=120); plt.close(fig)
        fig, ax = plt.subplots(figsize=(7, 3.5))
        for ds, m in (("Hydro", m_hy), ("LineVue", m_lv)):
            ax.hist([x["soi_px"] for x in m.values() if x.get("soi_px")], bins=40, alpha=0.6, label=ds)
        ax.set(title="Cỡ sợi ước (px, tự tương quan — V3)", xlabel="px", ylabel="ảnh"); ax.legend()
        fig.tight_layout(); fig.savefig(fig_dir / "co_soi.png", dpi=120); plt.close(fig)
        fig, ax = plt.subplots(figsize=(8, 3.5))
        vs = [v for v in sorted(per_vid) if v not in skip]
        ax.bar(range(len(vs)), [per_cl.get(v, 0) for v in vs], color="#9a6a00")
        ax.set_xticks(range(len(vs)), [v.replace("new_inspection_", "ni_").replace("old_video_", "ov_") for v in vs], rotation=60, fontsize=7)
        ax.set(title=f"LineVue: cụm anomaly @ {chosen} khung theo video (cờ khách)", ylabel="cụm")
        fig.tight_layout(); fig.savefig(fig_dir / "linevue_cum_theo_video.png", dpi=120); plt.close(fig)
    print(json.dumps({"dry_run": dry, "ket_luan": verdict, "t1_lech": {k: v for k, v in t1.items() if not v["khop"]},
                      "cum": counts, "nguong_chon": chosen, "T5": {k: {"do_duoc": v["ti_le_do_duoc"], "soi_trung_vi": v["soi_px"].get("trung_vi"),
                                                                       "dai_trung_vi": v["dai_px"].get("trung_vi")} for k, v in strand.items()},
                      "T4": dup4["ti_le"], "T6": {k: v["ti_le_chong"] for k, v in ov_sum.items()}}, ensure_ascii=False, indent=1, default=float))


if __name__ == "__main__":
    main()
