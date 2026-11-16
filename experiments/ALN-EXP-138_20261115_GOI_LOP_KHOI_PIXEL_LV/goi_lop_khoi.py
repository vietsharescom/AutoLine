"""ALN-EXP-138 v1.0 (QĐ 349) — gọi lớp LineVue 3 lớp: đo trên KHỐI PIXEL máy tự gom trong box ↔ đo trên lõi BOX (cùng code, cùng đặc trưng).
Dữ liệu: registry `exp118_cong_lop` (configs/data_sources.yaml, kiểm sha) — 345 box, nhãn Andy v5. Ảnh: data/raw/linevue.
Bản đồ pixel = EXP-094 `khao_sat_v04.ban_do` · vùng đo = EXP-095 `_vung_do` (cùng chỉ tiêu). Mask dải cáp SAM (kho EXP-065) khi có.
LỆCH README §3.1 (ghi thật): chỉ 63 / 185 ảnh có mask dải cáp → nền = VÀNH quanh box (box nới 1,5 sợi trừ box nới 0,25 sợi, trừ box khác, ∩ mask nếu có),
đặc trưng = (vùng − vành) — áp GIỐNG NHAU cho BOX và KHỐI; báo riêng ảnh có / không mask.
    python experiments/ALN-EXP-138_…/goi_lop_khoi.py [--tam]   (--tam: chỉ vẽ tấm khối 30 box rồi dừng)
"""
import argparse
import hashlib
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

import cv2
import numpy as np
import yaml
from scipy import ndimage as ndi

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
for p in ("experiments/ALN-EXP-094_20261112_BAN_DO_DAC_TRUNG_DEPOSIT_LV", "experiments/ALN-EXP-095_20261112_BAN_DO_DAC_TRUNG_DEPOSIT_HYDRO",
          "experiments/ALN-EXP-065_20261109_KHAO_SAT_TINH_HUONG_BE_MAT", "experiments/ALN-EXP-067_20261110_DAC_TINH_VET_TRONG_BOX_CHUYEN_GIA", "src"):
    sys.path.insert(0, str(ROOT / p))
RAW = ROOT / "data/raw/linevue"
OUT = ROOT / "runs/ALN-EXP-138"
SOI = json.loads((ROOT / "experiments/ALN-EXP-044_20261107_BE_RONG_SOI_LUAT_GOP_VET_DAI/soi_px.json").read_text(encoding="utf-8"))
V5 = {"long scratch": "LONG_SCRATCH", "scratch": "LONG_SCRATCH", "deposit": "DEPOSIT", "abrasion": "ABRASION"}
LOP = ["LONG_SCRATCH", "DEPOSIT", "ABRASION"]
SEED = 20261115
K_MAD = 2.0          # §3.2 lệch nền > 2 MAD
MIN_SOI2 = 0.02      # §3.2 bỏ thành phần < 0,02 sợi²


def _sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def tai_registry():
    cfg = yaml.safe_load((ROOT / "configs/data_sources.yaml").read_text(encoding="utf-8"))
    e = next(x for x in cfg["bo_nhan"] if x["id"] == "exp118_cong_lop")
    for k in ("danh_sach", "nhan"):
        assert _sha(ROOT / e[k]) == e[k + "_sha256"], f"sha lệch {k}"
    ds = {a["path"]: a for a in json.loads((ROOT / e["danh_sach"]).read_text(encoding="utf-8"))["anh"]}
    nhan = json.loads((ROOT / e["nhan"]).read_text(encoding="utf-8"))["anh"]
    return ds, nhan, set(e.get("loai_khoi_train") or [])


def soi_px(video):
    v = str(video).replace("new_", "")
    return float((SOI["video"].get(v) or {}).get("soi_px") or SOI.get("trung_vi_loai_A", 69.3))


def khoi_pixel(Bd, vung, ref, soi):
    """Khối = pixel trong `vung` lệch nền (`ref`) > K_MAD MAD ở ≥ 1 bản đồ: tối / sáng (L*) · nhám (|Laplace|) · cạnh (gradient)."""
    m = np.zeros_like(vung)
    for key, hai_phia in (("L", True), ("lap", False), ("mag", False)):
        x = Bd[key]; r = x[ref]
        med = np.median(r); mad = np.median(np.abs(r - med)) * 1.4826 + 1e-6
        z = (x - med) / mad
        m |= (np.abs(z) > K_MAD) if hai_phia else (z > K_MAD)
    m &= vung
    lb, n = ndi.label(m)
    if not n:
        return m
    sz = ndi.sum(np.ones_like(m, dtype=float), lb, range(1, n + 1))
    giu = 1 + np.where(sz >= MIN_SOI2 * soi * soi)[0]
    return np.isin(lb, giu)


