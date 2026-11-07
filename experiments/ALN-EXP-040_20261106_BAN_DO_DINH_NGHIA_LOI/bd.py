"""ALN-EXP-040 — bản đồ định nghĩa lỗi (README v0.1 — chạy SAU khi Andy APPROVE, QĐ 109). 0 USD, không gọi GPT.

    python scripts/run_exp.py ALN-EXP-040 -- python experiments/ALN-EXP-040_20261106_BAN_DO_DINH_NGHIA_LOI/bd.py --buoc <do|cay|ban_do|rf|bao_cao>
Bước (README §3.2): do (đặc điểm mỗi box) → cay (cây thay thế, CV theo ảnh) → ban_do (DINOv2 + t-SNE + cụm) → rf (che ô RF-DETR) → bao_cao.
Nguồn = box / hình phiên 25 (README §3.1): GPT-LineVue `A*-nnn` (RPT-026) · GPT-Hydro `HA*-nnn` (EXP-039) · người-Hydro (chuyên gia,
≤ 150 / lớp) · người-LineVue (Andy, bộ train pilot · E2 · L01). KHÔNG đọc gold E3 / Q4 / `_09`; bỏ box GPT-LineVue thuộc video `_09` / `_14`.
"""
import argparse
import collections
import importlib.util
import json
import random
import re
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
RUNS = ROOT / "runs" / "ALN-EXP-040"
FIG = HERE / "figs"
SEED = 20261106
MAX_HY_LOP = 150
VIDEO_CAM = re.compile(r"new_inspection_(09|14)_")          # video nghiệm thu / gold — không dùng (RPT-030 §2)
NHAN_BO_TRAIN = {"pilot": "runs/ALN-176/cvat/pilot_t11_khoa_20261105_qd138.json",
                 "e2": "runs/ALN-176/cvat/e2_khoa_20261105_qd138.json",
                 "l01": "runs/ALN-176/cvat/stage1_L01_khoa_20261105_qd138.json"}
DS_BO_TRAIN = {"pilot": ("runs/ALN-044/pilot/danh_sach.json", "anh"), "e2": ("runs/ALN-135/e2_e3_danh_sach.json", "e2"),
               "l01": ("runs/STAGE1/lo_L01/danh_sach.json", "anh")}
LOAI_PILOT = {"P17", "P19"}                                  # QĐ 114
DAC = ["rong", "dai", "ti_le", "goc_soi", "toi", "nham", "canh", "bao_hoa"]


def _mod(ten, tep):
    sp = importlib.util.spec_from_file_location(ten, tep)
    m = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)
    return m


def _w(p, o):
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(o, ensure_ascii=False, indent=1), encoding="utf-8")


def _r(p):
    return json.loads(Path(p).read_text(encoding="utf-8"))


