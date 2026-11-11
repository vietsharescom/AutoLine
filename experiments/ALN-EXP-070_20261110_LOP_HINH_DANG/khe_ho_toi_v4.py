"""EXP-070 §4d — bent ↔ broken v4 (Andy phiên 35: "tre_deposit_hydro TỐT HƠN NHIỀU OK … đã quay lại kiểm code bent tối ưu khe hẹp lại chưa" → "LÀM CHO XONG BENT").

Sửa 3 lỗi còn lại của v3 (khe_ho_toi.py, README §4c):
  1. Hạt giống nhỏ nằm trên khe THƯỜNG (C1:016 / C3:108_01) → lan dọc khe thường.
     v4: TRỄ như khối v3 deposit (khoi_v2.TRE): LÕI = tối ≥ 30 % + mở 0,15 sợi; giữ MỌI lõi ≥ 0,05 sợi² nhưng chỉ lõi RỘNG hơn
     khe thường của chính khung đó (bề rộng lõi ≥ 1,5 × bề rộng khe thường đo ở vành ngoài box) → khe thường bị loại.
     LAN viền: pixel tối ≥ 15 % liền kề lõi, dọc dải trục lõi (như v3) — lượt 1 thêm giới hạn 0,5 sợi quanh lõi đã bỏ (cắt đuôi nêm).
  (Phát hiện khi vẽ: hình §4c cũ của v3 vẽ với sợi cố định 33 px thay vì sợi thật của khung → hình cũ ≠ số đo; v4 vẽ cả v3 bằng sợi thật.)
  2. Phần tô chạy ra ngoài box → CẮT ĐÚNG BOX (như khối v3 Andy duyệt QĐ 231).
  3. Broken sợi bung SÁNG (46 % box không thấy khe hở) → nhánh SÁNG: pixel sáng ≥ 25 % so nền, mở 3×3, thành phần lớn nhất trong box
     → H7 góc lệch đốm sáng so hướng sợi (sợi đứt bung ra lệch; vệt loá thường chạy dọc sợi) · H8 diện tích đốm sáng / sợi².
  + ALN-242 (định nghĩa Hydro Bảng S1: bent = lệch < / > 1 sợi): H9 = (bề rộng khe hở max − bề rộng khe thường) / sợi = độ tách ngang.
Tham số Claude đặt TRƯỚC khi chạy (không dò trên mẫu): LOI 0,30 · VIEN 0,15 · MO 0,15 · RONG_X 1,5 · SANG 0,25.
CPU, 0 USD. Dùng cache runs/ALN-EXP-070/khung. Ra runs/ALN-EXP-070/khe_ho_toi_v4.json · figs/khe_ho_toi_v4.png (v3 ↔ v4).
"""
import glob
import json
import os
from collections import defaultdict
from pathlib import Path

import cv2
import numpy as np
from scipy import ndimage as ndi

import khe_ho_toi as V3

HERE, ROOT = V3.HERE, V3.ROOT
LOP = V3.LOP
LOI, VIEN, MO, RONG_X, SANG, DT_MIN = 0.30, 0.15, 0.15, 1.5, 0.25, 0.05


def _crop(im, mk, box, soi):
    H, W = mk.shape
    x, y, w, h = [int(round(v)) for v in box]
    x0, y0, x1, y1 = max(0, x), max(0, y), min(W, x + w), min(H, y + h)
    p = int(2 * soi)
    X0, Y0, X1, Y1 = max(0, x0 - p), max(0, y0 - p), min(W, x1 + p), min(H, y1 + p)
    g = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY).astype(np.float32)[Y0:Y1, X0:X1]
    mc = mk[Y0:Y1, X0:X1].astype(bool)
    fill = np.where(mc, g, np.median(g[mc]) if mc.any() else g.mean())
    nen = ndi.median_filter(fill, size=max(5, int(2 * soi) | 1))
    with np.errstate(invalid="ignore", divide="ignore"):
        t = (g - nen) / np.maximum(nen, 1)
    inbox = np.zeros_like(mc)
    inbox[y0 - Y0:y1 - Y0, x0 - X0:x1 - X0] = True
    return t, mc, inbox, X0, Y0


