"""ALN-EXP-095 (QĐ 259 / 260) — ĐO đặc trưng tổng quát 8 lớp, Hydro + LineVue, cùng một thước.

Vùng vết = LÕI box (co 15 % mỗi cạnh) ∩ dải cáp — cùng định nghĩa cho 2 nguồn (khách mới cũng chỉ có box / vùng);
Hydro thêm vùng = mask seg (cable_n_seg.json) khi có. Nền = 6 hình chữ nhật CÙNG CỠ lõi box trong dải cáp, cách mọi box > 2 sợi,
cùng khoảng cách tới mép cáp (± 0,3 sợi, nới nếu thiếu). Chỉ tiêu = bộ EXP-094 v0.4 (ban_do) + tỉ lệ sáng, C* p90, lệch hướng,
lệch viền cáp, cỡ box (sợi). Cáp DỌC: Hydro chuyển vị như EXP-067. Bề rộng sợi đo từng khung (be_rong_soi.do_soi), thiếu → trung vị video.
Hydro ≤ 4 khung / vết (ưu tiên khung có mask seg, seed 20261112). LineVue = nhóm Andy v2 (+ sửa QĐ 231), bỏ E3 / Q4 / EXP-045 (hàm EXP-067).
Không train, không GPT, CPU, 0 USD.   python do_dac_trung.py  → runs/ALN-EXP-095/do.json
"""
import ast, json, sys, zlib
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import cv2
import numpy as np
from scipy import ndimage as ndi

HERE = Path(__file__).resolve().parent; ROOT = HERE.parents[1]
for p in ("experiments/ALN-EXP-094_20261112_BAN_DO_DAC_TRUNG_DEPOSIT_LV", "experiments/ALN-EXP-067_20261110_DAC_TINH_VET_TRONG_BOX_CHUYEN_GIA", "src"):
    sys.path.insert(0, str(ROOT / p))
OUT = ROOT / "runs/ALN-EXP-095"; OUT.mkdir(parents=True, exist_ok=True)
HY = ROOT / "data/raw/cableinspect_ad"
SEED = 20261112
LOP_HY = ["deposit", "long scratch", "crushed", "welded strand", "spaced strand", "bent strand", "broken strand"]
LOP_LV = {"deposit": "deposit", "long_scratch": "long scratch", "gouge_nick": "long scratch", "Crushed": "crushed",
          "welded_strand": "welded strand", "abrasion": "abrasion"}
CO, N_NEN = 0.15, 6


def _attr(a):
    at = a.get("attributes", {})
    return at if isinstance(at, dict) else ast.literal_eval(at)


def ds_hydro(rng):
    """→ {file: {"cap", "video", "boxes": [tất cả box], "dich": [box đích + seg]}}"""
    from pycocotools import mask as MU
    khung = {}
    for cap in (1, 2, 3):
        d = json.loads((HY / f"cable_{cap}.json").read_text(encoding="utf-8"))
        cat = {c["id"]: c["name"] for c in d["categories"]}
        im = {i["id"]: i["file_name"] for i in d["images"]}
        s = json.loads((HY / f"cable_{cap}_seg.json").read_text(encoding="utf-8"))
        ims = {str(i["id"]): i["file_name"] for i in s["images"]}
        seg = {}
        for a in s["annotations"]:
            sg = a["segmentation"] if isinstance(a["segmentation"], dict) else ast.literal_eval(a["segmentation"])
            r = MU.frPyObjects(sg, *sg["size"]) if isinstance(sg["counts"], list) else sg
            seg[(ims[str(a["image_id"])], _attr(a).get("anomaly_id"), cat[int(a["category_id"])])] = r
        theo_anh, theo_vet = defaultdict(list), defaultdict(set)
        for a in d["annotations"]:
            at = _attr(a); f = im[a["image_id"]]; lop = cat[a["category_id"]]
            b = {"lop": lop, "box": [float(v) for v in a["bbox"]], "vet": f"C{cap}:{at.get('anomaly_id')}", "an": at.get("anomaly_id"), "muc": at.get("gradation")}
            theo_anh[f].append(b); theo_vet[(lop, b["vet"])].add(f)
        for (lop, vet), fs in sorted(theo_vet.items()):
            an = vet.split(":", 1)[1]
            fs = sorted(fs); co_seg = [f for f in fs if (f, an, lop) in seg]; khong = [f for f in fs if f not in co_seg]
            chon = [co_seg[i] for i in rng.permutation(len(co_seg))[:4]]
            chon += [khong[i] for i in rng.permutation(len(khong))[:4 - len(chon)]]
            for f in chon:
                k = khung.setdefault(f, {"bo": "Hydro", "path": str(HY / f), "cap": cap, "video": f"C{cap}:" + Path(f).parts[-2], "boxes": theo_anh[f], "dich": []})
                for b in theo_anh[f]:
                    if b["vet"] == vet and b["lop"] == lop:
                        k["dich"].append(b | {"seg": seg.get((f, an, lop))})
    return khung