def khoi_v3(path, b, soi, mk_full, H, W):
    """v1.1 (Andy Tin #1869): khối = VẾT của EXP-065 `nen_theo_soi_v3` (nền theo vị trí ngang trên sợi, che khe thường, |z| ≥ K, dài ≥ MIN_DAI)
    → mask bool cỡ ảnh. Không tìm được khe / không có vết → None."""
    import nen_theo_soi_v3 as V3
    if mk_full is None:
        return None
    r = V3.do(b["id"], c={"soi": soi, "path": path, "box": list(b["bbox"])}, mask=mk_full, out=OUT / "pixel_v3", ve_hinh=False, tra_mang=True)
    if not r:
        return None
    ket, A = r
    z = (A["G"] - np.nan_to_num(A["nen"])) / (ket["do_nham"] or 1.0)
    ngoai = A["vung"] & ~A["khe"] & ~np.isnan(A["nen"])
    m = np.zeros((H, W), bool); x0, y0 = A["o0"]; hh, ww = z.shape
    for mk in ((z <= -V3.K) & ngoai, (z >= V3.K) & ngoai):
        lab, n = ndi.label(mk)
        for i in range(1, n + 1):
            p = lab == i; ys, xs = np.nonzero(p)
            if max(np.ptp(xs), np.ptp(ys)) + 1 >= V3.MIN_DAI * soi:
                m[y0:y0 + hh, x0:x0 + ww] |= p
    return m if m.any() else None


def mot_anh(rel, boxes, mk_full, im, soi, path=None):
    import khao_sat_v04 as K94
    import do_dac_trung as E95
    H, W = im.shape[:2]
    out = []
    for b in boxes:
        x, y, w, h = b["bbox"]
        p = 1.5 * soi
        X0, Y0, X1, Y1 = int(max(0, x - p)), int(max(0, y - p)), int(min(W, x + w + p)), int(min(H, y + h + p))
        crop = im[Y0:Y1, X0:X1]
        mk = np.ones(crop.shape[:2], bool) if mk_full is None else mk_full[Y0:Y1, X0:X1].copy()
        if mk.sum() < 100:
            mk = np.ones(crop.shape[:2], bool)
        Bd = K94.ban_do(crop, mk, soi)
        a, bb, c = Bd["jxx"][mk].sum(), Bd["jyy"][mk].sum(), Bd["jxy"][mk].sum()
        g_toan = 0.5 * np.degrees(np.arctan2(2 * c, a - bb)) + 90
        yy, xx = np.mgrid[Y0:Y1, X0:X1]

        def hop(x0, y0, x1, y1):
            return (xx >= x0) & (xx < x1) & (yy >= y0) & (yy < y1)
        q = 0.25 * soi
        ref = mk & ~hop(x - q, y - q, x + w + q, y + h + q)
        for o in boxes:
            if o["id"] != b["id"]:
                ox, oy, ow, oh = o["bbox"]; ref &= ~hop(ox, oy, ox + ow, oy + oh)
        if ref.sum() < 200:                                  # vành quá hẹp (box dày đặc) → nới: chỉ trừ box đích
            ref = mk & ~hop(x - q, y - q, x + w + q, y + h + q)
        co = 0.15
        loi = mk & hop(x + co * w, y + co * h, x + (1 - co) * w, y + (1 - co) * h)
        if loi.sum() < 30:
            loi = mk & hop(x, y, x + w, y + h)
        vung_khoi = mk & hop(x - 0.5 * soi, y - 0.5 * soi, x + w + 0.5 * soi, y + h + 0.5 * soi)
        kv3 = khoi_v3(path, b, soi, mk_full, H, W) if path else None
        km = (kv3[Y0:Y1, X0:X1] & mk) if kv3 is not None else np.zeros_like(mk)   # v1.1: thay khoi_pixel (v1.0, bắt khe sợi thường)
        khong_khoi = km.sum() < MIN_SOI2 * soi * soi
        f_ref = E95._vung_do(Bd, ref, soi, g_toan)
        f_box = E95._vung_do(Bd, loi, soi, g_toan)
        f_khoi = f_box if khong_khoi else E95._vung_do(Bd, km, soi, g_toan)
        if f_ref is None or f_box is None or f_khoi is None:
            out.append({"id": b["id"], "loi": "khong_do_duoc"}); continue
        keys = sorted(f_box)
        d_box = [f_box[k] - f_ref[k] for k in keys] + [min(w, h) / soi, max(w, h) / soi, max(w, h) / max(min(w, h), 1)]
        if khong_khoi:
            kb = [x, y, w, h]; d_khoi = list(d_box) + [0.0]
        else:
            ys, xs = np.nonzero(km)
            kx0, ky0, kx1, ky1 = xs.min() + X0, ys.min() + Y0, xs.max() + X0 + 1, ys.max() + Y0 + 1
            kb = [float(kx0), float(ky0), float(kx1 - kx0), float(ky1 - ky0)]
            kw, kh = kb[2], kb[3]
            d_khoi = [f_khoi[k] - f_ref[k] for k in keys] + [min(kw, kh) / soi, max(kw, kh) / soi, max(kw, kh) / max(min(kw, kh), 1),
                                                            float(km.sum()) / (w * h)]
        if len(d_box) == len(keys) + 3:
            d_box = d_box + [1.0]
        out.append({"id": b["id"], "keys": keys, "f_box": d_box, "f_khoi": d_khoi, "khong_khoi": bool(khong_khoi), "khoi_bbox": kb,
                    "khoi_px": int(km.sum()), "co_mask": mk_full is not None, "_km": km, "_xy": (X0, Y0)})
    return out