# ---------------------------------------------------------------- nạp box (4 nhóm)
def nap():
    HT = _mod("hinh_ten", ROOT / "experiments/ALN-EXP-039_20261106_GPT_GOI_TEN_HYDRO/hinh_ten.py")
    out = []
    for b in HT.nap_hy():
        out.append({"id": b["id"], "nhom_box": "gpt", "bo": "hydro", "nhan": b["nhom"], "ten": b["ten"], "chuyen_gia": b["trung"],
                    "anh": b["khung"], "tep": b["tep"], "bbox": [b["x"], b["y"], b["w"], b["h"]]})
    for b in HT.nap_lv():
        if VIDEO_CAM.search(b["anh"]):
            continue
        out.append({"id": b["id"], "nhom_box": "gpt", "bo": "linevue", "nhan": b["nhom"], "ten": b["chuan"], "chuyen_gia": "",
                    "anh": Path(b["anh"]).stem, "tep": b["tep"], "bbox": [b["x"], b["y"], b["w"], b["h"]]})
    # người — Hydro (chuyên gia), lấy mẫu ≤ 150 / lớp
    raw = ROOT / "data/raw/cableinspect_ad"
    theo = collections.defaultdict(list)
    for i in (1, 2, 3):
        d = _r(raw / f"cable_{i}.json")
        cat = {c["id"]: c["name"] for c in d["categories"]}
        img = {m["id"]: m["file_name"] for m in d["images"]}
        for a in d["annotations"]:
            theo[cat[a["category_id"]]].append((img[a["image_id"]], a["bbox"], a["attributes"].get("anomaly_id", "")))
    rng = random.Random(SEED)
    for lop in sorted(theo):
        xs = sorted(theo[lop])
        rng.shuffle(xs)
        for k, (fn, bb, aid) in enumerate(xs[:MAX_HY_LOP]):
            out.append({"id": f"NH-{lop.split()[0][:4]}-{k:03d}", "nhom_box": "nguoi", "bo": "hydro", "nhan": lop, "ten": lop,
                        "chuyen_gia": lop, "anh": Path(fn).stem, "tep": str(raw / fn), "bbox": list(bb), "nhom_vet": aid})
    # người — LineVue (Andy, chỉ bộ train)
    kho = ROOT / "data/raw/linevue"
    for bo, p in NHAN_BO_TRAIN.items():
        ds_tep, khoa = DS_BO_TRAIN[bo]
        ds = {a["ma"]: a for a in _r(ROOT / ds_tep)[khoa]}
        for ma, v in _r(ROOT / p)["anh"].items():
            if ma in LOAI_PILOT or VIDEO_CAM.search(ds[ma]["path"]):
                continue
            for k, b in enumerate(v["box"]):
                out.append({"id": f"NL-{ma}-{k:02d}", "nhom_box": "nguoi", "bo": "linevue", "nhan": b["lop"], "ten": b["lop"],
                            "chuyen_gia": b["lop"], "anh": Path(ds[ma]["path"]).stem, "tep": str(kho / ds[ma]["path"]), "bbox": list(b["bbox"])})
    return out


# ---------------------------------------------------------------- 1. đặc điểm
def _goc_soi(g):
    """Hướng sợi chủ đạo (độ, 0–180) từ tensor cấu trúc của gradient vùng xám g."""
    import cv2
    gx, gy = cv2.Sobel(g, cv2.CV_64F, 1, 0, ksize=3), cv2.Sobel(g, cv2.CV_64F, 0, 1, ksize=3)
    jxx, jyy, jxy = (gx * gx).sum(), (gy * gy).sum(), (gx * gy).sum()
    goc_grad = 0.5 * np.degrees(np.arctan2(2 * jxy, jxx - jyy))       # hướng gradient trội
    return (goc_grad + 90) % 180                                        # sợi ⟂ gradient


def dac_diem(im_rgb, bb):
    import cv2
    H, W = im_rgb.shape[:2]
    x, y, w, h = bb
    x0, y0, x1, y1 = int(max(0, x)), int(max(0, y)), int(min(W, x + w)), int(min(H, y + h))
    m = max(w, h) * 0.5
    X0, Y0, X1, Y1 = int(max(0, x - m)), int(max(0, y - m)), int(min(W, x + w + m)), int(min(H, y + h + m))
    g = cv2.cvtColor(im_rgb, cv2.COLOR_RGB2GRAY).astype(np.float64)
    hsv = cv2.cvtColor(im_rgb, cv2.COLOR_RGB2HSV).astype(np.float64)
    trong = np.zeros((H, W), bool)
    trong[y0:y1, x0:x1] = True
    vanh = np.zeros((H, W), bool)
    vanh[Y0:Y1, X0:X1] = True
    vanh &= ~trong
    gi, go = g[trong], g[vanh]
    if gi.size < 4 or go.size < 4:
        return None
    sd = go.std() + 1e-6
    canh = cv2.Canny(g[y0:y1, x0:x1].astype(np.uint8), 50, 150)
    goc_box = 0.0 if w >= h else 90.0
    lech = abs(((goc_box - _goc_soi(g[Y0:Y1, X0:X1])) + 90) % 180 - 90)  # 0 = dọc sợi · 90 = ngang sợi
    return {"rong": float(min(w, h)), "dai": float(max(w, h)), "ti_le": float(max(w, h) / max(min(w, h), 1)),
            "goc_soi": float(lech), "toi": float((go.mean() - gi.mean()) / sd), "nham": float(gi.std()),
            "canh": float((canh > 0).mean()), "bao_hoa": float(hsv[..., 1][trong].mean() - hsv[..., 1][vanh].mean())}


