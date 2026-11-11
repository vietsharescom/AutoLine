"""ALN-238 (QĐ 222 / CT-029): bước MÁY cho bộ ảnh Andy gom folder — thử trên Andy1011 Deposit.

1. GỘP FRAME TRÙNG: cùng video, số frame cách nhau ≤ 30 → một VẾT (sự kiện); giữ frame giữa. Ảnh thư mục cũ (idx…) = 1 vết / ảnh.
2. CHUẨN HOÁ: dùng số đo pixel v3 đã có (cả dải cáp, mask SAM 3); ảnh có bóng (T1-15) dùng số đo trên ảnh chuẩn hoá
   (deposit_andy1011.py) và bỏ vết chạm ranh giới bóng.
3. GOM KHỐI: vết tối rõ (tỉ lệ tương phản ≥ 0,30, QĐ 217) → BỎ vết dạng VẠCH (rộng < 0,25 sợi và dài / rộng ≥ 3: khe, mép sợi,
   xước) → tô khung các vết còn lại, nới 0,25 sợi, nối liền → KHỐI; điểm khối = tổng pixel tối. Khối lớn nhất = ứng viên deposit.
   (Tham số Claude đặt, V0 — chưa chọn trên dữ liệu; tấm kiểm quyết.)
4. TẤM KIỂM MẪU 50 ô (chia đều video, vòng tròn) — Andy ghi số ô SAI chỗ.
Ra: runs/ALN-EXP-065/deposit_khoi.json · figs/deposit_khoi/tam_kiem_50.png + tam_kiem_50.csv. CPU, 0 USD, không train.
"""
import csv
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

import cv2
import numpy as np
from scipy import ndimage as ndi

EXP = Path(__file__).resolve().parent
ROOT = EXP.parents[1]
sys.path.insert(0, str(EXP))
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "docs/records/references/ALN-REF-018"))
import dac_tinh_be_mat as BM  # noqa: E402
import deposit_andy1011 as DA  # noqa: E402
import deposit_mau as DM  # noqa: E402
import quet_nau_do as Q  # noqa: E402

LV = ROOT / "data/raw/linevue"
R1 = ROOT / "runs/ALN-EXP-065/andy1011/px"
R2 = ROOT / "runs/ALN-EXP-065/deposit_andy1011/px"
FIG = EXP / "figs/deposit_khoi"
GAP, TL, VACH_RONG, VACH_TL, NOI = 30, 0.30, 0.25, 3.0, 0.25
N_KIEM = 50


def su_kien(rows):
    """Gộp frame trùng → list (video, [rows]) ; giữ thứ tự frame."""
    g = defaultdict(list)
    for r in rows:
        m = re.search(r"_f(\d+)_", r["anh"])
        g[r["video"] if m else r["anh"]].append((int(m.group(1)) if m else 0, r))
    out = []
    for v, L in g.items():
        L.sort(key=lambda t: t[0])
        cur = [L[0]]
        for a, b in zip(L, L[1:]):
            if b[0] - a[0] > GAP:
                out.append((v, [r for _, r in cur])); cur = []
            cur.append(b)
        out.append((v, [r for _, r in cur]))
    return out


def vet_v3(r):
    stem = Path(r["anh"]).stem
    f = (R2 / f"{stem}_chuan.json") if r["co_bong"] else (R1 / f"{stem}.json")
    k = json.loads(f.read_text(encoding="utf-8"))
    vet = [v for v in k["vet"] if v["loai"] == "toi" and v["ti_le_tuong_phan"] >= TL]
    if r["co_bong"]:
        im = cv2.imread(str(LV / r["anh"]))
        _, _, _, _, rg = DA.bong_anh(im, Q.mask_sam(r["anh"]), r["soi_px"])
        vet = [v for v in vet if not rg[v["x"][1]:v["x"][1] + v["x"][3], v["x"][0]:v["x"][0] + v["x"][2]].any()]
    return vet


def khoi(r):
    soi = r["soi_px"]
    im = cv2.imread(r["anh_do"])
    H, W = im.shape[:2]
    vet = vet_v3(r)
    giu = []
    for v in vet:
        w, h = v["x"][2], v["x"][3]
        rong, dai = min(w, h) / soi, max(w, h) / soi
        if not (rong < VACH_RONG and dai / max(rong, 1e-6) >= VACH_TL):
            giu.append(v)
    M = np.zeros((H, W), np.int32)
    for i, v in enumerate(giu, 1):
        x, y, w, h = v["x"]
        M[y:y + h, x:x + w] = i
    lab, n = ndi.label(ndi.binary_dilation(M > 0, iterations=max(1, int(NOI * soi))))
    K = []
    for j in range(1, n + 1):
        ids = set(np.unique(M[(lab == j) & (M > 0)])) - {0}
        mem = [giu[i - 1] for i in ids]
        if not mem:
            continue
        xs = [v["x"][0] for v in mem] + [v["x"][0] + v["x"][2] for v in mem]
        ys = [v["x"][1] for v in mem] + [v["x"][1] + v["x"][3] for v in mem]
        K.append({"x": [min(xs), min(ys), max(xs) - min(xs), max(ys) - min(ys)], "so_vet": len(mem),
                  "dien_tich_toi_soi2": round(sum(v["so_px"] for v in mem) / soi ** 2, 4),
                  "tl_tb": round(float(np.mean([v["ti_le_tuong_phan"] for v in mem])), 3)})
    K.sort(key=lambda k: -k["dien_tich_toi_soi2"])
    out = {"so_vet_ro": len(vet), "so_vach_bo": len(vet) - len(giu), "so_khoi": len(K), "khoi": K[:3]}
    if K:
        k0 = K[0]
        x, y, w, h = k0["x"]
        k0 |= {"rong_soi": round(min(w, h) / soi, 3), "dai_soi": round(max(w, h) / soi, 3)}
        m = DM.do(r["anh_do"], k0["x"], soi) or {}
        k0.update({kk: round(float(m[kk]), 2) for kk in ("dL", "C_vet", "da", "db") if kk in m})
        rgb = cv2.cvtColor(im, cv2.COLOR_BGR2RGB)
        f = BM.do_vung(cv2.cvtColor(rgb, cv2.COLOR_RGB2GRAY).astype(np.float32), rgb, tuple(k0["x"]), soi) or {}
        k0.update({kk: round(float(f[kk]), 3) for kk in ("coh", "canh", "do_nham", "khoi_toi") if kk in f})
    return out