def ds_linevue():
    import csv
    import do_vet_box as E67
    soi_csv = {"LV:" + x["id"]: float(x["soi_px_goc"]) for x in csv.DictReader(open(ROOT / "experiments/ALN-EXP-065_20261109_KHAO_SAT_TINH_HUONG_BE_MAT/nhom_andy_v2_20261110.csv", encoding="utf-8-sig")) if x["soi_px_goc"]}
    khung = {}
    for lop in ("deposit", "welded strand", "long scratch", "crushed", "abrasion"):
        for k in E67.linevue(lop):
            kk = khung.setdefault(k["tep"], {"bo": "LineVue", "path": str(k["path"]), "tep": k["tep"], "cap": None, "video": k["cap"],
                                             "boxes": [b | {"lop": LOP_LV.get(b["lop"], b["lop"])} for b in k["box_tat_ca"]], "dich": [], "soi_csv": soi_csv.get(k["vet"])})
            b = next(x for x in kk["boxes"] if x["vet"] == k["vet"])
            if not any(x["vet"] == b["vet"] for x in kk["dich"]):
                kk["dich"].append(b | {"lop": lop, "seg": None})
    return khung


# ------------------------------------------------------------------ đo
def _vung_do(Bd, m, soi, g_toan):
    import khao_sat_v04 as K94
    n = int(m.sum())
    if n < 30:
        return None
    ys, xs = np.nonzero(m)
    cy, cx, r = ys.mean(), xs.mean(), 0
    a, b, c = Bd["jxx"][m].sum(), Bd["jyy"][m].sum(), Bd["jxy"][m].sum()
    C = np.hypot(Bd["A"][m], Bd["B"][m])
    huong = 0.5 * np.degrees(np.arctan2(2 * c, a - b)) + 90
    lech = abs((huong - g_toan + 90) % 180 - 90)
    return {"L_tb": float(Bd["L"][m].mean() - Bd["Lmed"]), "L_p10": float(np.percentile(Bd["L"][m], 10) - Bd["Lmed"]),
            "L_p90": float(np.percentile(Bd["L"][m], 90) - Bd["Lmed"]),
            "ti_toi": float(Bd["toi"][m].mean()), "ti_sang": float(Bd["sang"][m].mean()),
            "a": float(Bd["A"][m].mean() - Bd["Amed"]), "b": float(Bd["B"][m].mean() - Bd["Bmed"]), "C": float(C.mean()), "C_p90": float(np.percentile(C, 90)),
            "dai_toi": float(Bd["dai"][m].mean()), "rong_dai": float(2 * Bd["dt"][m].max() / soi), "nham": float(Bd["lap"][m].mean()),
            "cham": float(ndi.label(Bd["nho"] & m)[1] / (n / soi ** 2)),
            "coh": float(np.sqrt((a - b) ** 2 + 4 * c * c) / max(a + b, 1e-9)), "canh": float(Bd["mag"][m].mean()), "lech_huong": float(lech)}


def _vien(mk, y0, y1, soi):
    """Lệch viền cáp (sợi): bề rộng dải trong các hàng của vùng so trung vị ±2 sợi ngoài vùng (cáp dọc). Dương = hẹp lại (lõm)."""
    H = mk.shape[0]; w = mk.sum(1).astype(float)
    trong = w[max(0, y0):min(H, y1)]
    ngoai = np.r_[w[max(0, int(y0 - 2 * soi)):max(0, y0)], w[min(H, y1):min(H, int(y1 + 2 * soi))]]
    ngoai = ngoai[ngoai > 0]
    if trong.size == 0 or ngoai.size < 5:
        return None
    return float((np.median(ngoai) - trong.min()) / soi)


