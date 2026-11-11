"""EXP-070 §4c (Andy phiên 34, xem tấm bent ↔ broken: "xem lại thuật toán, vẫn chưa ổn").

Chẩn đoán G9 (đầu mút khe): vòng vàng rải khắp các khe BÌNH THƯỜNG (dò khe đứt đoạn trên sợi bóng / nhỏ) → đếm đầu mút ≠ chỗ sợi đứt.
Quan sát trên tấm: lỗi là MỘT KHE HỞ TỐI RỘNG — bent: khe hình NÊM chạy DỌC sợi (C1:032, C2:073, C2:075); broken: chỗ hở CẮT NGANG / xiên
sợi (C3:090, C1:016), có đầu sợi sáng.
Cách mới (không dùng đường khe): trong box, pixel tối hơn nền cục bộ ≥ 25 % (nền = trung vị cửa sổ ~2 sợi trong mask) → MỞ hình thái
bán kính 0,2 sợi (xoá khe mảnh bình thường, giữ khe hở rộng) → thành phần lớn nhất ≥ 0,05 sợi² = KHE HỞ. Đặc trưng:
  H1 góc lệch trục khe hở so hướng sợi (độ; bent nhỏ — dọc sợi, broken lớn — cắt ngang)
  H2 độ THON (nêm): |hệ số góc bề rộng theo trục dài| × dài / bề rộng max (bent cao)
  H3 số LÀN sợi bị cắt = bề ngang theo phương vuông góc sợi / sợi (broken cao)
  H4 bề rộng max / sợi · H5 dài / rộng
  H6 đầu sợi SÁNG cạnh khe hở (pixel sáng hơn nền ≥ 25 %, sau mở, chạm vành 0,3 sợi quanh khe hở) / diện tích khe hở
Tham số Claude đặt, CHƯA chọn trên dữ liệu. Dùng cache runs/ALN-EXP-070/khung (khoá vết, lớp). CPU, 0 USD.
Ra runs/ALN-EXP-070/khe_ho_toi.json · figs/khe_ho_toi.png.
"""
import glob
import json
import sys
from collections import defaultdict
from pathlib import Path

import cv2
import numpy as np
from scipy import ndimage as ndi

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "experiments/ALN-EXP-067_20261110_DAC_TINH_VET_TRONG_BOX_CHUYEN_GIA"))
sys.path.insert(0, str(ROOT / "experiments/ALN-EXP-065_20261109_KHAO_SAT_TINH_HUONG_BE_MAT"))
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "docs/records/references/ALN-REF-018"))
import do_vet_box as D  # noqa: E402

LOP = ("bent strand", "broken strand")
import os
TOI, MO, DT_MIN = float(os.environ.get("KHT_TOI", 0.25)), float(os.environ.get("KHT_MO", 0.2)), 0.05


def anh_khung(tep):
    im = cv2.imread(str(D.HY / tep))
    mk = D.mask_hydro(im)
    return np.ascontiguousarray(im.transpose(1, 0, 2)), np.ascontiguousarray(mk.T)


