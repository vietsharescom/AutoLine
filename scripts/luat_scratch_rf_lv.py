"""ALN-282 (Andy Tin #1218 / #1219 "tích hợp rule scratch autoline hiện nay vào rf") — gắn LUẬT SCRATCH hiện hành lên từng box nháp RF
(00_LINEVUE_CHUA_PHAN_NHOM/rf_nhap.json, scripts/rf_nhap_lv_khao_sat.py).
Ngưỡng đọc từ BANG_CHINH (src/autoline/tieu_chuan.py, QĐ 262) — không ghi cứng. Đo = thước EXP-095 (lõi box 70 % ∩ dải cáp, 6 cửa sổ nền
cùng ảnh), z so nền CÙNG VIDEO (trung vị / MAD mọi cửa sổ nền của video đó).
Luật (dòng QUYẾT luat_scratch): tầng 1 bề mặt = nhám HOẶC cạnh · tầng 2 = b* ≤ ngưỡng → cả 2 = SCRATCH (tự nhận) · chỉ tầng 1 = BÁO NGƯỜI · không = KHÔNG.
⚠️ LineVue không có mask đúng hình vết → BỎ cổng hình học (góc trục ≥ 10°, dài / rộng mask ≥ 6) — ghi rõ trong đầu ra.
⚠️ Ngưỡng CHUNG đặt trên Hydro — trên LineVue CHƯA kiểm (review Andy = thước).
Dải cáp: mask SAM kho EXP-065 nếu có, không có → chữ nhật [cat_x0, cat_x1] × cả chiều cao.
→ 00_LINEVUE_CHUA_PHAN_NHOM/rf_nhap_luat.json
    python scripts/luat_scratch_rf_lv.py
"""
import csv, json, sys
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
for p in ("src", "experiments/ALN-EXP-095_20261112_BAN_DO_DAC_TRUNG_DEPOSIT_HYDRO", "experiments/ALN-EXP-094_20261112_BAN_DO_DAC_TRUNG_DEPOSIT_LV",
          "experiments/ALN-EXP-067_20261110_DAC_TINH_VET_TRONG_BOX_CHUYEN_GIA", "experiments/ALN-EXP-065_20261109_KHAO_SAT_TINH_HUONG_BE_MAT"):
    sys.path.insert(0, str(ROOT / p))
OUT = ROOT / "Andy1011/KHAO_SAT_DAC_TINH/00_LINEVUE_CHUA_PHAN_NHOM"
LOP = "scratch"


def _do(k):
    import cv2
    import quet_nau_do as Q
    import do_dac_trung as DD
    goc = Q.mask_sam

    def mask(rel):
        m = goc(rel)
        im = cv2.imread(k["path"]); H, W = im.shape[:2]
        if m is not None and m.shape == (H, W):   # mask SAM kho có ảnh khác cỡ (vd 1665 × 934 vs mask 1080) → dùng chữ nhật cắt
            return m
        r = np.zeros((H, W), bool); r[:, k["x0"]:k["x1"]] = True
        return r
    Q.mask_sam = mask
    r = DD.do_khung(k)
    return (k["key"], k["dai_cap"], r)


def main():
    from autoline import tieu_chuan as T
    ng = T.nguong_chung(LOP)
    t1 = {m: ng[m] for m in ("nham", "canh") if m in ng}; t2 = {m: v for m, v in ng.items() if v[0] == "2"}
    bo_hinh = {m: v for m, v in ng.items() if m in ("goc_truc", "dai_rong_mask")}
    import quet_nau_do as Q
    sam = json.loads((Q.OUT / "dai_cap/dai_cap.json").read_text(encoding="utf-8"))
    rf = json.loads((OUT / "rf_nhap.json").read_text(encoding="utf-8"))
    rows = {f"{r['thu_muc_goc']}/{r['ten_track']}": r for r in csv.DictReader(open(OUT / "chi_muc.csv", encoding="utf-8-sig")) if r["ten_track"]}
    K = []
    for key, bs in rf["anh"].items():
        if not bs:
            continue
        r = rows[key]; x0 = int(r["cat_x0"]); rel = f"{r['thu_muc_goc']}/{r['anh']}"
        boxes = [{"box": [b["bbox"][0] + x0, b["bbox"][1], b["bbox"][2], b["bbox"][3]], "vet": f"b{i}", "lop": "?"} for i, b in enumerate(bs)]
        K.append({"key": key, "bo": "LineVue", "path": r["duong_dan_goc"], "tep": rel, "cap": None, "video": r["video"], "soi_csv": None,
                  "x0": x0, "x1": int(r["cat_x1"]), "dai_cap": "mask_SAM" if (rel in sam and "khoa" in sam[rel]) else "chu_nhat_cat",
                  "boxes": boxes, "dich": [b | {"seg": None} for b in boxes]})
    print(len(K), "ảnh có box", flush=True)
    with ProcessPoolExecutor(max_workers=3) as ex:
        R = list(ex.map(_do, K, chunksize=4))
    # z theo video
    nv = defaultdict(lambda: defaultdict(list))
    for _, _, r in R:
        for v in (r or {}).get("vet", []):
            for w in v["nen"]:
                for m in ng:
                    if w.get(m) is not None:
                        nv[v["video"]][m].append(w[m])
    C = {v: {m: (np.median(x), max(np.median(np.abs(np.asarray(x) - np.median(x))), 0.5 * np.std(x), 1e-6)) for m, x in d.items() if len(x) >= 10} for v, d in nv.items()}

    def vuot(z, chieu, t):
        return z is not None and (z >= t if chieu == ">" else z <= t)
    kq = {k: [dict(b, luat="KHONG_DO", z={}) for b in bs] for k, bs in rf["anh"].items()}
    meta = {}
    for key, dai, r in R:
        meta[key] = dai
        for v in (r or {}).get("vet", []):
            i = int(v["vet"][1:]); c = C.get(v["video"], {})
            z = {m: round((v["vung"][m] - c[m][0]) / c[m][1], 2) for m in list(t1) + list(t2) if m in c and v["vung"].get(m) is not None}
            a1 = any(vuot(z.get(m), ch, t) for m, (_, ch, t) in t1.items()); a2 = any(vuot(z.get(m), ch, t) for m, (_, ch, t) in t2.items())
            kq[key][i]["z"] = z
            kq[key][i]["luat"] = "SCRATCH" if (a1 and a2) else ("BAO_NGUOI" if a1 else "KHONG")
    dem = defaultdict(int)
    for bs in kq.values():
        for b in bs:
            dem[b["luat"]] += 1
    out = {"loai": "ALN-282 nháp RF + luật scratch hiện hành (BANG_CHINH) — chờ Andy review", "nguon_box": "rf_nhap.json",
           "nguong_tang_1": t1, "nguong_tang_2": t2, "bo_qua_cong_hinh_hoc": bo_hinh,
           "ghi_chu": "LineVue không có mask đúng hình vết → bỏ cổng góc trục / dài-rộng mask; ngưỡng z đặt trên Hydro, chưa kiểm LineVue",
           "dem": dict(dem), "dai_cap": meta, "anh": kq}
    (OUT / "rf_nhap_luat.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print(dict(dem))


if __name__ == "__main__":
    main()
