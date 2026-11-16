"""Andy Tin #1851 — kiểm nhanh quan sát từ tấm BENT: vết BENT hay nằm ở MÉP cáp (sợi bung khỏi đường viền)?
Mỗi box Hydro (bent / spaced / broken / crushed, ≤ 300 box ngẫu nhiên / lớp, seed cố định): % pixel nền xanh trong box (nới 0,5 sợi) → box chạm mép cáp khi ≥ 5 %.
Thống kê theo VẾT (trung vị box của vết). 0 USD, chỉ đọc ảnh + nhãn chuyên gia.
"""
import ast, json
from collections import defaultdict
from pathlib import Path
import cv2, numpy as np
ROOT = Path(__file__).resolve().parents[3]; HY = ROOT / "data/raw/cableinspect_ad"
LOP = ["bent strand", "spaced strand", "broken strand", "crushed"]
rng = np.random.default_rng(20261115); box = defaultdict(list)
for cap in (1, 2, 3):
    d = json.loads((HY / f"cable_{cap}.json").read_text(encoding="utf-8"))
    cat = {c["id"]: c["name"] for c in d["categories"]}; im = {i["id"]: i["file_name"] for i in d["images"]}
    for a in d["annotations"]:
        L = cat[a["category_id"]]
        if L in LOP:
            at = a["attributes"] if isinstance(a["attributes"], dict) else ast.literal_eval(a["attributes"])
            b = a["bbox"] if isinstance(a["bbox"], list) else ast.literal_eval(a["bbox"])
            box[L].append((im[a["image_id"]], [float(v) for v in b], f"C{cap}:{at.get('anomaly_id')}"))
kq = {}
for L in LOP:
    B = box[L]; B = [B[i] for i in rng.permutation(len(B))[:300]]
    theo = defaultdict(list)
    for f, (x, y, w, h), v in B:
        img = cv2.imread(str(HY / f)); p = 16
        c = img[max(0, int(y) - p):int(y + h) + p, max(0, int(x) - p):int(x + w) + p]
        hsv = cv2.cvtColor(c, cv2.COLOR_BGR2HSV)
        xanh = ((hsv[..., 0] > 35) & (hsv[..., 0] < 90) & (hsv[..., 1] > 60)).mean()
        theo[v].append(xanh)
    r = [float(np.median(t)) for t in theo.values()]
    kq[L] = {"vet": len(r), "box": len(B), "pct_vet_cham_mep": round(float(np.mean([x >= 0.05 for x in r])), 3),
             "trung_vi_pct_nen": round(float(np.median(r)), 3)}
    print(L, kq[L])
(ROOT / "runs/ALN-EXP-137/bent_mep_cap.json").write_text(json.dumps(kq, ensure_ascii=False, indent=1), encoding="utf-8")