def nhung(items):
    import torch
    from PIL import Image
    from transformers import AutoModel
    dev = "cuda" if torch.cuda.is_available() else "cpu"
    m = AutoModel.from_pretrained(str(ROOT / "models/dinov2_small")).eval().to(dev)
    mu, sd = torch.tensor([0.485, 0.456, 0.406]).view(3, 1, 1), torch.tensor([0.229, 0.224, 0.225]).view(3, 1, 1)
    cache = {}; E = []
    for path, box, soi in items:                         # cùng cách cắt EXP-118: lề 0,5 sợi, vuông, 224
        if path not in cache:
            cache = {path: Image.open(path).convert("RGB")}
        im = cache[path]; bx, by, bw, bh = box; p = 0.5 * soi
        c = im.crop((int(max(0, bx - p)), int(max(0, by - p)), int(min(im.width, bx + bw + p)), int(min(im.height, by + bh + p))))
        w, h = c.size; qq = Image.new("RGB", (max(w, h), max(w, h)), (0, 0, 0)); qq.paste(c, ((max(w, h) - w) // 2, (max(w, h) - h) // 2))
        t = ((torch.tensor(np.asarray(qq.resize((224, 224))), dtype=torch.float32).permute(2, 0, 1) / 255 - mu) / sd).unsqueeze(0).to(dev)
        with torch.no_grad():
            E.append(m(pixel_values=t).last_hidden_state[0, 1:].mean(0).cpu().numpy())
    return np.stack(E)


def bang(y, p):
    out = {}
    for L in LOP:
        tp = sum(a == L and b == L for a, b in zip(y, p)); n = sum(a == L for a in y); pp = sum(b == L for b in p)
        r = tp / n if n else 0.0; pr = tp / pp if pp else 0.0
        out[L] = {"n": n, "recall": round(r, 3), "precision": round(pr, 3), "f1": round(2 * pr * r / (pr + r), 3) if pr + r else 0.0}
    out["macro_f1"] = round(float(np.mean([out[L]["f1"] for L in LOP])), 3)
    return out


def ktc(y, preds, vid, n=2000):
    V = defaultdict(list)
    for j, v in enumerate(vid):
        V[v].append(j)
    K = list(V); rng = np.random.default_rng(SEED); bs = defaultdict(list)
    for _ in range(n):
        js = [j for v in rng.choice(K, len(K)) for j in V[v]]
        yy = [y[j] for j in js]
        for t, p in preds.items():
            bs[t].append(bang(yy, [p[j] for j in js])["macro_f1"])
        bs["C3_KHOI-C3_BOX"].append(bs["C3_KHOI"][-1] - bs["C3_BOX"][-1])
    return {t: [round(float(np.percentile(v, 2.5)), 3), round(float(np.percentile(v, 97.5)), 3)] for t, v in bs.items()}


def ve_tam(rec, nhan_box, n_moi_lop=10):
    rng = np.random.default_rng(SEED); o = []
    for L in LOP:
        ids = [r for r in rec if nhan_box[r["id"]]["lop"] == L and "keys" in r]
        for r in [ids[i] for i in rng.permutation(len(ids))[:n_moi_lop]]:
            b = nhan_box[r["id"]]; im = cv2.imdecode(np.fromfile(b["path"], np.uint8), cv2.IMREAD_COLOR)
            x, y, w, h = map(int, b["bbox"]); m = int(min(w, h) * 0.8) + 30
            x0, y0 = max(0, x - m), max(0, y - m); c = im[y0:y + h + m, x0:x + w + m].copy()
            X0, Y0 = r["_xy"]; km = r["_km"]
            ov = np.zeros(im.shape[:2], bool); ov[Y0:Y0 + km.shape[0], X0:X0 + km.shape[1]] = km
            sub = ov[y0:y0 + c.shape[0], x0:x0 + c.shape[1]]
            c[sub] = (0.5 * c[sub] + 0.5 * np.array([0, 0, 255])).astype(np.uint8)
            cv2.rectangle(c, (x - x0, y - y0), (x - x0 + w, y - y0 + h), (52, 104, 235), 2)
            s = 300 / max(c.shape[:2]); c = cv2.resize(c, None, fx=s, fy=s); t = np.full((330, 300, 3), 255, np.uint8); t[:c.shape[0], :c.shape[1]] = c
            cv2.putText(t, f"{L[:7]} {r['id']}{' KHONG KHOI' if r['khong_khoi'] else ''}", (4, 322), cv2.FONT_HERSHEY_SIMPLEX, 0.45, (0, 0, 200), 1)
            o.append(t)
    while len(o) % 10:
        o.append(np.full((330, 300, 3), 255, np.uint8))
    tam = np.vstack([np.hstack(o[i:i + 10]) for i in range(0, len(o), 10)])
    (HERE / "figs").mkdir(exist_ok=True)
    cv2.imwrite(str(HERE / "figs/tam_khoi_30_box.jpg"), tam, [cv2.IMWRITE_JPEG_QUALITY, 88])


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--tam", action="store_true"); a = ap.parse_args()
    import quet_nau_do as Q
    OUT.mkdir(parents=True, exist_ok=True)
    ds, nhan, loai = tai_registry()
    # 122 / 185 khoá ảnh trong registry không có thư mục con (anomaly/ · good/) → tìm theo tên tệp trong data/raw/linevue, kiểm sha registry
    ten = {}
    for p in RAW.rglob("*.jpg"):
        ten.setdefault(p.name, []).append(p)

    # 122 ảnh vòng 1–3: registry ghi tên ảnh GỐC nhưng sha + toạ độ box là của ẢNH CẮT (Andy1011/…/anh_cat, EXP-118 sang_mau) → dùng ảnh cắt, kiểm sha
    cat = defaultdict(list)
    for f in ("tam_cham_dep_abr_may.json", "tam_cham_vong2_may.json", "tam_cham_vong3_may.json"):
        j = json.loads((ROOT / "runs/ALN-EXP-118" / f).read_text(encoding="utf-8"))
        for u in (j if isinstance(j, list) else next(v for v in j.values() if isinstance(v, list))):
            if isinstance(u, dict) and "anh_cat" in u:
                cat[u["anh_goc"]].append(Path(u["anh_cat"]))

    def tep(anh):
        c = ([RAW / anh] if (RAW / anh).exists() else ten.get(Path(anh).name, [])) + cat.get(anh, [])
        for p in c:
            if _sha(p) == ds[anh]["sha256"]:
                return p
        return None
    duong = {anh: tep(anh) for anh in nhan}
    print("ảnh tìm được (khớp sha):", sum(p is not None for p in duong.values()), "/", len(nhan), flush=True)
    nhan_box = {}
    for anh, v in nhan.items():
        for b in v["box"]:
            nhan_box[b["id"]] = {"lop": V5[b["lop"]], "bbox": b["bbox"], "anh": anh, "path": str(duong[anh]) if duong[anh] else None,
                                 "anh_cat": bool(duong[anh]) and RAW not in duong[anh].parents,
                                 "video": ds[anh]["video"], "ma": ds[anh]["ma"]}
    rec = []
    for i, (anh, v) in enumerate(sorted(nhan.items())):
        if duong[anh] is None:
            print("  KHÔNG TÌM ĐƯỢC ẢNH:", anh, flush=True); continue
        rel = str(duong[anh].relative_to(RAW)).replace("\\", "/") if RAW in duong[anh].parents else None
        im = cv2.imdecode(np.fromfile(str(duong[anh]), np.uint8), cv2.IMREAD_COLOR)
        mk = Q.mask_sam(rel if rel else str(duong[anh]))       # v1.1: ảnh cắt có mask SAM 3 khoá theo đường dẫn tuyệt đối (mask_anh_cat.py)
        if im is None:
            print("  KHÔNG ĐỌC ĐƯỢC ẢNH:", anh, flush=True); continue
        rec += mot_anh(anh, v["box"], mk, im, soi_px(ds[anh]["video"]), path=str(duong[anh]))
        if (i + 1) % 25 == 0:
            print(f"  {i + 1} / {len(nhan)} ảnh", flush=True)
    ve_tam(rec, nhan_box)
    print("tấm khối:", HERE / "figs/tam_khoi_30_box.jpg", flush=True)
    if a.tam:
        return
    ok = [r for r in rec if "keys" in r]
    ids = [r["id"] for r in ok]; y = [nhan_box[i]["lop"] for i in ids]; vid = [nhan_box[i]["video"] for i in ids]
    hoc_duoc = np.array([nhan_box[i]["ma"] not in loai for i in ids])
    Fb = np.array([r["f_box"] for r in ok], float); Fk = np.array([r["f_khoi"] for r in ok], float)
    Eb = nhung([(nhan_box[i]["path"], nhan_box[i]["bbox"], soi_px(nhan_box[i]["video"])) for i in ids])
    Ek = nhung([(nhan_box[r["id"]]["path"], r["khoi_bbox"], soi_px(nhan_box[r["id"]]["video"])) for r in ok])
    from sklearn.linear_model import LogisticRegression
    from sklearn.pipeline import make_pipeline
    from sklearn.preprocessing import StandardScaler
    X = {"C1_BOX": Eb, "C2_BOX": Fb, "C3_BOX": np.hstack([Eb, Fb]), "C1_KHOI": Ek, "C2_KHOI": Fk, "C3_KHOI": np.hstack([Ek, Fk])}
    vids = np.array(vid); yy = np.array(y); P = {}
    for t, M in X.items():
        p = np.empty(len(ids), dtype=object)
        for v in sorted(set(vid)):
            hoc = (vids != v) & hoc_duoc; thu = vids == v
            m = make_pipeline(StandardScaler(), LogisticRegression(class_weight="balanced", C=1.0, max_iter=5000, random_state=SEED)).fit(M[hoc], yy[hoc])
            p[thu] = m.predict(M[thu])
        P[t] = list(p)
    kq = {"n_box": len(ids), "loi_do": len(rec) - len(ok), "lop": dict(Counter(y)), "so_video": len(set(vid)),
          "co_mask": sum(r["co_mask"] for r in ok), "khong_khoi": {L: [sum(1 for r, l in zip(ok, y) if l == L and r["khong_khoi"]), y.count(L)] for L in LOP},
          "bo": {t: bang(y, p) | {"ma_tran": {f"{a}→{b}": n for (a, b), n in sorted(Counter(zip(y, p)).items())}} for t, p in P.items()},
          "theo_mask": {s: {t: bang([l for l, r in zip(y, ok) if r["co_mask"] == s], [q for q, r in zip(P[t], ok) if r["co_mask"] == s])["macro_f1"]
                            for t in ("C3_BOX", "C3_KHOI")} for s in (True, False)}}
    kq["ktc_video"] = ktc(y, P, vid)
    d = kq["bo"]["C3_KHOI"]["macro_f1"] - kq["bo"]["C3_BOX"]["macro_f1"]; lo = kq["ktc_video"]["C3_KHOI-C3_BOX"][0]
    kq["ket_luan"] = ("PIXEL-REGION TỐT HƠN" if d >= 0.05 and lo > 0 else "KÉM HƠN" if d <= -0.05 else "NGANG") + " (EXPLORATORY)"
    kq["lop_khong_ap_dung_khoi"] = [L for L, (k, n) in kq["khong_khoi"].items() if n and k / n > 0.30]
    (OUT / "ket_qua.json").write_text(json.dumps(kq, ensure_ascii=False, indent=1), encoding="utf-8")
    (OUT / "du_doan.json").write_text(json.dumps({"ids": ids, "y": y, "video": vid, **P,
                                                  "khong_khoi": [r["khong_khoi"] for r in ok], "co_mask": [r["co_mask"] for r in ok]}, ensure_ascii=False), encoding="utf-8")
    for t in X:
        b = kq["bo"][t]; print(f"{t:8s} {b['macro_f1']:.3f} {kq['ktc_video'][t]} · " + " · ".join(f"{L[:5]} {b[L]['recall']:.2f}" for L in LOP))
    print("KHỐI − BOX (C3):", round(d, 3), kq["ktc_video"]["C3_KHOI-C3_BOX"], "→", kq["ket_luan"])
    print("không khối:", kq["khong_khoi"], "· có mask:", kq["co_mask"], "/", len(ok), "· theo mask:", kq["theo_mask"])


if __name__ == "__main__":
    main()
