"""ALN-EXP-036 v0.1 (QĐ 147) — box nháp lệch box Andy vẽ kiểu nào: phân loại từng vết pilot (README §3.2) + số phụ + "nếu thì" (§3.3).
Chỉ pilot 76 vết (nhãn bản ALN-176), box nháp = nháp Stage 1 (EXP-030 m3.nap_nhap). KHÔNG đọc Q4 / gold E3. 0 USD, CPU.
    python scripts/run_exp.py ALN-EXP-036 -- python experiments/ALN-EXP-036_20261105_BOX_NHAP_LECH_KIEU_NAO/lk.py"""
import json
import math
import sys
from collections import Counter
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(next((ROOT / "experiments").glob("ALN-EXP-030_*"))))
import m3  # noqa: E402

S = m3.score
RUNS = ROOT / "runs" / "ALN-EXP-036"
NHOM = ("khop", "sot", "chia_nho", "hep", "ngan", "to", "lech")
LO, HI, DAI = 0.67, 1.5, 4.0                      # README §3.2 / §3.3 — ghi trước


def _tam(b):
    return b[0] + b[2] / 2, b[1] + b[3] / 2


def _trong(p, b):
    return b[0] <= p[0] <= b[0] + b[2] and b[1] <= p[1] <= b[1] + b[3]


def _hop(bs):
    x0, y0 = min(b[0] for b in bs), min(b[1] for b in bs)
    return (x0, y0, max(b[0] + b[2] for b in bs) - x0, max(b[1] + b[3] for b in bs) - y0)


def _ti_le_canh(b):
    """Tỉ lệ cạnh dài / ngắn — trên cạnh OBB nếu box xoay (như EXP-034 §3.1)."""
    if b.get("obb"):
        p = np.asarray(b["obb"], float)
        e = sorted([np.linalg.norm(p[1] - p[0]), np.linalg.norm(p[2] - p[1])])
    else:
        e = sorted(b["bbox"][2:])
    return e[1] / max(e[0], 1e-9)


def phan_loai(g, preds):
    """README §3.2 — g: box Andy xywh; preds: [xywh]. → (nhóm, chi tiết)."""
    iou = [S.iou(p, g) for p in preds]
    lq = [p for p in preds if _trong(_tam(p), g) or _trong(_tam(g), p)]
    ngang = g[2] >= g[3]
    if lq:
        best = max(lq, key=lambda p: S.iou(p, g))
        L = (best[2] / g[2]) if ngang else (best[3] / g[3])
        W = (best[3] / g[3]) if ngang else (best[2] / g[2])
    else:
        best, L, W = None, None, None
    ct = {"iou_max": max(iou or [0.0]), "n_lien_quan": len(lq), "L": L, "W": W, "best": best,
          "iou_hop": S.iou(_hop(lq), g) if lq else 0.0, "lien_quan": lq}
    if ct["iou_max"] >= 0.5:
        return "khop", ct
    if not lq:
        return "sot", ct
    if len(lq) >= 2 and ct["iou_hop"] >= 0.5:
        return "chia_nho", ct
    if LO <= L <= HI and W < LO:
        return "hep", ct
    if L < LO and W <= HI:
        return "ngan", ct
    if L > HI or W > HI:
        return "to", ct
    return "lech", ct


def _r05(ds, gold, nhap):
    kq = {m: [{"moi": (b[0], b[1], b[0] + b[2], b[1] + b[3]), "gop": None} for b in v] for m, v in nhap.items()}
    for v in kq.values():
        for r in v:
            r["gop"] = r["moi"]
    return m3.cham(ds, gold, kq)["R05"]


def _no(b, k):
    """Nới cạnh ngắn box xywh ×k quanh tâm."""
    x, y, w, h = b
    if w <= h:
        return (x - w * (k - 1) / 2, y, w * k, h)
    return (x, y - h * (k - 1) / 2, w, h * k)


