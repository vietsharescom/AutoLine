"""ALN-EXP-010 — EDA theo nhom vet Hydro (S1–S7) + do dai cum / doan good LineVue (L1–L3). README v0.2 APPROVED.
Nhom vet = (cap, anomaly_id). Chi doc data/raw (khong sua), khong train, CPU.
  python scripts/run_exp.py ALN-EXP-010 -- python experiments/ALN-EXP-010_20261029_GROUP_EDA/group_eda.py --config experiments/ALN-EXP-010_20261029_GROUP_EDA/config.yaml
  --limit-groups N = thu kho (BH-P3): chi N nhom dau, ghi vao runs/ALN-EXP-010/dry/ (khong ghi results/ figs/).
"""
import argparse
import csv
import json
import math
import random
import re
import statistics as st
import sys
from collections import Counter, defaultdict
from itertools import combinations
from pathlib import Path

import cv2
import numpy as np
import yaml

EXP = Path(__file__).resolve().parent
ROOT = EXP.parents[1]
sys.path.insert(0, str(ROOT / "experiments" / "ALN-EXP-000_20261029_EDA_0"))
from eda0 import HY_NAME, LV_FR, LV_VID, cable_band, band_crop, clusters, dhash, mask_green  # noqa: E402  cung dinh nghia EXP-000


def jdump(path, obj):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=1, default=str), encoding="utf-8")


def wcsv(path, header, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)


def pct(v, q):
    v = sorted(v)
    return v[min(len(v) - 1, int(q * len(v)))] if v else None


def summ(v):
    return {"n": len(v), "min": min(v), "trung_vi": st.median(v), "trung_binh": round(st.mean(v), 2), "p75": pct(v, .75),
            "p90": pct(v, .9), "max": max(v)} if v else {"n": 0}


def wilson_half(p, n, z=1.96):
    if not n:
        return None
    den = 1 + z * z / n
    return round(z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / den, 3)


class UF:
    def __init__(self, items):
        self.p = {i: i for i in items}

    def find(self, x):
        while self.p[x] != x:
            self.p[x] = self.p[self.p[x]]
            x = self.p[x]
        return x

    def union(self, a, b):
        self.p[self.find(a)] = self.find(b)

    def groups(self):
        out = defaultdict(list)
        for i in self.p:
            out[self.find(i)].append(i)
        return sorted((sorted(c) for c in out.values()), key=lambda c: (-len(c), c[0]))


# ---------- doc Hydro ----------
def load_hydro(root):
    imgs, boxes = {}, []
    for n in (1, 2, 3):
        d = json.loads((root / f"cable_{n}.json").read_text(encoding="utf-8"))
        cats = {c["id"]: c["name"] for c in d["categories"]}
        for im in d["images"]:
            m = HY_NAME.search(im["file_name"])
            imgs[(n, im["id"])] = {"tep": im["file_name"], "cap": n, "mat": m.group(2), "luot": m.group(3),
                                   "video": f"C{n}_{m.group(2)}{m.group(3)}", "khung": int(m.group(4)), "W": im.get("width", 1920)}
        for a in d["annotations"]:
            at = a.get("attributes", {})
            x, y, w, h = a["bbox"]
            im = imgs[(n, a["image_id"])]
            boxes.append({"img": (n, a["image_id"]), "g": f"C{n}:{at.get('anomaly_id')}", "lop": cats[a["category_id"]],
                          "muc": at.get("gradation"), "x": x, "y": y, "w": w, "h": h, **{k: im[k] for k in ("cap", "mat", "luot", "video", "khung")}})
    return imgs, boxes


# ---------- S4: crop + so sanh ----------
def ssim(a, b):
    a, b = a.astype(np.float64), b.astype(np.float64)
    c1, c2 = (0.01 * 255) ** 2, (0.03 * 255) ** 2
    blur = lambda z: cv2.GaussianBlur(z, (11, 11), 1.5)  # noqa: E731
    ma, mb = blur(a), blur(b)
    va, vb, cab = blur(a * a) - ma * ma, blur(b * b) - mb * mb, blur(a * b) - ma * mb
    return float((((2 * ma * mb + c1) * (2 * cab + c2)) / ((ma * ma + mb * mb + c1) * (va + vb + c2))).mean())


def local_band(gray, cx, half=100):
    """Dai cap cuc bo quanh cot cx (do sang theo hang, cung cach EXP-000) -> (a, b) hoac None. V3."""
    x0, x1 = int(max(0, cx - half)), int(min(gray.shape[1], cx + half))
    if x1 - x0 < 20:
        return None
    prof = cv2.GaussianBlur(gray[:, x0:x1].astype(np.float32).mean(axis=1).reshape(-1, 1), (1, 31), 0).ravel()
    lo, hi = np.percentile(prof, 10), prof.max()
    on = np.append(prof > lo + 0.5 * (hi - lo), False)
    runs, s = [], None
    for i, x in enumerate(on):
        if x and s is None:
            s = i
        elif not x and s is not None:
            runs.append((s, i))
            s = None
    return max(runs, key=lambda t: t[1] - t[0]) if runs else None


def box_features(root, imgs, boxes, cfg):
    """Doc moi anh co box 1 lan -> moi box: crop 64 (dHash / SSIM / pha), crop 128 (ORB), vi tri tuong doi trong dai cap,
    do net trong box, cham mep anh."""
    by_img = defaultdict(list)
    for b in boxes:
        by_img[b["img"]].append(b)
    co = cfg["s4"]["co"]
    for k, L in by_img.items():
        color = cv2.imdecode(np.fromfile(str(root / imgs[k]["tep"]), np.uint8), cv2.IMREAD_COLOR)
        gray = cv2.cvtColor(color, cv2.COLOR_BGR2GRAY)                       # crop / do net: ca anh
        gband = cv2.cvtColor(mask_green(color), cv2.COLOR_BGR2GRAY)          # dai cap: bo dai xanh day anh (CT-007)
        H, W = gray.shape
        for b in L:
            cx, cy = b["x"] + b["w"] / 2, b["y"] + b["h"] / 2
            s = max(b["w"], b["h"]) * cfg["s4"]["gian"] / 2 + cfg["s4"]["them_px"]
            crop = gray[int(max(0, cy - s)):int(min(H, cy + s)), int(max(0, cx - s)):int(min(W, cx + s))]
            b["c64"] = cv2.resize(crop, (co, co), interpolation=cv2.INTER_AREA)
            b["c128"] = cv2.resize(crop, (2 * co, 2 * co), interpolation=cv2.INTER_AREA)
            b["dh"] = dhash(b["c64"])
            band = local_band(gband, cx) if cy < gband.shape[0] else None
            b["vi_tri_dai"] = round((cy - band[0]) / max(1, band[1] - band[0]), 3) if band and band[1] - band[0] > 40 else None
            roi = gray[int(max(0, b["y"])):int(min(H, b["y"] + b["h"])), int(max(0, b["x"])):int(min(W, b["x"] + b["w"]))]
            b["net"] = float(cv2.Laplacian(roi, cv2.CV_64F, ksize=3).var()) if roi.size else 0.0
            b["cham_mep"] = b["x"] <= 1 or b["x"] + b["w"] >= imgs[k]["W"] - 1


