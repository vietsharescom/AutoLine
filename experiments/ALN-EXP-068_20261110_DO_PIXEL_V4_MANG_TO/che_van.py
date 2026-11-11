"""EXP-068 §4d — thử dấu hiệu CHE VÂN (Andy phiên 34 "ok làm lại hết" · "không phải chờ") cho 2 loại deposit khối v2 còn trượt:
(1) SƠN TRẮNG / lớp phủ sáng gần bằng mặt sợi (ô 5 C1:012_00) · (2) deposit LOANG NHẠT (ô 7 C1:023_01, ô 11 C2:048_00, C2:062_01).

Ý tưởng: lớp phủ che mất VÂN / KHE giữa sợi → đo vân, không đo độ sáng.
Trong box nới 0,25 sợi ∩ mask, chia ô ~0,5 × 0,5 sợi; mỗi ô:
  (a) E_van = trung bình |gradient ngang| (Sobel x, ảnh xám làm mượt σ 1) — cáp đã DỌC, khe chạy gần dọc (xoắn 8–12°) → gradient
      ngang = biên độ vân / khe; so E_lanh = trung vị các ô sợi lành cùng khung (ngoài mọi box nới 0,5 sợi).
  (b) khe_mat = 1 − (tỉ lệ pixel khe trong ô / tỉ lệ khe trung vị ô lành), cắt [0, 1] — bản đồ khe v4 (npz dùng lại nếu có).
  (c) dE = ΔE Lab trung bình ô so trung vị màu ô lành · |t| = |ảnh − nền v4| / nền trung bình ô.
Ô CHE VÂN ⇔ (E_van < 0,5 × E_lanh HOẶC khe_mat ≥ 0,6) VÀ (dE ≥ 6 HOẶC |t| ≥ 0,10). Bỏ ô có < 70 % pixel trong mask (mép cáp).
NGƯỠNG TẠM — fork Claude đặt, CHƯA chọn trên dữ liệu.
Vùng v3 = khối v2 (khoi_v2.vung_box) ∪ ô che vân. Báo nhầm: 10 cửa sổ SỢI LÀNH (ngoài mọi box, cỡ = box của ca; 6 Hydro + 4 LineVue).
Ra: figs/sua_khoi/che_van_<ca>.png + runs/ALN-EXP-068/che_van_thu.json. CPU (tối đa 2 tiến trình), 0 USD.
"""
import csv
import json
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import cv2
import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(ROOT / "experiments/ALN-EXP-067_20261110_DAC_TINH_VET_TRONG_BOX_CHUYEN_GIA"))
sys.path.insert(0, str(ROOT / "experiments/ALN-EXP-065_20261109_KHAO_SAT_TINH_HUONG_BE_MAT"))
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "docs/records/references/ALN-REF-018"))

O_SOI, E_TL, KHE_MAT, DE_MIN, T_MIN, MASK_MIN, NOI = 0.5, 0.5, 0.6, 6.0, 0.10, 0.7, 0.25
CACHE_CHUNG = ROOT / "runs/ALN-EXP-067_khoiv2/_maps_v4"
CACHE_RIENG = ROOT / "runs/ALN-EXP-068/_maps_che_van"
OUT_FIG = HERE / "figs/sua_khoi"
SEED = 20261110


def lay_maps(path, mk, soi):
    import khoi_v2 as KV
    f = CACHE_CHUNG / f"{Path(path).stem}.npz"
    if f.exists():
        try:
            z = np.load(f)
            return {"G": z["G"], "nen": z["nen"], "khe": z["khe"], "o0": tuple(z["o0"])}
        except Exception:
            pass
    return KV.v4_maps(path, mk, soi, CACHE_RIENG)


