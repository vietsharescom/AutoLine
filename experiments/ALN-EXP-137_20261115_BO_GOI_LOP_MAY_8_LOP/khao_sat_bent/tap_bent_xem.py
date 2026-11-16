"""Andy Tin #1852 "tập hợp lỗi bent tôi xem" — mỗi vết BENT 1 tệp ảnh to: hàng 1 = toàn khung (box vẽ cam) của khung giữa,
các hàng sau = MỌI box của vết, ô 420 px, lề 0,8 cạnh ngắn + 20 px để thấy sợi xung quanh. Tên tệp: <thứ tự>_<vết>_<máy C3 gọi>.jpg
→ khao_sat_bent/xem/ (0 USD, chỉ đọc ảnh + nhãn chuyên gia Hydro)."""
import ast, json
from collections import defaultdict
from pathlib import Path
import cv2, numpy as np
HERE = Path(__file__).resolve().parent; ROOT = HERE.parents[2]; HY = ROOT / "data/raw/cableinspect_ad"; OUT = HERE / "xem"; OUT.mkdir(exist_ok=True)
O, COT = 420, 4
NG = {"spaced strand": "SPACED", "deposit": "DEPOSIT", "broken strand": "BROKEN", "crushed": "CRUSHED", "long scratch": "SCRATCH",
      "welded strand": "WELDED", "bent strand": "BENT", "uncertain": "UNC"}
box = defaultdict(list)
for cap in (1, 2, 3):
    d = json.loads((HY / f"cable_{cap}.json").read_text(encoding="utf-8"))
    cat = {c["id"]: c["name"] for c in d["categories"]}; im = {i["id"]: i["file_name"] for i in d["images"]}
    for a in d["annotations"]:
        if cat[a["category_id"]] == "bent strand":
            at = a["attributes"] if isinstance(a["attributes"], dict) else ast.literal_eval(a["attributes"])
            b = a["bbox"] if isinstance(a["bbox"], list) else ast.literal_eval(a["bbox"])
            box[f"C{cap}:{at.get('anomaly_id')}"].append((im[a["image_id"]], [float(v) for v in b], at.get("gradation")))
dd = json.loads((ROOT / "runs/ALN-EXP-137/du_doan_v12.json").read_text(encoding="utf-8")); j = {i: k for k, i in enumerate(dd["ids"])}
def chu(img, s, xy, sc=0.8, mau=(0, 0, 0)):
    cv2.putText(img, s, xy, cv2.FONT_HERSHEY_SIMPLEX, sc, (255, 255, 255), 4); cv2.putText(img, s, xy, cv2.FONT_HERSHEY_SIMPLEX, sc, mau, 2)
for n, v in enumerate(sorted(box), 1):
    L = sorted(box[v]); k = j.get(f"{v}|bent strand")
    may = NG.get(dd["cum:C3_ca_hai"][k], "?") if k is not None else "?"; gpt = NG.get(dd["GPT_M1"][k], "?") if k is not None else "?"
    f0, b0, _ = L[len(L) // 2]; full = cv2.imread(str(HY / f0))
    x, y, w, h = map(int, b0); cv2.rectangle(full, (x, y), (x + w, y + h), (52, 104, 235), 4)
    full = cv2.resize(full, (O * COT, int(full.shape[0] * O * COT / full.shape[1])))
    chu(full, f"{v}  ({len(L)} box)  chuyen gia: BENT  |  may C3: {may}  |  GPT M1: {gpt}", (16, 40), 1.0, (0, 0, 200))
    chu(full, f"toan khung {Path(f0).stem}", (16, 80), 0.8)
    o = []
    for f, (x, y, w, h), muc in L:
        img = cv2.imread(str(HY / f)); m = int(min(w, h) * 0.8) + 20      # lề vừa: thấy sợi quanh vết mà vết vẫn to
        x0, y0 = max(0, int(x) - m), max(0, int(y) - m)
        c = img[y0:int(y + h) + m, x0:int(x + w) + m].copy()
        cv2.rectangle(c, (int(x) - x0, int(y) - y0), (int(x + w) - x0, int(y + h) - y0), (52, 104, 235), 2)
        s = O / max(c.shape[:2]); c = cv2.resize(c, None, fx=s, fy=s)
        t = np.full((O, O, 3), 255, np.uint8); t[:c.shape[0], :c.shape[1]] = c
        chu(t, Path(f).stem[-12:] + (" IMPORTANT" if muc == "important" else ""), (8, O - 12), 0.6, (0, 0, 200)); o.append(t)
    while len(o) % COT:
        o.append(np.full((O, O, 3), 255, np.uint8))
    tam = np.vstack([full] + [np.hstack(o[i:i + COT]) for i in range(0, len(o), COT)])
    cv2.imwrite(str(OUT / f"{n:02d}_{v.replace(':', '_')}_may_{may}.jpg"), tam, [cv2.IMWRITE_JPEG_QUALITY, 88])
print(sorted(p.name for p in OUT.glob("*.jpg")))
