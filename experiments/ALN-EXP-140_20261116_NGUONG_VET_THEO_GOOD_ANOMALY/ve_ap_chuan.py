"""Andy Tin #2132: hình xem kết quả áp thử chuẩn (RPT-049 §7):
 1) bieu_do_canh_nham.png — mỗi box Andy xét (lô 1 / lô 2): năng lượng cạnh × độ nhám, xanh = Andy giữ, đỏ = bỏ, nét đứt = ngưỡng 88 / 7,7
 2) tam_lo2_theo_canh.jpg — 118 box lô 2 xếp theo cạnh tăng dần, khung xanh = giữ, đỏ = bỏ, dải vàng = vượt ngưỡng 88
    python experiments/ALN-EXP-140_…/ve_ap_chuan.py
"""
import json
from collections import defaultdict
from pathlib import Path

import cv2
import numpy as np

ROOT = Path(__file__).resolve().parents[2]
R = ROOT / "runs"
KHO = ROOT / "data/raw/linevue"
FIG = ROOT / "docs/records/reports/ALN-RPT-049_20261117_KIEM_TRA_GOOD_ANOMALY_LINEVUE/figs"
T_CANH, T_NHAM = 88, 7.7


def lay(lo, vd):
    vet = json.loads((R / f"ALN-EXP-140/vet_{lo}.json").read_text(encoding="utf-8"))["vet"]
    B = defaultdict(list)
    for r in vet:
        B[r["box"]].append(r)
    nh = json.loads((R / f"STAGE1/lo_{lo}/nhap.json").read_text(encoding="utf-8"))
    theo = defaultdict(list)
    for b in nh["box"]:
        theo[b["frame"]].append(b)
    ds = {a["ma"]: a for a in json.loads((R / f"STAGE1/lo_{lo}/danh_sach.json").read_text(encoding="utf-8"))["anh"]}
    vf = json.loads((R / f"ALN-EXP-113/{vd}/verify_ket_qua.json").read_text(encoding="utf-8"))["roi"]
    out = []
    for ma, v in vf.items():
        for dx in v["de_xuat"]:
            if dx.get("qd") not in ("giu", "bo"):
                continue
            x, y, w, h = dx["box_may"]
            i = next((k for k, b in enumerate(theo.get(ma, [])) if abs(b["points"][0] - x) < 1 and abs(b["points"][1] - y) < 1), None)
            vs = B.get(f"{ma}#{i}", [])
            out.append({"id": dx["id"], "giu": dx["qd"] == "giu", "lop": dx.get("lop") or dx["lop_may"], "box": dx["box_may"], "path": ds[ma]["path"],
                        "thu_muc": ds[ma]["thu_muc"], "canh": max([r.get("d_canh") or 0 for r in vs], default=0),
                        "nham": max([r.get("d_nham") or 0 for r in vs], default=0)})
    return out


def bieu_do(L1, L2):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    fig, ax = plt.subplots(1, 2, figsize=(14, 5.5))
    for a, (ten, D) in zip(ax, (("Lô 2 — Andy chấm theo chuẩn khách (118 box)", L2), ("Lô 1 — chuẩn cũ, giữ cả vết nhỏ (115 box)", L1))):
        for giu, mau, nh in ((True, "#2e7d32", "Andy GIỮ (là lỗi)"), (False, "#c62828", "Andy BỎ")):
            v = [d for d in D if d["giu"] == giu]
            a.scatter([d["canh"] for d in v], [d["nham"] for d in v], s=26, color=mau, alpha=.75, label=f"{nh}: {len(v)}")
        a.axvline(T_CANH, ls="--", color="k", lw=1); a.axhline(T_NHAM, ls=":", color="k", lw=1)
        tp = sum(d["canh"] >= T_CANH and d["giu"] for d in D); P = sum(d["giu"] for d in D)
        fp = sum(d["canh"] >= T_CANH and not d["giu"] for d in D); N = len(D) - P
        a.set_title(f"{ten}\ncạnh ≥ {T_CANH}: bắt {tp}/{P} box giữ · bỏ nhầm {fp}/{N}", fontsize=10)
        a.set_xlabel("Năng lượng cạnh (vết − nền)"); a.set_ylabel("Độ nhám (vết − nền)"); a.legend(fontsize=9)
    fig.suptitle("Áp thử chuẩn: box nằm phải nét đứt (cạnh ≥ 88) = máy coi là LỖI", fontsize=11)
    fig.tight_layout(); fig.savefig(FIG / "bieu_do_canh_nham.png", dpi=110)


def tam(D, ra):
    D = sorted(D, key=lambda d: d["canh"])
    o, cache = [], {}
    for d in D:
        if d["path"] not in cache:
            cache = {d["path"]: cv2.imdecode(np.fromfile(str(KHO / d["path"]), np.uint8), cv2.IMREAD_COLOR)}
        im = cache[d["path"]]
        x, y, w, h = map(int, d["box"]); m = 40
        c = im[max(0, y - m):y + h + m, max(0, x - m):x + w + m].copy()
        mau = (50, 160, 50) if d["giu"] else (40, 40, 200)
        cv2.rectangle(c, (x - max(0, x - m), y - max(0, y - m)), (x - max(0, x - m) + w, y - max(0, y - m) + h), mau, 2)
        s = min(150 / c.shape[1], 230 / c.shape[0], 3.0); c = cv2.resize(c, None, fx=s, fy=s)
        t = np.full((270, 160, 3), 255, np.uint8)
        if d["canh"] >= T_CANH:
            t[:, :] = (180, 240, 255)
        t[:c.shape[0], :c.shape[1]] = c
        cv2.putText(t, f"{'GIU' if d['giu'] else 'BO'} c{d['canh']:.0f}", (3, 250), cv2.FONT_HERSHEY_SIMPLEX, .45, mau, 1)
        cv2.putText(t, f"{d['lop'][:5]} {d['thu_muc'][:4]}", (3, 265), cv2.FONT_HERSHEY_SIMPLEX, .38, (90, 90, 90), 1)
        o.append(t)
    while len(o) % 12:
        o.append(np.full((270, 160, 3), 255, np.uint8))
    cv2.imwrite(str(ra), np.vstack([np.hstack(o[i:i + 12]) for i in range(0, len(o), 12)]), [cv2.IMWRITE_JPEG_QUALITY, 82])


def main():
    L1, L2 = lay("X113V1", "verify_v1"), lay("X113V2", "verify_v2")
    bieu_do(L1, L2)
    tam(L2, FIG / "tam_lo2_theo_canh.jpg")
    print("→", FIG / "bieu_do_canh_nham.png", "·", FIG / "tam_lo2_theo_canh.jpg")


if __name__ == "__main__":
    main()
