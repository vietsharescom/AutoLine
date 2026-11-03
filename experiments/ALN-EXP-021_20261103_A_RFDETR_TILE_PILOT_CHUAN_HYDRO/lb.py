"""ALN-EXP-021 §4c — L-b offline (Andy #849): đổi CÁCH LẤY NHÁP trên dự đoán đã lưu (checkpoint cuối, fold 1–3), không train, 0 USD.
Biến thể khai trước khi xem số (báo cả lưới, không chọn một):
  V0 top 10 (mốc) · V1 ngưỡng điểm t · V2 cổng ảnh: ảnh có điểm max < g → 0 nháp · V3 gộp: NMS theo IoMin ≥ 0,5 (box lồng / trùng)
  + gộp box cùng vết dọc sợi (chồng ≥ 50 % theo trục ngắn, cách ≤ 10 px theo trục dài → hợp) · V4 = V2 + V3 + (t hoặc top K).
Ghi runs/ALN-EXP-021/lb.json + lb.json, figs/lb_luoi.png. Lưu ý: chọn trên chính 15 ảnh kiểm → số tốt nhất là LẠC QUAN.
"""
import importlib.util
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
sp = importlib.util.spec_from_file_location("a", HERE / "a.py")
A = importlib.util.module_from_spec(sp)
sp.loader.exec_module(A)
E1, RUNS = A.E1, A.RUNS


def iomin(a, b):
    ix0, iy0 = max(a[0], b[0]), max(a[1], b[1])
    ix1, iy1 = min(a[0] + a[2], b[0] + b[2]), min(a[1] + a[3], b[1] + b[3])
    if ix1 <= ix0 or iy1 <= iy0:
        return 0.0
    return (ix1 - ix0) * (iy1 - iy0) / max(1e-6, min(a[2] * a[3], b[2] * b[3]))


def gop_doc(a, b, gap=10.0):
    """Hai box cùng vết dọc sợi: chồng ≥ 50 % theo trục ngắn chung, cách ≤ gap theo trục dài."""
    for ngan, dai in ((0, 1), (1, 0)):            # (x ngắn, y dài) hoặc ngược lại
        lo, hi = max(a[ngan], b[ngan]), min(a[ngan] + a[2 + ngan], b[ngan] + b[2 + ngan])
        if hi - lo < 0.5 * min(a[2 + ngan], b[2 + ngan]):
            continue
        g = max(a[dai], b[dai]) - min(a[dai] + a[2 + dai], b[dai] + b[2 + dai])
        if g <= gap and min(a[2 + dai], b[2 + dai]) >= min(a[2 + ngan], b[2 + ngan]):   # cả hai dài theo trục `dai`
            return True
    return False


def v3(boxes):
    """IoMin-NMS rồi gộp box cùng vết (lặp tới khi ổn định); giữ điểm cao nhất."""
    keep = []
    for b in sorted(boxes, key=lambda b: -b["score"]):
        if all(iomin(b["box"], k["box"]) < 0.5 for k in keep):
            keep.append(dict(b))
    doi = True
    while doi:
        doi = False
        for i in range(len(keep)):
            for j in range(i + 1, len(keep)):
                a, b = keep[i]["box"], keep[j]["box"]
                if gop_doc(a, b):
                    x0, y0 = min(a[0], b[0]), min(a[1], b[1])
                    x1, y1 = max(a[0] + a[2], b[0] + b[2]), max(a[1] + a[3], b[1] + b[3])
                    keep[i] = {"box": [x0, y0, x1 - x0, y1 - y0], "score": max(keep[i]["score"], keep[j]["score"])}
                    del keep[j]
                    doi = True
                    break
            if doi:
                break
    return sorted(keep, key=lambda b: -b["score"])


def v3a(boxes):
    """Chỉ IoMin-NMS (bỏ box lồng / trùng), KHÔNG nối box — bổ sung sau khi xem số."""
    keep = []
    for b in sorted(boxes, key=lambda b: -b["score"]):
        if all(iomin(b["box"], k["box"]) < 0.5 for k in keep):
            keep.append(dict(b))
    return keep


def chon(raw, gate=None, gop=False, t=None, k=None, chi_iomin=False):
    out = {}
    for m, v in raw.items():
        v = sorted(v, key=lambda b: -b["score"])
        if gate is not None and (not v or v[0]["score"] < gate):
            out[m] = []
            continue
        if gop:
            v = v3([b for b in v if b["score"] >= 0.05])
        if chi_iomin:
            v = v3a(v)
        if t is not None:
            v = [b for b in v if b["score"] >= t]
        if k is not None:
            v = v[:k]
        out[m] = v
    return out


ds, ref, crops = A.nap()
raw = {}
for f in (1, 2, 3):
    raw.update(json.loads((RUNS / "preds" / f"T1_f{f}_last.json").read_text(encoding="utf-8")))