def main():
    ds, nhap, dem = m3.nap_nhap("pilot")
    _, nhan, sha = m3._bo("pilot_t11")
    gold = {m: [{"id": f"{m}:b{i}", "box": tuple(b["bbox"]), "xoay": bool(b.get("obb")), "tl": _ti_le_canh(b)}
                for i, b in enumerate(v["box"])] for m, v in nhan.items() if m not in m3.LOAI}
    if sum(map(len, gold.values())) != 76:
        raise SystemExit("DỪNG: pilot ≠ 76 vết")
    vet = []
    for a in ds:
        m = a["ma"]
        for g in gold.get(m, []):
            n, ct = phan_loai(g["box"], nhap[m])
            vet.append({"id": g["id"], "ma": m, "path": a["path"], "nhom": n, "dai": g["tl"] > DAI, "xoay": g["xoay"], "box": g["box"],
                        **{k: v for k, v in ct.items() if k not in ("lien_quan",)}, "lien_quan": ct["lien_quan"]})
    dem_nhom = Counter(v["nhom"] for v in vet)
    tach = {k: dict(Counter(v["nhom"] for v in vet if f(v))) for k, f in
            (("dai", lambda v: v["dai"]), ("ngan_vet", lambda v: not v["dai"]), ("thang", lambda v: not v["xoay"]), ("xoay", lambda v: v["xoay"]))}
    co = [v for v in vet if v["L"] is not None]
    pct = lambda xs: np.percentile(xs, [25, 50, 75]).round(3).tolist()  # noqa: E731
    phu = {"L_p25_50_75": pct([v["L"] for v in co]), "W_p25_50_75": pct([v["W"] for v in co]),
           "L_p_khong_khop": pct([v["L"] for v in co if v["nhom"] != "khop"]), "W_p_khong_khop": pct([v["W"] for v in co if v["nhom"] != "khop"]),
           "be_ngang_andy_px": pct([min(v["box"][2:]) for v in co]), "be_ngang_may_px": pct([min(v["best"][2:]) for v in co]),
           "n_lien_quan": dict(Counter(min(v["n_lien_quan"], 4) for v in vet))}
    neu = {"A": _r05(ds, gold, nhap)}
    for k in (1.5, 2.0):
        neu[f"no_ngang_x{k}"] = _r05(ds, gold, {m: [_no(b, k) for b in v] for m, v in nhap.items()})
    neu["gop_ly_tuong_tran"] = sum(v["iou_max"] >= 0.5 or (v["n_lien_quan"] >= 2 and v["iou_hop"] >= 0.5) for v in vet) / len(vet)
    lech = [v for v in vet if v["nhom"] not in ("khop", "sot")]
    lon = Counter(v["nhom"] for v in lech).most_common(1)[0] if lech else None
    out = {"loai": "ALN-EXP-036 v0.1 — mô tả trên pilot (đã xem), không Q4 / E3", "nhan_pilot_sha256": sha, "nhap": dem,
           "nhom": {k: dem_nhom.get(k, 0) for k in NHOM}, "tach": tach, "phu": phu, "neu_thi_R05": neu,
           "doc": {"n_lech": len(lech), "nhom_lon_nhat": lon, "ty_le": lon[1] / len(lech) if lon else None,
                   "luat": "nhóm lớn nhất ≥ 40 % vết lệch → hướng §3.4; không thì 'nhiều nguyên nhân'"},
           "vet": [{k: v[k] for k in v if k not in ("lien_quan", "path")} for v in vet]}
    RUNS.mkdir(parents=True, exist_ok=True)
    (RUNS / "ket_qua.json").write_text(json.dumps(out, ensure_ascii=False, indent=1, default=float), encoding="utf-8")
    (HERE / "ket_qua.json").write_text(json.dumps({k: v for k, v in out.items() if k != "vet"}, ensure_ascii=False, indent=1, default=float),
                                       encoding="utf-8")
    ve(vet, out)
    print("nhóm", out["nhom"], "\ntách", tach, "\nphụ", phu, "\nnếu thì", neu, "\nđọc", out["doc"], flush=True)


