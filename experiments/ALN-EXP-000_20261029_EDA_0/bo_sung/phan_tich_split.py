"""ALN-EXP-000 bo sung (Andy tin #103): phan tich Hydro sau hon de chon cach split.
1 lop theo nhom vet · 2 do phuc tap nhom · 3 box / nhom · 4 khung / luot · 5 da dang goc nhin · 6 lop x nhom · 7 kha thi holdout.
Nhom vet = (cap, anomaly_id). Chi doc data/raw/cableinspect_ad (khong sua), khong train.
Chay: python experiments/ALN-EXP-000_20261029_EDA_0/bo_sung/phan_tich_split.py
"""
import json
import math
import random
import re
import statistics as st
from collections import Counter, defaultdict
from itertools import combinations
from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter

EXP = Path(__file__).resolve().parents[1]
ROOT = EXP.parents[1]
HY = ROOT / "data/raw/cableinspect_ad"
OUT = EXP / "bo_sung" / "ALN-EXP-000_PHAN_TICH_SPLIT_HYDRO.xlsx"
OUT_JSON = EXP / "bo_sung" / "phan_tich_split.json"
NAME = re.compile(r"C(\d+)_([AB])(\d+)_frame_(\d+)\.png$")
SEED = 20261029
BUFFER = 30        # so khung: 2 vet cung video cach <= 30 khung -> canh nhau (vung dem CT-005)
SMALL = 32         # canh ngan box < 32 px = box nho / goc khuat
TEST_SHARE = 0.20
N_SEARCH = 5000
K_FOLD = 5


# ---------- doc du lieu ----------
def load():
    imgs, boxes = {}, []
    for n in (1, 2, 3):
        d = json.loads((HY / f"cable_{n}.json").read_text(encoding="utf-8"))
        cats = {c["id"]: c["name"] for c in d["categories"]}
        for im in d["images"]:
            m = NAME.search(im["file_name"])
            imgs[(n, im["id"])] = {"tep": im["file_name"], "cap": n, "mat": m.group(2), "luot": m.group(3),
                                   "video": f"C{n}_{m.group(2)}{m.group(3)}", "khung": int(m.group(4))}
        for a in d["annotations"]:
            at = a.get("attributes", {})
            x, y, w, h = a["bbox"]
            boxes.append({"img": (n, a["image_id"]), "g": f"C{n}:{at.get('anomaly_id')}", "lop": cats[a["category_id"]],
                          "muc": at.get("gradation"), "w": w, "h": h, "y": y + h / 2, "x0": x, "y0": y})
    for b in boxes:
        b.update({k: imgs[b["img"]][k] for k in ("cap", "mat", "luot", "video", "khung")})
    return imgs, boxes


# ---------- union-find ----------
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
        return list(out.values())


def pct(v, q):
    v = sorted(v)
    return v[min(len(v) - 1, int(q * len(v)))] if v else None


def lv_stats():
    """LineVue: cum anomaly @30 (cung luat eda0) + doan good lien tiep (theo thu tu so khung trong video)."""
    import sys
    sys.path.insert(0, str(EXP))
    from eda0 import LV_FR, LV_VID, clusters
    root = ROOT / "data/raw/linevue"
    vids = defaultdict(list)
    for p in root.rglob("*.jpg"):
        vids[LV_VID.search(p.name).group(1)].append((int(LV_FR.search(p.name).group(1)), p.parent.name))
    rows, all_n, all_len, all_glen, all_gn, all_gap = [], [], [], [], [], []
    for v in sorted(vids):
        if v == "old_defect_folder":
            continue
        seq = sorted(vids[v])
        an = [f for f, c in seq if c == "anomaly"]
        good = [f for f, c in seq if c == "good"]
        ids = clusters(an, 30)
        cl = defaultdict(list)
        for f, i in zip(an, ids):
            cl[i].append(f)
        cls = [cl[i] for i in sorted(cl)]
        runs, cur = [], []
        for f, c in seq:                       # doan good = cac anh good lien nhau, khong xen anh anomaly
            if c == "good":
                cur.append(f)
            elif cur:
                runs.append(cur); cur = []
        if cur:
            runs.append(cur)
        gaps = [(a[-1], b[0]) for a, b in zip(cls, cls[1:])]
        gap_good = sum(1 for lo, hi in gaps if any(lo < f < hi for f in good))
        n_img = [len(c) for c in cls]
        lens = [c[-1] - c[0] for c in cls]
        glen = [r[-1] - r[0] for r in runs]
        all_n += n_img; all_len += lens; all_glen += glen; all_gn += [len(r) for r in runs]; all_gap += [hi - lo for lo, hi in gaps]
        note = "chỉ có anomaly — không biết đâu là cáp sạch" if not good else ("chỉ có good" if not an else "")
        rows.append([v, len(cls), st.median(n_img) if n_img else None, max(n_img, default=None),
                     st.median(lens) if lens else None, max(lens, default=None), len(good), len(runs),
                     st.median(glen) if glen else None, st.median([len(r) for r in runs]) if runs else None,
                     st.median([hi - lo for lo, hi in gaps]) if gaps else None,
                     f"{gap_good}/{len(gaps)}" if gaps else "-", note])
    dist = []
    for name, v in (("Ảnh / cụm anomaly", all_n), ("Độ dài cụm anomaly (khung)", all_len),
                    ("Độ dài đoạn good (khung)", all_glen), ("Ảnh / đoạn good", all_gn),
                    ("Khoảng giữa 2 cụm anomaly liền nhau (khung)", all_gap)):
        dist.append([name, len(v), min(v), pct(v, .25), st.median(v), pct(v, .75), pct(v, .9), max(v)])
    return {"video": rows, "phan_bo": dist}