def buoc_do():
    from PIL import Image
    rows = nap()
    cache = {}
    bo_qua = 0
    for r in rows:
        if r["tep"] not in cache:
            cache = {r["tep"]: np.asarray(Image.open(r["tep"]).convert("RGB"))}
        f = dac_diem(cache[r["tep"]], r["bbox"])
        if f is None:
            bo_qua += 1
        r["dac"] = f
    rows = [r for r in rows if r["dac"]]
    _w(RUNS / "do.json", rows)
    dem = collections.Counter((r["nhom_box"], r["bo"]) for r in rows)
    print(f"{len(rows)} box có đặc điểm (bỏ {bo_qua}) · {dict(dem)}")


# ---------------------------------------------------------------- 2. cây thay thế
def _cay(rows, ten):
    from sklearn.metrics import f1_score
    from sklearn.model_selection import GroupKFold
    from sklearn.tree import DecisionTreeClassifier, export_text
    dem = collections.Counter(r["nhan"] for r in rows)
    giu = {k for k, v in dem.items() if v >= 5}
    rows = [r for r in rows if r["nhan"] in giu]
    if len(giu) < 2 or len({r["anh"] for r in rows}) < 5:
        return {"ten": ten, "bo_qua": "ít lớp / ít ảnh", "dem": dict(dem)}
    X = np.array([[r["dac"][k] for k in DAC] for r in rows])
    y = np.array([r["nhan"] for r in rows])
    grp = np.array([r["anh"] for r in rows])
    pred = np.empty(len(y), dtype=object)
    for tr, te in GroupKFold(5).split(X, y, grp):
        c = DecisionTreeClassifier(max_depth=4, class_weight="balanced", random_state=SEED).fit(X[tr], y[tr])
        pred[te] = c.predict(X[te])
    full = DecisionTreeClassifier(max_depth=4, class_weight="balanced", random_state=SEED).fit(X, y)
    da_so = collections.Counter(y).most_common(1)[0]
    return {"ten": ten, "n": len(y), "lop": dict(collections.Counter(y)), "khop_cv": float((pred == y).mean()),
            "macro_f1_cv": float(f1_score(y, pred, average="macro")), "duong_co_so_da_so": float(da_so[1] / len(y)),
            "do_quan_trong": dict(zip(DAC, map(float, full.feature_importances_))),
            "luat": export_text(full, feature_names=DAC, decimals=1)}


def buoc_cay():
    rows = _r(RUNS / "do.json")
    sel = lambda nb, bo: [r for r in rows if r["nhom_box"] == nb and (bo is None or r["bo"] == bo)]  # noqa: E731
    kq = [_cay(sel("gpt", "linevue"), "GPT · LineVue · nhóm tên"), _cay(sel("gpt", "hydro"), "GPT · Hydro · nhóm tên"),
          _cay(sel("gpt", None), "GPT · chung · nhóm tên"), _cay(sel("nguoi", "hydro"), "Người · Hydro · 7 lớp chuyên gia"),
          _cay(sel("nguoi", "linevue"), "Người · LineVue · lớp Andy")]
    _w(HERE / "cay.json", kq)
    for c in kq:
        print(c["ten"], {k: c.get(k) for k in ("n", "khop_cv", "macro_f1_cv", "duong_co_so_da_so", "bo_qua")})


# ---------------------------------------------------------------- 3. bản đồ DINOv2
def _crop_vuong(im, bb, co=224):
    x, y, w, h = bb
    s = max(w, h) * 1.35 + 30
    cx, cy = x + w / 2, y + h / 2
    x0, y0 = max(0, cx - s / 2), max(0, cy - s / 2)
    return im.crop((int(x0), int(y0), int(min(im.width, x0 + s)), int(min(im.height, y0 + s)))).resize((co, co))