def main():
    rows = json.loads((ROOT / "runs/ALN-EXP-065/deposit_andy1011.json").read_text(encoding="utf-8"))["anh"]
    sk = su_kien(rows)
    print("anh", len(rows), "vet that (su kien)", len(sk), flush=True)
    kq = []
    for i, (v, L) in enumerate(sk):
        r = L[len(L) // 2]
        kq.append({"su_kien": i, "video": v if r["video"] == v else "old", "so_frame": len(L), "anh": r["anh"], "anh_do": r["anh_do"],
                   "de_danh": r["de_danh"], "co_bong": r["co_bong"], "soi_px": r["soi_px"], **khoi(r)})
    ket = {"n_anh": len(rows), "n_vet_that": len(kq), "frame_moi_vet_trung_vi": float(np.median([k["so_frame"] for k in kq])),
           "theo_video": {v: sum(1 for k in kq if k["video"] == v) for v in sorted({k["video"] for k in kq})},
           "vach_bo_trung_vi": float(np.median([k["so_vach_bo"] for k in kq])),
           "vet_ro_trung_vi": float(np.median([k["so_vet_ro"] for k in kq])),
           "so_khoi_trung_vi": float(np.median([k["so_khoi"] for k in kq]))}
    (ROOT / "runs/ALN-EXP-065/deposit_khoi.json").write_text(json.dumps(ket | {"vet": kq}, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(ket, ensure_ascii=False, indent=1))
    tam_kiem(kq)


def tam_kiem(kq):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    theo = defaultdict(list)
    for k in kq:
        if k["khoi"]:
            theo[k["video"]].append(k)
    rng = np.random.default_rng(20261110)
    for v in theo:
        rng.shuffle(theo[v])
    chon, vs = [], sorted(theo, key=lambda v: (v == "old", v))
    while len(chon) < N_KIEM and any(theo.values()):
        for v in vs:
            if theo[v] and len(chon) < N_KIEM:
                chon.append(theo[v].pop())
    FIG.mkdir(parents=True, exist_ok=True)
    with open(FIG / "tam_kiem_50.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["o", "su_kien", "video", "anh", "khoi_x", "andy_dung_cho (1/0)", "ghi_chu"])
        for i, k in enumerate(chon, 1):
            w.writerow([i, k["su_kien"], k["video"], k["anh"], k["khoi"][0]["x"], "", ""])
    fig, ax = plt.subplots(5, 10, figsize=(26, 15))
    for i, (a, k) in enumerate(zip(ax.ravel(), chon), 1):
        im = cv2.cvtColor(cv2.imread(k["anh_do"]), cv2.COLOR_BGR2RGB)
        s = k["soi_px"]
        x, y, w, h = k["khoi"][0]["x"]
        p = int(2.5 * s)
        X0, Y0 = max(0, x - p), max(0, y - p)
        a.imshow(im[Y0:y + h + p, X0:x + w + p])
        a.add_patch(plt.Rectangle((x - X0, y - Y0), w, h, fill=False, ec="red", lw=1.4))
        if len(k["khoi"]) > 1:
            x2, y2, w2, h2 = k["khoi"][1]["x"]
            a.add_patch(plt.Rectangle((x2 - X0, y2 - Y0), w2, h2, fill=False, ec="yellow", lw=0.9, ls="--"))
        a.set_title(f"{i}. {k['video'][-13:]}{' B' if k['co_bong'] else ''} ×{k['so_frame']}", fontsize=8)
        a.set_xticks([]); a.set_yticks([])
    for a in ax.ravel()[len(chon):]:
        a.axis("off")
    fig.suptitle("TẤM KIỂM MẪU 50 vết deposit (sau gộp frame trùng) — ĐỎ = khối máy chọn · vàng đứt = khối thứ 2 · B = có bóng · ×n = số frame gộp. "
                 "Andy ghi SỐ Ô máy chọn SAI chỗ.", fontsize=12)
    fig.tight_layout()
    fig.savefig(FIG / "tam_kiem_50.png", dpi=75)
    plt.close(fig)


if __name__ == "__main__":
    main()