ORB = cv2.ORB_create(nfeatures=300, edgeThreshold=15, patchSize=15)
BF = cv2.BFMatcher(cv2.NORM_HAMMING)


def orb_ratio(a, b):
    ka, da = ORB.detectAndCompute(a, None)
    kb, db = ORB.detectAndCompute(b, None)
    if da is None or db is None or len(ka) < 5 or len(kb) < 5:
        return None
    good = [m for m in BF.knnMatch(da, db, k=2) if len(m) == 2 and m[0].distance < 0.75 * m[1].distance]
    return round(len(good) / min(len(ka), len(kb)), 4)


def compare(ba, bb, win):
    """-> hamming, ssim, dinh_pha, ssim_can_chinh, orb, ti_le_co, vi_tri_dai_a, vi_tri_dai_b"""
    a, b = ba["c64"].astype(np.float32), bb["c64"].astype(np.float32)
    (dx, dy), peak = cv2.phaseCorrelate(a, b, win)
    m = np.float32([[1, 0, -dx], [0, 1, -dy]])
    bal = cv2.warpAffine(bb["c64"], m, (a.shape[1], a.shape[0]), borderMode=cv2.BORDER_REFLECT)
    e = 8
    return (bin(ba["dh"] ^ bb["dh"]).count("1"), round(ssim(ba["c64"], bb["c64"]), 4), round(float(peak), 4),
            round(ssim(ba["c64"][e:-e, e:-e], bal[e:-e, e:-e]), 4), orb_ratio(ba["c128"], bb["c128"]),
            round(bb["w"] * bb["h"] / max(1.0, ba["w"] * ba["h"]), 3), ba["vi_tri_dai"], bb["vi_tri_dai"])