def buoc_ban_do():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import torch
    from PIL import Image
    from sklearn.cluster import KMeans
    from sklearn.manifold import TSNE
    from transformers import AutoModel
    rows = _r(RUNS / "do.json")
    dv = AutoModel.from_pretrained(str(ROOT / "models/dinov2_small")).eval().to("cuda")
    mu, sd = torch.tensor([0.485, 0.456, 0.406]).view(3, 1, 1), torch.tensor([0.229, 0.224, 0.225]).view(3, 1, 1)
    E, cache = [], {}
    for r in rows:
        if r["tep"] not in cache:
            cache = {r["tep"]: Image.open(r["tep"]).convert("RGB")}
        o = _crop_vuong(cache[r["tep"]], r["bbox"])
        t = (torch.tensor(np.asarray(o), dtype=torch.float32).permute(2, 0, 1) / 255 - mu) / sd
        with torch.no_grad():
            h = dv(pixel_values=t[None].to("cuda")).last_hidden_state[0].float().cpu().numpy()
        E.append(h[1:].mean(0))
    E = np.stack(E)
    E /= np.linalg.norm(E, axis=1, keepdims=True) + 1e-9
    Z = TSNE(2, random_state=SEED, init="pca", perplexity=30).fit_transform(E)
    km = KMeans(12, random_state=SEED, n_init=10).fit(E)
    for r, z, c in zip(rows, Z, km.labels_):
        r["xy"], r["cum"] = [float(z[0]), float(z[1])], int(c)
    _w(RUNS / "ban_do.json", rows)
    FIG.mkdir(exist_ok=True)
    fig, ax = plt.subplots(2, 2, figsize=(16, 14))
    for a, (tieu_de, key) in zip(ax.ravel(), (("tên GPT (nhóm) — chỉ box GPT", "gpt"), ("lớp người — chỉ box người", "nguoi"),
                                             ("bộ dữ liệu", "bo"), ("nguồn box", "nhom_box"))):
        if key in ("gpt", "nguoi"):
            sub = [r for r in rows if r["nhom_box"] == key]
            nh = [r["nhan"] for r in sub]
        else:
            sub, nh = rows, [r[key] for r in rows]
        for v in sorted(set(nh)):
            p = np.array([r["xy"] for r, n in zip(sub, nh) if n == v])
            a.scatter(p[:, 0], p[:, 1], s=8, label=f"{v} ({len(p)})", alpha=0.7)
        a.set_title(tieu_de)
        a.legend(fontsize=7, markerscale=2)
    fig.tight_layout()
    fig.savefig(FIG / "ban_do_tsne.png", dpi=110)
    plt.close(fig)
    _trang_cum(rows, E, km)
    del dv
    torch.cuda.empty_cache()
    print(f"bản đồ: {len(rows)} box · 12 cụm → figs/ban_do_tsne.png · figs/cum.png")


# tên dạng vết mỗi cụm — Claude đặt khi xem 8 ảnh tiêu biểu (V1, Andy sửa được); cùng seed → cùng số cụm
TEN_CUM = {0: "Vết gọn lẫn lộn (hàn · đứt · bám · bẹp)", 1: "Cả đoạn cáp — sợi cong / hở (bối cảnh)", 2: "Cục kim loại chảy / bẹp",
           3: "Vạch mảnh trên mặt sợi (cận)", 4: "Đốm / lỗ tối trên sợi", 5: "Vạch mảnh trên nhiều sợi",
           6: "Cả đoạn cáp — xước dài / hở (bối cảnh)", 7: "Cả đoạn cáp — sợi hở / cong (bối cảnh)", 8: "Box to có kẹp / bu-lông (bối cảnh)",
           9: "Vạch mảnh / vết cạo (cận)", 10: "Mảng sứt / chảy trên sợi", 11: "Vết nhỏ tối cận cảnh (bám · bẹp · đứt)"}
MAU_NGUON = {"gpt": (200, 100, 0), "nguoi": (0, 80, 200)}