def be_rong(m):
    """Bề rộng điển hình (px) của các vệt trong mặt nạ = 2 × khoảng cách tới viền, lấy p90 trên đường xương (≈ trục vệt)."""
    if not m.any():
        return 0.0
    d = ndi.distance_transform_edt(m)
    xuong = d >= ndi.maximum_filter(d, size=3) - 1e-6
    v = d[xuong & m]
    return float(2 * np.percentile(v, 90)) if v.size else 0.0


def goc_lech(m, th0):
    ys, xs = np.nonzero(m)
    pts = np.c_[xs, ys].astype(np.float32)
    c = pts.mean(0)
    _, _, vt = np.linalg.svd(pts - c, full_matrices=False)
    g = np.degrees(np.arctan2(vt[0][0], vt[0][1]))
    return abs(((g - th0) + 90) % 180 - 90), pts, c, vt


def khe_ho_v4(im, mk, box, soi, th0):
    t, mc, inbox, X0, Y0 = _crop(im, mk, box, soi)
    r = max(1, int(round(MO * soi)))
    ker = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1, 2 * r + 1))
    toi_vien = (t <= -VIEN) & mc
    # khe thường của khung: pixel tối ≥ 15 % ở VÀNH ngoài box (box nới 2 sợi trừ box) — đo bề rộng điển hình
    w_thuong = be_rong(toi_vien & ~inbox)
    loi = cv2.morphologyEx(((t <= -LOI) & mc & inbox).astype(np.uint8), cv2.MORPH_OPEN, ker).astype(bool)
    lab, n = ndi.label(loi)
    giu = np.zeros_like(loi)
    so_loi_bo = 0
    for j in range(1, n + 1):
        m = lab == j
        if m.sum() / soi ** 2 < DT_MIN:
            continue
        if be_rong(m) < RONG_X * w_thuong:
            so_loi_bo += 1
            continue
        giu |= m
    f, ra = {"w_khe_thuong_soi": round(w_thuong / soi, 3), "so_loi_bo_vi_hep": so_loi_bo}, {"X0": X0, "Y0": Y0}
    khe = np.zeros_like(loi)
    if giu.any():
        # lan viền liền kề (TRỄ), trong 0,5 sợi quanh lõi, dọc dải trục mỗi lõi, CẮT ĐÚNG BOX
        lg, ng = ndi.label(giu)
        yy, xx = np.mgrid[0:mc.shape[0], 0:mc.shape[1]]
        dai = np.zeros_like(loi)
        for j in range(1, ng + 1):
            ys0, xs0 = np.nonzero(lg == j)
            P = np.c_[xs0, ys0].astype(np.float32)
            c0 = P.mean(0)
            if len(P) < 3:
                continue
            _, _, v0 = np.linalg.svd(P - c0, full_matrices=False)
            nua = 0.5 * float(np.ptp((P - c0) @ v0[1])) + 0.3 * soi
            dai |= np.abs((xx - c0[0]) * v0[1][0] + (yy - c0[1]) * v0[1][1]) <= nua
        # (lượt 1 giới hạn thêm 0,5 sợi quanh lõi → cắt mất đuôi nêm bent C1:032 / C3:108_00; dải trục đã chặn ngang → bỏ giới hạn đó)
        khe = ndi.binary_propagation(giu, mask=(toi_vien & dai & inbox) | giu)
    if khe.sum() / soi ** 2 >= DT_MIN:
        lech, pts, c, vt = goc_lech(khe, th0)
        tt, q = (pts - c) @ vt[0], (pts - c) @ vt[1]
        dl = float(np.ptp(tt) + 1)
        bins = np.linspace(tt.min(), tt.max() + 1e-6, max(4, int(dl / (0.25 * soi)) + 1))
        idx = np.digitize(tt, bins) - 1
        rong = np.array([np.ptp(q[idx == i]) + 1 if (idx == i).sum() > 1 else 0 for i in range(len(bins) - 1)], float)
        rmax = float(rong.max()) if len(rong) else 1.0
        a = np.radians(th0)
        lan = float(np.ptp(pts @ np.array([np.cos(a), -np.sin(a)])) / soi)
        f |= {"H1_goc_lech": round(float(lech), 1), "H3_lan_cat": round(lan, 2), "H4_rong_max_soi": round(rmax / soi, 2),
              "H5_dai_rong": round(dl / max(rmax, 1), 2), "dt_soi2": round(float(khe.sum() / soi ** 2), 3),
              "H9_tach_ngang_soi": round(float((rmax - w_thuong) / soi), 3)}
        ra["khe"] = khe
    # nhánh SÁNG — đầu sợi đứt / sợi bung
    sang = cv2.morphologyEx(((t >= SANG) & mc & inbox).astype(np.uint8), cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)).astype(bool)
    ls, ns = ndi.label(sang)
    if ns:
        dt = np.bincount(ls.ravel())[1:]
        j = int(np.argmax(dt)) + 1
        if dt[j - 1] / soi ** 2 >= DT_MIN:
            ms = ls == j
            f |= {"H7_lech_sang": round(float(goc_lech(ms, th0)[0]), 1), "H8_dt_sang_soi2": round(float(ms.sum() / soi ** 2), 3)}
            ra["sang"] = ms
    return f, ra


