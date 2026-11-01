#!/usr/bin/env python3
"""ALN-EXP-016 v0.3 — do HYDRO_DATA tren box chuyen gia Hydro (README §3). Chi DO MO TA: khong dat luat, khong chon nguong, khong train.
  python do.py --config config.yaml [--out DIR] [--limit-frames 40 --kho]   (thu kho: chi M1 + cau truc M2–M4, KHONG ghi so M2–M4)
  python do.py --config config.yaml --sinh-danh-sach                        (in danh sach khung M1 + Q2 theo seed -> dan vao config TRUOC chay)
  python do.py --config config.yaml --out DIR --q2 dem_tay.json             (tinh Q2 tu so dem tay, sau luot chinh)
  python do.py --so-sanh A/hydro_data.json B/hydro_data.json                (Q5: trung tung byte)
M1 (khoa v0.2): pho 2D trong dai giua M_CORE -> dinh trong [rong / chia_max, rong / chia_min] px = chu ky ranh theo phuong VUONG GOC soi
= be rong 1 soi. 5 ma khung khong do duoc, khong ep so. M2–M4 theo NHOM VET (source_group_id = C<cap>:<anomaly_id>), bao them theo fold.
@req SRS-DATA-001 SRS-DATA-002 SRS-CS-001"""
import argparse
import csv
import hashlib
import itertools
import json
import math
import random
import statistics
import sys
from collections import defaultdict
from pathlib import Path

import cv2
import numpy as np
import yaml
from scipy import fft as sfft
from scipy.ndimage import maximum_filter

EXP = Path(__file__).resolve().parent
ROOT = EXP.parents[1]
sys.path.insert(0, str(ROOT / "src"))
from autoline.data import rotated_aabb  # noqa: E402

LOP_7 = ("broken strand", "welded strand", "bent strand", "long scratch", "crushed", "spaced strand", "deposit")  # thu tu id Hydro 1..7
CAP_21 = tuple(itertools.combinations(sorted(LOP_7), 2))
MA_KHONG_DO = ("cap_ngan", "phinh", "mo", "khong_dinh", "hai_dinh")
NGUONG_S1 = {"bent strand": ("max", 1.0), "crushed": ("max", 1.0), "deposit": ("max", 1.0), "long scratch": ("min", 1 / 3)}
BOI_UOC = (1.0, 2.0, 3.0, 0.5, 1 / 3)
Z95 = 1.959964


class KhoaError(ValueError):
    """Config lech diem khoa (danh sach khung, seed) -> dung, khong chay."""


# ---------------- M1: be rong soi ----------------
def khoang_chu_ky(rong, cfg):
    return rong / cfg["chia_max"], rong / cfg["chia_min"]


def _truc(core):
    cols = np.flatnonzero(core.any(axis=0))
    ys = np.arange(core.shape[0], dtype=float)[:, None]
    n = core[:, cols].sum(axis=0)
    yc = (core[:, cols] * ys).sum(axis=0) / n
    a, b = np.polyfit(cols.astype(float), yc, 1)
    return a, b


def goc_truc_cap(mask):
    """Goc truc cap (do, y huong xuong) = duong tam M_CORE theo cot, khop bac 1."""
    a, _ = _truc(mask == 1)
    return math.degrees(math.atan(a))


def dai_giua(core, rong, f):
    a, b = _truc(core)
    y, x = np.mgrid[0:core.shape[0], 0:core.shape[1]]
    d = np.abs(y - (a * x + b)) * math.cos(math.atan(a))
    hw = f * rong / 2
    return core & (d <= hw), d / hw


def _tukey(n, alpha=0.1):
    w = np.ones(n)
    k = max(1, int(alpha * n / 2))
    r = 0.5 * (1 - np.cos(np.pi * np.arange(k) / k))
    w[:k], w[n - k:] = r, r[::-1]
    return w


def _p2(n):
    return 1 << max(8, int(math.ceil(math.log2(n))))


def _tinh_dinh(mag, iy, ix):
    def para(a, b, c):
        a, b, c = np.log(a + 1e-12), np.log(b + 1e-12), np.log(c + 1e-12)
        den = a - 2 * b + c
        return 0.0 if den == 0 else 0.5 * (a - c) / den
    dy = para(mag[iy - 1, ix], mag[iy, ix], mag[iy + 1, ix]) if 0 < iy < mag.shape[0] - 1 else 0.0
    dx = para(mag[iy, ix - 1], mag[iy, ix], mag[iy, ix + 1]) if 0 < ix < mag.shape[1] - 1 else 0.0
    return iy + dy, ix + dx