def _trang_cum(rows, E, km, k=8):
    """Lưu 8 box gần tâm mỗi cụm vào cum.json rồi vẽ (ve_cum)."""
    tom = []
    for c in range(12):
        idx = [i for i, r in enumerate(rows) if r["cum"] == c]
        dist = np.linalg.norm(E[idx] - km.cluster_centers_[c], axis=1)
        gan = [rows[idx[j]]["id"] for j in np.argsort(dist)[:k]]
        thanh = collections.Counter(f"{rows[i]['nhom_box']}:{rows[i]['bo'][:2]}:{rows[i]['nhan'].split(' (')[0]}" for i in idx).most_common(4)
        tom.append({"cum": c, "n": len(idx), "thanh_phan": thanh, "dien_hinh": gan,
                    "bo": dict(collections.Counter(rows[i]["bo"] for i in idx))})
    _w(HERE / "cum.json", tom)
    ve_cum()


def ve_cum():
    """Hình cụm: cột trái = số cụm · tên dạng vết · bộ dữ liệu · thành phần; 8 ảnh đánh số 1–8, nhãn màu theo nguồn (cam GPT · xanh người)."""
    from PIL import Image, ImageDraw, ImageFont
    f, fb, fl = (ImageFont.truetype(n, s) for n, s in (("arial.ttf", 12), ("arialbd.ttf", 13), ("arialbd.ttf", 17)))
    rows = {r["id"]: r for r in _r(RUNS / "ban_do.json")}
    tom = _r(HERE / "cum.json")
    for c in tom:                                          # cum.json bản đầu chưa lưu ảnh điển hình → lấy 8 box gần tâm cụm trên bản đồ 2D
        if "dien_hinh" not in c:
            ids = [i for i, r in rows.items() if r["cum"] == c["cum"]]
            tam = np.mean([rows[i]["xy"] for i in ids], axis=0)
            c["dien_hinh"] = sorted(ids, key=lambda i: float(np.linalg.norm(np.array(rows[i]["xy"]) - tam)))[:8]
            c["bo"] = dict(collections.Counter(rows[i]["bo"] for i in ids))
    L, o, cao, top = 330, 150, 150 + 36, 70
    can = Image.new("RGB", (L + 8 * o, top + len(tom) * (cao + 8)), "white")
    d = ImageDraw.Draw(can)
    d.text((6, 6), "Cụm ảnh DINOv2 (máy tự gom theo hình, KHÔNG biết tên) — mỗi hàng 1 cụm, 8 ảnh gần tâm cụm nhất", fill="black", font=fl)
    d.text((6, 30), "Mã: A… = GPT LineVue · HA… = GPT Hydro · NH-… = chuyên gia Hydro · NL-… = Andy LineVue.   Nhãn ảnh: cam = tên GPT · xanh = lớp người."
           "   Tên dạng vết cột trái do Claude đặt khi xem ảnh (Andy sửa).", fill=(60, 60, 60), font=f)
    cache = {}
    for c in tom:
        y0 = top + c["cum"] * (cao + 8)
        d.rectangle([0, y0 - 2, L + 8 * o, y0 + cao + 4], outline=(200, 200, 200))
        d.text((8, y0 + 4), f"CỤM {c['cum']}", fill="black", font=fl)
        d.text((8, y0 + 28), TEN_CUM.get(c["cum"], ""), fill=(150, 0, 0), font=fb)
        d.text((8, y0 + 48), f"{c['n']} box · " + " · ".join(f"{k} {v}" for k, v in c["bo"].items()), fill=(60, 60, 60), font=f)
        for j, (k, v) in enumerate(c["thanh_phan"]):
            nb, bo, nh = k.split(":", 2)
            d.text((8, y0 + 68 + j * 17), f"{v:>3} · {'GPT' if nb == 'gpt' else 'người'} · {'Hydro' if bo == 'hy' else 'LineVue'} · {nh}",
                   fill=MAU_NGUON[nb], font=f)
        for j, rid in enumerate(c["dien_hinh"]):
            r = rows[rid]
            if r["tep"] not in cache:
                cache = {r["tep"]: Image.open(r["tep"]).convert("RGB")}
            X = L + j * o
            can.paste(_crop_vuong(cache[r["tep"]], r["bbox"], o - 4), (X + 2, y0))
            d.rectangle([X + 2, y0, X + 22, y0 + 16], fill="white")
            d.text((X + 5, y0 + 1), str(j + 1), fill="black", font=fb)
            d.text((X + 3, y0 + o - 2), r["nhan"].split(" (")[0][:22], fill=MAU_NGUON[r["nhom_box"]], font=fb)
            d.text((X + 3, y0 + o + 15), r["id"], fill=(110, 110, 110), font=f)
    can.save(FIG / "cum.png")

