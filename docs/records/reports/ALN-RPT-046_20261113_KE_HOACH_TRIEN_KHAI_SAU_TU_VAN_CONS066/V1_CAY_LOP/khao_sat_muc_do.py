"""Tin #1418: định nghĩa mức (light / important …) phải quy ra số — khảo sát trên mức chuyên gia Hydro, 7 lớp.
Dữ liệu: runs/ALN-278/<lớp>_hydro_day_du.json (3.820 box, 9 video, mức S1 chuyên gia; `vung` = đo trong box, `seg` = trong mask).
Mỗi cặp mức kề nhau × mỗi đặc tính: trung vị 2 mức · AUC (mức nặng > nhẹ; < 0,5 đảo chiều) · KTC 95 % bootstrap theo video (500 lần)
· ngưỡng Youden + % bắt mức nặng / % mức nhẹ vượt. Chỉ mô tả số đã đo (QĐ 227) — không train, không đổi vận hành.
Chạy: python <tệp này>  → <tệp>.json + .xlsx
"""
import json
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[5]
THU_TU = {"light": 0, "important": 1, "superficial": 0, "partial": 1, "deep": 2, "complete": 1, "extracted": 2}
LOP = {"long_scratch": ["light", "important"], "crushed": ["light", "important"], "bent_strand": ["light", "important"],
       "spaced_strand": ["light", "important"], "deposit": ["light", "important"],
       "welded_strand": ["superficial", "partial", "deep"], "broken_strand": ["partial", "complete", "extracted"]}
rng = np.random.default_rng(0)


def gia_tri(e):
    v = {k: x for k, x in e["vung"].items() if isinstance(x, (int, float)) and x == x}
    if "rong_box" in v and "dai_box" in v:
        v["dien_tich_box"] = v["rong_box"] * v["dai_box"]
    if e.get("seg") and e["seg"].get("dien_tich"):
        v["dien_tich_mask"] = e["seg"]["dien_tich"]
    return v


def auc(p, n):
    p, n = np.asarray(p), np.asarray(n)
    if not len(p) or not len(n):
        return np.nan
    return float((p[:, None] > n[None, :]).mean() + 0.5 * (p[:, None] == n[None, :]).mean())


def ktc(rows, k, nhe, nang):
    vids = sorted({r[0] for r in rows})
    out = []
    for _ in range(500):
        chon = rng.choice(vids, len(vids))
        P = [r[2][k] for v in chon for r in rows if r[0] == v and r[1] == nang and k in r[2]]
        N = [r[2][k] for v in chon for r in rows if r[0] == v and r[1] == nhe and k in r[2]]
        a = auc(P, N)
        if not np.isnan(a):
            out.append(a)
    return [round(float(np.percentile(out, 2.5)), 2), round(float(np.percentile(out, 97.5)), 2)]


ket = {}
for lop, muc in LOP.items():
    d = json.load(open(ROOT / f"runs/ALN-278/{lop}_hydro_day_du.json", encoding="utf-8"))
    rows = [(e["video"], e["muc"], gia_tri(e)) for e in d]
    for a_, b_ in zip(muc, muc[1:]):
        cap = f"{lop}: {a_} → {b_}"
        res = []
        for k in sorted({k for r in rows for k in r[2]}):
            N = [r[2][k] for r in rows if r[1] == a_ and k in r[2]]
            P = [r[2][k] for r in rows if r[1] == b_ and k in r[2]]
            if len(N) < 10 or len(P) < 10:
                continue
            A = auc(P, N)
            dao = A < 0.5
            Pp, Nn = (np.array(P), np.array(N)) if not dao else (-np.array(P), -np.array(N))
            t = max(sorted(set(Pp) | set(Nn)), key=lambda x: np.mean(Pp >= x) - np.mean(Nn >= x))
            res.append({"dac_tinh": k, "n_nhe": len(N), "n_nang": len(P), "tv_nhe": round(float(np.median(N)), 3),
                        "tv_nang": round(float(np.median(P)), 3), "auc": round(max(A, 1 - A), 2),
                        "chieu": "<" if dao else ">", "nguong": round(float(-t if dao else t), 3),
                        "bat_nang": round(float(np.mean(Pp >= t)), 2), "nhe_vuot": round(float(np.mean(Nn >= t)), 2)})
        res.sort(key=lambda r: -r["auc"])
        for r in res[:3]:
            r["ktc_video"] = ktc([(v, m, (g if r["chieu"] == ">" else {kk: -vv for kk, vv in g.items()}))
                                  for v, m, g in rows], r["dac_tinh"], a_, b_)
        ket[cap] = res
Path(__file__).with_suffix(".json").write_text(json.dumps(ket, ensure_ascii=False, indent=1), encoding="utf-8")
from openpyxl import Workbook
wb = Workbook(); ws = wb.active; ws.title = "muc_do"
cot = ["cap_muc", "dac_tinh", "n_nhe", "n_nang", "tv_nhe", "tv_nang", "auc", "ktc_video", "chieu", "nguong", "bat_nang", "nhe_vuot"]
ws.append(cot)
for cap, res in ket.items():
    for r in res:
        ws.append([cap] + [str(r.get(c, "")) if c == "ktc_video" else r.get(c) for c in cot[1:]])
wb.save(Path(__file__).with_suffix(".xlsx"))
for cap, res in ket.items():
    print(cap, "|", " · ".join(f"{r['dac_tinh']} AUC {r['auc']} {r.get('ktc_video','')} {r['chieu']} {r['nguong']} (nặng {r['bat_nang']:.0%} / nhẹ vượt {r['nhe_vuot']:.0%}; tv {r['tv_nhe']}→{r['tv_nang']})" for r in res[:3]))
