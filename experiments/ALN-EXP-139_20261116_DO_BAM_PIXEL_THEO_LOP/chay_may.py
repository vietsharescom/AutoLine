"""ALN-EXP-139 v0.3 Bước 2H — chạy pixel engine trên 92 vết mẫu Hydro: SAM 3 (crop_zoom P1, như EXP-099) + khối pixel
(`nen_theo_soi_v3`, như EXP-138 v1.1). CHỈ lưu mask + trạng thái; KHÔNG chấm (chấm ở Bước 4H sau khi Andy verify Reference —
giữ Andy mù với output máy ở Bước 1H). 0 USD · GPU RTX 2060.
Trạng thái (EXP-113 v1.1 §2.13 c): mask rỗng / engine không ra → NO_VALID_MASK · > 1 thành phần (sau lọc (0,1 sợi)²) →
MULTI_FRAGMENT · còn lại MASK_PROPOSED. Ảnh đọc qua registry ALN-DS-002, kiểm sha từng ảnh.
    python scripts/run_exp.py ALN-EXP-139 -- python experiments/ALN-EXP-139_20261116_DO_BAM_PIXEL_THEO_LOP/chay_may.py
"""
import hashlib
import json
import sys
import time
from pathlib import Path

import cv2
import numpy as np
import yaml
from scipy import ndimage as ndi

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
for p in ("src", "experiments/ALN-EXP-067_20261110_DAC_TINH_VET_TRONG_BOX_CHUYEN_GIA",
          "experiments/ALN-EXP-065_20261109_KHAO_SAT_TINH_HUONG_BE_MAT"):
    sys.path.insert(0, str(ROOT / p))
OUT = ROOT / "runs/ALN-EXP-139"
MAU = OUT / "mau_hydro_v1.json"
SAM_CFG = {"che_do": "crop_zoom", "prompt": "P1", "s_min": 256, "k_le": 1.2}
_K8 = np.ones((3, 3), int)


def sha(p, chunk=1 << 22):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        while b := f.read(chunk):
            h.update(b)
    return h.hexdigest()


def rle(m):
    from pycocotools import mask as MU
    r = MU.encode(np.asfortranarray(m.astype(np.uint8)))
    return {"size": r["size"], "counts": r["counts"].decode("ascii")}


def trang_thai(m, soi):
    if m is None or not m.any():
        return "NO_VALID_MASK", 0
    lab, n = ndi.label(m, structure=_K8)
    s = ndi.sum(m, lab, index=np.arange(1, n + 1))
    k = int((s >= (0.1 * soi) ** 2).sum())
    if k == 0:
        return "NO_VALID_MASK", 0
    return ("MULTI_FRAGMENT" if k > 1 else "MASK_PROPOSED"), k


PHIEN_BAN = "v2"      # v2 (Andy Tin #1962): chuẩn hoá hướng cáp trước khối (huong_cap.py) — v1 giữ lịch sử
M1 = ROOT / "experiments/ALN-EXP-016_20261101_HYDRO_DATA_CHUAN_LOP/results/m1_khung.csv"


def goc_exp016():
    """Góc trục cáp EXP-016 theo khung (đo cũ, dùng lại để đối chiếu PCA)."""
    import csv
    return {r["image_id"]: float(r["goc_deg"]) for r in csv.DictReader(open(M1, encoding="utf-8")) if r.get("goc_deg")}