def ban_do_o(im, mk, maps, soi, boxes_cam):
    """Tính đặc trưng mọi ô lưới trong mask; trả dict mảng theo ô + tham chiếu lành."""
    H, W = mk.shape
    c = max(4, int(round(O_SOI * soi)))
    g = cv2.GaussianBlur(cv2.cvtColor(im, cv2.COLOR_BGR2GRAY).astype(np.float32), (0, 0), 1.0)
    gx = np.abs(cv2.Sobel(g, cv2.CV_32F, 1, 0, ksize=3))
    lab = cv2.cvtColor(im, cv2.COLOR_BGR2LAB).astype(np.float32)
    ox, oy = maps["o0"]
    G, nen, khe = maps["G"], maps["nen"], maps["khe"]
    gh, gw = G.shape
    t = np.zeros((H, W), np.float32)
    kf = np.zeros((H, W), bool)
    with np.errstate(invalid="ignore", divide="ignore"):
        t[oy:oy + gh, ox:ox + gw] = np.nan_to_num((G - nen) / np.maximum(nen, 1))
    kf[oy:oy + gh, ox:ox + gw] = khe
    cam = np.zeros((H, W), bool)
    p = int(0.5 * soi)
    for b in boxes_cam:
        x, y, w, h = [int(v) for v in b]
        cam[max(0, y - p):y + h + p, max(0, x - p):x + w + p] = True
    ny, nx = H // c, W // c
    o = {k: np.full((ny, nx), np.nan, np.float32) for k in ("E", "khe", "t", "mk", "lanh")}
    o["lab"] = np.full((ny, nx, 3), np.nan, np.float32)
    for i in range(ny):
        for j in range(nx):
            sl = (slice(i * c, (i + 1) * c), slice(j * c, (j + 1) * c))
            m = mk[sl]
            fm = m.mean()
            o["mk"][i, j] = fm
            if fm < MASK_MIN:
                continue
            o["E"][i, j] = gx[sl][m].mean()
            o["khe"][i, j] = kf[sl][m].mean()
            o["t"][i, j] = np.abs(t[sl][m]).mean()
            o["lab"][i, j] = lab[sl][m].mean(0)
            o["lanh"][i, j] = float(not cam[sl].any())
    # SỬA (fork lượt 2): ô 0,5 sợi nhỏ hơn khoảng khe (~1 sợi) → nhiều ô lành không chứa khe → khe_mat = 1 giả (lượt 1: cửa sổ lành
    # bị gắn che vân 40–64 %). Gộp E / khe trên lân cận 3 × 3 ô (≈ 1,5 × 1,5 sợi, luôn chứa ≥ 1 khe) trước khi so.
    from scipy import ndimage as ndi
    for kk in ("E", "khe", "t"):
        a = o[kk]
        v = np.nan_to_num(a)
        w = np.isfinite(a).astype(np.float32)
        s, n = ndi.uniform_filter(v, 3, mode="constant"), ndi.uniform_filter(w, 3, mode="constant")
        o[kk] = np.where(np.isfinite(a), s / np.maximum(n, 1e-6), np.nan).astype(np.float32)
    L = (o["lanh"] == 1)
    ref = {"E": float(np.nanmedian(o["E"][L])), "khe": float(np.nanmedian(o["khe"][L])),
           "lab": np.nanmedian(o["lab"][L], axis=0), "n_o_lanh": int(L.sum()), "c": c}
    return o, ref


