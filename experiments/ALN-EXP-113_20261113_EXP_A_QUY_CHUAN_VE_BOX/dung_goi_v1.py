"""ALN-EXP-113 v1.3 Bước 0b (QĐ 360–362, G2) — dựng gói verify V1: 20 ảnh LineVue + đề xuất nháp B + lớp gợi ý + BẪY ≈ 20 %.

Nguồn đề xuất (khoá hash): `scripts/stage1_lo.py chon / nhap --lo X113V1` = nháp B đang vận hành (configs/stage1_nhap.yaml, QĐ 311:
RF-DETR p23_hydro1 · NMS IoU · top 7 · dải cáp). Lớp gợi ý = logistic trên nhúng DINOv2-small (cắt như EXP-118 / 138) học từ
345 box LineVue Andy gán lớp (registry `exp118_cong_lop`, 3 lớp SCRATCH / DEPOSIT / ABRASION) — bản gọn của bộ gọi lớp EXP-138
(chỉ nhúng, không đặc tính đo — LỆCH README §3.0 ghi thật, "vừa đủ" QĐ 362).
Bẫy (seed 113, ≈ 20 % đề xuất, xoay vòng T1–T4): T1 dời box ngang trục cáp ≥ 1 sợi · T2 đổi lớp sang lớp dễ nhầm (Sổ) ·
T3 thêm box trên vùng cáp xa mọi đề xuất · T4 phình 2,2 × / hụt 0,45 × quanh tâm. Danh sách bẫy → `bay.json` (KHÔNG vào trang).
    python scripts/run_exp.py ALN-EXP-113 --parent-run-id <nhap> -- python experiments/ALN-EXP-113_…/dung_goi_v1.py
"""
import hashlib
import json
import os
import sys
from pathlib import Path

import numpy as np
import yaml

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path[:0] = [str(ROOT / "scripts"), str(ROOT / "src"), str(ROOT / "experiments/ALN-EXP-138_20261115_GOI_LOP_KHOI_PIXEL_LV")]
LO = ROOT / "runs/STAGE1/lo_X113V1"
RAW = ROOT / "data/raw/linevue"
OUT = ROOT / "runs/ALN-EXP-113/verify_v1"
SEED = 113
TI_LE_BAY = 0.0          # Andy Tin #2016 "không cần thử mù nữa. máy đề xuất luôn" → bỏ bẫy (QĐ 363); bản có bẫy = 0.20 (QĐ 360)
DE_NHAM = {"LONG_SCRATCH": "ABRASION", "ABRASION": "DEPOSIT", "DEPOSIT": "ABRASION"}   # Sổ v0.4 `khong_nham_voi`


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def bo_goi_lop():
    """Học logistic trên nhúng DINOv2 của 345 box Andy gán lớp (đọc qua registry, kiểm sha) → hàm gọi lớp."""
    import goi_lop_khoi as K
    from collections import defaultdict
    from sklearn.linear_model import LogisticRegression
    from sklearn.pipeline import make_pipeline
    from sklearn.preprocessing import StandardScaler
    ds, nhan, _ = K.tai_registry()
    ten = {}
    for p in RAW.rglob("*.jpg"):
        ten.setdefault(p.name, []).append(p)
    cat = defaultdict(list)
    for f in ("tam_cham_dep_abr_may.json", "tam_cham_vong2_may.json", "tam_cham_vong3_may.json"):
        j = json.loads((ROOT / "runs/ALN-EXP-118" / f).read_text(encoding="utf-8"))
        for u in (j if isinstance(j, list) else next(v for v in j.values() if isinstance(v, list))):
            if isinstance(u, dict) and "anh_cat" in u:
                cat[u["anh_goc"]].append(Path(u["anh_cat"]))
    items, y = [], []
    for anh, v in nhan.items():
        c = ([RAW / anh] if (RAW / anh).exists() else ten.get(Path(anh).name, [])) + cat.get(anh, [])
        p = next((q for q in c if sha(q) == ds[anh]["sha256"]), None)
        if p is None:
            continue
        for b in v["box"]:
            items.append((str(p), b["bbox"], K.soi_px(ds[anh]["video"])))
            y.append(K.V5[b["lop"]])
    E = K.nhung(items)
    m = make_pipeline(StandardScaler(), LogisticRegression(class_weight="balanced", C=1.0, max_iter=5000, random_state=SEED)).fit(E, y)
    return m, K, {"n_box_hoc": len(y), "lop": sorted(set(y))}