DAC = ("H1_goc_lech", "H3_lan_cat", "H4_rong_max_soi", "H5_dai_rong", "dt_soi2", "H9_tach_ngang_soi", "H7_lech_sang", "H8_dt_sang_soi2")


def main():
    rows = []
    for fp in sorted(glob.glob(str(ROOT / "runs/ALN-EXP-070/khung/*.json"))):
        r = json.loads(Path(fp).read_text(encoding="utf-8"))
        if r.get("lop") not in LOP or "box" not in r:
            continue
        im, mk = V3.anh_khung(r["tep"])
        for b in r["box"]:
            ft, _ = khe_ho_v4(im, mk, b["box"], r["soi"], r["chuan"]["th0"])
            rows.append({"lop": r["lop"], "vet": r["vet"], "tep": r["tep"], "box": b["box"], "soi": r["soi"], "th0": r["chuan"]["th0"], "f": ft})
    V = defaultdict(lambda: defaultdict(list))
    lopv = {}
    for x in rows:
        k = (x["vet"], x["lop"])
        lopv[k] = x["lop"]
        for d, v in x["f"].items():
            V[k][d].append(v)
    vet = {k: {d: float(np.median(v)) for d, v in dd.items()} for k, dd in V.items()}
    co_khe = sum(1 for x in rows if "H1_goc_lech" in x["f"])
    co_sang = sum(1 for x in rows if "H7_lech_sang" in x["f"])
    co_mot = sum(1 for x in rows if "H1_goc_lech" in x["f"] or "H7_lech_sang" in x["f"])
    ket = {"phien_ban": "v4", "tham_so": {"LOI": LOI, "VIEN": VIEN, "MO": MO, "RONG_X": RONG_X, "SANG": SANG},
           "n_box": len(rows), "box_co_khe": co_khe, "box_co_sang": co_sang, "box_co_khe_hoac_sang": co_mot,
           "n_vet": {l: sum(1 for k in vet if lopv[k] == l) for l in LOP}, "auc_bent_vs_broken": {}}
    # H9 ≥ 1 sợi (ngưỡng định nghĩa Hydro, không dò): tỉ lệ vết mỗi lớp
    for l in LOP:
        h9 = [v["H9_tach_ngang_soi"] for k, v in vet.items() if lopv[k] == l and "H9_tach_ngang_soi" in v]
        ket[f"H9_ge_1soi_{l.split()[0]}"] = f"{sum(1 for x in h9 if x >= 1)} / {len(h9)}"
    rng = np.random.default_rng(20261110)
    B = [v for k, v in vet.items() if lopv[k] == LOP[0]]
    K = [v for k, v in vet.items() if lopv[k] == LOP[1]]
    for d in DAC:
        p, n = [v[d] for v in B if d in v], [v[d] for v in K if d in v]
        a = V3.auc(p, n)
        if a is None:
            continue
        bs = [V3.auc(list(rng.choice(p, len(p))), list(rng.choice(n, len(n)))) for _ in range(2000)]
        lo, hi = float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5))
        # quy về hướng tách (≥ 0,5): AUC < 0,5 nghĩa là broken cao hơn
        ket["auc_bent_vs_broken"][d] = {"auc": round(a, 3), "auc_huong": round(max(a, 1 - a), 3),
                                        "ktc95_huong": [round(lo, 3), round(hi, 3)] if a >= 0.5 else [round(1 - hi, 3), round(1 - lo, 3)],
                                        "n": [len(p), len(n)], "trung_vi_bent": round(float(np.median(p)), 3),
                                        "trung_vi_broken": round(float(np.median(n)), 3)}
    (ROOT / "runs/ALN-EXP-070/khe_ho_toi_v4.json").write_text(json.dumps(ket | {"box": rows}, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(ket, ensure_ascii=False, indent=1))
    ve(rows)


CHO = ["C1:032_00", "C1:036_00", "C2:073_00", "C2:075_00", "C3:105_00", "C3:108_00",
       "C1:001_03", "C1:016_00", "C2:043_00", "C2:058_00", "C3:090_00", "C3:108_01"]


def _to(crop, m, ox, oy, X0, Y0, mau):
    ys, xs = np.nonzero(m)
    ys, xs = ys + oy - Y0, xs + ox - X0
    ok = (ys >= 0) & (xs >= 0) & (ys < crop.shape[0]) & (xs < crop.shape[1])
    crop[ys[ok], xs[ok]] = (0.4 * crop[ys[ok], xs[ok]] + 0.6 * np.array(mau)).astype(np.uint8)


def ve(rows):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    f, ax = plt.subplots(4, 6, figsize=(24, 21))
    for i, v in enumerate(CHO):
        hang = (i // 6) * 2
        a3, a4 = ax[hang, i % 6], ax[hang + 1, i % 6]
        a3.axis("off"), a4.axis("off")
        x = next((r for r in rows if r["vet"] == v), None)
        if not x:
            continue
        im, mk = V3.anh_khung(x["tep"])
        soi, th0 = x["soi"], x["th0"]
        bx, by, bw, bh = [int(t) for t in x["box"]]
        p = int(1.5 * soi)
        X0, Y0 = max(0, bx - p), max(0, by - p)
        goc = cv2.cvtColor(im[Y0:by + bh + p, X0:bx + bw + p], cv2.COLOR_BGR2RGB)
        # v3
        c3 = goc.copy()
        f3, mm = V3.khe_ho(im, mk, x["box"], soi, th0)
        if mm is not None:
            _to(c3, mm[0], mm[1], mm[2], X0, Y0, (255, 0, 255))
        a3.imshow(c3)
        a3.add_patch(plt.Rectangle((bx - X0, by - Y0), bw, bh, fill=False, ec="deepskyblue", lw=1.5))
        a3.set_title(f"v3 · {x['lop'].split()[0]} {v}\n" + (f"lệch {f3['H1_goc_lech']}°" if f3 else "không thấy khe hở"), fontsize=10)
        # v4
        c4 = goc.copy()
        f4, ra = khe_ho_v4(im, mk, x["box"], soi, th0)
        if "khe" in ra:
            _to(c4, ra["khe"], ra["X0"], ra["Y0"], X0, Y0, (255, 0, 255))
        if "sang" in ra:
            _to(c4, ra["sang"], ra["X0"], ra["Y0"], X0, Y0, (255, 200, 0))
        a4.imshow(c4)
        a4.add_patch(plt.Rectangle((bx - X0, by - Y0), bw, bh, fill=False, ec="deepskyblue", lw=1.5))
        t = (f"khe lệch {f4['H1_goc_lech']}° · tách {f4['H9_tach_ngang_soi']} sợi" if "H1_goc_lech" in f4 else f"không khe (bỏ {f4['so_loi_bo_vi_hep']} lõi hẹp)")
        t += f"\nsáng lệch {f4['H7_lech_sang']}°" if "H7_lech_sang" in f4 else "\nkhông đốm sáng"
        a4.set_title(f"v4 · {v}\n{t}", fontsize=10)
    f.suptitle("EXP-070 §4d — v3 (hàng 1, 3) ↔ v4 (hàng 2, 4): tím = khe hở tối · vàng = đốm sáng (đầu sợi đứt) · xanh = box chuyên gia\n"
               "bent hàng 1–2 · broken hàng 3–4 · v4: trễ lõi 0,30 → viền 0,15, bỏ lõi hẹp như khe thường, cắt đúng box", fontsize=14)
    f.tight_layout()
    f.savefig(HERE / "figs/khe_ho_toi_v4.png", dpi=65)
    plt.close(f)


if __name__ == "__main__":
    main()