def do_soi(gray, core, rong, cfg):
    """Mot khung -> {w_px, goc_deg, ly_do ('' | khong_dinh | hai_dinh), lap, dinh_noi, dinh2_ti_le}. Khong do duoc -> w_px None."""
    core = core.astype(bool)
    band, dn = dai_giua(core, rong, cfg["dai_giua"])
    kq = {"w_px": None, "goc_deg": None, "ly_do": "khong_dinh", "lap": None, "dinh_noi": None, "dinh2_ti_le": None}
    if band.sum() < 100:
        return kq
    rows, cols = np.flatnonzero(band.any(axis=1)), np.flatnonzero(band.any(axis=0))
    y0, y1, x0, x1 = rows[0], rows[-1] + 1, cols[0], cols[-1] + 1
    pmin, pmax = khoang_chu_ky(rong, cfg)
    lap = cv2.Laplacian(gray[y0:y1, x0:x1], cv2.CV_64F)
    b = band[y0:y1, x0:x1]
    kq["lap"] = float(lap[b].var())
    # loc thong cao (tru mo Gauss sigma = pmax / 2): bo bong sang toi ngang cap; cua so Blackman ngang dai (thuy phu -58 dB)
    # de nang luong ngoai khoang khong ro vao khoang do (test khoa2_khong_dinh_khi_soc_ngoai_khoang)
    gf = gray.astype(float)
    g = (gf - cv2.GaussianBlur(gf, (0, 0), pmax / 2))[y0:y1, x0:x1]
    u = np.clip(dn[y0:y1, x0:x1], 0, 1)
    taper = (0.42 + 0.5 * np.cos(np.pi * u) + 0.08 * np.cos(2 * np.pi * u)) * _tukey(x1 - x0)[None, :]
    v = (g - g[b].mean()) * b * taper
    h, w = v.shape
    Py, Px = _p2(4 * h), _p2(2 * w)
    mag = np.abs(sfft.fftshift(sfft.fft2(v, s=(Py, Px), workers=-1)))
    fy = (np.arange(Py) - Py // 2)[:, None] / Py
    fx = (np.arange(Px) - Px // 2)[None, :] / Px
    r = np.hypot(fy, fx)
    vung = (r >= 1 / pmax) & (r <= 1 / pmin) & ((fy > 0) | ((fy == 0) & (fx > 0)))
    vals = np.where(vung, mag, 0.0)
    iy, ix = np.unravel_index(int(np.argmax(vals)), vals.shape)
    m1 = mag[iy, ix]
    kq["dinh_noi"] = float(m1 / np.median(mag[vung]))
    loc = max(1, int(math.ceil(Py / h))), max(1, int(math.ceil(Px / w)))
    if m1 < mag[max(0, iy - 1):iy + 2, max(0, ix - 1):ix + 2].max() or kq["dinh_noi"] < cfg["dinh_noi_toi_thieu"]:
        return kq                                                     # dinh nam tren bien khoang / khong noi -> khong_dinh
    ry, rx = _tinh_dinh(mag, iy, ix)
    f_y, f_x = (ry - Py // 2) / Py, (rx - Px // 2) / Px
    p1 = 1 / math.hypot(f_y, f_x)
    cuc = (maximum_filter(mag, size=(2 * loc[0] + 1, 2 * loc[1] + 1)) == mag) & vung
    yy, xx = np.nonzero(cuc)
    xa = (np.abs(yy - iy) > 3 * loc[0]) | (np.abs(xx - ix) > 3 * loc[1])    # thuy chinh Blackman ±3 bin goc
    kq["goc_deg"] = math.degrees(math.atan2(-f_x, f_y))
    if xa.any():
        j = int(np.argmax(mag[yy[xa], xx[xa]]))
        m2, jy, jx = mag[yy[xa][j], xx[xa][j]], yy[xa][j], xx[xa][j]
        kq["dinh2_ti_le"] = float(m2 / m1)
        if m2 >= cfg["dinh_hai_ti_le"] * m1:
            p2 = 1 / r[jy, jx]
            if not any(abs(p1 / p2 / k - 1) <= cfg["boi_uoc_dung_sai"] for k in BOI_UOC):
                kq.update(ly_do="hai_dinh", goc_deg=None)
                return kq
    kq.update(w_px=float(p1), ly_do="")
    return kq


def ly_do_khung(cot_co_cap, rong_tv, rong_video, lap, lap_video, W, cfg):
    """Ma khung khong do duoc truoc pho, thu tu co dinh: cap_ngan > phinh > mo. '' = qua."""
    if cot_co_cap < cfg["cap_ngan_ti_le"] * W:
        return "cap_ngan"
    if abs(rong_tv - rong_video) > cfg["phinh_ti_le"] * rong_video:
        return "phinh"
    if lap is None or lap < cfg["mo_ti_le"] * lap_video:
        return "mo"
    return ""


def m1_cap(kq, cfg):
    """kq: list {w_px, ti_le, ly_do} cua cac khung M1 mot cap -> M1 cap (khong ep: khung hong khong lay so).
    v0.4: M1 = ti le soi / be ngang cap (khong doi khi camera phong to); Q1 CV tinh tren ti le; px chi bao kem."""
    do = [r for r in kq if r["ly_do"] == "" and r["w_px"] is not None]
    ws, qs = [r["w_px"] for r in do], [r["ti_le"] for r in do]
    n = len(kq)
    out = {"n_khung": n, "n_do": len(ws), "n_khong_do": n - len(ws), "ti_le_khong_do": (n - len(ws)) / n if n else None,
           "w_tv": statistics.median(ws) if ws else None, "ti_le_tv": statistics.median(qs) if qs else None, "cv": None, "cv_px": None,
           "ly_do_khong_do": {m: sum(r["ly_do"] == m for r in kq) for m in MA_KHONG_DO}}
    if ws:
        out["cv"] = statistics.pstdev(qs) / statistics.fmean(qs)
        out["cv_px"] = statistics.pstdev(ws) / statistics.fmean(ws)
        out["iqr_ti_le"] = [float(np.percentile(qs, 25)), float(np.percentile(qs, 75))]
    ly = []
    if len(ws) < cfg["khung_toi_thieu"]:
        ly.append("it_khung")
    if n and (n - len(ws)) / n > cfg["khong_do_toi_da"]:
        ly.append("khong_do_qua_nguong")
    if out["cv"] is None or out["cv"] > cfg["cv_toi_da"]:
        ly.append("cv")
    out["dat"], out["ly_do"] = not ly, ly
    return out


def chon_khung_m1(ds, n, seed):
    """{cap: [image_id]} -> {cap: n khung theo seed}; thu tu ket qua = thu tu kiem tay Q2."""
    return {int(c): random.Random(f"{seed}:{int(c)}").sample(sorted(ds[c]), min(n, len(ds[c]))) for c in sorted(ds, key=int)}


def kiem_danh_sach(cfg_ds, ds, n, seed):
    if {int(k): list(v) for k, v in cfg_ds.items()} != chon_khung_m1(ds, n, seed):
        raise KhoaError("danh sach khung M1 trong config khac danh sach sinh lai tu seed — config bi sua sau khoa")


def chon_q2(thu_tu, ly_do, k, khong_doc=()):
    """k khung do duoc dau tien theo thu tu seed; khung vach thuoc vuong vet (khong_doc) -> lay khung ke (v0.4, Andy #439)."""
    return [i for i in thu_tu if ly_do.get(i) == "" and i not in khong_doc][:k]


def lap_mau_q2(ds_m1, tho, so_khung, du_phong):
    """Mau doc thuoc Q2 — DOC MU (v0.4, Andy #439): khong co so may; so_khung + du_phong khung do duoc dau tien / cap theo thu tu seed."""
    out = []
    for c, ids in ds_m1.items():
        co = [i for i in ids if i in tho]
        for j, i in enumerate(chon_q2(co, {k: tho[k]["ly_do"] for k in co}, so_khung + du_phong)):
            out.append({"image_id": i, "cap": c, "thu_tu": j, "goc_deg": tho[i]["goc_deg"], "y_ranh": None})
    return out


def q2_tong(mau, w_may, cfg):
    """Q2 tu mau da doc: moi cap lay so_khung khung doc duoc dau tien theo thu_tu (y_ranh = 'khong_doc_duoc' -> bo qua, dem);
    khung doc duoc ma lech KHONG bi bo. Cap dat = du so khung va moi khung lech <= nguong."""
    if any(r["y_ranh"] is None for r in mau):
        raise ValueError("con khung chua doc (y_ranh null) — doc het truoc khi tinh Q2")
    k = cfg["so_khung_moi_cap"]
    theo = defaultdict(list)
    for r in mau:
        theo[int(r["cap"])].append(r)
    out = {}
    for c, rs in sorted(theo.items()):
        rs = sorted(rs, key=lambda r: r["thu_tu"])
        doc = [r for r in rs if r["y_ranh"] != "khong_doc_duoc"][:k]
        moc = doc[-1]["thu_tu"] if len(doc) == k else math.inf
        kq = [dict(image_id=r["image_id"], w_may=w_may[r["image_id"]], **q2_mot_khung(w_may[r["image_id"]], r["y_ranh"], r["goc_deg"], cfg))
              for r in doc]
        ly = "thieu_khung_doc_duoc" if len(doc) < k else ("" if all(x["dat"] for x in kq) else "lech")
        out[c] = {"khung": [r["image_id"] for r in doc], "ket_qua": kq, "dat": ly == "", "ly_do": ly,
                  "bo_qua_khong_doc": sum(r["y_ranh"] == "khong_doc_duoc" and r["thu_tu"] < moc for r in rs)}
    return {"theo_cap": out, "q2": all(v["dat"] for v in out.values())}


def m1_sach(kq, sach, cfg):
    """M1 chi tren khung CONFIRMED_CLEAN — EXPLORATORY (v0.4, Andy #439): xem vet loi co lam lech so; KHONG vao Q1."""
    m = m1_cap([r for r in kq if r.get("image_id") in sach], cfg)
    m.pop("dat")
    m.pop("ly_do")
    m["trang_thai"] = "EXPLORATORY"
    return m


def q2_mot_khung(w_may, y_ranh, goc_deg, cfg):
    """v0.4 doc thuoc: hang cac ranh tren duong doc giua hinh (trong dai giua) -> w_tay = khoang cach TB x cos(goc soi).
    Dat: |w_may - w_tay| / w_tay <= q2_lech_toi_da."""
    y = sorted(y_ranh)
    if len(y) < 2:
        raise ValueError("can >= 2 ranh")
    w_tay = (y[-1] - y[0]) / (len(y) - 1) * math.cos(math.radians(goc_deg))
    lech = abs(w_may - w_tay) / w_tay
    return {"w_tay": w_tay, "lech": lech, "dat": lech <= cfg["q2_lech_toi_da"]}


def ket_luan(q1, q2, q3, q4, q5):
    if q5 is False:
        return "INCONCLUSIVE"
    if q1 is False or q2 is False:
        return "KHONG_DAT"
    if not (q3 and q4):
        return "LOI_PHEP_DO"
    if q2 is None:
        return "CHO_Q2"
    if q5 is None:
        return "CHO_Q5"
    return "DAT"


def dung_duoc(m1_dat):
    return {"M2": bool(m1_dat), "M3": True, "M4": bool(m1_dat)}


# ---------------- M2–M4 ----------------
def canh_box(x, y, w, h, rot, goc_cap):
    """Box [x, y, w, h] xoay rot do quanh tam (cung quy uoc rotated_aabb) -> (dai doc truc cap, cao ngang cap) px."""
    cx, cy, t = x + w / 2, y + h / 2, math.radians(rot or 0.0)
    c, s = math.cos(t), math.sin(t)
    pts = [(cx + dx * c - dy * s, cy + dx * s + dy * c) for dx, dy in ((-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, h / 2), (-w / 2, h / 2))]
    g = math.radians(goc_cap)
    u, n = (math.cos(g), math.sin(g)), (-math.sin(g), math.cos(g))
    pu = [p[0] * u[0] + p[1] * u[1] for p in pts]
    pn = [p[0] * n[0] + p[1] * n[1] for p in pts]
    return max(pu) - min(pu), max(pn) - min(pn)


def bang_nhom(boxes, ti_le_cap):
    """Box -> dong nhom vet (nhom, lop, muc): trung vi cac box cua (dai / cao ÷ soi px); soi px = ti le soi cap x rong cap
    cua CHINH khung box (v0.4). Cap khong dat M1 (ti le None) -> bo."""
    g = defaultdict(list)
    for b in boxes:
        if ti_le_cap.get(b["cap"]):
            g[(b["nhom"], b["lop"], b["muc"], b["cap"])].append(b)
    out = []
    for (nh, lop, muc, cap), bs in sorted(g.items()):
        q = ti_le_cap[cap]
        out.append({"nhom": nh, "lop": lop, "muc": muc, "cap": cap, "n_box": len(bs),
                    "dai": statistics.median(b["dai_px"] / (q * b["rong_px"]) for b in bs),
                    "cao": statistics.median(b["cao_px"] / (q * b["rong_px"]) for b in bs)})
    return out


def _tom(xs):
    return {"tv": float(np.median(xs)), "q1": float(np.percentile(xs, 25)), "q3": float(np.percentile(xs, 75))}


def o_lop_muc(nh, toi_thieu):
    g = defaultdict(list)
    for r in nh:
        g[(r["lop"], r["muc"])].append(r)
    return {k: {"n_nhom": len(rs), "n_box": sum(r["n_box"] for r in rs), "dai": _tom([r["dai"] for r in rs]),
                "cao": _tom([r["cao"] for r in rs]),
                "trang_thai": "PRE_REGISTERED" if len(rs) >= toi_thieu else "INSUFFICIENT_EVIDENCE"} for k, rs in sorted(g.items())}


def ma_tran_cap(nh):
    lop = defaultdict(set)
    for r in nh:
        lop[r["nhom"]].add(r["lop"])
    mt = {(a, b): 0 for a, b in CAP_21} | {(a, a): 0 for a in sorted(LOP_7)}
    for s in lop.values():
        for a in s:
            mt[(a, a)] += 1
        for a, b in itertools.combinations(sorted(s), 2):
            mt[(a, b)] += 1
    return mt


def phia_s1(lop, dai, cao):
    if lop not in NGUONG_S1:
        return None
    cach, nguong = NGUONG_S1[lop]
    v = max(dai, cao) if cach == "max" else min(dai, cao)
    return "nho_hon" if v < nguong else "lon_hon"


def khop_muc(muc, phia):
    return {"light": "nho_hon", "important": "lon_hon"}.get(muc) == phia


def wilson(k, n, z=Z95):
    if not n:
        return None, None
    p = k / n
    c = (p + z * z / (2 * n)) / (1 + z * z / n)
    h = z / (1 + z * z / n) * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n))
    return c - h, c + h


def m4(nh, toi_thieu):
    g = defaultdict(list)
    for r in nh:
        g[(r["lop"], r["muc"])].append(r)
    out = {}
    for (lop, muc), rs in sorted(g.items()):
        if lop not in NGUONG_S1:
            out[(lop, muc)] = {"trang_thai": "NOT_TESTED", "ly_do": "nguong S1 dinh tinh"}
            continue
        k = sum(khop_muc(muc, phia_s1(lop, r["dai"], r["cao"])) for r in rs)
        lo, hi = wilson(k, len(rs))
        out[(lop, muc)] = {"n_nhom": len(rs), "khop": k, "ti_le": k / len(rs), "ktc95": [lo, hi], "chieu": NGUONG_S1[lop][0],
                           "trang_thai": "PRE_REGISTERED" if len(rs) >= toi_thieu else "INSUFFICIENT_EVIDENCE"}
    return out


def iou_cap(boxes):
    """M3 ta: trong cung khung + cung nhom, IoU box KHAC lop (khung thang rotation_correct). Chi mo ta."""
    g = defaultdict(list)
    for b in boxes:
        g[(b["khung"], b["nhom"])].append(b)
    out = defaultdict(list)
    for bs in g.values():
        for p, q in itertools.combinations(bs, 2):
            if p["lop"] != q["lop"]:
                out[tuple(sorted((p["lop"], q["lop"])))].append((_iou(p["aabb"], q["aabb"]), p["nhom"]))
    return {k: {"n_cap_box": len(v), "n_nhom": len({n for _, n in v}), "iou_tv": float(np.median([i for i, _ in v])),
                "ti_le_cham": sum(i > 0 for i, _ in v) / len(v)} for k, v in sorted(out.items())}


def _iou(a, b):
    ax2, ay2, bx2, by2 = a[0] + a[2], a[1] + a[3], b[0] + b[2], b[1] + b[3]
    iw, ih = max(0.0, min(ax2, bx2) - max(a[0], b[0])), max(0.0, min(ay2, by2) - max(a[1], b[1]))
    u = a[2] * a[3] + b[2] * b[3] - iw * ih
    return iw * ih / u if u > 0 else 0.0


# ---------------- JSON tat dinh (Q5) ----------------
def _sach(v):
    if isinstance(v, float):
        return None if math.isnan(v) or math.isinf(v) else round(v, 6)
    if isinstance(v, dict):
        return {("|".join(k) if isinstance(k, tuple) else str(k)): _sach(x) for k, x in v.items()}
    if isinstance(v, (list, tuple)):
        return [_sach(x) for x in v]
    if isinstance(v, np.generic):
        return _sach(v.item())
    return v


def ghi_json(path, d):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes((json.dumps(_sach(d), sort_keys=True, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))


def _sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def dau_khoa(config_path):
    """QĐ 67: sha256 do.py + config ghi vao ket qua (run_exp chi ghi git_commit / git_dirty) -> doi chieu voi sha khoa o README."""
    return {"do_py_sha256": _sha(Path(__file__)), "config_sha256": _sha(config_path)}


# ---------------- Doc du lieu ----------------
def nap(cfg):
    raw, der, spl = ROOT / cfg["du_lieu"]["raw"], ROOT / cfg["du_lieu"]["mask"], ROOT / cfg["du_lieu"]["split"]
    khung = {}
    with open(spl / "hydro_split_v1.csv", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            iid = Path(r["tep"]).stem
            khung[iid] = {"tep": r["tep"], "video": r["video"], "cap": int(r["video"][1:3]), "sach": r["clean_status"] == "CONFIRMED_CLEAN"}
    so_do = {}
    for line in (der / "so_do.jsonl").read_text(encoding="utf-8").splitlines():
        r = json.loads(line)
        so_do[r["image_id"]] = r
    mask = {r["parent_image_id"]: r["mask_id"] for r in json.loads((der / "manifest.json").read_text(encoding="utf-8"))["records"]}
    lock = json.loads((spl / "split_hydro_lock.json").read_text(encoding="utf-8"))
    fold = {n: c["fold"] for c in lock["fold_cum"] for n in c["nhom"]}
    boxes = []
    for c in (1, 2, 3):
        d = json.loads((raw / f"cable_{c}.json").read_text(encoding="utf-8"))
        cats = {x["id"]: x["name"] for x in d["categories"]}
        imgs = {x["id"]: x for x in d["images"]}
        for a in d["annotations"]:
            im, at = imgs[a["image_id"]], a["attributes"]
            boxes.append({"khung": Path(im["file_name"]).stem, "cap": c, "nhom": f"C{c}:{at['anomaly_id']}", "lop": cats[a["category_id"]],
                          "muc": at["gradation"], "rot": float(at.get("rotation") or 0.0), "bbox": a["bbox"], "W": im["width"], "H": im["height"]})
    return {"raw": raw, "der": der, "khung": khung, "so_do": so_do, "mask": mask, "fold": fold, "boxes": boxes}


def _doc_mask(D, iid):
    return cv2.imread(str(D["der"] / D["mask"][iid]), cv2.IMREAD_UNCHANGED) == 1


def danh_sach_cap(D):
    ds = defaultdict(list)
    for iid, k in D["khung"].items():
        ds[k["cap"]].append(iid)
    return ds


def rong_video(D):
    g = defaultdict(list)
    for iid, k in D["khung"].items():
        g[k["video"]].append(D["so_do"][iid]["rong_tv"])
    return {v: statistics.median(x) for v, x in g.items()}


# ---------------- Chay ----------------
def chay_m1(D, cfg, ds_m1, limit):
    p = cfg["m1"]
    rv = rong_video(D)
    tho = {}
    for cap, ids in ds_m1.items():
        for iid in ids[:limit] if limit else ids:
            k = D["khung"][iid]
            gray = cv2.imread(str(D["raw"] / k["tep"]), cv2.IMREAD_GRAYSCALE)
            r = do_soi(gray, _doc_mask(D, iid), D["so_do"][iid]["rong_tv"], p)   # v0.4: khoang chu ky theo rong cap cua khung
            r.update(image_id=iid, cap=cap, video=k["video"], W=gray.shape[1])
            tho[iid] = r
    lap_v = defaultdict(list)
    for r in tho.values():
        if r["lap"] is not None:
            lap_v[r["video"]].append(r["lap"])
    lap_v = {v: statistics.median(x) for v, x in lap_v.items()}
    for iid, r in tho.items():
        s = D["so_do"][iid]
        ma = ly_do_khung(s["cot_co_cap"], s["rong_tv"], rv[r["video"]], r["lap"], lap_v.get(r["video"], 0.0), r["W"], p)
        if ma:
            r.update(ly_do=ma, w_px=None)
        r["rong_tv"] = s["rong_tv"]
        r["ti_le"] = r["w_px"] / s["rong_tv"] if r["w_px"] else None
    return tho


def chay_box(D, limit):
    goc, out = {}, []
    theo_cap = defaultdict(list)
    for b in D["boxes"]:
        theo_cap[b["cap"]].append(b["khung"])
    giu = None
    if limit:
        giu = {k for c, ks in theo_cap.items() for k in sorted(set(ks))[:limit]}
    for b in D["boxes"]:
        if giu is not None and b["khung"] not in giu:
            continue
        if b["khung"] not in goc:
            goc[b["khung"]] = goc_truc_cap(_doc_mask(D, b["khung"]).astype(np.uint8))
        x, y, w, h = b["bbox"]
        dai, cao = canh_box(x, y, w, h, b["rot"], goc[b["khung"]])
        out.append(dict(b, dai_px=dai, cao_px=cao, goc_cap=goc[b["khung"]], rong_px=D["so_do"][b["khung"]]["rong_tv"], aabb=rotated_aabb(x, y, w, h, b["rot"], b["W"], b["H"])))
    return out


def pham_vi(D):
    folds = sorted(set(D["fold"].values()))
    pv = {"tat_ca": lambda n: True}
    for k in folds:
        pv[f"fold_{k}"] = (lambda kk: lambda n: D["fold"][n] == kk)(k)
        pv[f"train_{k}"] = (lambda kk: lambda n: D["fold"][n] != kk)(k)
    return pv


def ve_q2(D, iid, r, out, cfg):
    """Hinh doc thuoc Q2: cot giua anh ±60 px, phong x3, vach 10 px (so moi 50), 2 vach xanh = bien dai giua (noi doc hang ranh)."""
    k = D["khung"][iid]
    img = cv2.imread(str(D["raw"] / k["tep"]))
    m = _doc_mask(D, iid)
    xc = img.shape[1] // 2
    rows = np.flatnonzero(m[:, xc])
    y0, y1 = max(0, rows[0] - 20), rows[-1] + 20
    crop = cv2.resize(img[y0:y1, xc - 60:xc + 60], None, fx=3, fy=3, interpolation=cv2.INTER_NEAREST)
    a, b = _truc(m)
    hw = cfg["m1"]["dai_giua"] * r["rong_tv"] / 2
    for yb in (a * xc + b - hw, a * xc + b + hw):
        cv2.line(crop, (0, int(round((yb - y0) * 3))), (crop.shape[1] - 1, int(round((yb - y0) * 3))), (255, 128, 0), 1)
    for y in range((y0 // 10 + 1) * 10, y1, 10):
        yy = (y - y0) * 3
        cv2.line(crop, (0, yy), (30 if y % 50 == 0 else 12, yy), (0, 0, 255), 1)
        if y % 50 == 0:
            cv2.putText(crop, str(y), (34, yy + 5), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0, 255), 1)
    (out / "figs").mkdir(parents=True, exist_ok=True)
    cv2.imwrite(str(out / "figs" / f"q2_{iid}.png"), crop)


def chay(cfg, out, limit, kho, khoa=None):
    D = nap(cfg)
    ds = danh_sach_cap(D)
    p = cfg["m1"]
    kiem_danh_sach(p["khung"], ds, p["so_khung_moi_cap"], cfg["seed"])
    ds_m1 = {int(c): list(v) for c, v in p["khung"].items()}
    tho = chay_m1(D, cfg, ds_m1, limit)
    m1 = {c: m1_cap([tho[i] for i in ids if i in tho], p) for c, ids in ds_m1.items()}
    q1 = all(m["dat"] for m in m1.values())
    sach = {i for i in tho if D["khung"][i]["sach"]}
    m1_s = {c: m1_sach([tho[i] for i in ids if i in tho], sach, p) for c, ids in ds_m1.items()}
    mau_q2 = lap_mau_q2(ds_m1, tho, cfg["q2"]["so_khung_moi_cap"], cfg["q2"]["du_phong"])
    for r in mau_q2:
        ve_q2(D, r["image_id"], tho[r["image_id"]], out, cfg)
    ghi_json(out / "kiem_tay_q2_mau.json", mau_q2)                 # doc mu: khong co so may
    with open(out / "m1_khung.csv", "w", encoding="utf-8", newline="\n") as f:
        wr = csv.writer(f, lineterminator="\n")
        wr.writerow(["image_id", "cap", "video", "ly_do", "w_px", "ti_le", "goc_deg", "dinh_noi", "dinh2_ti_le", "lap", "rong_tv"])
        for iid in sorted(tho):
            r = tho[iid]
            wr.writerow([iid, r["cap"], r["video"], r["ly_do"]] + [("" if r[k] is None else f"{r[k]:.6f}") for k in
                                                                   ("w_px", "ti_le", "goc_deg", "dinh_noi", "dinh2_ti_le", "lap", "rong_tv")])
    w_cap = {c: (m["ti_le_tv"] if m["dat"] else None) for c, m in m1.items()}
    boxes = chay_box(D, limit)
    nh = bang_nhom(boxes, w_cap)
    nh_lop = [{"nhom": b["nhom"], "lop": b["lop"]} for b in boxes]
    tt = cfg["toi_thieu_nhom"]
    kq = {"exp": "ALN-EXP-016", "readme": "v1.0", "khoa": khoa, "seed": cfg["seed"], "kho": bool(kho), "limit_frames": limit,
          "M1": {"theo_cap": m1, "q1": q1, "khung_sach_exploratory": m1_s, "q2_mau": [r["image_id"] for r in mau_q2]}, "dung_duoc": dung_duoc(q1),
          "cap_m2_m4": sorted(c for c, w in w_cap.items() if w), "doi_chieu": {"box": len(boxes), "nhom": len({b["nhom"] for b in boxes})}}
    pv = pham_vi(D)
    if kho:   # thu kho: chi cau truc, khong so M2–M4 (chong hau nghiem hoa — so chi nhin o luot chinh)
        kq["cau_truc"] = {"dong_nhom": len(nh), "o_lop_muc": len(o_lop_muc(nh, tt)), "pham_vi": sorted(pv)}
    else:
        kq["theo_pham_vi"] = {}
        for ten, f in pv.items():
            n_ = [r for r in nh if f(r["nhom"])]
            kq["theo_pham_vi"][ten] = {"M2": o_lop_muc(n_, tt), "M3": {"ma_tran": ma_tran_cap([r for r in nh_lop if f(r["nhom"])]),
                                                                     "iou": iou_cap([b for b in boxes if f(b["nhom"])])},
                                       "M4": m4(n_, tt), "n_nhom": len({r["nhom"] for r in nh_lop if f(r["nhom"])})}
        o = kq["theo_pham_vi"]["tat_ca"]
        q3 = all(v["n_nhom"] >= 1 for v in o["M2"].values())
        q4 = all(v["trang_thai"] in ("PRE_REGISTERED", "INSUFFICIENT_EVIDENCE") for v in o["M2"].values())
        kq["Q"] = {"q1": q1, "q2": None, "q3": q3, "q4": q4, "q5": None, "o_chua_du": sum(v["trang_thai"] == "INSUFFICIENT_EVIDENCE" for v in o["M2"].values())}
        kq["ket_luan"] = ket_luan(q1, None, q3, q4, None)
        with open(out / "bang_lop_muc.csv", "w", encoding="utf-8", newline="\n") as f:
            wr = csv.writer(f, lineterminator="\n")
            wr.writerow(["lop", "muc", "n_nhom", "n_box", "dai_tv", "dai_q1", "dai_q3", "cao_tv", "cao_q1", "cao_q3", "trang_thai",
                         "m4_khop", "m4_ti_le", "m4_ktc_lo", "m4_ktc_hi", "m4_trang_thai"])
            for (lop, muc), v in o["M2"].items():
                m = o["M4"].get((lop, muc), {})
                k = m.get("ktc95", [None, None])
                wr.writerow([lop, muc, v["n_nhom"], v["n_box"]] + [f"{v[a][s]:.6f}" for a in ("dai", "cao") for s in ("tv", "q1", "q3")]
                            + [v["trang_thai"], m.get("khop", ""), "" if m.get("ti_le") is None else f"{m['ti_le']:.6f}",
                               "" if k[0] is None else f"{k[0]:.6f}", "" if k[1] is None else f"{k[1]:.6f}", m.get("trang_thai", "")])
        with open(out / "ma_tran_cap.csv", "w", encoding="utf-8", newline="\n") as f:
            wr = csv.writer(f, lineterminator="\n")
            wr.writerow(["lop"] + sorted(LOP_7))
            mt = o["M3"]["ma_tran"]
            for a in sorted(LOP_7):
                wr.writerow([a] + [mt[tuple(sorted((a, b)))] for b in sorted(LOP_7)])
    ghi_json(out / "hydro_data.json", kq)
    return kq


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--config")
    ap.add_argument("--out")
    ap.add_argument("--limit-frames", type=int, default=0)
    ap.add_argument("--kho", action="store_true")
    ap.add_argument("--sinh-danh-sach", action="store_true")
    ap.add_argument("--q2")
    ap.add_argument("--so-sanh", nargs=2)
    a = ap.parse_args(argv)
    if a.so_sanh:
        s = [_sha(p) for p in a.so_sanh]
        print(json.dumps({"q5": s[0] == s[1], "sha": s}))
        return 0
    cfg = yaml.safe_load(Path(a.config).read_text(encoding="utf-8"))
    if a.sinh_danh_sach:
        D = nap(cfg)
        ds = chon_khung_m1(danh_sach_cap(D), cfg["m1"]["so_khung_moi_cap"], cfg["seed"])
        print(yaml.safe_dump({"khung": ds}, default_flow_style=None, width=200))
        return 0
    if a.limit_frames and not a.kho:
        raise SystemExit("--limit-frames chi dung voi --kho (thu kho)")
    out = Path(a.out) if a.out else EXP / "results"
    out.mkdir(parents=True, exist_ok=True)
    if a.q2:
        mau = json.loads(Path(a.q2).read_text(encoding="utf-8"))
        with open(out / "m1_khung.csv", encoding="utf-8") as f:
            w_may = {r["image_id"]: float(r["w_px"]) for r in csv.DictReader(f) if r["w_px"]}
        kq = q2_tong(mau, w_may, cfg["q2"])
        ghi_json(out / "q2.json", kq)
        print(json.dumps(kq, ensure_ascii=False))
        return 0
    kq = chay(cfg, out, a.limit_frames, a.kho, dau_khoa(a.config))
    print(json.dumps({"M1": {c: {k: m[k] for k in ("n_do", "n_khong_do", "w_tv", "ti_le_tv", "cv", "cv_px", "dat")} for c, m in kq["M1"]["theo_cap"].items()},
                      "ket_luan": kq.get("ket_luan")}, ensure_ascii=False, default=str))
    return 0


if __name__ == "__main__":
    sys.exit(main())