def che_van_trong(o, ref, vung_xyxy, H, W):
    """Mặt nạ pixel của các ô che vân nằm trong vùng [X0, Y0, X1, Y1]."""
    c = ref["c"]
    X0, Y0, X1, Y1 = vung_xyxy
    out = np.zeros((H, W), bool)
    dem = {"o": 0, "che": 0, "do_E": 0, "do_khe": 0}
    for i in range(int(Y0 // c), int(np.ceil(Y1 / c))):
        for j in range(int(X0 // c), int(np.ceil(X1 / c))):
            if i >= o["E"].shape[0] or j >= o["E"].shape[1] or not np.isfinite(o["E"][i, j]):
                continue
            dem["o"] += 1
            e_thap = o["E"][i, j] < E_TL * ref["E"]
            km = float(np.clip(1 - o["khe"][i, j] / max(ref["khe"], 1e-6), 0, 1))
            k_mat = km >= KHE_MAT
            dE = float(np.sqrt(((o["lab"][i, j] - ref["lab"]) ** 2).sum()))
            if (e_thap or k_mat) and dE >= DE_MIN and o["t"][i, j] >= T_MIN:   # SỬA lượt 2: màu VÀ tương phản (HOẶC quá lỏng)
                dem["che"] += 1
                dem["do_E"] += int(e_thap)
                dem["do_khe"] += int(k_mat)
                out[i * c:(i + 1) * c, j * c:(j + 1) * c] = True
    out[:int(Y0)] = False
    out[int(Y1):] = False
    out[:, :int(X0)] = False
    out[:, int(X1):] = False
    return out, dem


def mot_ca(arg):
    import khoi_v2 as KV
    import do_vet_box as D
    ten, r, cua_so = arg       # cua_so: [(ten_cs, box)] cửa sổ lành cùng khung
    soi = r["soi"]
    im = cv2.imread(r["anh_do"])
    mk = KV.mask_khung(r)
    H, W = mk.shape
    maps = lay_maps(r["anh_do"], mk, soi)
    o, ref = ban_do_o(im, mk, maps, soi, r["_boxes"])
    kq = []
    for nhan, box, la_lanh in [(ten, r["box"], False)] + [(cs, b, True) for cs, b in cua_so]:
        bx, by, bw, bh = box
        p = NOI * soi
        X0, Y0, X1, Y1 = max(0, bx - p), max(0, by - p), min(W, bx + bw + p), min(H, by + bh + p)
        kh, v2, _ = KV.vung_box(maps, im, mk, box, soi)
        cv_, dem = che_van_trong(o, ref, (X0, Y0, X1, Y1), H, W)
        cv_ &= mk
        v3 = v2 | cv_
        dt_box = max(1.0, bw * bh)
        rec = {"ca": nhan, "lanh": la_lanh, "vet": r["vet"], "bo": r["bo"], "box": [round(v, 1) for v in box],
               "v2_tren_box": round(float(v2.sum() / dt_box), 3), "che_van_tren_box": round(float(cv_.sum() / dt_box), 3),
               "v3_tren_box": round(float(v3.sum() / dt_box), 3), "o": dem,
               "ref": {"E_lanh": round(ref["E"], 2), "khe_lanh": round(ref["khe"], 3), "n_o_lanh": ref["n_o_lanh"]}}
        if v3.any():
            ys, xs = np.nonzero(v3)
            rec["khung_v3"] = [int(xs.min()), int(ys.min()), int(np.ptp(xs) + 1), int(np.ptp(ys) + 1)]
        kq.append(rec)
        ve(nhan, r, im, box, v2, cv_, rec, soi, la_lanh)
    return kq


def ve(nhan, r, im, box, v2, cv_, rec, soi, la_lanh):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    rgb = cv2.cvtColor(im, cv2.COLOR_BGR2RGB)
    bx, by, bw, bh = [int(v) for v in box]
    p = int(1.5 * soi)
    X0, Y0, X1, Y1 = max(0, bx - p), max(0, by - p), bx + bw + p, by + bh + p
    f, ax = plt.subplots(1, 4, figsize=(15, 6))
    crop = rgb[Y0:Y1, X0:X1]
    for a in ax:
        a.imshow(crop)
        a.add_patch(plt.Rectangle((bx - X0, by - Y0), bw, bh, fill=False, ec="deepskyblue", lw=2))
        a.set_xticks([]); a.set_yticks([])
    for a, m, mau in ((ax[1], v2, (255, 0, 255)), (ax[2], cv_, (0, 200, 0))):
        ov = crop.copy()
        mm = m[Y0:Y1, X0:X1]
        ov[mm] = (0.45 * ov[mm] + 0.55 * np.array(mau)).astype(np.uint8)
        a.imshow(ov)
        a.add_patch(plt.Rectangle((bx - X0, by - Y0), bw, bh, fill=False, ec="deepskyblue", lw=2))
    if rec.get("khung_v3"):
        x, y, w, h = rec["khung_v3"]
        ax[3].add_patch(plt.Rectangle((x - X0, y - Y0), w, h, fill=False, ec="lime", lw=2.5))
    ax[0].set_title("Ảnh + box (xanh dương)" + (" — CỬA SỔ LÀNH" if la_lanh else ""), fontsize=9)
    ax[1].set_title(f"v2 (tím) — vùng / box {rec['v2_tren_box']}", fontsize=9)
    ax[2].set_title(f"CHE VÂN (lục) — {rec['che_van_tren_box']} · ô che {rec['o']['che']}/{rec['o']['o']}", fontsize=9)
    ax[3].set_title(f"v3 = v2 ∪ che vân — vùng / box {rec['v3_tren_box']}", fontsize=9)
    f.suptitle(f"{nhan} — {r['vet']} ({r['bo']})", fontsize=11)
    f.tight_layout()
    OUT_FIG.mkdir(parents=True, exist_ok=True)
    f.savefig(OUT_FIG / f"che_van_{nhan}.png", dpi=75)
    plt.close(f)


def cua_so_lanh(r, mk, n, rng):
    """n cửa sổ cỡ box của ca, trong mask ≥ 90 %, không chạm box nào (nới 0,5 sợi)."""
    H, W = mk.shape
    bx, by, bw, bh = r["box"]
    w, h = int(min(bw, W - 2)), int(min(bh, H - 2))
    p = 0.5 * r["soi"]
    out = []
    ys, xs = np.nonzero(mk)
    for _ in range(400):
        if len(out) >= n:
            break
        i = rng.integers(len(ys))
        x, y = int(xs[i] - w / 2), int(ys[i] - h / 2)
        if x < 0 or y < 0 or x + w > W or y + h > H or mk[y:y + h, x:x + w].mean() < 0.9:
            continue
        if any(not (x + w < q[0] - p or q[0] + q[2] + p < x or y + h < q[1] - p or q[1] + q[3] + p < y) for q in r["_boxes"]):
            continue
        out.append([float(x), float(y), float(w), float(h)])
    return out


def chuan_bi_ca():
    import khoi_v2 as KV
    import do_vet_box as D
    K = json.loads((ROOT / "runs/ALN-EXP-068/ket_qua.json").read_text(encoding="utf-8"))["viec"]
    rows = {int(r["o"]): r for r in csv.DictReader(open(HERE / "figs/tam_kiem_50.csv", encoding="utf-8"))}
    ca = [(f"o{o}", rows[o]["vet"], rows[o]["tep"]) for o in (5, 6, 7, 11)] + \
         [("C2_062", "C2:062_01", "Cable_2/images/02/C02_B02_frame_000074.png")]
    hy = D.hydro("deposit", np.random.default_rng(D.SEED))
    lv = D.linevue("deposit")
    tat_ca = {(k["tep"], k["vet"]): k for k in hy + lv}
    rng = np.random.default_rng(SEED)
    viec = []
    hydro_lanh = 0
    for ten, vet_id, tep in ca:
        r = dict(next(x for x in K if x.get("vet") == vet_id and x.get("tep") == tep))
        k = tat_ca[(tep, vet_id)]
        cb = D.chuan_bi(k, ROOT / "runs/ALN-EXP-068")
        r["_boxes"] = [b["box"] for b in cb[3]]
        mk = KV.mask_khung(r)
        cs = []
        if hydro_lanh < 6:   # 6 cửa sổ lành Hydro: 2 / khung ở 3 ca đầu
            cs = [(f"lanh_{ten}_{i}", b) for i, b in enumerate(cua_so_lanh(r, mk, 2, rng))]
            hydro_lanh += len(cs)
        viec.append((ten, r, cs))
    # 4 cửa sổ lành LineVue: 2 khung deposit LineVue, 2 cửa sổ / khung
    lvK = [x for x in K if x.get("bo") == "LineVue" and x.get("v4")]
    for idx in rng.permutation(len(lvK))[:30]:
        if sum(1 for v in viec if v[1]["bo"] == "LineVue") >= 2:
            break
        r = dict(lvK[idx])
        k = tat_ca.get((r["tep"], r["vet"].split("#")[0] if "#" in r["vet"] else r["vet"]))
        if k is None:
            k = next((x for x in lv if x["tep"] == r["tep"]), None)
        if k is None:
            continue
        cb = D.chuan_bi(k, ROOT / "runs/ALN-EXP-068")
        if cb is None:
            continue
        r["_boxes"] = [b["box"] for b in cb[3]]
        mk = KV.mask_khung(r)
        if mk is None:
            continue
        cs = [(f"lanh_LV{len([v for v in viec if v[1]['bo'] == 'LineVue'])}_{i}", b) for i, b in enumerate(cua_so_lanh(r, mk, 2, rng))]
        if len(cs) < 2:
            continue
        viec.append((f"LV_{Path(r['tep']).stem[-12:]}", r, cs))
    return viec


def main():
    viec = chuan_bi_ca()
    print("việc:", [(t, len(cs)) for t, _, cs in viec], flush=True)
    with ProcessPoolExecutor(max_workers=2) as ex:
        kq = [x for L in ex.map(mot_ca, viec) for x in L]
    (ROOT / "runs/ALN-EXP-068").mkdir(parents=True, exist_ok=True)
    (ROOT / "runs/ALN-EXP-068/che_van_thu.json").write_text(json.dumps(kq, ensure_ascii=False, indent=1), encoding="utf-8")
    for r in kq:
        print(r["ca"], "lanh" if r["lanh"] else "CA", r["bo"], "v2", r["v2_tren_box"], "che", r["che_van_tren_box"], "v3", r["v3_tren_box"],
              r["o"], r["ref"], flush=True)


if __name__ == "__main__":
    main()