def main():
    from PIL import Image
    ds = json.loads((LO / "danh_sach.json").read_text(encoding="utf-8"))
    nh = json.loads((LO / "nhap.json").read_text(encoding="utf-8"))
    anh = {a["ma"]: a for a in ds["anh"]}
    theo = {}
    for b in nh["box"]:
        theo.setdefault(b["frame"], []).append(b)                # gan_nhap: frame = mã ảnh lô (X113V1-nn)
    m, K, info = bo_goi_lop()
    rng = np.random.default_rng(SEED)
    roi, tat = [], []
    for ma, a in sorted(anh.items()):
        p = RAW / a["path"]
        if sha(p) != a["sha256"]:
            raise SystemExit(f"[G2] sha ảnh lệch {a['path']}")
        W, H = Image.open(p).size
        bs = theo.get(ma, [])
        dx = []
        for i, b in enumerate(bs):
            x1, y1, x2, y2 = b["points"]
            dx.append({"id": f"{ma}-p{i}", "box": [round(x1, 1), round(y1, 1), round(x2 - x1, 1), round(y2 - y1, 1)]})
        if dx:
            P = m.predict(K.nhung([(str(p), d["box"], K.soi_px(a["run"])) for d in dx]))
            for d, l in zip(dx, P):
                d["lop"] = str(l)
        roi.append({"ma": ma, "anh": Path(os.path.relpath(p, OUT)).as_posix(), "w": W, "h": H, "de_xuat": dx,
                    "_soi": K.soi_px(a["run"]), "_mask": str(LO / "dai_cap" / "mask" / f"{ma}.png")})
        tat += [(ma, d["id"]) for d in dx]
    # ---- bẫy
    n_bay = int(round(TI_LE_BAY * len(tat)))
    loai = ["T1", "T2", "T3", "T4"]
    chon = [tat[i] for i in rng.permutation(len(tat))]
    bay, k = [], 0
    rmap = {r["ma"]: r for r in roi}
    for j in range(n_bay):
        L = loai[j % 4]
        if L == "T3":                                            # thêm box trên vùng cáp xa mọi đề xuất
            r = rmap[sorted(rmap)[int(rng.integers(len(rmap)))]]
            mk = np.asarray(Image.open(r["_mask"])) > 0 if Path(r["_mask"]).exists() else np.ones((r["h"], r["w"]), bool)
            sz = float(np.median([d["box"][2] for d in r["de_xuat"]] or [r["_soi"] * 2]))
            ys, xs = np.nonzero(mk)
            for _ in range(200):
                t = int(rng.integers(len(xs)))
                b = [float(xs[t] - sz / 2), float(ys[t] - sz / 2), sz, sz]
                if all(abs((b[0] + sz / 2) - (d["box"][0] + d["box"][2] / 2)) > sz + d["box"][2] for d in r["de_xuat"]):
                    break
            idd = f"{r['ma']}-p{len(r['de_xuat'])}"
            r["de_xuat"].append({"id": idd, "box": [round(v, 1) for v in b], "lop": str(rng.choice(sorted(DE_NHAM)))})
            bay.append({"roi": r["ma"], "id": idd, "loai": "T3", "goc": None})
            continue
        ma, idd = chon[k]; k += 1
        d = next(x for x in rmap[ma]["de_xuat"] if x["id"] == idd)
        goc = {"box": list(d["box"]), "lop": d["lop"]}
        x, y, w, h = d["box"]
        if L == "T1":
            s = rmap[ma]["_soi"]
            dxx = (w + s) * (1 if rng.random() < 0.5 else -1)
            d["box"] = [round(min(max(0, x + dxx), rmap[ma]["w"] - w), 1), y, w, h]
        elif L == "T2":
            d["lop"] = DE_NHAM.get(d["lop"], "ABRASION")
        else:
            f = 2.2 if rng.random() < 0.5 else 0.45
            cx, cy = x + w / 2, y + h / 2
            d["box"] = [round(cx - w * f / 2, 1), round(cy - h * f / 2, 1), round(w * f, 1), round(h * f, 1)]
        bay.append({"roi": ma, "id": idd, "loai": L, "goc": goc})
    for r in roi:
        r.pop("_soi"); r.pop("_mask")
    spec = yaml.safe_load((ROOT / "configs/ref018_v3/defect_spec.yaml").read_text(encoding="utf-8"))
    dn = {l["node"]: {k_: l.get(k_) for k_ in ("dinh_nghia", "dau_hieu_duong", "khong_nham_voi", "pixel_bang_chung")} for l in spec["lop"]}
    goi = {"ten": "Stage0 V1 (QĐ 363, không bẫy)" if not TI_LE_BAY else "EXP-113 V1 (QĐ 362)", "dinh_nghia": dn, "roi": roi}
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "goi_verify.json").write_text(json.dumps(goi, ensure_ascii=False, indent=1), encoding="utf-8")
    (OUT / "bay.json").write_text(json.dumps({"seed": SEED, "ti_le": TI_LE_BAY, "bay": bay}, ensure_ascii=False, indent=1), encoding="utf-8")
    import trang_verify_de_xuat as T
    T.sinh_trang(OUT)
    khoa = {"danh_sach_sha256": sha(LO / "danh_sach.json"), "nhap_sha256": sha(LO / "nhap.json"), "cau_hinh_nhap_sha": nh.get("cau_hinh_sha"),
            "goi_sha256": sha(OUT / "goi_verify.json"), "bay_sha256": sha(OUT / "bay.json"), "dung_goi_sha256": sha(__file__),
            "bo_goi_lop": {**info, "kieu": "logistic DINOv2-small (chỉ nhúng) — bản gọn EXP-138"},
            "n_roi": len(roi), "n_de_xuat": sum(len(r["de_xuat"]) for r in roi), "n_bay": len(bay),
            "bay_theo_loai": {L: sum(b["loai"] == L for b in bay) for L in loai}}
    (OUT / "khoa.json").write_text(json.dumps(khoa, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps({k_: v for k_, v in khoa.items() if not k_.endswith("sha256")}, ensure_ascii=False))
    print("→", OUT / "verify.html")


if __name__ == "__main__":
    main()
