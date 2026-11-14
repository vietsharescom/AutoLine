"""Tin #1415 / #1416: ngưỡng L3 scratch phải dựa số khảo sát — kiểm bề rộng (box · mask) có tách mức chuyên gia Hydro light / important không.
Dữ liệu: runs/ALN-278/long_scratch_hydro_day_du.json (515 box long scratch Hydro, 9 video, mức S1 của chuyên gia; 136 có mask).
Bề rộng mask ước = sqrt(diện tích × rộng/dài) (giả định vết ≈ chữ nhật — ƯỚC). Chạy: python <tệp này>
"""
import json
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[5]
d = json.load(open(ROOT / "runs/ALN-278/long_scratch_hydro_day_du.json", encoding="utf-8"))


def auc(p, n):
    p, n = np.array(p), np.array(n)
    return float((p[:, None] > n[None, :]).mean() + 0.5 * (p[:, None] == n[None, :]).mean())


out = {}
for ten, f in (("rong_box_soi", lambda e: e["vung"]["rong_box"]),
               ("rong_mask_uoc_soi", lambda e: (e["seg"]["dien_tich"] * e["seg"]["rong_dai"]) ** 0.5 if e.get("seg") else None),
               ("dien_tich_mask_soi2", lambda e: e["seg"]["dien_tich"] if e.get("seg") else None)):
    L = [v for e in d if e["muc"] == "light" and (v := f(e)) is not None]
    I = [v for e in d if e["muc"] == "important" and (v := f(e)) is not None]
    t = max(sorted(set(L + I)), key=lambda x: np.mean(np.array(I) >= x) - np.mean(np.array(L) >= x))
    out[ten] = {"n_light": len(L), "n_important": len(I), "tv_light": round(float(np.median(L)), 2),
                "tv_important": round(float(np.median(I)), 2), "auc": round(auc(I, L), 2), "youden": round(float(t), 2),
                "bat_important": round(float(np.mean(np.array(I) >= t)), 2), "light_vuot": round(float(np.mean(np.array(L) >= t)), 2),
                "light_duoi_1_3_soi": round(float(np.mean(np.array(L) < 1 / 3)), 2)}
p = Path(__file__).with_suffix(".json")
p.write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps(out, ensure_ascii=False, indent=1))