def khe_ho(im, mk, box, soi, th0):
    H, W = mk.shape
    x, y, w, h = [int(round(v)) for v in box]
    x0, y0, x1, y1 = max(0, x), max(0, y), min(W, x + w), min(H, y + h)
    g = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY).astype(np.float32)
    p = int(2 * soi)
    X0, Y0, X1, Y1 = max(0, x0 - p), max(0, y0 - p), min(W, x1 + p), min(H, y1 + p)
    gc, mc = g[Y0:Y1, X0:X1], mk[Y0:Y1, X0:X1]
    fill = np.where(mc, gc, np.median(gc[mc]) if mc.any() else gc.mean())
    nen = ndi.median_filter(fill, size=max(5, int(2 * soi) | 1))
    r = max(1, int(round(MO * soi)))
    ker = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1, 2 * r + 1))
    inbox = np.zeros_like(mc)
    inbox[y0 - Y0:y1 - Y0, x0 - X0:x1 - X0] = True
    # v2 (Andy: "khoảng hở vẫn còn … code chưa tốt"): hạt giống = phần DÀY trong box (sau mở); rồi LAN theo pixel tối LIỀN MẠCH
    # (tái dựng hình thái) trong box nới 1 sợi → giữ đuôi nêm mảnh nối thân + phần chạy ra ngoài box; khe thường đứng riêng không có hạt → bỏ.
    nb = int(soi)
    rong = np.zeros_like(mc)
    rong[max(0, y0 - Y0 - nb):y1 - Y0 + nb, max(0, x0 - X0 - nb):x1 - X0 + nb] = True
    toi_tho = (gc <= (1 - TOI) * nen) & mc
    hat = cv2.morphologyEx((toi_tho & inbox).astype(np.uint8), cv2.MORPH_OPEN, ker).astype(bool)
    if hat.any():
        # chỉ lan DỌC TRỤC hạt giống (v3: v2 lan sang khe bình thường bên cạnh ở broken — hình chữ H): dải quanh trục chính của hạt lớn nhất,
        # nửa bề rộng = nửa bề ngang hạt + 0,3 sợi
        lh, nh = ndi.label(hat)
        j0 = int(np.argmax(np.bincount(lh.ravel())[1:])) + 1
        ys0, xs0 = np.nonzero(lh == j0)
        P = np.c_[xs0, ys0].astype(np.float32)
        c0 = P.mean(0)
        _, _, v0 = np.linalg.svd(P - c0, full_matrices=False)
        nua = 0.5 * float(np.ptp((P - c0) @ v0[1])) + 0.3 * soi
        yy, xx = np.mgrid[0:mc.shape[0], 0:mc.shape[1]]
        dai_truc = np.abs((xx - c0[0]) * v0[1][0] + (yy - c0[1]) * v0[1][1])
        dai = (dai_truc <= nua)
        toi = ndi.binary_propagation(lh == j0, mask=toi_tho & rong & dai)
    else:
        toi = hat
    lab, n = ndi.label(toi)
    if not n:
        return None, None
    dt = np.bincount(lab.ravel())[1:]
    j = int(np.argmax(dt)) + 1
    if dt[j - 1] / soi ** 2 < DT_MIN:
        return None, None
    m = lab == j
    ys, xs = np.nonzero(m)
    pts = np.c_[xs, ys].astype(np.float32)
    c = pts.mean(0)
    u, s_, vt = np.linalg.svd(pts - c, full_matrices=False)
    truc = vt[0]
    goc_khe = np.degrees(np.arctan2(truc[0], truc[1]))          # so trục dọc ảnh (cáp đã xoay dọc)
    lech = abs(((goc_khe - th0) + 90) % 180 - 90)               # so hướng sợi (th0 độ so trục dọc)
    t = (pts - c) @ truc
    q = (pts - c) @ vt[1]
    dai = float(np.ptp(t) + 1)
    bins = np.linspace(t.min(), t.max() + 1e-6, max(4, int(dai / (0.25 * soi)) + 1))
    idx = np.digitize(t, bins) - 1
    rong = np.array([np.ptp(q[idx == i]) + 1 if (idx == i).sum() > 1 else 0 for i in range(len(bins) - 1)], float)
    vtb = (bins[:-1] + bins[1:]) / 2
    ok = rong > 0
    he = np.polyfit(vtb[ok], rong[ok], 1)[0] if ok.sum() >= 3 else 0.0
    rmax = float(rong.max()) if len(rong) else 1.0
    # làn bị cắt: bề ngang vuông góc hướng sợi
    a = np.radians(th0)
    vuong = np.array([np.cos(a), -np.sin(a)])                     # vuông góc hướng sợi (hướng sợi ≈ (sin a, cos a))
    lan = float(np.ptp(pts @ vuong) / soi)
    sang = (gc >= (1 + TOI) * nen) & mc
    sang = cv2.morphologyEx(sang.astype(np.uint8), cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)).astype(bool)
    vanh = ndi.binary_dilation(m, iterations=max(1, int(0.3 * soi))) & ~m
    f = {"H1_goc_lech": round(float(lech), 1), "H2_thon": round(float(abs(he) * dai / max(rmax, 1)), 3),
         "H3_lan_cat": round(lan, 2), "H4_rong_max_soi": round(rmax / soi, 2), "H5_dai_rong": round(dai / max(rmax, 1), 2),
         "H6_dau_sang": round(float((sang & vanh).sum() / max(1, m.sum())), 3), "dt_soi2": round(float(m.sum() / soi ** 2), 3)}
    return f, (m, X0, Y0)


def auc(p, n):
    p, n = np.asarray(p, float), np.asarray(n, float)
    if len(p) < 3 or len(n) < 3:
        return None
    return float((p[:, None] > n[None, :]).mean() + 0.5 * (p[:, None] == n[None, :]).mean())