def view_similarity(boxes, imgs):
    """PILOT S4: crop quanh box (gian 1,5x, ve 64x64 xam) -> dHash; so khung lien nhau CUNG luot vs khung giua (median) cua 2 luot KHAC."""
    import sys
    import cv2
    import numpy as np
    sys.path.insert(0, str(EXP))
    from eda0 import dhash
    per = defaultdict(lambda: defaultdict(list))
    for b in boxes:
        per[(b["g"], b["lop"])][b["video"]].append(b)
    cache = {}

    def code(b):
        k = (b["img"], b["x0"], b["y0"])
        if k not in cache:
            img = cv2.imdecode(np.fromfile(str(HY / imgs[b["img"]]["tep"]), np.uint8), cv2.IMREAD_GRAYSCALE)
            cx, cy = b["x0"] + b["w"] / 2, b["y0"] + b["h"] / 2
            s = max(b["w"], b["h"]) * 0.75 + 16
            crop = img[int(max(0, cy - s)):int(cy + s), int(max(0, cx - s)):int(cx + s)]
            cache[k] = dhash(cv2.resize(crop, (64, 64), interpolation=cv2.INTER_AREA))
        return cache[k]

    within, cross = [], []
    for (g, lop), vids in per.items():
        mids = []
        for v, L in vids.items():
            L.sort(key=lambda b: b["khung"])
            for a, b in zip(L, L[1:]):
                within.append(bin(code(a) ^ code(b)).count("1"))
            mids.append(L[len(L) // 2])
        for a, b in combinations(mids, 2):
            cross.append(bin(code(a) ^ code(b)).count("1"))
    return within, cross


def cid_of(comps, g):
    return next(i for i, c in enumerate(comps) if g in c)


def wilson_half(p, n, z=1.96):
    if n == 0:
        return None
    den = 1 + z * z / n
    return round(z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / den, 3)


def main():
    imgs, boxes = load()
    G = defaultdict(list)
    for b in boxes:
        G[b["g"]].append(b)
    groups = sorted(G, key=lambda s: (int(s[1]), s))
    classes = sorted({b["lop"] for b in boxes})

    # ---- thong tin tung nhom ----
    info = {}
    for g in groups:
        bs = G[g]
        per_vid = defaultdict(list)
        for b in bs:
            per_vid[b["video"]].append(b)
        area_vid = {v: st.median([b["w"] * b["h"] for b in L]) for v, L in per_vid.items()}
        h_in = [max(b["h"] for b in L) / max(1, min(b["h"] for b in L)) for L in per_vid.values() if len(L) >= 3]
        frames = {b["img"] for b in bs}
        info[g] = {
            "cap": bs[0]["cap"], "lop": sorted({b["lop"] for b in bs}), "muc": sorted({str(b["muc"]) for b in bs}),
            "box": len(bs), "khung": len(frames), "video": sorted(per_vid), "mat": sorted({b["mat"] for b in bs}),
            "luot": sorted({b["luot"] for b in bs}),
            "khung_luot": {v: len({b["img"] for b in L}) for v, L in per_vid.items()},
            "box_lop": dict(Counter(b["lop"] for b in bs)),
            "dt_giua_luot": round(max(area_vid.values()) / max(1, min(area_vid.values())), 2) if len(area_vid) > 1 else 1.0,
            "cao_trong_luot": round(max(h_in), 2) if h_in else None,
            "ti_le_box_nho": round(sum(min(b["w"], b["h"]) < SMALL for b in bs) / len(bs), 3),
            "range": {v: (min(b["khung"] for b in L), max(b["khung"] for b in L)) for v, L in per_vid.items()},
        }

    # ---- 2. lien ket: chung khung (muc 0) va canh nhau <= BUFFER khung cung video (muc 1) ----
    img_groups = defaultdict(set)
    for b in boxes:
        img_groups[b["img"]].add(b["g"])
    uf0, uf1 = UF(groups), UF(groups)
    co = Counter()
    for gs in img_groups.values():
        for a, b in combinations(sorted(gs), 2):
            uf0.union(a, b); uf1.union(a, b); co[(a, b)] += 1
    near = set()
    by_vid = defaultdict(list)
    for g in groups:
        for v, (lo, hi) in info[g]["range"].items():
            by_vid[v].append((lo, hi, g))
    for v, L in by_vid.items():
        for (l1, h1, g1), (l2, h2, g2) in combinations(L, 2):
            if l1 <= h2 + BUFFER and l2 <= h1 + BUFFER and g1 != g2:
                uf1.union(g1, g2); near.add(tuple(sorted((g1, g2))))
    comp0, comp1 = uf0.groups(), uf1.groups()

    def comps_at(buf):
        uf = UF(groups)
        for gs in img_groups.values():
            for a, b in combinations(sorted(gs), 2):
                uf.union(a, b)
        for L in by_vid.values():
            for (l1, h1, g1), (l2, h2, g2) in combinations(L, 2):
                if l1 <= h2 + buf and l2 <= h1 + buf and g1 != g2:
                    uf.union(g1, g2)
        return uf.groups()
    t_buf = []
    for buf in (0, 3, 6, 9, 15, 30):
        cs = comps_at(buf)
        t_buf.append([buf, len(cs), max(map(len, cs)), sum(len(c) == 1 for c in cs),
                      round(max(map(len, cs)) / len(groups), 3)])
    # anomaly_id = "NNN_MM": vet cung tien to NNN co nam chung cum chung-khung khong?
    pre = defaultdict(list)
    for g in groups:
        pre[(g.split(":")[0], g.split(":")[1].split("_")[0])].append(g)
    same_pre = [v for v in pre.values() if len(v) > 1]
    pre_same_comp = sum(1 for v in same_pre if len({cid_of(comp0, g) for g in v}) == 1) if same_pre else 0
    cid0 = {g: i for i, c in enumerate(sorted(comp0, key=len, reverse=True)) for g in c}
    cid1 = {g: i for i, c in enumerate(sorted(comp1, key=len, reverse=True)) for g in c}
    for g in groups:
        nb0 = {x for p in co for x in p if g in p} - {g}
        nb1 = {x for p in near for x in p if g in p} - {g}
        i = info[g]
        i["chung_khung_voi"] = sorted(nb0)
        i["canh_nhau_voi"] = sorted(nb1 - nb0)
        i["cum0"], i["cum1"] = cid0[g], cid1[g]
        score = (len(i["lop"]) > 1) + (len(i["video"]) > 3) + (len(i["mat"]) > 1) + bool(nb0) + (i["dt_giua_luot"] >= 3)
        i["phuc_tap"] = score
        i["muc_phuc_tap"] = "đơn giản" if score == 0 else ("vừa" if score <= 2 else "phức tạp")

    # ---- 1. lop theo nhom ----
    t1 = []
    for c in classes:
        gs = [g for g in groups if c in info[g]["lop"]]
        bs = [b for b in boxes if b["lop"] == c]
        only = sum(1 for g in gs if info[g]["lop"] == [c])
        mucs = Counter(str(b["muc"]) for b in bs)
        t1.append([c, len(gs), round(len(gs) / len(groups), 3), only, len(gs) - only, len(bs),
                   len({b["img"] for b in bs}), round(len(bs) / len(gs), 1),
                   st.median([info[g]["box_lop"][c] for g in gs]),
                   sum(1 for g in gs if info[g]["cap"] == 1), sum(1 for g in gs if info[g]["cap"] == 2),
                   sum(1 for g in gs if info[g]["cap"] == 3),
                   ", ".join(f"{k}:{v}" for k, v in mucs.most_common()), "DƯỚI 30 VẾT" if len(gs) < 30 else ""])

    # ---- 3. box / nhom ----
    nbox = sorted((info[g]["box"] for g in groups), reverse=True)
    top10 = sum(nbox[: max(1, len(nbox) // 10)]) / sum(nbox)
    t3 = [[c, st.median([info[g]["box_lop"][c] for g in groups if c in info[g]["lop"]]),
           min(info[g]["box_lop"][c] for g in groups if c in info[g]["lop"]),
           max(info[g]["box_lop"][c] for g in groups if c in info[g]["lop"]),
           round(max(info[g]["box_lop"][c] for g in groups if c in info[g]["lop"]) / sum(info[g]["box_lop"].get(c, 0) for g in groups), 3)]
          for c in classes]

    # ---- 4. khung / luot ----
    kl = [n for g in groups for n in info[g]["khung_luot"].values()]
    kl_cls = {c: [n for g in groups if c in info[g]["lop"] for n in info[g]["khung_luot"].values()] for c in classes}
    luot_dist = Counter(len(info[g]["video"]) for g in groups)

    # ---- 5. da dang goc nhin ----
    def bucket(r):
        return "thấp (<1,5×)" if r < 1.5 else ("vừa (1,5–3×)" if r < 3 else "cao (≥3×)")
    t5 = []
    for c in classes:
        gs = [g for g in groups if c in info[g]["lop"]]
        bk = Counter(bucket(info[g]["dt_giua_luot"]) for g in gs if len(info[g]["video"]) > 1)
        small = [b for b in boxes if b["lop"] == c]
        t5.append([c, len(gs), sum(len(info[g]["video"]) > 1 for g in gs), bk.get("thấp (<1,5×)", 0), bk.get("vừa (1,5–3×)", 0),
                   bk.get("cao (≥3×)", 0), st.median([info[g]["dt_giua_luot"] for g in gs]),
                   round(sum(min(b["w"], b["h"]) < SMALL for b in small) / len(small), 3)])

    # ---- 6. lop x nhom: dong xuat hien lop trong cung nhom ----
    pair = Counter()
    for g in groups:
        for a, b in combinations(info[g]["lop"], 2):
            pair[(a, b)] += 1
    t6 = [[c] + [(sum(1 for g in groups if c in info[g]["lop"] and len(info[g]["lop"]) == 1) if c == d
                  else pair.get(tuple(sorted((c, d))), 0)) for d in classes] for c in classes]

    # ---- 7. kha thi holdout ----
    def cls_vec(units):
        v = Counter()
        for g in units:
            for c in info[g]["lop"]:
                v[c] += 1
        return v
    total = cls_vec(groups)
    comps = sorted(comp0, key=len, reverse=True)  # don vi chia = cum chung khung; vet canh nhau xu ly bang bo khung dem

    def purge(test_set):
        """so box / khung cua vet TRAIN nam cach vet TEST <= BUFFER khung cung video -> phai bo khoi train."""
        rng_t = defaultdict(list)
        for g in test_set:
            for v, (lo, hi) in info[g]["range"].items():
                rng_t[v].append((lo - BUFFER, hi + BUFFER))
        bad = [b for b in boxes if b["g"] not in test_set and any(lo <= b["khung"] <= hi for lo, hi in rng_t.get(b["video"], []))]
        return len(bad), len({b["img"] for b in bad}), len({b["g"] for b in bad})

    # 7a. moi cap lam test (leave-one-cable-out)
    t7a = [[c] + [sum(1 for g in groups if c in info[g]["lop"] and info[g]["cap"] == n) for n in (1, 2, 3)] for c in classes]

    # 7b. holdout ngau nhien theo cum (muc 1), tim seed tot nhat
    rng = random.Random(SEED)
    best = None
    for _ in range(N_SEARCH):
        test = [c for c in comps if rng.random() < TEST_SHARE]
        tg = [g for c in test for g in c]
        v = cls_vec(tg)
        share = len(tg) / len(groups)
        loss = sum(abs(v[c] / total[c] - TEST_SHARE) for c in classes) + 3 * abs(share - TEST_SHARE) + sum(5 for c in classes if v[c] < 2)
        if best is None or loss < best[0]:
            best = (loss, tg)
    tg = set(best[1])
    vt, vtr = cls_vec(tg), cls_vec(set(groups) - tg)
    t7b = [[c, total[c], vtr[c], vt[c], round(vt[c] / total[c], 2), wilson_half(0.7, vt[c]),
            "không đủ để kết luận theo lớp" if vt[c] < 10 else ""] for c in classes]
    test_box = sum(info[g]["box"] for g in tg)
    pg_box, pg_img, pg_vet = purge(tg)
    fold_purge = [purge(set(f)) for f in []]  # dien sau khi co folds

    # 7c. k-fold theo cum: moi vet duoc cham dung 1 lan
    rng = random.Random(SEED)
    best_f = None
    for _ in range(N_SEARCH // 5):
        order = comps[:]
        rng.shuffle(order)
        folds = [[] for _ in range(K_FOLD)]
        for c in sorted(order, key=len, reverse=True):
            # gan cum vao fold dang thieu nhat theo lop cua cum
            need = [sum(cls_vec(f)[x] for x in cls_vec(c)) + len(f) * 0.01 for f in folds]
            folds[need.index(min(need))].extend(c)
        mins = [min(cls_vec(f)[c] for f in folds) for c in classes]
        loss = -sum(mins) + 0.01 * (max(len(f) for f in folds) - min(len(f) for f in folds))
        if best_f is None or loss < best_f[0]:
            best_f = (loss, [list(f) for f in folds])
    folds = best_f[1]
    fold_purge = [purge(set(f)) for f in folds]
    t7c = [[c, total[c]] + [cls_vec(f)[c] for f in folds] + [wilson_half(0.7, total[c])] for c in classes]
    t7c.append(["(số vết)", len(groups)] + [len(f) for f in folds] + [wilson_half(0.7, len(groups))])
    t7c.append(["(số box)", len(boxes)] + [sum(info[g]["box"] for g in f) for f in folds] + [None])
    t7c.append([f"(box train phải bỏ — vùng đệm {BUFFER} khung)", None] + [p[0] for p in fold_purge] + [None])

    # ---- LineVue: do dai cum + khoang good ----
    lv = lv_stats()
    # ---- S4: giong nhau trong luot vs giua luot ----
    w_in, w_x = view_similarity(boxes, imgs)
    t5b = [[name, len(v), min(v), pct(v, .25), st.median(v), pct(v, .75), max(v), round(sum(x <= 10 for x in v) / len(v), 3)]
           for name, v in (("Khung liền nhau, CÙNG lượt", w_in), ("Khung giữa của 2 lượt KHÁC nhau", w_x))]

    # ---- tong hop ----
    summ = {
        "vet": len(groups), "box": len(boxes), "khung_co_box": len(img_groups), "lop": len(classes),
        "vet_nhieu_lop": sum(len(info[g]["lop"]) > 1 for g in groups),
        "vet_hai_mat": sum(len(info[g]["mat"]) > 1 for g in groups),
        "so_video_moi_vet": dict(sorted(luot_dist.items())),
        "cum_chung_khung": {"so_cum": len(comp0), "lon_nhat": max(map(len, comp0)), "vet_don_le": sum(len(c) == 1 for c in comp0)},
        f"cum_chung_khung_hoac_canh_{BUFFER}": {"so_cum": len(comp1), "lon_nhat": max(map(len, comp1)), "vet_don_le": sum(len(c) == 1 for c in comp1)},
        "muc_phuc_tap": dict(Counter(info[g]["muc_phuc_tap"] for g in groups)),
        "box_moi_vet": {"trung_vi": st.median(nbox), "max": nbox[0], "min": nbox[-1], "top10pct_vet_giu_ti_le_box": round(top10, 3)},
        "khung_moi_luot": {"trung_vi": st.median(kl), "p10": sorted(kl)[len(kl) // 10], "p90": sorted(kl)[len(kl) * 9 // 10], "so_luot_vet": len(kl)},
        "holdout_20": {"vet_test": len(tg), "box_test": test_box, "lop_test_duoi_10": [c for c in classes if vt[c] < 10],
                       "train_bo_vung_dem": {"box": pg_box, "khung": pg_img, "vet": pg_vet}},
        "kfold": {"k": K_FOLD, "vet_moi_fold": [len(f) for f in folds], "box_train_bo_moi_fold": [p[0] for p in fold_purge]},
        "vung_dem": t_buf, "tien_to": {"nhom": len(same_pre), "tron_1_cum": pre_same_comp},
        "so_lop_moi_vet": dict(sorted(Counter(len(info[g]["lop"]) for g in groups).items())),
        "linevue": lv["phan_bo"],
        "s4_giong_nhau": t5b,
    }

    # ---------- Excel ----------
    HEAD, FILL = Font(bold=True, color="FFFFFF"), PatternFill("solid", fgColor="2F6F5E")
    WARN = PatternFill("solid", fgColor="FCE4D6")

    def sheet(name, title, header, rows, warn=None, widths=None):
        ws = wb.create_sheet(name)
        ws.cell(1, 1, title).font = Font(bold=True)
        for j, h in enumerate(header, 1):
            c = ws.cell(3, j, h)
            c.font, c.fill = HEAD, FILL
            c.alignment = Alignment(wrap_text=True, vertical="top")
        for i, row in enumerate(rows, 4):
            for j, v in enumerate(row, 1):
                ws.cell(i, j, v)
            if warn and warn(row):
                for j in range(1, len(header) + 1):
                    ws.cell(i, j).fill = WARN
        ws.freeze_panes = "B4"
        ws.auto_filter.ref = f"A3:{get_column_letter(len(header))}{3 + len(rows)}"
        for j, h in enumerate(header, 1):
            ws.column_dimensions[get_column_letter(j)].width = (widths or {}).get(j, max(11, min(30, len(h) + 2)))
        return ws

    wb = Workbook()
    ws = wb.active
    ws.title = "TOM_TAT"
    lines = [
        "ALN-EXP-000 bổ sung — phân tích Hydro để chọn cách split (Andy tin #103, 2026-10-29). V0 từ data/raw/cableinspect_ad; script bo_sung/phan_tich_split.py",
        "Nhóm vết = (cáp, anomaly_id) = 1 chỗ hỏng thật. Mọi số dưới đây đếm theo nhóm, không theo ảnh.",
        "",
        f"Vết {summ['vet']} · box {summ['box']} · khung có box {summ['khung_co_box']} · lớp {summ['lop']} · vết nhiều lớp {summ['vet_nhieu_lop']} · vết ở cả 2 mặt {summ['vet_hai_mat']}",
        f"Số video (mặt × lượt) mỗi vết: {summ['so_video_moi_vet']}",
        f"Cụm phải đi chung (chung khung): {summ['cum_chung_khung']['so_cum']} cụm, lớn nhất {summ['cum_chung_khung']['lon_nhat']} vết, {summ['cum_chung_khung']['vet_don_le']} vết đứng riêng",
        f"Cụm phải đi chung (chung khung HOẶC cách ≤ {BUFFER} khung cùng video): {len(comp1)} cụm, lớn nhất {max(map(len, comp1))} vết, {sum(len(c) == 1 for c in comp1)} vết đứng riêng",
        f"Độ phức tạp nhóm: {summ['muc_phuc_tap']}",
        f"Box / vết: trung vị {summ['box_moi_vet']['trung_vi']}, max {summ['box_moi_vet']['max']}; 10 % vết nhiều box nhất giữ {summ['box_moi_vet']['top10pct_vet_giu_ti_le_box']:.0%} số box",
        f"Khung / (vết, lượt): trung vị {summ['khung_moi_luot']['trung_vi']} (p10 {summ['khung_moi_luot']['p10']}, p90 {summ['khung_moi_luot']['p90']}) trên {summ['khung_moi_luot']['so_luot_vet']} lượt-vết",
        f"Holdout 20 % theo cụm chung khung (tốt nhất / {N_SEARCH} lần thử): {len(tg)} vết, {test_box} box; lớp < 10 vết ở test: {summ['holdout_20']['lop_test_duoi_10']}; "
        f"train phải bỏ {pg_box} box / {pg_img} khung của {pg_vet} vết nằm trong vùng đệm {BUFFER} khung",
        f"{K_FOLD}-fold theo cụm: vết mỗi fold {summ['kfold']['vet_moi_fold']}",
        "",
        "CÁC SHEET: 1_LOP (+ số lớp / vết + tổ hợp lớp) · 2_PHUC_TAP · 2b_VUNG_DEM · LV_CUM_DAI · LV_PHAN_BO · 3_BOX · 4_KHUNG_LUOT · 5_GOC_NHIN · 6_LOP_X_LOP · 7a_THEO_CAP · 7b_HOLDOUT · 7c_KFOLD · NHOM (mỗi vết 1 dòng) · CUM (cụm phải đi chung)",
        "Độ phức tạp = số điều kiện đúng trong: nhiều lớp · > 3 video · 2 mặt · chung khung với vết khác · diện tích box giữa các lượt lệch ≥ 3×. 0 = đơn giản, 1–2 = vừa, ≥ 3 = phức tạp.",
        "KTC: nửa độ rộng khoảng Wilson 95 % nếu recall thật = 0,7 — vd ±0,30 nghĩa là đo ra 0,7 thì thật có thể 0,4–1,0.",
    ]
    for i, t in enumerate(lines, 1):
        ws.cell(i, 1, t).font = Font(bold=i in (1, 14))
    ws.column_dimensions["A"].width = 160

    sheet("1_LOP", "1. Phân bố lớp theo nhóm vết (một vết nhiều lớp được đếm ở mỗi lớp của nó)",
          ["Lớp", "Vết", "Tỉ lệ vết", "Vết chỉ 1 lớp này", "Vết có lớp khác kèm", "Box", "Khung", "Box / vết",
           "Box / vết (trung vị)", "Vết cáp 1", "Vết cáp 2", "Vết cáp 3", "Mức (gradation) theo box", "Cảnh báo"],
          t1, warn=lambda r: r[-1] != "", widths={13: 40})
    sheet("2_PHUC_TAP", "2. Độ phức tạp nhóm — mỗi vết 1 dòng",
          ["Vết", "Lớp", "Số lớp", "Số video", "Mặt", "Box", "Khung", "Chung khung với", "Cạnh nhau (≤30 khung) với",
           "Diện tích box giữa lượt (max/min)", "Điểm", "Mức"],
          [[g, ", ".join(info[g]["lop"]), len(info[g]["lop"]), len(info[g]["video"]), "".join(info[g]["mat"]), info[g]["box"],
            info[g]["khung"], ", ".join(info[g]["chung_khung_voi"]), ", ".join(info[g]["canh_nhau_voi"]),
            info[g]["dt_giua_luot"], info[g]["phuc_tap"], info[g]["muc_phuc_tap"]] for g in groups],
          warn=lambda r: r[-1] == "phức tạp", widths={2: 30, 8: 30, 9: 30})
    sheet("3_BOX", f"3. Box / nhóm theo lớp — 10 % vết nhiều box nhất giữ {top10:.0%} box (chấm theo box sẽ bị vài vết dài chi phối)",
          ["Lớp", "Box / vết (trung vị)", "Min", "Max", "Vết lớn nhất giữ tỉ lệ box của lớp"], t3)
    ws3 = wb["3_BOX"]
    r0 = len(t3) + 6
    ws3.cell(r0, 1, "Phân bố box / vết (mọi lớp)").font = Font(bold=True)
    for i, (k, v) in enumerate(sorted(Counter(nbox).items()), r0 + 1):
        ws3.cell(i, 1, k); ws3.cell(i, 2, v)
    sheet("4_KHUNG_LUOT", "4. Khung / lượt — số khung một vết hiện trong MỘT video (mặt × lượt)",
          ["Lớp", "Lượt-vết", "Khung / lượt (trung vị)", "p10", "p90", "Max"],
          [[c, len(v), st.median(v), sorted(v)[len(v) // 10], sorted(v)[len(v) * 9 // 10], max(v)] for c, v in kl_cls.items()]
          + [["(mọi lớp)", len(kl), st.median(kl), sorted(kl)[len(kl) // 10], sorted(kl)[len(kl) * 9 // 10], max(kl)]])
    ws4 = wb["4_KHUNG_LUOT"]
    r0 = len(kl_cls) + 7
    ws4.cell(r0, 1, "Số video mỗi vết").font = Font(bold=True)
    for i, (k, v) in enumerate(sorted(luot_dist.items()), r0 + 1):
        ws4.cell(i, 1, f"{k} video"); ws4.cell(i, 2, v)
    ws1 = wb["1_LOP"]
    r0 = len(t1) + 6
    ws1.cell(r0, 1, "Số lớp mỗi vết (classes per group)").font = Font(bold=True)
    for i, (k, v) in enumerate(sorted(Counter(len(info[g]["lop"]) for g in groups).items()), r0 + 1):
        ws1.cell(i, 1, f"{k} lớp"); ws1.cell(i, 2, v)
    r0 += 6
    ws1.cell(r0, 1, "Tổ hợp lớp của vết nhiều lớp (group/class structure)").font = Font(bold=True)
    for i, (k, v) in enumerate(Counter(" + ".join(info[g]["lop"]) for g in groups if len(info[g]["lop"]) > 1).most_common(), r0 + 1):
        ws1.cell(i, 1, k); ws1.cell(i, 2, v)
    sheet("2b_VUNG_DEM", "2b. Độ nhạy vùng đệm: nối các vết chung khung HOẶC cách ≤ N khung cùng video → còn bao nhiêu cụm độc lập",
          ["Vùng đệm (khung)", "Số cụm", "Cụm lớn nhất (vết)", "Vết đứng riêng", "Cụm lớn nhất / tổng vết"], t_buf)
    ws2b = wb["2b_VUNG_DEM"]
    ws2b.cell(len(t_buf) + 6, 1, f"anomaly_id cùng tiền tố NNN (vd 024_00, 024_05): {len(same_pre)} nhóm tiền tố; "
                                 f"{pre_same_comp} nhóm nằm trọn trong 1 cụm chung khung")
    sheet("LV_CUM_DAI", "LineVue — độ dài cụm anomaly (@30 khung, cờ khách) theo video",
          ["Video", "Cụm", "Ảnh / cụm (trung vị)", "Ảnh / cụm (max)", "Độ dài cụm khung (trung vị)", "Độ dài cụm khung (max)",
           "Ảnh good", "Đoạn good", "Độ dài đoạn good khung (trung vị)", "Ảnh good / đoạn (trung vị)",
           "Khoảng giữa 2 cụm (trung vị khung)", "Khoảng giữa cụm có ảnh good / tổng khoảng", "Ghi chú"],
          lv["video"], warn=lambda r: r[-1] != "", widths={1: 20, 13: 34})
    sheet("LV_PHAN_BO", "LineVue — phân bố (mọi video, trừ old_defect_folder)",
          ["Đại lượng", "n", "min", "p25", "trung vị", "p75", "p90", "max"], lv["phan_bo"], widths={1: 50})
    sheet("5_GOC_NHIN", "5. Đa dạng góc nhìn — diện tích box trung vị ở lượt lớn nhất / lượt nhỏ nhất (cáp xoay / xoắn giữa các lượt)",
          ["Lớp", "Vết", "Vết ≥ 2 video", "Lệch thấp <1,5×", "Lệch vừa 1,5–3×", "Lệch cao ≥3×", "Lệch (trung vị)",
           f"Tỉ lệ box nhỏ (cạnh < {SMALL} px)"], t5)
    sheet("5b_GIONG_NHAU", "5b. (PILOT S4) Độ giống vùng quanh box: Hamming dHash 64 bit trên crop 64×64 — nhỏ = giống. Cùng vết, cùng lớp",
          ["So sánh", "Cặp", "min", "p25", "trung vị", "p75", "max", "Tỉ lệ ≤ 10 bit (gần trùng)"], t5b, widths={1: 34})
    sheet("6_LOP_X_LOP", "6. Lớp × nhóm — đường chéo: vết chỉ có 1 lớp đó; ngoài chéo: số vết có cả 2 lớp",
          ["Lớp"] + classes, t6, widths={1: 16})
    sheet("7a_THEO_CAP", "7a. Chia theo cáp (giữ 1 cáp làm test) — số vết mỗi lớp trên mỗi cáp. Ô 0 = lớp đó không có trong test nếu giữ cáp đó",
          ["Lớp", "Cáp 1", "Cáp 2", "Cáp 3"], t7a, warn=lambda r: 0 in r[1:])
    sheet("7b_HOLDOUT", f"7b. Holdout {TEST_SHARE:.0%} theo cụm (chung khung / cạnh nhau đi chung) — tốt nhất trong {N_SEARCH} lần thử, seed {SEED}",
          ["Lớp", "Tổng vết", "Train", "Test", "Tỉ lệ test", "KTC ± (recall 0,7)", "Ghi chú"], t7b,
          warn=lambda r: r[-1] != "", widths={7: 30})
    sheet("7c_KFOLD", f"7c. {K_FOLD}-fold theo cụm — mỗi vết được chấm đúng 1 lần (khi ở fold test); KTC tính trên tổng số vết của lớp",
          ["Lớp", "Tổng"] + [f"Fold {i + 1}" for i in range(K_FOLD)] + ["KTC ± khi gộp 5 fold"], t7c)
    sheet("NHOM", "Mỗi vết 1 dòng — dùng để kiểm / lọc",
          ["Vết", "Cáp", "Lớp", "Mức", "Box", "Khung", "Video", "Khung / video", "Diện tích giữa lượt", "Cao trong lượt (max/min)",
           "Tỉ lệ box nhỏ", "Cụm (chung khung)", f"Cụm (≤{BUFFER} khung)", "Holdout 7b", "Fold 7c"],
          [[g, info[g]["cap"], ", ".join(info[g]["lop"]), ", ".join(info[g]["muc"]), info[g]["box"], info[g]["khung"],
            ", ".join(info[g]["video"]), ", ".join(f"{v}:{n}" for v, n in sorted(info[g]["khung_luot"].items())),
            info[g]["dt_giua_luot"], info[g]["cao_trong_luot"], info[g]["ti_le_box_nho"], info[g]["cum0"], info[g]["cum1"],
            "test" if g in tg else "train", next(i + 1 for i, f in enumerate(folds) if g in f)] for g in groups],
          widths={3: 30, 7: 40, 8: 50})
    sheet("CUM", f"Cụm vết phải đi chung một phía (chung khung hoặc cách ≤ {BUFFER} khung cùng video) — chỉ cụm ≥ 2 vết",
          ["Cụm", "Số vết", "Vết", "Lớp", "Box"],
          [[cid1[c[0]], len(c), ", ".join(sorted(c)), ", ".join(sorted({x for g in c for x in info[g]["lop"]})), sum(info[g]["box"] for g in c)]
           for c in comps if len(c) > 1], widths={3: 60, 4: 50})
    wb.save(OUT)
    OUT_JSON.write_text(json.dumps({"tom_tat": summ, "lop": t1, "goc_nhin": t5, "theo_cap": t7a, "holdout": t7b, "kfold": t7c,
                                    "box_lop": t3}, ensure_ascii=False, indent=1, default=str), encoding="utf-8")
    print(json.dumps(summ, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