# ---------------------------------------------------------------- 4. RF-DETR nhìn vào đâu (che ô)
RF = {"hydro1_p23": "runs/ALN-EXP-027/models/p23_hydro1_s0/last.ckpt",                        # pipeline v0 (1 lớp)
      "hydro7": "models/rfdetr_hydro_lvl_exp010/box_s0/checkpoint_best_total.pth"}            # 7 lớp Hydro (EXP-022 hydro7)
HYDRO7 = ["bent strand", "broken strand", "crushed", "deposit", "long scratch", "spaced strand", "welded strand"]


def _iou(a, b):
    ix0, iy0 = max(a[0], b[0]), max(a[1], b[1])
    ix1, iy1 = min(a[0] + a[2], b[0] + b[2]), min(a[1] + a[3], b[1] + b[3])
    i = max(0.0, ix1 - ix0) * max(0.0, iy1 - iy0)
    u = a[2] * a[3] + b[2] * b[3] - i
    return i / u if u > 0 else 0.0


def _diem(m, im, bb_crop, nguong=0.05):
    """Điểm cao nhất của box RF-DETR khớp bb_crop (IoU ≥ 0,1) + class_id; không có → (0, None)."""
    d = m.predict(im, threshold=nguong)
    best = (0.0, None)
    for (x1, y1, x2, y2), sc, cid in zip(d.xyxy, d.confidence, d.class_id):
        if _iou((x1, y1, x2 - x1, y2 - y1), bb_crop) >= 0.1 and sc > best[0]:
            best = (float(sc), int(cid))
    return best


def buoc_rf(n_moi=40, luoi=8):
    """Che ô xám trượt (luoi × luoi) trên crop 512 quanh box người / GPT → điểm giảm = vùng model dựa vào."""
    import rfdetr
    from PIL import Image
    rows = _r(RUNS / "do.json")
    rng = random.Random(SEED)
    viec = {"hydro1_p23": [r for r in rows if r["bo"] == "linevue" and r["nhom_box"] == "nguoi"],
            "hydro7": [r for r in rows if r["bo"] == "hydro"]}
    kq = {}
    for ten, ck in RF.items():
        m = rfdetr.RFDETRSmall(pretrain_weights=str(ROOT / ck))
        xs = viec[ten][:]
        rng.shuffle(xs)
        out, da_che = [], 0
        for r in xs[:n_moi * (3 if ten == "hydro7" else 1)]:            # hydro7: đoán lớp nhiều box hơn, chỉ che ô n_moi box đầu có điểm
            im = Image.open(r["tep"]).convert("RGB")
            x, y, w, h = r["bbox"]
            S = max(512, 1.1 * max(w, h))
            x0 = int(min(max(0, x + w / 2 - S / 2), max(0, im.width - S)))
            y0 = int(min(max(0, y + h / 2 - S / 2), max(0, im.height - S)))
            cr = im.crop((x0, y0, int(x0 + min(S, im.width)), int(y0 + min(S, im.height))))
            bbc = (x - x0, y - y0, w, h)
            goc, cid = _diem(m, cr, bbc)
            hm = np.zeros((luoi, luoi))
            if goc > 0 and da_che < n_moi:
                da_che += 1
                a = np.asarray(cr).copy()
                sx, sy = cr.width / luoi, cr.height / luoi
                for i in range(luoi):
                    for j in range(luoi):
                        b = a.copy()
                        b[int(i * sy):int((i + 1) * sy), int(j * sx):int((j + 1) * sx)] = 128
                        hm[i, j] = goc - _diem(m, Image.fromarray(b), bbc)[0]
            lop = HYDRO7[cid] if (ten == "hydro7" and cid is not None and 0 <= cid < 7) else None
            out.append({"id": r["id"], "nhan": r["nhan"], "nhom_box": r["nhom_box"], "chuyen_gia": r.get("chuyen_gia"),
                        "diem": goc, "lop_rf": lop, "crop": [x0, y0], "bb_crop": bbc, "hm": hm.tolist()})
        kq[ten] = out
        del m
    _w(RUNS / "rf.json", kq)
    _ve_rf(kq)
    for ten, out in kq.items():
        print(ten, len(out), "box · có điểm", sum(o["diem"] > 0 for o in out))


