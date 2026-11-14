"""Ngưỡng gom máy ↔ mắt người trên 40 ô (Andy Tin #1527): gom thô theo QUYẾT ĐỊNH người, tìm ngưỡng 1 số dễ tách.
Dùng lại số đã đo (bang_40_o.json + px vết EXP-067 / EXP-065) — không đo mới.

Gom (theo phân nhóm Andy Tin #1522–#1526):
  A "1 vết scratch"       = nhóm 2 xước dài li ti + 3 khoét / ngấn + 3b ngấn nhẹ (gouge → scratch, QĐ 213 / 214)
  B "vùng li ti"          = nhóm 1 vân mây
  C "chưa gọi lỗi (nhỏ)"  = nhóm 4
  D "nhô / OTHER"         = nhô 9 · 20 · 29 · 36 + rộp nhô 27
Quyết định cần ngưỡng: Q1 có lỗi? (A + B ↔ C) · Q2 1 vết hay vùng? (A ↔ B) · Q3 lõm (scratch) hay nhô? (A ↔ D)

  python experiments/ALN-EXP-072_20261110_VUNG_SCRATCH_DAY_DAC/nguong_gom.py
"""
import csv
import json
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
import vung_day_dac as V  # noqa: E402

GOM = {2: "A", 3: "A", 6: "A", 1: "B", 4: "C", 5: "D", 7: "D"}
TRUNG = {23, 31}                                  # = ô 3


def tuong_phan(r, soi):
    """Tương phản vết trong box: max + tổng (px vết tối / sáng tương phản ≥ 0,30) ÷ diện tích box (sợi²) — số EXP-067 / 065."""
    from pathlib import Path as P
    stem = P(r["anh"]).stem
    px, _ = V.tim_px("Li_" + stem, stem)
    x, y, w, h = json.loads(r["box"])
    if px is None:
        return {}
    v = [u for u in px["vet"] if x <= u["tam_xy"][0] <= x + w and y <= u["tam_xy"][1] <= y + h]
    out = {}
    for loai in ("toi", "sang"):
        u = [z for z in v if z["loai"] == loai]
        out[f"tp_max_{loai}"] = max([z["ti_le_tuong_phan"] for z in u], default=0.0)
        out[f"px_{loai}_soi2"] = sum(z["so_px"] for z in u if z["ti_le_tuong_phan"] >= V.TL) / soi ** 2
    out["tp_max"] = max(out["tp_max_toi"], out["tp_max_sang"])
    return out


def nguong_tot(a, b):
    """Ngưỡng 1 số tách tập a ↔ b tốt nhất (đúng nhiều nhất), cả 2 chiều. → (ngưỡng, chiều, đúng / tổng, AUC)."""
    a, b = np.asarray([x for x in a if x is not None and np.isfinite(x)], float), np.asarray([x for x in b if x is not None and np.isfinite(x)], float)
    if len(a) < 2 or len(b) < 2:
        return None
    best = None
    for t in np.unique(np.r_[a, b]):
        for ch in (1, -1):
            dung = int(((a * ch) >= t * ch).sum() + ((b * ch) < t * ch).sum())
            if best is None or dung > best[2]:
                best = (float(t), ch, dung)
    auc = float((a[:, None] > b[None, :]).mean() + 0.5 * (a[:, None] == b[None, :]).mean())
    return {"nguong": round(best[0], 3), "chieu": "≥" if best[1] > 0 else "≤", "dung": f"{best[2]} / {len(a) + len(b)}", "auc": round(max(auc, 1 - auc), 3)}


def main():
    d = json.loads((ROOT / "runs/ALN-EXP-072/bang_40_o.json").read_text(encoding="utf-8"))
    rows = {int(r["o"]): r for r in csv.DictReader(open(HERE / "figs/andy_cham_vung_roi.csv", encoding="utf-8"))}
    bang = json.loads((ROOT / "experiments/ALN-EXP-044_20261107_BE_RONG_SOI_LUAT_GOP_VET_DAI/soi_px.json").read_text(encoding="utf-8"))["video"]
    sys.path.insert(0, str(ROOT / "src"))
    from autoline import be_rong_soi as BR
    X = []
    for x in d["o"]:
        if x["o"] in TRUNG or x["nhom"] is None:
            continue
        r = rows[x["o"]]
        soi = (bang.get(BR.khoa_video(r["anh"])) or {}).get("soi_px", 69.3)
        x = x | tuong_phan(r, soi) | {"gom": GOM[x["nhom"]], "thon": round(x["dai_soi"] / max(x["rong_soi"], 1e-6), 2)}
        X.append(x)
    so = ["dai_soi", "rong_soi", "dien_tich_soi2", "thon", "toi_so_vet", "toi_kc_nn", "manh_sang", "giao_cat_sang_soi2", "S", "B2",
          "tp_max", "tp_max_toi", "tp_max_sang", "px_toi_soi2", "px_sang_soi2"]
    ket = {}
    for q, A_, B_ in (("Q1 có lỗi? (A+B ↔ C)", "AB", "C"), ("Q2 1 vết hay vùng? (A ↔ B)", "A", "B"), ("Q3 scratch lõm ↔ nhô (A ↔ D)", "A", "D")):
        r = {}
        for c in so:
            k = nguong_tot([x.get(c) for x in X if x["gom"] in A_], [x.get(c) for x in X if x["gom"] in B_])
            if k:
                r[c] = k
        ket[q] = dict(sorted(r.items(), key=lambda kv: -kv[1]["auc"])[:5])
    ket["n"] = {g: sum(x["gom"] == g for x in X) for g in "ABCD"}
    (ROOT / "runs/ALN-EXP-072/nguong_gom.json").write_text(json.dumps({"ket": ket, "o": X}, ensure_ascii=False, indent=1, default=str), encoding="utf-8")
    print(ket["n"])
    for q in list(ket)[:3]:
        print(q)
        for c, k in ket[q].items():
            print("  ", c, k)
    for x in X:
        print(x["o"], x["gom"], x["dai_soi"], x["rong_soi"], x["thon"], round(x.get("tp_max", 0), 2), round(x.get("px_toi_soi2", 0), 3), round(x.get("px_sang_soi2", 0), 3))


if __name__ == "__main__":
    main()