def main():
    import cv2 as _cv2
    from autoline import huong_cap as HC
    from autoline import mask_obb as M
    import do_vet_box as E67
    import nen_theo_soi_v3 as V3
    src = yaml.safe_load((ROOT / "configs/data_sources.yaml").read_text(encoding="utf-8"))
    ds = next(d for d in src["datasets"] if d["id"] == "ALN-DS-002")
    base = ROOT / ds["path"]
    man = {t["path"]: t["sha256"] for t in json.loads((ROOT / ds["manifest"]).read_text(encoding="utf-8"))["tep"]}
    doc = json.loads(MAU.read_text(encoding="utf-8"))
    cfg = {"sam": SAM_CFG, "sam_weights_sha256": sha(ROOT / "models/sam3/model.safetensors"),
           "khoi": {"engine": "nen_theo_soi_v3", "K": V3.K, "MIN_DAI": V3.MIN_DAI, "nen_theo_soi_v3_sha256": sha(Path(V3.__file__))},
           "mau_sha256": sha(MAU), "chay_may_sha256": sha(__file__), "mask_cap": "do_vet_box.mask_hydro (EXP-067)",
           "huong_cap": {"ham": "autoline.huong_cap (PCA mask cáp; |góc| < 45° → rot90 ngược kim như EXP-020)",
                         "sha256": sha(ROOT / "src/autoline/huong_cap.py")}, "phien_ban": PHIEN_BAN}
    G16 = goc_exp016()
    cfg["cau_hinh_sha256"] = hashlib.sha256(json.dumps(cfg, sort_keys=True).encode()).hexdigest()
    seg = M.Sam3Seg(ROOT / "models" / "sam3")
    kq, t0 = [], time.time()
    for i, m in enumerate(doc["mau"], 1):
        p = base / m["khung"]
        if man.get(m["khung"]) != sha(p):
            raise SystemExit(f"[EXP-139] sai sha ảnh {m['khung']}")
        img = cv2.imread(str(p))
        H, W = img.shape[:2]
        cap = E67.mask_hydro(img)
        cap = cap.astype(bool) if cap is not None else np.ones((H, W), bool)
        x, y, w, h = m["box_xywh"]
        _, masks = M.xu_ly(cv2.cvtColor(img, cv2.COLOR_BGR2RGB), [{"id": "v", "xyxy": (x, y, x + w, y + h)}],
                           SAM_CFG["che_do"], SAM_CFG["prompt"], {"s_min": SAM_CFG["s_min"], "k_le": SAM_CFG["k_le"]}, seg)
        ms = masks["v"].astype(bool) & cap
        goc = HC.goc_truc_pca(cap)
        xoay = HC.can_xoay_doc(cap)
        p_k, cap_k, box_k = p, cap, list(m["box_xywh"])
        if xoay:                                   # chuẩn hoá hướng: cáp về DỌC trước khối (engine quét khe theo hàng)
            img_x, cap_k, box_k = HC.xoay_doc(img, cap, m["box_xywh"])
            p_k = OUT / "xoay" / f"{m['ma']}.png"
            p_k.parent.mkdir(parents=True, exist_ok=True)
            _cv2.imwrite(str(p_k), img_x)
        try:
            r = V3.do(m["ma"], c={"soi": m["soi_px"], "path": str(p_k), "box": box_k}, mask=cap_k,
                      out=OUT / "pixel_v3", ve_hinh=False, tra_mang=True)
        except Exception as e:                       # noqa: BLE001 — engine lỗi = không ra mask, ghi lý do
            r, loi = None, f"{type(e).__name__}: {e}"
        else:
            loi = None
        mk = None
        if r:
            ket, A = r
            z = (A["G"] - np.nan_to_num(A["nen"])) / (ket["do_nham"] or 1.0)
            ngoai = A["vung"] & ~A["khe"] & ~np.isnan(A["nen"])
            Hk, Wk = cap_k.shape
            mk = np.zeros((Hk, Wk), bool)
            x0, y0 = A["o0"]
            hh, ww = z.shape
            for sel in ((z <= -V3.K) & ngoai, (z >= V3.K) & ngoai):
                lab, n = ndi.label(sel)
                for j in range(1, n + 1):
                    q = lab == j
                    ys, xs = np.nonzero(q)
                    if max(np.ptp(xs), np.ptp(ys)) + 1 >= V3.MIN_DAI * m["soi_px"]:
                        mk[y0:y0 + hh, x0:x0 + ww] |= q
            if xoay:
                mk = HC.ve_goc(mk)                 # về hệ ảnh gốc
        st_s, n_s = trang_thai(ms, m["soi_px"])
        st_k, n_k = trang_thai(mk, m["soi_px"])
        kq.append({"ma": m["ma"], "lop": m["lop"], "cap": m["cap"], "khung": m["khung"],
                   # goc_soi_xoan_exp016 = góc VÂN SỢI (đỉnh FFT, do_soi EXP-016) — KHÔNG phải trục cáp, không so với goc_pca
                   "huong": {"goc_pca": goc, "xoay_90": xoay, "goc_soi_xoan_exp016": G16.get(Path(m["khung"]).stem)},
                   "sam": {"trang_thai": st_s, "so_thanh_phan": n_s, "px": int(ms.sum()), "rle": rle(ms) if ms.any() else None},
                   "khoi": {"trang_thai": st_k, "so_thanh_phan": n_k, "px": int(mk.sum()) if mk is not None else 0,
                            "rle": rle(mk) if mk is not None and mk.any() else None, "loi": loi}})
        if i % 20 == 0:
            print(f"{i} / {len(doc['mau'])} · {time.time() - t0:.0f} s", flush=True)
    seg.close()
    out = {"exp": "ALN-EXP-139 v0.3", "buoc": "2H chạy máy (CHƯA chấm — chờ 1H)", "cau_hinh": cfg, "ket_qua": kq}
    p = OUT / f"may_hydro_{PHIEN_BAN}.json"
    p.write_text(json.dumps(out, ensure_ascii=False), encoding="utf-8")
    from collections import Counter
    print(f"ghi {p} · sha {sha(p)} · {time.time() - t0:.0f} s")
    for eng in ("sam", "khoi"):
        print(eng, dict(Counter(r[eng]["trang_thai"] for r in kq)))


if __name__ == "__main__":
    main()