ds_k = [a for a in ds if a["ma"] in raw]
sach = {a["ma"] for a in ds_k if not ref[a["ma"]]["box"]}
c3 = dict(E1.CFG["cham"], iou=0.3, fp_nho_px=10, phu_ti_le=0.5)

BIEN = {"V0 top10": dict(k=10)}
for t in (0.2, 0.25, 0.3):
    BIEN[f"V1 t{t}"] = dict(t=t)
for g in (0.3, 0.35, 0.4):
    BIEN[f"V2 gate{g} top10"] = dict(gate=g, k=10)
BIEN["V3 gộp top10"] = dict(gop=True, k=10)
BIEN["V3 gộp top5"] = dict(gop=True, k=5)
for g in (0.3, 0.35, 0.4):
    BIEN[f"V4 gate{g}+gộp top10"] = dict(gate=g, gop=True, k=10)
    BIEN[f"V4 gate{g}+gộp t0.2"] = dict(gate=g, gop=True, t=0.2)

# --- bổ sung SAU KHI XEM SỐ (chẩn đoán, không chọn cấu hình) — tách IoMin khỏi nối box, và cổng + ngưỡng không gộp
BIEN["+ IoMin top10 (bổ sung)"] = dict(chi_iomin=True, k=10)
BIEN["+ gate0.3 IoMin top10 (bổ sung)"] = dict(gate=0.3, chi_iomin=True, k=10)
BIEN["+ gate0.3 t0.2 (bổ sung)"] = dict(gate=0.3, t=0.2)
BIEN["+ gate0.3 IoMin t0.2 (bổ sung)"] = dict(gate=0.3, chi_iomin=True, t=0.2)

kq = {}
for ten, kw in BIEN.items():
    sel = chon(raw, **kw)
    pr = {m: [(f"r{n:03d}", tuple(b["box"])) for n, b in enumerate(v)] for m, v in sel.items()}
    kqa, _ = A._cham_tap(ds_k, ref, crops, pr, c3)
    h = A._tong(kqa, ds_k, ref)
    kq[ten] = {"P": h["iou"]["p"], "R03": h["iou"]["r"], "R_tam": h["tam"]["r"], "box_anh": h["box_moi_anh"],
               "box_anh_sach": sum(len(sel[m]) for m in sach), "nho20_tam": h["theo_canh_ngan"]["<20"]["hit_tam"]}
# GPT v2.3 mốc
_, _, rs = E1._du_lieu_lv("goi_lv_v23.jsonl")
pr = {a["ma"]: E1._anh_lv(a, ref, rs.get(f"lv|{a['ma']}|x1|0"))[0] for a in ds_k}
kqa, _ = A._cham_tap(ds_k, ref, crops, pr, c3)
h = A._tong(kqa, ds_k, ref)
kq["GPT v2.3"] = {"P": h["iou"]["p"], "R03": h["iou"]["r"], "R_tam": h["tam"]["r"], "box_anh": h["box_moi_anh"],
                  "box_anh_sach": sum(len(pr[m]) for m in sach), "nho20_tam": h["theo_canh_ngan"]["<20"]["hit_tam"]}
out = {"loai": "L-b offline — chọn trên chính 15 ảnh kiểm → số tốt nhất LẠC QUAN (QĐ 102 khám phá)", "anh_kiem": len(ds_k),
       "anh_sach": len(sach), "bien_the": kq}
for p in (RUNS / "lb.json", HERE / "lb.json"):
    p.write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
for ten, v in kq.items():
    print(f"{ten:24s} P {v['P'] and round(v['P'],3)!s:6} R@0,3 {v['R03'] and round(v['R03'],3)!s:6} R tâm {round(v['R_tam'],3):5} "
          f"box/ảnh {v['box_anh']:4.1f} box ảnh sạch {v['box_anh_sach']:3d} <20px {v['nho20_tam']}")

import matplotlib  # noqa: E402
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
fig, ax = plt.subplots(figsize=(9, 5.2))
for ten, v in kq.items():
    if v["P"] is None:
        continue
    mau = "#1d6f42" if ten.startswith("GPT") else "#999999" if ten.startswith("V0") else "#d62828" if ten.startswith("V4") else "#f4a261"
    ax.scatter(v["R03"], v["P"], s=30 + 12 * v["box_anh"], color=mau, alpha=0.8, edgecolor="k", lw=0.4)
    ax.annotate(ten, (v["R03"], v["P"]), textcoords="offset points", xytext=(5, 3), fontsize=7)
ax.set_xlabel("R @ IoU 0,3")
ax.set_ylabel("P @ IoU 0,3")
ax.set_title("L-b offline — đổi cách lấy nháp RF-DETR (cỡ chấm = box / ảnh) vs GPT v2.3\n15 ảnh kiểm, chọn trên chính tập này → lạc quan", fontsize=9.5)
ax.grid(alpha=0.3)
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig(HERE / "figs" / "lb_luoi.png", dpi=130)
print("ok")
