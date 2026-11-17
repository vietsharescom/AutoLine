"""ALN-EXP-140 v0.5 (QĐ 367) — bộ gọi lớp máy EXP-138 (C3_BOX: DINOv2 + đặc tính lõi box − vành) fit MỘT LẦN trên đủ 345 box Andy
(registry `exp118_cong_lop`, kiểm sha; bỏ mã `loai_khoi_train`) → runs/ALN-EXP-140/goi_lop_full.joblib (+ sha).
EXP-138 chỉ chạy bỏ-1-video, không lưu model. Cùng code đo (`goi_lop_khoi.mot_anh`, path=None = nhánh BOX), cùng LogisticRegression + SEED.
    python experiments/ALN-EXP-140_…/goi_lop_full.py fit
Dùng: `du_doan(items)` với items = [(path, im_bgr, boxes_xywh(id, bbox), mask_cap|None, soi)] → [(lop, xac_suat)] theo thứ tự box.
"""
import hashlib
import json
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "experiments/ALN-EXP-138_20261115_GOI_LOP_KHOI_PIXEL_LV"))
import goi_lop_khoi as K  # noqa: E402

OUT = ROOT / "runs/ALN-EXP-140"
MODEL = OUT / "goi_lop_full.joblib"
NGUONG_XS = 0.5


def _du_lieu_hoc():
    import cv2
    import quet_nau_do as Q
    ds, nhan, loai = K.tai_registry()
    ten = {}
    for p in K.RAW.rglob("*.jpg"):
        ten.setdefault(p.name, []).append(p)
    cat = defaultdict(list)
    for f in ("tam_cham_dep_abr_may.json", "tam_cham_vong2_may.json", "tam_cham_vong3_may.json"):
        j = json.loads((ROOT / "runs/ALN-EXP-118" / f).read_text(encoding="utf-8"))
        for u in (j if isinstance(j, list) else next(v for v in j.values() if isinstance(v, list))):
            if isinstance(u, dict) and "anh_cat" in u:
                cat[u["anh_goc"]].append(Path(u["anh_cat"]))

    def tep(anh):
        c = ([K.RAW / anh] if (K.RAW / anh).exists() else ten.get(Path(anh).name, [])) + cat.get(anh, [])
        for p in c:
            if K._sha(p) == ds[anh]["sha256"]:
                return p
        return None
    F, items, y, vid = [], [], [], []
    for anh, v in sorted(nhan.items()):
        p = tep(anh)
        if p is None or ds[anh]["ma"] in loai:
            continue
        rel = str(p.relative_to(K.RAW)).replace("\\", "/") if K.RAW in p.parents else None
        im = cv2.imdecode(np.fromfile(str(p), np.uint8), cv2.IMREAD_COLOR)
        if im is None:
            continue
        soi = K.soi_px(ds[anh]["video"])
        lop = {b["id"]: K.V5[b["lop"]] for b in v["box"]}
        bb = {b["id"]: b["bbox"] for b in v["box"]}
        for r in K.mot_anh(anh, v["box"], Q.mask_sam(rel if rel else str(p)), im, soi, path=None):
            if "keys" not in r:
                continue
            F.append(r["f_box"]); items.append((str(p), bb[r["id"]], soi)); y.append(lop[r["id"]]); vid.append(ds[anh]["video"])
    return np.array(F, float), items, y, vid


def fit():
    import joblib
    from sklearn.linear_model import LogisticRegression
    from sklearn.pipeline import make_pipeline
    from sklearn.preprocessing import StandardScaler
    F, items, y, vid = _du_lieu_hoc()
    E = K.nhung(items)
    X = np.hstack([E, F])
    m = make_pipeline(StandardScaler(), LogisticRegression(class_weight="balanced", C=1.0, max_iter=5000, random_state=K.SEED)).fit(X, y)
    OUT.mkdir(parents=True, exist_ok=True)
    joblib.dump(m, MODEL)
    sha = hashlib.sha256(MODEL.read_bytes()).hexdigest()
    from collections import Counter
    info = {"n_box": len(y), "lop": dict(Counter(y)), "so_video": len(set(vid)), "n_dac_trung": int(X.shape[1]), "model_sha256": sha,
            "cau_hinh": "EXP-138 C3_BOX · LogisticRegression balanced C=1 · SEED " + str(K.SEED)}
    (OUT / "goi_lop_full.json").write_text(json.dumps(info, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(info, ensure_ascii=False))


def du_doan(items):
    """items: [(path, im_bgr, boxes[{id, bbox xywh}], mask_cap|None, soi)] → {box_id: (lop | CHUA_RO, xs_max, {lop: xs})}."""
    import joblib
    m = joblib.load(MODEL)
    F, emb_items, ids = [], [], []
    for path, im, boxes, mk, soi in items:
        bb = {b["id"]: b["bbox"] for b in boxes}
        for r in K.mot_anh(path, boxes, mk, im, soi, path=None):
            if "keys" not in r:
                continue
            F.append(r["f_box"]); emb_items.append((path, bb[r["id"]], soi)); ids.append(r["id"])
    if not ids:
        return {}
    X = np.hstack([K.nhung(emb_items), np.array(F, float)])
    P = m.predict_proba(X)
    out = {}
    for i, p in zip(ids, P):
        j = int(np.argmax(p))
        out[i] = (m.classes_[j] if p[j] >= NGUONG_XS else "CHUA_RO", float(p[j]), {c: round(float(q), 3) for c, q in zip(m.classes_, p)})
    return out


if __name__ == "__main__":
    {"fit": fit}[sys.argv[1]]()