# ---------- LineVue L1–L3 ----------
def linevue(root, cfg):
    vids = defaultdict(list)
    for p in root.rglob("*.jpg"):
        vids[LV_VID.search(p.name).group(1)].append((int(LV_FR.search(p.name).group(1)), p.parent.name))
    n_img = sum(len(v) for v in vids.values())
    rows, D = [], defaultdict(list)
    n_cum = 0
    for v in sorted(vids):
        seq = sorted(vids[v])
        an = [f for f, c in seq if c == "anomaly"]
        good = [f for f, c in seq if c == "good"]
        cl = defaultdict(list)
        for f, i in zip(an, clusters(an, cfg["linevue"]["cum_khung"])):
            cl[i].append(f)
        cls = [cl[i] for i in sorted(cl)]
        if v not in cfg["linevue"]["bo_qua_nhom"]:
            n_cum += len(cls)
        runs, cur = [], []
        for f, c in seq:
            if c == "good":
                cur.append(f)
            elif cur:
                runs.append(cur)
                cur = []
        if cur:
            runs.append(cur)
        gaps = [(a[-1], b[0]) for a, b in zip(cls, cls[1:])]
        gap_good = [any(lo < f < hi for f in good) for lo, hi in gaps]
        skip = v in cfg["linevue"]["bo_qua_nhom"]
        if not skip:
            D["anh_moi_cum"] += [len(c) for c in cls]
            D["khung_moi_cum"] += [c[-1] - c[0] for c in cls]
            D["khung_moi_doan_good"] += [r[-1] - r[0] for r in runs]
            D["anh_moi_doan_good"] += [len(r) for r in runs]
            D["khoang_giua_cum"] += [hi - lo for lo, hi in gaps]
            D["khoang_co_good"] += [int(x) for x in gap_good]
        note = "không phải video — không tính" if skip else ("chỉ có anomaly" if not good else ("chỉ có good" if not an else ""))
        rows.append([v, len(seq), len(an), len(good), len(cls), st.median([len(c) for c in cls]) if cls else "",
                     st.median([c[-1] - c[0] for c in cls]) if cls else "", len(runs),
                     st.median([r[-1] - r[0] for r in runs]) if runs else "", st.median([len(r) for r in runs]) if runs else "",
                     len(gaps), sum(gap_good), st.median([hi - lo for lo, hi in gaps]) if gaps else "", note])
    dist = {k: summ(v) for k, v in D.items() if k != "khoang_co_good"}
    dist["khoang_giua_cum_co_anh_good"] = {"co": sum(D["khoang_co_good"]), "tong": len(D["khoang_co_good"])}
    return {"anh": n_img, "cum": n_cum, "video": rows, "phan_bo": dist}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", required=True)
    ap.add_argument("--limit-groups", type=int, default=0)
    args = ap.parse_args()
    cfg = yaml.safe_load(Path(args.config).read_text(encoding="utf-8"))
    dry = args.limit_groups > 0
    out = ROOT / "runs" / "ALN-EXP-010" / "dry" if dry else EXP
    res, figd = out / "results", out / "figs"
    hroot = ROOT / cfg["data"]["hydro"]
    imgs, boxes = load_hydro(hroot)

    # ---- T1 doi chieu (tren toan bo, truoc khi gioi han) ----
    dc = cfg["doi_chieu"]
    G_all = defaultdict(list)
    for b in boxes:
        G_all[b["g"]].append(b)
    lv = linevue(ROOT / cfg["data"]["linevue"], cfg)
    actual = {"hydro_khung": len(imgs), "hydro_khung_co_box": len({b["img"] for b in boxes}), "hydro_box": len(boxes),
              "hydro_nhom": len(G_all), "hydro_cap_nhom_lop": len({(b["g"], b["lop"]) for b in boxes}),
              "hydro_lop": len({b["lop"] for b in boxes}),
              "hydro_nhom_hai_mat": sum(1 for v in G_all.values() if len({b["mat"] for b in v}) == 2),
              "linevue_anh": lv["anh"], "linevue_cum_30": lv["cum"]}
    t1 = {k: {"mong_doi": dc[k], "thuc_te": actual[k], "khop": dc[k] == actual[k]} for k in dc}

    groups = sorted(G_all, key=lambda s: (int(s[1]), s))
    if dry:
        groups = groups[:args.limit_groups]
        boxes = [b for b in boxes if b["g"] in set(groups)]
    G = {g: G_all[g] for g in groups}
    classes = sorted({b["lop"] for b in boxes})

    # ---- thong tin nhom ----
    info = {}
    for g in groups:
        bs = G[g]
        pv = defaultdict(list)
        for b in bs:
            pv[b["video"]].append(b)
        info[g] = {"cap": bs[0]["cap"], "lop": sorted({b["lop"] for b in bs}), "box": len(bs), "khung": len({b["img"] for b in bs}),
                   "video": sorted(pv), "luot": sorted({b["luot"] for b in bs}), "mat": sorted({b["mat"] for b in bs}),
                   "khung_video": {v: len({b["img"] for b in L}) for v, L in pv.items()},
                   "range": {v: (min(b["khung"] for b in L), max(b["khung"] for b in L)) for v, L in pv.items()},
                   "box_lop": dict(Counter(b["lop"] for b in bs)), "muc": sorted({str(b["muc"]) for b in bs})}

    # ---- S1 do phuc tap nhom ----
    ncls = [len(info[g]["lop"]) for g in groups]
    co = {c: {d: 0 for d in classes} for c in classes}
    for g in groups:
        L = info[g]["lop"]
        if len(L) == 1:
            co[L[0]][L[0]] += 1
        for a, b in combinations(L, 2):
            co[a][b] += 1
            co[b][a] += 1
    s1 = {"so_lop_moi_nhom": dict(sorted(Counter(ncls).items())), "thong_ke": summ(ncls),
          "nhom_nhieu_lop": {g: info[g]["lop"] for g in groups if len(info[g]["lop"]) > 1},
          "luot_gan_lop_them": sum(n - 1 for n in ncls),
          "to_hop": dict(Counter(" + ".join(info[g]["lop"]) for g in groups if len(info[g]["lop"]) > 1).most_common()),
          "ma_tran_ghi_chu": "đường chéo = nhóm chỉ có đúng 1 lớp đó; ngoài chéo = số nhóm có cả 2 lớp"}

    # ---- S2 box / nhom + tach 3 nguon ----
    gf = {(b["g"], b["img"]) for b in boxes}
    gfc = {(b["g"], b["img"], b["lop"]) for b in boxes}
    a_src = len(gf)
    b_src = len(gfc) - len(gf)
    c_src = len(boxes) - len(gfc)
    nbox = [info[g]["box"] for g in groups]
    s2 = {"box_moi_nhom": summ(nbox),
          "theo_lop": {c: summ([info[g]["box_lop"][c] for g in groups if c in info[g]["lop"]]) for c in classes},
          "theo_cap": {f"C{n}": summ([info[g]["box"] for g in groups if info[g]["cap"] == n]) for n in (1, 2, 3)},
          "tach_3_nguon": {"a_nhom_khung": a_src, "b_them_do_nhieu_lop": b_src, "c_them_do_cung_lop_tach_box": c_src,
                           "kiem_tong": a_src + b_src + c_src == len(boxes), "box": len(boxes),
                           "giai_thich": "box = (a) số cặp (nhóm, khung) + (b) lớp thứ 2–n của nhóm trên cùng khung + (c) box cùng lớp thừa trên cùng khung"}}

    # ---- S3 khung / luot ----
    kv = [n for g in groups for n in info[g]["khung_video"].values()]
    s3 = {"khung_moi_nhom_video": summ(kv), "so_video_moi_nhom": dict(sorted(Counter(len(info[g]["video"]) for g in groups).items())),
          "so_luot_moi_nhom": dict(sorted(Counter(len(info[g]["luot"]) for g in groups).items())),
          "lop_theo_luot": {c: {p: sum(1 for g in groups if c in info[g]["lop"] and any(b["luot"] == p and b["lop"] == c for b in G[g]))
                                for p in ("01", "02", "03")} for c in classes}}
    vids_all = sorted({b["video"] for b in boxes})
    fpp_rows = [[g, info[g]["cap"], ", ".join(info[g]["lop"])] + [info[g]["khung_video"].get(v, 0) for v in vids_all] + [info[g]["khung"]]
                for g in groups]

    # ---- S6 dong gop tung luot ----
    vis_rows, only1 = [], []
    for g in groups:
        for c in info[g]["lop"]:
            per = defaultdict(list)
            for b in G[g]:
                if b["lop"] == c:
                    per[b["video"]].append(b["w"] * b["h"])
            med = {v: st.median(a) for v, a in per.items()}
            mx = max(med.values())
            for v in info[g]["video"]:
                if v in med:
                    r = med[v] / mx
                    lvl = "rõ" if r >= cfg["s6"]["ro"] else ("một phần" if r >= cfg["s6"]["mot_phan"] else "rất nhỏ")
                    vis_rows.append([g, c, v, len(per[v]), round(med[v]), round(r, 3), lvl])
                else:
                    vis_rows.append([g, c, v, 0, 0, 0, "không có"])
            if len(per) == 1 and len(info[g]["video"]) > 1:
                only1.append([g, c, next(iter(per))])
    s6 = {"muc_thay": dict(Counter(r[6] for r in vis_rows)), "lop_chi_thay_1_video_trong_khi_nhom_co_nhieu_video": len(only1),
          "chi_tiet_chi_1_video": only1,
          "theo_lop": {c: dict(Counter(r[6] for r in vis_rows if r[1] == c)) for c in classes}}

    # S6+: (nhom, lop) co it nhat 1 luot "ro" va it nhat 1 luot "rat nho" / "khong co"
    lv_map = defaultdict(set)
    for r in vis_rows:
        lv_map[(r[0], r[1])].add(r[6])
    s6["ro_va_rat_nho_hoac_khong"] = sum(1 for s in lv_map.values() if "rõ" in s and ({"rất nhỏ", "không có"} & s))
    s6["tong_cap_nhom_lop"] = len(lv_map)

    # S1+: phan bo so lop / nhom theo tung lop chinh
    s1["so_lop_theo_lop"] = {c: dict(sorted(Counter(len(info[g]["lop"]) for g in groups if c in info[g]["lop"]).items())) for c in classes}

    # S3+: khung khong co box cua nhom nhung nam trong khoang theo doi (khung dau -> cuoi) o tung video
    vid_frames = defaultdict(list)
    for k, im in imgs.items():
        vid_frames[im["video"]].append((im["khung"], k))
    img_groups = defaultdict(set)
    for b in boxes:
        img_groups[b["img"]].add(b["g"])
    kk_rows = []
    for g in groups:
        for v, (lo, hi) in info[g]["range"].items():
            inr = [k for f, k in vid_frames[v] if lo <= f <= hi]
            no_g = [k for k in inr if g not in img_groups.get(k, set())]
            kk_rows.append([g, v, lo, hi, len(inr), len(inr) - len(no_g), len(no_g), sum(1 for k in no_g if not img_groups.get(k))])
    s3["khung_trong_khoang"] = {"cap_nhom_video": len(kk_rows), "co_khung_trong_khong_box": sum(1 for r in kk_rows if r[6] > 0),
                                "tong_khung_trong": sum(r[6] for r in kk_rows), "trong_do_khung_sach": sum(r[7] for r in kk_rows),
                                "khung_trong_moi_cap": summ([r[6] for r in kk_rows])}

    # ---- S4 giong nhau trong luot vs giua luot (+ S4+: SSIM can chinh, ORB, ti le co, vi tri trong dai cap) ----
    box_features(hroot, imgs, boxes, cfg)
    win = cv2.createHanningWindow((cfg["s4"]["co"], cfg["s4"]["co"]), cv2.CV_32F)
    within, cross = [], []
    for g in groups:
        for c in info[g]["lop"]:
            per = defaultdict(list)
            for b in G[g]:
                if b["lop"] == c:
                    per[b["video"]].append(b)
            mids = []
            for v, L in sorted(per.items()):
                L.sort(key=lambda b: (b["khung"], b["x"]))
                seen = {}
                for b in L:  # 1 box / khung (box lon nhat) de so khung lien nhau
                    if b["khung"] not in seen or b["w"] * b["h"] > seen[b["khung"]]["w"] * seen[b["khung"]]["h"]:
                        seen[b["khung"]] = b
                Lk = [seen[k] for k in sorted(seen)]
                for a, b in zip(Lk, Lk[1:]):
                    within.append([g, c, v, a["khung"], b["khung"], *compare(a, b, win)])
                mids.append((v, Lk[len(Lk) // 2]))
            for (v1, a), (v2, b) in combinations(mids, 2):
                cross.append([g, c, f"{v1}↔{v2}", a["khung"], b["khung"], *compare(a, b, win)])

    def s4sum(rows):
        col = lambda i: [r[i] for r in rows if r[i] is not None]  # noqa: E731
        return {"cap": len(rows), "hamming": summ(col(5)), "ssim": summ(col(6)), "dinh_pha": summ(col(7)), "ssim_can_chinh": summ(col(8)),
                "orb_ti_le_khop": summ(col(9)), "ti_le_co_b_tren_a": summ(col(10)),
                "lech_vi_tri_dai": summ([abs(r[12] - r[11]) for r in rows if r[11] is not None and r[12] is not None]),
                "cap_co_vi_tri_dai": sum(1 for r in rows if r[11] is not None and r[12] is not None)}
    s4 = {"trong_luot": s4sum(within), "giua_luot": s4sum(cross),
          "ghi_chu": "chỉ báo số, không kết luận trùng bằng một ngưỡng (README T5). Hamming nhỏ / SSIM lớn / đỉnh pha lớn / ORB lớn = giống; "
                     "lệch vị trí trong dải cáp: 0 = cùng chỗ trên mặt cắt, lớn = vết xoay ra chỗ khác (V3, dải cáp đo cục bộ)"}

    # ---- S7+: tang luot / phien + dieu kien anh ----
    luot = {}
    for p in ("01", "02", "03"):
        bs = [b for b in boxes if b["luot"] == p]
        luot[p] = {"box": len(bs), "nhom": len({b["g"] for b in bs}), "lop": dict(Counter(b["lop"] for b in bs)),
                   "dien_tich_box_trung_vi": round(st.median([b["w"] * b["h"] for b in bs])) if bs else None,
                   "net_box_trung_vi": round(st.median([b["net"] for b in bs])) if bs else None}
    rng_c = random.Random(cfg["seed"])
    dk_rows = []
    for v in sorted(vid_frames):
        sample = rng_c.sample(vid_frames[v], min(cfg["s7"]["mau_dieu_kien_anh"], len(vid_frames[v])))
        for f, k in sample:
            color = cv2.imdecode(np.fromfile(str(hroot / imgs[k]["tep"]), np.uint8), cv2.IMREAD_COLOR)
            gm = cv2.cvtColor(mask_green(color), cv2.COLOR_BGR2GRAY)
            ax_, a_, b_ = cable_band(gm)
            bc = band_crop(gm, ax_, a_, b_)
            dk_rows.append([v, imgs[k]["cap"], imgs[k]["luot"], f, round(float(gm.mean()), 1),
                            round(float(cv2.Laplacian(bc, cv2.CV_64F, ksize=3).var()), 1) if bc.size else None, b_ - a_])
    dk = {}
    for key, idx in (("video", 0), ("cap", 1), ("luot", 2)):
        grp = defaultdict(list)
        for r in dk_rows:
            grp[r[idx]].append(r)
        dk[key] = {str(kk): {"khung_mau": len(L), "sang_tv": st.median([r[4] for r in L]),
                             "net_tv": st.median([r[5] for r in L if r[5] is not None]), "dai_cap_tv": st.median([r[6] for r in L])}
                   for kk, L in sorted(grp.items())}
    s7plus = {"theo_luot": luot, "dieu_kien_anh": dk}

    # ---- S8 thu gon khung F0 / F1 / F2 (chi so sanh) ----
    def frame_info(g, v):
        per = defaultdict(list)
        for b in G[g]:
            if b["video"] == v:
                per[b["img"]].append(b)
        out = []
        for k, L in per.items():
            big = max(L, key=lambda b: b["w"] * b["h"])
            out.append({"img": k, "khung": imgs[k]["khung"], "dt": sum(b["w"] * b["h"] * (0.5 if b["cham_mep"] else 1) for b in L),
                        "net": max(b["net"] for b in L), "lop": {b["lop"] for b in L}, "dh": big["dh"], "box": len(L)})
        return sorted(out, key=lambda x: x["khung"])
    pick = {"F0": defaultdict(list), "F1": defaultdict(list), "F2": defaultdict(list)}
    cand_rows = []
    for g in groups:
        for v in info[g]["video"]:
            fr = frame_info(g, v)
            pick["F0"][g] += [x["img"] for x in fr]
            f1 = max(fr, key=lambda x: (x["dt"], x["net"]))
            pick["F1"][g].append(f1["img"])
            pick["F2"][g].append(f1["img"])
            rest = [x for x in fr if x["img"] != f1["img"]]
            f2 = None
            if rest:
                new_cls = [x for x in rest if x["lop"] - f1["lop"]]
                if new_cls:
                    f2 = max(new_cls, key=lambda x: (x["dt"], x["net"]))
                else:
                    vis = [x for x in rest if x["dt"] >= 0.5 * max(y["dt"] for y in fr)] or rest
                    f2 = max(vis, key=lambda x: (bin(x["dh"] ^ f1["dh"]).count("1"), x["dt"]))
                pick["F2"][g].append(f2["img"])
            rep = ";".join(str(x["khung"]) for x in fr)
            cand_rows.append(["F1", g, v, f1["khung"], imgs[f1["img"]]["tep"], len(fr), sum(x["box"] for x in fr), rep, ""])
            if f2:
                cand_rows.append(["F2", g, v, f2["khung"], imgs[f2["img"]]["tep"], len(fr), sum(x["box"] for x in fr), rep,
                                  "lớp mới" if f2["lop"] - f1["lop"] else "khác hình nhiều nhất"])
    all_box_imgs = {b["img"] for b in boxes}
    pairs_gc = {(b["g"], b["lop"]) for b in boxes}
    pairs_gv = {(b["g"], b["video"]) for b in boxes}
    th = {}
    for name, pk in pick.items():
        K = {k for L in pk.values() for k in L}
        kept_g = {g: set(L) for g, L in pk.items()}
        div = []
        for g, L in kept_g.items():
            dhs = [max((b for b in G[g] if b["img"] == k), key=lambda b: b["w"] * b["h"])["dh"] for k in L]
            if len(dhs) > 1:
                div.append(st.mean(bin(a ^ b).count("1") for a, b in combinations(dhs, 2)))
        th[name] = {"khung_giu": len(K), "khung_co_box": len(all_box_imgs), "giam_khung": round(1 - len(K) / len(all_box_imgs), 3),
                    "phu_nhom": round(sum(1 for g in groups if kept_g.get(g)) / len(groups), 4),
                    "phu_nhom_lop": round(sum(1 for g, c in pairs_gc if any(b["img"] in kept_g.get(g, ()) and b["lop"] == c for b in G[g])) / len(pairs_gc), 4),
                    "phu_box": round(sum(1 for b in boxes if b["img"] in K) / len(boxes), 4),
                    "phu_luot_nhom_video": round(sum(1 for g, v in pairs_gv if any(imgs[k]["video"] == v for k in kept_g.get(g, ()))) / len(pairs_gv), 4),
                    "da_dang_hamming_tb": round(st.mean(div), 2) if div else None}
    s8_ok = all(th[n]["phu_nhom"] == 1 and th[n]["phu_luot_nhom_video"] == 1 for n in ("F1", "F2"))

    # ---- S5 nhom doc lap theo lop ----
    s5 = []
    for c in classes:
        gs = [g for g in groups if c in info[g]["lop"]]
        bs = [b for b in boxes if b["lop"] == c]
        mp = sum(1 for g in gs if len({b["luot"] for b in G[g] if b["lop"] == c}) > 1)
        s5.append([c, len({b["img"] for b in bs}), len(bs), len(gs), len(gs) - mp, mp,
                   sum(1 for g in gs if info[g]["cap"] == 1), sum(1 for g in gs if info[g]["cap"] == 2), sum(1 for g in gs if info[g]["cap"] == 3),
                   sum(1 for g in gs if len(info[g]["lop"]) > 1), "chưa đủ kết luận (< %d)" % cfg["lop_it_nhom"] if len(gs) < cfg["lop_it_nhom"] else ""])

    # ---- S7 do nhay split ----
    img_g = defaultdict(set)
    for b in boxes:
        img_g[b["img"]].add(b["g"])
    by_vid = defaultdict(list)
    for g in groups:
        for v, (lo, hi) in info[g]["range"].items():
            by_vid[v].append((lo, hi, g))

    def comps_at(buf):
        uf = UF(groups)
        for gs in img_g.values():
            for a, b in combinations(sorted(gs), 2):
                uf.union(a, b)
        if buf > 0:
            for L in by_vid.values():
                for (l1, h1, g1), (l2, h2, g2) in combinations(L, 2):
                    if l1 <= h2 + buf and l2 <= h1 + buf:
                        uf.union(g1, g2)
        return uf.groups()
    sens = []
    for buf in cfg["s7"]["vung_dem_do_nhay"]:
        cs = comps_at(buf)
        sens.append({"vung_dem": buf, "so_cum": len(cs), "cum_lon_nhat": len(cs[0]), "nhom_dung_rieng": sum(len(c) == 1 for c in cs),
                     "cum_lon_nhat_ti_le": round(len(cs[0]) / len(groups), 3)})
    comps = comps_at(cfg["s7"]["gop_cum_vung_dem"])
    cid = {g: i for i, c in enumerate(comps) for g in c}
    total = Counter(c for g in groups for c in info[g]["lop"])
    PB = cfg["s7"]["bo_train_vung_dem"]
    clean = [(im["video"], im["khung"]) for k, im in imgs.items() if k not in img_g and (not dry)]

    def cls_vec(gs):
        return Counter(c for g in gs for c in info[g]["lop"])

    def evaluate(name, eval_set):
        E = set(eval_set)
        rng_e = defaultdict(list)
        for g in E:
            for v, (lo, hi) in info[g]["range"].items():
                rng_e[v].append((lo - PB, hi + PB))
        inb = lambda v, f: any(lo <= f <= hi for lo, hi in rng_e.get(v, []))  # noqa: E731
        bad = [b for b in boxes if b["g"] not in E and inb(b["video"], b["khung"])]
        train_imgs = {b["img"] for b in boxes if b["g"] not in E} - {b["img"] for b in bad}
        eval_imgs = {b["img"] for b in boxes if b["g"] in E}
        ve = cls_vec(E)
        r2 = [c for c in classes if ve[c] < cfg["luat"]["r2_nhom_toi_thieu"]]
        return {"phuong_an": name, "nhom_cham": len(E), "box_cham": sum(info[g]["box"] for g in E),
                "nhom_cham_theo_lop": {c: ve[c] for c in classes},
                "ktc_theo_lop": {c: wilson_half(cfg["s7"]["ktc_recall_gia_dinh"], ve[c]) for c in classes},
                "lop_R2_khong_ket_luan": r2,
                "train_bo_vung_dem": {"box": len(bad), "khung": len({b["img"] for b in bad}), "nhom": len({b["g"] for b in bad}),
                                      "khung_sach": sum(1 for v, f in clean if inb(v, f))},
                "khung_dung_chung_train_cham": len(train_imgs & eval_imgs)}

    rng = random.Random(cfg["seed"])
    best = None
    p = cfg["s7"]["holdout"]
    for _ in range(cfg["s7"]["so_lan_tim"]):
        pick = [c for c in comps if rng.random() < p]
        tg = [g for c in pick for g in c]
        if not tg:
            continue
        v = cls_vec(tg)
        loss = sum(abs(v[c] / total[c] - p) for c in classes) + 3 * abs(len(tg) / len(groups) - p) + sum(5 for c in classes if v[c] == 0)
        if best is None or loss < best[0]:
            best = (loss, tg)
    hold = evaluate(f"holdout {p:.0%} theo cụm", best[1])

    k = cfg["s7"]["k"]
    rng = random.Random(cfg["seed"])
    best_f = None
    for _ in range(max(1, cfg["s7"]["so_lan_tim"] // 5)):
        order = comps[:]
        rng.shuffle(order)
        order.sort(key=len, reverse=True)
        folds = [[] for _ in range(k)]
        for c in order:
            cv = cls_vec(c)
            need = [sum(cls_vec(f)[x] for x in cv) + 0.01 * len(f) for f in folds]
            folds[need.index(min(need))].extend(c)
        score = sum(min(cls_vec(f)[c] for f in folds) for c in classes) - 0.01 * (max(map(len, folds)) - min(map(len, folds)))
        if best_f is None or score > best_f[0]:
            best_f = (score, [sorted(f) for f in folds])
    folds = best_f[1]
    kf = [evaluate(f"fold {i + 1}", f) for i, f in enumerate(folds)]
    kfold = {"phuong_an": f"{k}-fold theo cụm", "fold": kf,
             "nhom_cham_gop_theo_lop": {c: total[c] for c in classes},
             "ktc_gop_theo_lop": {c: wilson_half(cfg["s7"]["ktc_recall_gia_dinh"], total[c]) for c in classes},
             "lop_R2_khong_ket_luan_khi_gop": [c for c in classes if total[c] < cfg["luat"]["r2_nhom_toi_thieu"]]}
    loco = [evaluate(f"giữ cáp {n} làm test", [g for g in groups if info[g]["cap"] == n]) for n in (1, 2, 3)]

    # ---- T7 ap luat ----
    r3 = len(hold["lop_R2_khong_ket_luan"]) >= cfg["luat"]["r3_so_lop_toi_da"]
    r4 = [x["phuong_an"] for x in loco if not x["lop_R2_khong_ket_luan"]]
    t7 = {"R1": f"đơn vị chia = cụm nhóm chung khung: {len(comps)} cụm (lớn nhất {len(comps[0])} nhóm)",
          "R2_holdout": hold["lop_R2_khong_ket_luan"],
          "R3": ("holdout làm %d / %d lớp rơi vào R2 → đề xuất k-fold theo cụm cho phần chấm phát triển; holdout chỉ báo số tổng"
                 % (len(hold["lop_R2_khong_ket_luan"]), len(classes))) if r3 else "holdout giữ được: < %d lớp rơi vào R2" % cfg["luat"]["r3_so_lop_toi_da"],
          "R4": ("giữ cáp đạt R4: " + ", ".join(r4)) if r4 else "không cáp nào đủ ≥ %d nhóm cho mọi lớp → không đề xuất giữ 1 cáp làm test" % cfg["luat"]["r2_nhom_toi_thieu"],
          "de_xuat": "k-fold theo cụm" if r3 else "holdout theo cụm"}

    # ---- ghi ket qua ----
    jdump(res / "group_complexity.json", s1)
    jdump(res / "boxes_per_group.json", s2)
    jdump(res / "similarity_analysis.json", s4)
    jdump(res / "split_sensitivity.json", {"vung_dem": sens, "holdout": hold, "kfold": kfold, "giu_1_cap": loco, "T7": t7})
    jdump(res / "summary.json", {"dry_run": dry, "T1": t1,
                                 "S1": {k_: s1[k_] for k_ in ("so_lop_moi_nhom", "thong_ke", "luot_gan_lop_them", "so_lop_theo_lop")},
                                 "S2": s2, "S3": s3, "S4": s4,
                                 "S6": {k_: s6[k_] for k_ in ("muc_thay", "lop_chi_thay_1_video_trong_khi_nhom_co_nhieu_video",
                                                              "ro_va_rat_nho_hoac_khong", "tong_cap_nhom_lop")},
                                 "S7_vung_dem": sens, "S7_plus": s7plus, "S8": th, "T9_S8_phu_100": s8_ok, "T7": t7, "linevue": lv["phan_bo"]})
    jdump(res / "thinning_compare.json", {"phuong_an": th, "T9_phu_nhom_va_luot_100": s8_ok,
                                          "ghi_chu": "chỉ so sánh; số khung / lượt do EXP-001 chốt (README v0.3 S8)"})
    wcsv(res / "thinning_candidates.csv", ["phuong_an", "nhom", "video", "khung_giu", "tep", "khung_cua_nhom_trong_video", "box_cua_nhom_trong_video",
                                          "cac_khung_duoc_thay", "ly_do_F2"], cand_rows)
    wcsv(res / "khung_trong_khoang.csv", ["nhom", "video", "khung_dau", "khung_cuoi", "khung_trong_khoang", "khung_co_box_nhom", "khung_khong_box_nhom",
                                         "trong_do_khung_sach"], kk_rows)
    wcsv(res / "dieu_kien_anh.csv", ["video", "cap", "luot", "khung", "sang_tb", "net_laplacian_dai_cap", "be_rong_dai_cap_px"], dk_rows)
    jdump(res / "s7_luot_dieu_kien.json", s7plus)
    wcsv(res / "group_summary.csv", ["nhom", "cap", "lop", "so_lop", "muc", "box", "khung", "so_video", "video", "mat", "cum_chung_khung",
                                    "holdout", "fold"],
         [[g, info[g]["cap"], ";".join(info[g]["lop"]), len(info[g]["lop"]), ";".join(info[g]["muc"]), info[g]["box"], info[g]["khung"],
           len(info[g]["video"]), ";".join(info[g]["video"]), "".join(info[g]["mat"]), cid[g], "cham" if g in set(best[1]) else "train",
           next(i + 1 for i, f in enumerate(folds) if g in f)] for g in groups])
    wcsv(res / "group_class_matrix.csv", ["lop"] + classes, [[c] + [co[c][d] for d in classes] for c in classes])
    wcsv(res / "frames_per_pass.csv", ["nhom", "cap", "lop"] + vids_all + ["tong_khung"], fpp_rows)
    wcsv(res / "pass_visibility.csv", ["nhom", "lop", "video", "box", "dien_tich_trung_vi", "ti_le_so_luot_lon_nhat", "muc_thay"], vis_rows)
    wcsv(res / "similarity_pairs.csv", ["nhom", "lop", "video", "khung_a", "khung_b", "hamming", "ssim", "dinh_pha", "ssim_can_chinh", "orb",
                                       "ti_le_co_b_a", "vi_tri_dai_a", "vi_tri_dai_b", "loai"],
         [r + ["trong_luot"] for r in within] + [r + ["giua_luot"] for r in cross])
    wcsv(res / "split_candidates.csv", ["nhom", "cap", "cum", "holdout", "fold", "cap_test_neu_giu_cap"],
         [[g, info[g]["cap"], cid[g], "cham" if g in set(best[1]) else "train", next(i + 1 for i, f in enumerate(folds) if g in f), info[g]["cap"]]
          for g in groups])
    wcsv(res / "linevue_cluster_gap.csv", ["video", "anh", "anomaly", "good", "cum", "anh_moi_cum_tv", "khung_moi_cum_tv", "doan_good",
                                          "khung_moi_doan_good_tv", "anh_moi_doan_good_tv", "khoang_giua_cum", "khoang_co_good",
                                          "khoang_giua_cum_tv", "ghi_chu"], lv["video"])
    wcsv(res / "s5_nhom_theo_lop.csv", ["lop", "khung", "box", "nhom", "nhom_1_luot", "nhom_nhieu_luot", "nhom_cap1", "nhom_cap2", "nhom_cap3",
                                       "nhom_nhieu_lop", "canh_bao"], s5)

    # ---- hinh: moi hinh tra loi 1 cau hoi, cot so nguyen, 1 dong he qua ----
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    figd.mkdir(parents=True, exist_ok=True)

    def bar_int(vals, title, xl, yl, note, name):
        cnt = Counter(vals)
        fig, ax = plt.subplots(figsize=(8, 3.8))
        xs = list(range(min(cnt), max(cnt) + 1))
        ax.bar(xs, [cnt.get(x, 0) for x in xs], width=0.85, color="#2f6f5e")
        ax.set(title=title, xlabel=xl, ylabel=yl)
        fig.text(0.01, 0.01, note, fontsize=8, style="italic")
        fig.tight_layout(rect=(0, 0.05, 1, 1))
        fig.savefig(figd / name, dpi=120)
        plt.close(fig)
    bar_int(ncls, "S1 — Một nhóm vết thường có mấy lớp?", "số lớp / nhóm", "số nhóm",
            "→ FID-000: chấm theo lớp phải đếm theo cặp (nhóm, lớp); nhóm nhiều lớp làm các lớp không độc lập", "s1_lop_moi_nhom.png")
    bar_int(nbox, "S2 — Một nhóm vết cần bao nhiêu box?", "box / nhóm (mỗi cột = 1 giá trị)", "số nhóm",
            "→ FID-000: chấm theo box bị vài nhóm dài chi phối → đếm theo nhóm", "s2_box_moi_nhom.png")
    bar_int(kv, "S3 — Trong MỘT video (mặt × lượt), một nhóm hiện trên mấy khung?", "khung / (nhóm, video)", "số (nhóm, video)",
            "→ EXP-001: số khung giữ lại mỗi lượt", "s3_khung_moi_luot.png")
    fig, ax = plt.subplots(figsize=(8, 3.8))
    ax.hist([[r[5] for r in within], [r[5] for r in cross]], bins=range(0, 66, 2), label=["trong lượt (khung liền nhau)", "giữa lượt (cùng nhóm, lớp)"],
            color=["#2f6f5e", "#9a6a00"])
    ax.set(title="S4 — Vùng quanh vết: trong lượt giống nhau hơn giữa lượt?", xlabel="Hamming dHash 64 bit (nhỏ = giống)", ylabel="số cặp")
    ax.legend()
    fig.text(0.01, 0.01, "→ EXP-001: bỏ khung trong lượt; giữ các lượt khác nhau nếu khác biệt lớn", fontsize=8, style="italic")
    fig.tight_layout(rect=(0, 0.05, 1, 1))
    fig.savefig(figd / "s4_trong_vs_giua_luot.png", dpi=120)
    plt.close(fig)
    fig, ax = plt.subplots(figsize=(8, 3.8))
    bottom = np.zeros(len(classes))
    for n, col in zip((1, 2, 3), ("#2f6f5e", "#9a6a00", "#5b6fa8")):
        vals = np.array([r[5 + n] for r in s5])
        ax.bar(classes, vals, bottom=bottom, label=f"cáp {n}", color=col)
        bottom += vals
    ax.axhline(cfg["lop_it_nhom"], color="red", ls="--", lw=1)
    ax.set(title="S5 — Mỗi lớp có bao nhiêu nhóm vết độc lập (theo cáp)?", ylabel="số nhóm")
    ax.tick_params(axis="x", rotation=20, labelsize=8)
    ax.legend(fontsize=8)
    fig.text(0.01, 0.01, f"→ QĐ 11 / FID-001: lớp dưới vạch đỏ ({cfg['lop_it_nhom']}) chưa đủ kết luận theo lớp", fontsize=8, style="italic")
    fig.tight_layout(rect=(0, 0.05, 1, 1))
    fig.savefig(figd / "s5_nhom_theo_lop_cap.png", dpi=120)
    plt.close(fig)
    fig, ax = plt.subplots(figsize=(8, 3.8))
    ax.plot([s["vung_dem"] for s in sens], [s["so_cum"] for s in sens], "o-", color="#2f6f5e")
    for s in sens:
        ax.annotate(f"lớn nhất {s['cum_lon_nhat']}", (s["vung_dem"], s["so_cum"]), fontsize=7, xytext=(3, 3), textcoords="offset points")
    ax.set(title="S7 — Gộp nhóm theo vùng đệm: còn bao nhiêu cụm độc lập?", xlabel="vùng đệm (khung, cùng video)", ylabel="số cụm")
    fig.text(0.01, 0.01, "→ FID-001: chọn gộp theo chung khung + bỏ khung train trong vùng đệm (Andy tin #118)", fontsize=8, style="italic")
    fig.tight_layout(rect=(0, 0.05, 1, 1))
    fig.savefig(figd / "s7_vung_dem.png", dpi=120)
    plt.close(fig)

    # ---- Excel gom bang cho Andy doc ----
    from openpyxl import Workbook
    from openpyxl.styles import Font, PatternFill
    from openpyxl.utils import get_column_letter
    wb = Workbook()
    head, fill = Font(bold=True, color="FFFFFF"), PatternFill("solid", fgColor="2F6F5E")

    def sheet(name, title, header, rows):
        ws = wb.create_sheet(name)
        ws.cell(1, 1, title).font = Font(bold=True)
        for j, h in enumerate(header, 1):
            c = ws.cell(3, j, h)
            c.font, c.fill = head, fill
            ws.column_dimensions[get_column_letter(j)].width = max(11, min(40, len(str(h)) + 2))
        for i, r in enumerate(rows, 4):
            for j, v in enumerate(r, 1):
                ws.cell(i, j, v if not isinstance(v, (list, dict)) else json.dumps(v, ensure_ascii=False))
        ws.freeze_panes = "B4"
    ws = wb.active
    ws.title = "TOM_TAT"
    lines = [f"ALN-EXP-010 — EDA theo nhóm vết Hydro + LineVue L1–L3 ({'THỬ KHÔ' if dry else 'chính thức'}). Số V0 từ data/raw. Kết luận: README §4–§5",
             f"T1 đối chiếu: {sum(v['khop'] for v in t1.values())} / {len(t1)} khớp",
             f"S1 số lớp / nhóm: {s1['so_lop_moi_nhom']} · lượt gán lớp thêm {s1['luot_gan_lop_them']}",
             f"S2 box / nhóm: {s2['box_moi_nhom']} · tách 3 nguồn: {s2['tach_3_nguon']}",
             f"S3 khung / (nhóm, video): {s3['khung_moi_nhom_video']} · số video / nhóm {s3['so_video_moi_nhom']} · số lượt / nhóm {s3['so_luot_moi_nhom']}",
             f"S4 Hamming trong lượt: {s4['trong_luot']['hamming']} · giữa lượt: {s4['giua_luot']['hamming']}",
             f"S6 mức thấy: {s6['muc_thay']}",
             f"S7 cụm chung khung: {len(comps)} (lớn nhất {len(comps[0])}) · T7 đề xuất: {t7['de_xuat']}",
             f"T7 R3: {t7['R3']}", f"T7 R4: {t7['R4']}",
             f"S3+ khung trống trong khoảng theo dõi: {s3['khung_trong_khoang']}",
             f"S6+ (nhóm, lớp) có lượt rõ và lượt rất nhỏ / không có: {s6['ro_va_rat_nho_hoac_khong']} / {s6['tong_cap_nhom_lop']}",
             f"S8: " + " · ".join(f"{n} giữ {x['khung_giu']} khung (giảm {x['giam_khung']:.0%}), phủ box {x['phu_box']:.0%}, phủ (nhóm, lớp) {x['phu_nhom_lop']:.0%}"
                                 for n, x in th.items()) + f" · T9 phủ nhóm + lượt 100 %: {s8_ok}"]
    for i, t in enumerate(lines, 1):
        ws.cell(i, 1, t)
    ws.column_dimensions["A"].width = 180
    sheet("S1_MA_TRAN", "S1 — lớp × lớp: đường chéo = nhóm chỉ 1 lớp đó; ngoài chéo = số nhóm có cả 2", ["lớp"] + classes,
          [[c] + [co[c][d] for d in classes] for c in classes])
    sheet("S2_THEO_LOP", "S2 — box / nhóm theo lớp", ["lớp", "n", "min", "trung vị", "trung bình", "p75", "p90", "max"],
          [[c] + [s2["theo_lop"][c].get(x) for x in ("n", "min", "trung_vi", "trung_binh", "p75", "p90", "max")] for c in classes])
    sheet("S3_KHUNG_VIDEO", "S3 — khung của mỗi nhóm trong từng video", ["nhóm", "cáp", "lớp"] + vids_all + ["tổng khung"], fpp_rows)
    sheet("S5_NHOM_THEO_LOP", "S5 — nhóm độc lập theo lớp", ["lớp", "khung", "box", "nhóm", "nhóm 1 lượt", "nhóm nhiều lượt", "cáp 1", "cáp 2",
                                                            "cáp 3", "nhóm nhiều lớp", "cảnh báo"], s5)
    sheet("S6_MUC_THAY", "S6 — (nhóm, lớp, video): mức thấy", ["nhóm", "lớp", "video", "box", "diện tích tv", "tỉ lệ / lượt lớn nhất", "mức"], vis_rows)
    sheet("S7_VUNG_DEM", "S7 — độ nhạy vùng đệm (gộp)", ["vùng đệm", "số cụm", "cụm lớn nhất", "nhóm đứng riêng", "tỉ lệ cụm lớn nhất"],
          [[s["vung_dem"], s["so_cum"], s["cum_lon_nhat"], s["nhom_dung_rieng"], s["cum_lon_nhat_ti_le"]] for s in sens])
    sch = [hold] + kf + loco
    sheet("S7_PHUONG_AN", f"S7 — nhóm phía chấm theo lớp (KTC ± với recall {cfg['s7']['ktc_recall_gia_dinh']}) + box train bỏ do vùng đệm ±{PB} khung",
          ["phương án", "nhóm chấm", "box chấm"] + classes + ["lớp R2", "box train bỏ", "khung sạch trong vùng đệm", "khung dùng chung"],
          [[x["phuong_an"], x["nhom_cham"], x["box_cham"]] + [f"{x['nhom_cham_theo_lop'][c]} (±{x['ktc_theo_lop'][c]})" for c in classes]
           + [", ".join(x["lop_R2_khong_ket_luan"]), x["train_bo_vung_dem"]["box"], x["train_bo_vung_dem"]["khung_sach"], x["khung_dung_chung_train_cham"]]
           for x in sch]
          + [[kfold["phuong_an"] + " — gộp", len(groups), len(boxes)] + [f"{total[c]} (±{kfold['ktc_gop_theo_lop'][c]})" for c in classes]
             + [", ".join(kfold["lop_R2_khong_ket_luan_khi_gop"]), "", "", ""]])
    sheet("S1_LOP_THEO_LOP", "S1+ — trong các nhóm có lớp X: bao nhiêu nhóm có 1 / 2 / 3 lớp", ["lớp", "1 lớp", "2 lớp", "3 lớp"],
          [[c] + [s1["so_lop_theo_lop"][c].get(n, 0) for n in (1, 2, 3)] for c in classes])
    sheet("S3_KHUNG_TRONG", "S3+ — khung không có box của nhóm nhưng nằm trong khoảng theo dõi (khung đầu → cuối) ở từng video",
          ["nhóm", "video", "khung đầu", "khung cuối", "khung trong khoảng", "khung có box nhóm", "khung không box nhóm", "trong đó khung sạch"], kk_rows)
    sheet("S4_CAP", "S4 — từng cặp: trong lượt (khung liền nhau) / giữa lượt (khung giữa mỗi lượt), cùng nhóm cùng lớp",
          ["nhóm", "lớp", "video", "khung a", "khung b", "hamming", "ssim", "đỉnh pha", "ssim căn chỉnh", "orb", "tỉ lệ cỡ b/a", "vị trí dải a",
           "vị trí dải b", "loại"], [r + ["trong lượt"] for r in within] + [r + ["giữa lượt"] for r in cross])
    sheet("S4_TOM_TAT", "S4 — tóm tắt (trung vị, p25 = n/a, xem JSON để đủ)", ["chỉ số", "trong lượt", "giữa lượt"],
          [[m, s4["trong_luot"][m].get("trung_vi") if isinstance(s4["trong_luot"][m], dict) else s4["trong_luot"][m],
            s4["giua_luot"][m].get("trung_vi") if isinstance(s4["giua_luot"][m], dict) else s4["giua_luot"][m]]
           for m in ("cap", "hamming", "ssim", "dinh_pha", "ssim_can_chinh", "orb_ti_le_khop", "ti_le_co_b_tren_a", "lech_vi_tri_dai", "cap_co_vi_tri_dai")])
    sheet("S7_LUOT", "S7+ — tầng lượt 01 / 02 / 03", ["lượt", "box", "nhóm", "diện tích box tv", "độ nét box tv", "lớp"],
          [[p, x["box"], x["nhom"], x["dien_tich_box_trung_vi"], x["net_box_trung_vi"], x["lop"]] for p, x in luot.items()])
    sheet("S7_DIEU_KIEN", "S7+ — điều kiện ảnh theo video / cáp / lượt (trung vị trên khung mẫu)", ["nhóm theo", "giá trị", "khung mẫu", "sáng", "nét", "dải cáp px"],
          [[key, kk, x["khung_mau"], x["sang_tv"], x["net_tv"], x["dai_cap_tv"]] for key in ("cap", "luot", "video") for kk, x in dk[key].items()])
    sheet("S8_F0_F1_F2", "S8 — so sánh thu gọn khung (chỉ so sánh; EXP-001 chọn)",
          ["phương án", "khung giữ", "khung có box", "giảm khung", "phủ nhóm", "phủ (nhóm, lớp)", "phủ box", "phủ (nhóm, video)", "đa dạng Hamming tb"],
          [[n, x["khung_giu"], x["khung_co_box"], x["giam_khung"], x["phu_nhom"], x["phu_nhom_lop"], x["phu_box"], x["phu_luot_nhom_video"],
            x["da_dang_hamming_tb"]] for n, x in th.items()])
    sheet("S8_UNG_VIEN", "S8 — khung đại diện F1 / F2 + ánh xạ về các khung được thay", ["phương án", "nhóm", "video", "khung giữ", "tệp",
                                                                                      "khung của nhóm", "box của nhóm", "các khung được thay", "lý do F2"], cand_rows)
    sheet("LV_L1_L3", "LineVue — độ dài cụm, đoạn good, khoảng giữa cụm theo video",
          ["video", "ảnh", "anomaly", "good", "cụm", "ảnh/cụm tv", "khung/cụm tv", "đoạn good", "khung/đoạn good tv", "ảnh/đoạn good tv",
           "khoảng giữa cụm", "khoảng có ảnh good", "khoảng tv (khung)", "ghi chú"], lv["video"])
    wb.save(res / "KET_QUA_EXP010.xlsx")

    fig, ax = plt.subplots(figsize=(8, 3.8))
    names = list(th)
    xs = np.arange(len(names))
    ax.bar(xs - 0.2, [th[n]["khung_giu"] for n in names], 0.4, color="#2f6f5e", label="khung giữ")
    ax2 = ax.twinx()
    ax2.plot(xs, [th[n]["phu_box"] for n in names], "o-", color="#9a6a00", label="phủ box")
    ax2.plot(xs, [th[n]["phu_nhom_lop"] for n in names], "s--", color="#5b6fa8", label="phủ (nhóm, lớp)")
    ax2.set_ylim(0, 1.05)
    ax.set_xticks(xs, names)
    ax.set(title="S8 — Giữ ít khung hơn thì mất bao nhiêu box / lớp?", ylabel="khung giữ")
    ax2.set_ylabel("tỉ lệ phủ")
    fig.legend(loc="upper right", fontsize=8)
    fig.text(0.01, 0.01, "→ EXP-001: chọn số khung / lượt theo luật phủ vết ≥ 99 % / 100 %, giảm ≥ 50 % (S8 chỉ so sánh)", fontsize=8, style="italic")
    fig.tight_layout(rect=(0, 0.05, 1, 1))
    fig.savefig(figd / "s8_f0_f1_f2.png", dpi=120)
    plt.close(fig)

    print(json.dumps({"dry_run": dry, "S8": th, "T9_S8": s8_ok, "T1_lech": {k_: v for k_, v in t1.items() if not v["khop"]}, "nhom": len(groups),
                      "kiem_tong_S2": s2["tach_3_nguon"]["kiem_tong"], "cum": len(comps), "T7": t7,
                      "holdout_R2": hold["lop_R2_khong_ket_luan"], "khung_dung_chung": [hold["khung_dung_chung_train_cham"]] + [f["khung_dung_chung_train_cham"] for f in kf]},
                     ensure_ascii=False, indent=1))
    return 0 if all(v["khop"] for v in t1.values()) and s2["tach_3_nguon"]["kiem_tong"] and s8_ok else 1


if __name__ == "__main__":
    sys.exit(main())