def _ve_rf(kq, k=10):
    from PIL import Image, ImageDraw, ImageFont
    f = ImageFont.truetype("arial.ttf", 12)
    rows = {r["id"]: r for r in _r(RUNS / "do.json")}
    for ten, out in kq.items():
        co = [o for o in out if o["diem"] > 0 and np.max(o["hm"]) > 0][:k * 3]
        if not co:
            continue
        o_, cao = 200, 200 + 30
        can = Image.new("RGB", (k * o_, ((len(co) - 1) // k + 1) * cao), "white")
        d = ImageDraw.Draw(can)
        for n, o in enumerate(co):
            r = rows[o["id"]]
            im = Image.open(r["tep"]).convert("RGB")
            x0, y0 = o["crop"]
            S = max(512, 1.1 * max(r["bbox"][2], r["bbox"][3]))
            cr = im.crop((x0, y0, int(x0 + min(S, im.width)), int(y0 + min(S, im.height))))
            hm = np.clip(np.array(o["hm"]) / max(np.max(o["hm"]), 1e-6), 0, 1)
            nong = Image.fromarray((hm * 255).astype(np.uint8)).resize(cr.size)
            do = Image.new("RGB", cr.size, (255, 0, 0))
            cr = Image.composite(do, cr, nong.point(lambda v: int(v * 0.55)))
            dd = ImageDraw.Draw(cr)
            bx, by, bw, bh = o["bb_crop"]
            dd.rectangle([bx, by, bx + bw, by + bh], outline=(0, 255, 0), width=3)
            cr = cr.resize((o_ - 4, o_ - 4))
            X, Y = (n % k) * o_, (n // k) * cao
            can.paste(cr, (X + 2, Y))
            d.text((X + 3, Y + o_ - 2), f"{o['id']} {o['nhan'][:12]} · {o['diem']:.2f}" + (f" → {o['lop_rf']}" if o["lop_rf"] else ""),
                   fill="black", font=f)
        can.save(FIG / f"rf_{ten}.png")


# ---------------------------------------------------------------- 5. báo cáo (bảng số cho README §5)
def buoc_bao_cao():
    rows = _r(RUNS / "do.json")
    tk = {}
    for (nb, bo, nh), g in sorted(_nhom(rows).items()):
        tk[f"{nb}|{bo}|{nh}"] = {"n": len(g), **{k: round(float(np.median([r["dac"][k] for r in g])), 2) for k in DAC}}
    _w(HERE / "dac_diem_trung_vi.json", tk)
    for k, v in tk.items():
        print(k, v)


def _nhom(rows):
    g = collections.defaultdict(list)
    for r in rows:
        g[(r["nhom_box"], r["bo"], r["nhan"])].append(r)
    return g


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--buoc", required=True, choices=["do", "cay", "ban_do", "rf", "bao_cao", "ve_cum"])
    a = ap.parse_args()
    {"do": buoc_do, "cay": buoc_cay, "ban_do": buoc_ban_do, "rf": buoc_rf, "bao_cao": buoc_bao_cao, "ve_cum": ve_cum}[a.buoc]()