def do_khung(k):
    import khao_sat_v04 as K94
    import do_vet_box as E67
    from autoline import be_rong_soi as BR
    import quet_nau_do as Q
    im = cv2.imread(k["path"])
    if im is None:
        return None
    if k["bo"] == "Hydro":
        mk = E67.mask_hydro(im)
        if mk is None:
            return None
        im, mk = np.ascontiguousarray(im.transpose(1, 0, 2)), np.ascontiguousarray(mk.T)
        tf = lambda bx: [bx[1], bx[0], bx[3], bx[2]]  # noqa: E731
    else:
        mk = Q.mask_sam(k["tep"])
        if mk is None:
            return None
        tf = lambda bx: bx  # noqa: E731
    g = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY)
    s = BR.do_soi(g, mk)
    soi = s.get("soi_px")
    nen_cap = {"soi_px": soi, "rong_cap_px": s.get("rong_dai_px"), "goc": s.get("goc_do")}
    soi_dung = soi or k.get("soi_csv") or (33.0 if k["bo"] == "Hydro" else 69.3)
    Bd = K94.ban_do(im, mk, soi_dung)
    # hướng sợi toàn dải
    a, b, c = Bd["jxx"][mk].sum(), Bd["jyy"][mk].sum(), Bd["jxy"][mk].sum()
    g_toan = 0.5 * np.degrees(np.arctan2(2 * c, a - b)) + 90
    H, W = mk.shape
    nen_cap |= {"L_med": float(Bd["Lmed"]), "C_med": float(np.median(np.hypot(Bd["A"][mk], Bd["B"][mk]))),
                "nham_med": float(np.median(Bd["lap"][mk])), "coh_toan": float(np.sqrt((a - b) ** 2 + 4 * c * c) / max(a + b, 1e-9))}
    boxes = [tf(b["box"]) for b in k["boxes"]]
    dt_mep = ndi.distance_transform_edt(mk)
    rng = np.random.default_rng(SEED + (zlib.crc32(k["path"].encode()) % 1000))
    out = []
    for d in k["dich"]:
        x, y, w, h = tf(d["box"])
        x0, y0, x1, y1 = int(x + CO * w), int(y + CO * h), int(x + (1 - CO) * w), int(y + (1 - CO) * h)
        if x1 - x0 < 3 or y1 - y0 < 3:
            x0, y0, x1, y1 = int(x), int(y), int(x + w), int(y + h)
        m = np.zeros_like(mk); m[max(0, y0):y1, max(0, x0):x1] = True; m &= mk
        f = _vung_do(Bd, m, soi_dung, g_toan)
        if f is None:
            continue
        f |= {"rong_box": min(w, h) / soi_dung, "dai_box": max(w, h) / soi_dung, "dai_rong_box": max(w, h) / max(min(w, h), 1e-6),
              "vien": _vien(mk, int(y), int(y + h), soi_dung)}
        rec = {"bo": k["bo"], "lop": d["lop"], "vet": d["vet"], "muc": d.get("muc"), "video": k["video"], "anh": k["path"], "soi": soi_dung,
               "soi_do": soi, "vung": f}
        if d.get("seg") is not None:
            from pycocotools import mask as MU
            sm = MU.decode(d["seg"]).astype(bool)
            if sm.ndim == 3:
                sm = sm.any(2)
            sm = np.ascontiguousarray(sm.T) & mk
            fs = _vung_do(Bd, sm, soi_dung, g_toan)
            if fs:
                ys, xs = np.nonzero(sm)
                fs |= {"dien_tich": float(sm.sum() / soi_dung ** 2), "vien": _vien(mk, int(ys.min()), int(ys.max()) + 1, soi_dung)}
                rec["seg"] = fs
        # nền: cùng cỡ, cách mọi box > 2 sợi, cùng khoảng cách tới mép
        hh, ww = y1 - y0, x1 - x0
        d0 = dt_mep[min(H - 1, (y0 + y1) // 2), min(W - 1, (x0 + x1) // 2)]
        ys, xs = np.nonzero(mk)
        cand = rng.permutation(len(ys))[:6000]
        nen = []
        for gap, tol in ((2, 0.3), (2, 1.0), (2, 99), (1, 99), (0.5, 99)):   # nới khoảng cách box khi ảnh dày box (LineVue)
            for i in cand:
                if len(nen) >= N_NEN:
                    break
                cy, cx = ys[i], xs[i]
                if abs(dt_mep[cy, cx] - d0) > tol * soi_dung:
                    continue
                bx0, by0 = int(cx - ww / 2), int(cy - hh / 2)
                if bx0 < 0 or by0 < 0 or bx0 + ww > W or by0 + hh > H:
                    continue
                if any(not (bx0 + ww < X - gap * soi_dung or bx0 > X + Wb + gap * soi_dung or by0 + hh < Y - gap * soi_dung or by0 > Y + Hb + gap * soi_dung)
                       for X, Y, Wb, Hb in boxes):
                    continue
                mn = np.zeros_like(mk); mn[by0:by0 + hh, bx0:bx0 + ww] = True
                if (mn & mk).sum() < 0.9 * hh * ww:
                    continue
                if any(abs(bx0 - q[0]) < ww and abs(by0 - q[1]) < hh for q in [z["_xy"] for z in nen]):
                    continue
                fn = _vung_do(Bd, mn & mk, soi_dung, g_toan)
                if fn:
                    fn["vien"] = _vien(mk, by0, by0 + hh, soi_dung); fn["_xy"] = (bx0, by0); fn["gap"] = gap; nen.append(fn)
            if len(nen) >= N_NEN:
                break
        for z in nen:
            z.pop("_xy", None)
        rec["nen"] = nen
        out.append(rec)
    return {"cap": nen_cap | {"bo": k["bo"], "video": k["video"], "anh": k["path"]}, "vet": out}


def main():
    rng = np.random.default_rng(SEED)
    K = list(ds_hydro(rng).values()) + list(ds_linevue().values())
    print("khung", len(K), "· Hydro", sum(k["bo"] == "Hydro" for k in K), "· LineVue", sum(k["bo"] == "LineVue" for k in K), flush=True)
    kq, cap = [], []
    with ProcessPoolExecutor(max_workers=8) as ex:
        for i, r in enumerate(ex.map(do_khung, K, chunksize=4)):
            if r:
                kq += r["vet"]; cap.append(r["cap"])
            if i % 50 == 0:
                print(i, "/", len(K), flush=True)
    (OUT / "do.json").write_text(json.dumps({"vet": kq, "cap": cap}, ensure_ascii=False), encoding="utf-8")
    print("xong", len(kq), "bản ghi vết ·", len(cap), "khung")


if __name__ == "__main__":
    main()