def main():
    rows = []
    for f in sorted(glob.glob(str(ROOT / "runs/ALN-EXP-070/khung/*.json"))):
        r = json.loads(Path(f).read_text(encoding="utf-8"))
        if r.get("lop") not in LOP or "box" not in r:
            continue
        im, mk = anh_khung(r["tep"])
        for b in r["box"]:
            ft, mm = khe_ho(im, mk, b["box"], r["soi"], r["chuan"]["th0"])
            rows.append({"lop": r["lop"], "vet": r["vet"], "tep": r["tep"], "box": b["box"], "f": ft})
    V = defaultdict(lambda: defaultdict(list))
    lopv = {}
    for x in rows:
        k = (x["vet"], x["lop"])
        lopv[k] = x["lop"]
        if x["f"]:
            for d, v in x["f"].items():
                V[k][d].append(v)
    vet = {k: {d: float(np.median(v)) for d, v in dd.items()} for k, dd in V.items()}
    ket = {"n_box": len(rows), "box_khong_thay_khe_ho": sum(1 for x in rows if not x["f"]),
           "n_vet": {l: sum(1 for k in vet if lopv[k] == l) for l in LOP}, "auc_bent_vs_broken": {}}
    rng = np.random.default_rng(20261110)
    B = [v for k, v in vet.items() if lopv[k] == LOP[0]]
    K = [v for k, v in vet.items() if lopv[k] == LOP[1]]
    for d in ("H1_goc_lech", "H2_thon", "H3_lan_cat", "H4_rong_max_soi", "H5_dai_rong", "H6_dau_sang", "dt_soi2"):
        p, n = [v[d] for v in B if d in v], [v[d] for v in K if d in v]
        a = auc(p, n)
        if a is None:
            continue
        bs = [auc(list(rng.choice(p, len(p))), list(rng.choice(n, len(n)))) for _ in range(2000)]
        ket["auc_bent_vs_broken"][d] = {"auc": round(a, 3), "ktc95": [round(float(np.percentile(bs, 2.5)), 3), round(float(np.percentile(bs, 97.5)), 3)],
                                        "trung_vi_bent": round(float(np.median(p)), 3), "trung_vi_broken": round(float(np.median(n)), 3)}
    (ROOT / "runs/ALN-EXP-070/khe_ho_toi.json").write_text(json.dumps(ket | {"box": rows}, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(ket, ensure_ascii=False, indent=1))
    ve(rows)


def ve(rows):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    cho = ["C1:032_00", "C1:036_00", "C2:073_00", "C2:075_00", "C3:105_00", "C3:108_00",
           "C1:001_03", "C1:016_00", "C2:043_00", "C2:058_00", "C3:090_00", "C3:108_01"]
    f, ax = plt.subplots(2, 6, figsize=(24, 11))
    for a, v in zip(ax.ravel(), cho):
        x = next((r for r in rows if r["vet"] == v), None)
        a.axis("off")
        if not x:
            continue
        im, mk = anh_khung(x["tep"])
        soi = 33.0
        k = json.loads(next(Path(p).read_text(encoding="utf-8") for p in glob.glob(str(ROOT / "runs/ALN-EXP-070/khung/*.json"))
                            if json.loads(Path(p).read_text(encoding="utf-8")).get("tep") == x["tep"]))
        ft, mm = khe_ho(im, mk, x["box"], soi, k["chuan"]["th0"])
        bx, by, bw, bh = [int(t) for t in x["box"]]
        p = int(1.5 * soi)
        X0, Y0 = max(0, bx - p), max(0, by - p)
        crop = cv2.cvtColor(im[Y0:by + bh + p, X0:bx + bw + p], cv2.COLOR_BGR2RGB).copy()
        if mm is not None:
            m, mx0, my0 = mm
            ys, xs = np.nonzero(m)
            ys, xs = ys + my0 - Y0, xs + mx0 - X0
            okk = (ys >= 0) & (xs >= 0) & (ys < crop.shape[0]) & (xs < crop.shape[1])
            crop[ys[okk], xs[okk]] = (0.4 * crop[ys[okk], xs[okk]] + 0.6 * np.array([255, 0, 255])).astype(np.uint8)
        a.imshow(crop)
        a.add_patch(plt.Rectangle((bx - X0, by - Y0), bw, bh, fill=False, ec="deepskyblue", lw=1.5))
        t = (f"lệch {ft['H1_goc_lech']}° · thon {ft['H2_thon']}\nlàn cắt {ft['H3_lan_cat']} · sáng {ft['H6_dau_sang']}" if ft else "không thấy khe hở")
        a.set_title(f"{x['lop'].split()[0]} {v}\n{t}", fontsize=9)
    f.suptitle("EXP-070 §4c — KHE HỞ TỐI (tím) trong box (xanh): bent hàng trên · broken hàng dưới", fontsize=13)
    f.tight_layout()
    f.savefig(HERE / "figs/khe_ho_toi.png", dpi=70)
    plt.close(f)


if __name__ == "__main__":
    main()