def ve(vet, out):
    from PIL import Image
    (HERE / "figs").mkdir(exist_ok=True)
    mau = {"khop": "#1a9850", "sot": "#555555", "chia_nho": "#f28e2b", "hep": "#4e79a7", "ngan": "#e15759", "to": "#b07aa1", "lech": "#9c755f"}
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(12, 4.3))
    for i, (ten, f) in enumerate((("vết dài (tỉ lệ > 4)", lambda v: v["dai"]), ("vết ngắn", lambda v: not v["dai"]))):
        c = Counter(v["nhom"] for v in vet if f(v))
        day = 0
        for n in NHOM:
            a1.barh(i, c.get(n, 0), left=day, color=mau[n], label=n if i == 0 else None)
            if c.get(n, 0):
                a1.text(day + c[n] / 2, i, str(c[n]), ha="center", va="center", fontsize=8, color="white")
            day += c.get(n, 0)
    a1.set_yticks([0, 1], ["vết dài", "vết ngắn"])
    a1.set_xlabel("số vết (pilot 76)")
    a1.legend(fontsize=7, ncol=4, frameon=False, loc="upper center", bbox_to_anchor=(0.5, -0.18))
    a1.set_title("Nhóm nguyên nhân (README §3.2, xét theo thứ tự)", fontsize=9)
    co = [v for v in vet if v["L"] is not None]
    for n in NHOM:
        x = [v for v in co if v["nhom"] == n]
        a2.scatter([v["L"] for v in x], [v["W"] for v in x], s=16, color=mau[n], label=n)
    for t in (LO, HI):
        a2.axvline(t, color="#999", lw=0.6, ls=":")
        a2.axhline(t, color="#999", lw=0.6, ls=":")
    a2.axhline(1, color="#333", lw=0.5)
    a2.axvline(1, color="#333", lw=0.5)
    a2.set_xscale("log")
    a2.set_yscale("log")
    a2.set_xlabel("L = dọc trục box máy / box Andy")
    a2.set_ylabel("W = ngang trục box máy / box Andy")
    a2.set_title("Box máy tốt nhất (có liên quan) so với box Andy", fontsize=9)
    for a in (a1, a2):
        a.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    fig.savefig(HERE / "figs" / "f1_nhom_L_W.png", dpi=130)
    # ví dụ: tối đa 2 vết mỗi nhóm lệch (thứ tự id, không chọn)
    vd = [v for n in ("chia_nho", "hep", "ngan", "to", "lech", "sot") for v in [x for x in vet if x["nhom"] == n][:2]]
    fig, ax = plt.subplots(2, 6, figsize=(16, 6.5))
    for a, v in zip(ax.ravel(), vd):
        img = np.asarray(Image.open(m3.KHO / v["path"]).convert("RGB"))
        x, y, w, h = v["box"]
        c = max(48.0, 1.3 * max(w, h)) / 2
        cx, cy = x + w / 2, y + h / 2
        x0, y0, x1, y1 = int(max(0, cx - c)), int(max(0, cy - c)), int(min(img.shape[1], cx + c)), int(min(img.shape[0], cy + c))
        a.imshow(img[y0:y1, x0:x1], extent=(x0, x1, y1, y0))
        for b, col, lw in [(p, "#f28e2b", 0.8) for p in v["lien_quan"] if p != v["best"]] + ([(v["best"], "#d62728", 1.0)] if v["best"] else []) \
                + [(v["box"], "#1a9850", 1.0)]:
            a.plot([b[0], b[0] + b[2], b[0] + b[2], b[0], b[0]], [b[1], b[1], b[1] + b[3], b[1] + b[3], b[1]], color=col, lw=lw)
        a.set_xlim(x0, x1)
        a.set_ylim(y1, y0)
        a.set_title(f"{v['id']} · {v['nhom']}\nIoU {v['iou_max']:.2f}" + (f" · L {v['L']:.2f} W {v['W']:.2f}" if v["L"] else ""), fontsize=7)
        a.axis("off")
    for a in ax.ravel()[len(vd):]:
        a.axis("off")
    fig.suptitle("Ví dụ (2 vết đầu mỗi nhóm) · xanh = Andy vẽ · đỏ = box máy tốt nhất · cam = box máy liên quan khác", fontsize=10)
    fig.tight_layout(rect=(0, 0, 1, 0.95))
    fig.savefig(HERE / "figs" / "f2_vi_du.jpg", dpi=110)


if __name__ == "__main__":
    main()
