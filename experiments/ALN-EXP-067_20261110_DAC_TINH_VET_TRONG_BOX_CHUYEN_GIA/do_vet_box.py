"""ALN-EXP-067 (QĐ 222 / 223 / 224): đặc tính VẾT pixel trong box (box = chỗ tìm), Hydro chuyên gia ↔ LineVue, cùng thước.

python do_vet_box.py --lop deposit   → runs/ALN-EXP-067/<lop>/ket_qua.json + bang_ke_<lop>.csv + figs/<lop>/*.png

Hydro: cable_1|2|3.json, lớp tên Hydro; ≤ 3 khung / anomaly_id (seed 20261110); ảnh cáp NẰM NGANG trên nền xanh → mask dải =
       không-xanh (HSV) + thành phần lớn nhất; ảnh + mask + box được CHUYỂN VỊ (x ↔ y) để cáp DỌC như LineVue (đo pixel v3 giả định
       cáp dọc). Sợi 33 px (TẠM).
LineVue: nhom_andy_v2_20261110.csv nhóm Andy = lớp (bỏ Q4 / E3); mask SAM 3 kho EXP-065; sợi theo bảng EXP-044.
Mỗi khung: bóng T1-15 (bản hiện hành, deposit_andy1011.bong_anh) → đo pixel v3 cả dải → vết rõ (tl ≥ 0,30) → mỗi box: vết có tâm
trong box nới 0,25 sợi → (deposit: bỏ vạch) → gom khối → khối TỐI lớn nhất = vết đại diện → đặc tính; nền = 3 cửa sổ cùng cỡ trong dải,
ngoài mọi box. Thống kê theo VẾT (Hydro anomaly_id; LineVue 1 box = 1 vết). Chỉ mô tả + AUC, không chốt ngưỡng (gold chưa chia).
CPU, 0 USD, không train.
"""
import argparse
import ast
import csv
import json
import sys
from collections import defaultdict
from pathlib import Path

import cv2
import numpy as np
from scipy import ndimage as ndi

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
E65 = ROOT / "experiments/ALN-EXP-065_20261109_KHAO_SAT_TINH_HUONG_BE_MAT"
sys.path.insert(0, str(E65))
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "docs/records/references/ALN-REF-018"))
import dac_tinh_be_mat as BM  # noqa: E402
import deposit_andy1011 as DA  # noqa: E402
import deposit_mau as DM  # noqa: E402
import nen_theo_soi_v3 as V3  # noqa: E402
import nhom_andy as N  # noqa: E402
import quet_nau_do as Q  # noqa: E402
from autoline import be_rong_soi as BR  # noqa: E402

HY = ROOT / "data/raw/cableinspect_ad"
LV = ROOT / "data/raw/linevue"
SEED, SOI_HY, TL, NOI, VACH_RONG, VACH_TL, N_NEN = 20261110, 33.0, 0.30, 0.25, 0.25, 3.0, 3
LOP_LV = {"deposit": ("deposit",), "welded strand": ("welded_strand",), "long scratch": ("long_scratch", "gouge_nick"),  # QĐ 213 gộp gouge
          "crushed": ("Crushed",), "abrasion": ("abrasion",)}
DTS_VET = ["dien_tich_toi_soi2", "rong_soi", "dai_soi", "tl_tb", "vet_tren_box"]
DTS_SO = ["dL", "C_vet", "da", "db", "coh", "canh", "do_nham", "khoi_toi", "chenh_sang", "do_toi_lom", "do_sang_noi", "bao_hoa", "bong_min"]


# ---------------------------------------------------------------- dữ liệu
def hydro(lop, rng):
    out = []
    for cap in (1, 2, 3):
        d = json.loads((HY / f"cable_{cap}.json").read_text(encoding="utf-8"))
        cat = {c["id"]: c["name"] for c in d["categories"]}
        im = {i["id"]: i["file_name"] for i in d["images"]}
        theo_anh = defaultdict(list)
        for a in d["annotations"]:
            at = a["attributes"] if isinstance(a["attributes"], dict) else ast.literal_eval(a["attributes"])
            b = a["bbox"] if isinstance(a["bbox"], list) else ast.literal_eval(a["bbox"])
            theo_anh[im[a["image_id"]]].append({"lop": cat[a["category_id"]], "box": [float(v) for v in b],
                                               "vet": f"C{cap}:{at.get('anomaly_id')}", "muc": at.get("gradation")})
        theo_vet = defaultdict(set)
        for f, L in theo_anh.items():
            for b in L:
                if b["lop"] == lop:
                    theo_vet[b["vet"]].add(f)
        for vet, fs in sorted(theo_vet.items()):
            fs = sorted(fs)
            for i in sorted(rng.permutation(len(fs))[:3]):
                out.append({"bo": "Hydro", "tep": fs[i], "path": HY / fs[i], "cap": cap, "vet": vet, "box_tat_ca": theo_anh[fs[i]]})
    return out


def linevue(lop):
    kho = N._kho()
    rows = list(csv.DictReader(open(E65 / "nhom_andy_v2_20261110.csv", encoding="utf-8")))
    sua = {x["id"]: x["nhom_moi"] for x in csv.DictReader(open(HERE / "sua_nhom_lv_phien34.csv", encoding="utf-8"))}   # QĐ 231: 4 box deposit → mốc
    for x in rows:
        if x["id"] in sua:
            x["nhom_andy"] = sua[x["id"]]
    e3, q4 = Q.tap_cam()
    theo_anh = defaultdict(list)
    for x in rows:
        if "q4" in x["nguon"].lower() or x["anh_goc"] in q4 or x["anh_goc"] in e3:
            continue
        theo_anh[x["anh_goc"]].append(x)
    out = []
    for a, L in sorted(theo_anh.items()):
        p = (LV / a) if x_eq045(L[0]) else (kho / a)
        tat_ca = [{"lop": x["nhom_andy"], "box": [float(v) for v in ast.literal_eval(x["box"])], "vet": f"LV:{x['id']}", "muc": None} for x in L]
        for x in L:
            if x["nhom_andy"] in LOP_LV.get(lop, (lop,)):
                out.append({"bo": "LineVue", "tep": a, "path": p, "cap": BR.khoa_video(a), "vet": f"LV:{x['id']}", "box_tat_ca": tat_ca})
    return out


def x_eq045(x):
    return x["nguon"].startswith("EXP-045")


# ---------------------------------------------------------------- mask + chuẩn bị
def mask_hydro(im):
    hsv = cv2.cvtColor(im, cv2.COLOR_BGR2HSV)
    xanh = (hsv[..., 0] >= 35) & (hsv[..., 0] <= 90) & (hsv[..., 1] >= 60)
    m = ndi.binary_opening(~xanh, iterations=3)
    lab, n = ndi.label(m)
    if not n:
        return None
    m = lab == (1 + int(np.argmax(np.bincount(lab.ravel())[1:])))
    return ndi.binary_fill_holes(ndi.binary_closing(m, iterations=5))


def chuan_bi(k, out):
    """→ (ảnh BGR cáp dọc, mask, soi, các box đã đổi toạ độ, key)."""
    im = cv2.imread(str(k["path"]))
    if k["bo"] == "Hydro":
        mk = mask_hydro(im)
        if mk is None:
            return None
        im, mk = np.ascontiguousarray(im.transpose(1, 0, 2)), np.ascontiguousarray(mk.T)
        boxes = [b | {"box": [b["box"][1], b["box"][0], b["box"][3], b["box"][2]]} for b in k["box_tat_ca"]]
        soi = SOI_HY
    else:
        mk = Q.mask_sam(k["tep"])
        if mk is None:
            return None
        boxes = k["box_tat_ca"]
        soi = k.get("soi") or 69.3
    key = (k["bo"][:2] + "_" + Path(k["tep"]).stem).replace(" ", "_")
    return im, mk, soi, boxes, key


# ---------------------------------------------------------------- đo
def dac_tinh(im, x, soi, path=None):
    """Màu + bề mặt trên khung khối, nới tối thiểu 1 × 1 sợi quanh tâm (do_vung cần ≥ 30 px trong / vành) — cùng luật cho vết và nền.
    path = tệp ảnh đúng bằng `im` đã có trên đĩa (QĐ 227 tăng tốc: không ghi lại ảnh mỗi lần đo màu)."""
    H, W = im.shape[:2]
    cx, cy = x[0] + x[2] / 2, x[1] + x[3] / 2
    w2, h2 = max(x[2], soi), max(x[3], soi)
    x0, y0 = int(max(0, cx - w2 / 2)), int(max(0, cy - h2 / 2))
    x = [x0, y0, int(min(W - x0, w2)), int(min(H - y0, h2))]
    if path is None:
        import os
        path = OUT_TMP / f"_tam_{os.getpid()}.png"   # chạy song song: mỗi tiến trình một tệp tạm
        cv2.imwrite(str(path), im)
    m = DM.do(path, x, soi) or {}
    rgb = cv2.cvtColor(im, cv2.COLOR_BGR2RGB)
    f = BM.do_vung(cv2.cvtColor(rgb, cv2.COLOR_RGB2GRAY).astype(np.float32), rgb, tuple(x), soi) or {}
    return {kk: round(float(v[kk]), 3) for v in (m, f) for kk in DTS_SO if kk in v}


def khoi(vet, soi, H, W, bo_vach):
    giu = []
    for v in vet:
        w, h = v["x"][2], v["x"][3]
        rong, dai = min(w, h) / soi, max(w, h) / soi
        if bo_vach and rong < VACH_RONG and dai / max(rong, 1e-6) >= VACH_TL:
            continue
        giu.append(v)
    if not giu:
        return None
    M = np.zeros((H, W), np.int32)
    for i, v in enumerate(giu, 1):
        x, y, w, h = v["x"]
        M[y:y + h, x:x + w] = i
    lab, n = ndi.label(ndi.binary_dilation(M > 0, iterations=max(1, int(NOI * soi))))
    K = []
    for j in range(1, n + 1):
        mem = [giu[i - 1] for i in set(np.unique(M[(lab == j) & (M > 0)])) - {0}]
        xs = [v["x"][0] for v in mem] + [v["x"][0] + v["x"][2] for v in mem]
        ys = [v["x"][1] for v in mem] + [v["x"][1] + v["x"][3] for v in mem]
        K.append({"x": [min(xs), min(ys), max(xs) - min(xs), max(ys) - min(ys)], "so_vet": len(mem),
                  "so_px": sum(v["so_px"] for v in mem), "tl_tb": float(np.mean([v["ti_le_tuong_phan"] for v in mem]))})
    return max(K, key=lambda k: k["so_px"])


def trong(v, b, soi, noi=NOI):
    x, y, w, h = b
    cx, cy = v["tam_xy"]
    p = noi * soi
    return x - p <= cx <= x + w + p and y - p <= cy <= y + h + p


def tim_px_cu(k, key, co):
    """QĐ 227: số đo pixel v3 cả dải đã có (cùng K 2,0, cùng mask, cùng chuẩn hoá bóng) → dùng lại, không đo lại."""
    stem = Path(k["tep"]).stem
    ung = list((ROOT / "runs/ALN-EXP-067").glob(f"*/px/{key}.json"))
    if k["bo"] == "LineVue":
        ung += [ROOT / "runs/ALN-EXP-065/deposit_andy1011/px" / f"{stem}_chuan.json"] if co else \
               [ROOT / "runs/ALN-EXP-065/andy1011/px" / f"{stem}.json"]
    for f in ung:
        if f.exists():
            return json.loads(f.read_text(encoding="utf-8")), str(f)
    return None, None


def mot_khung(k, lop, rng):
    luu = OUT_TMP / "khung"
    r = chuan_bi(k, OUT_TMP)
    if r is None:
        return None, "khong_mask"
    im, mk, soi, boxes, key = r
    fk = luu / f"{key}__{k['vet'].replace(':', '_')}.json"
    if fk.exists():                                    # QĐ 227: lưu từng khung, chạy lại bỏ qua
        return json.loads(fk.read_text(encoding="utf-8")), None
    H, W = mk.shape
    co, tl_bong, _, im2, rg = DA.bong_anh(im, mk, soi)
    im_do = im2 if co else im
    p = OUT_TMP / f"{key}.png"
    if not p.exists():
        cv2.imwrite(str(p), im_do)
    kq, nguon_px = tim_px_cu(k, key, co)
    if kq is None:
        V3.K = 2.0
        kq = V3.do(key, {"path": str(p), "box": None, "soi": soi}, mask=mk, out=OUT_TMP / "px", ve_hinh=False)
    if not kq:
        return None, "khong_khe"
    vet = [v for v in kq["vet"] if v["ti_le_tuong_phan"] >= TL]
    if co:
        vet = [v for v in vet if not rg[v["x"][1]:v["x"][1] + v["x"][3], v["x"][0]:v["x"][0] + v["x"][2]].any()]
    toi = [v for v in vet if v["loai"] == "toi"]
    # (c) vết rõ ngoài mọi box
    ngoai = [v for v in toi if not any(trong(v, b["box"], soi, 0.5) for b in boxes)]
    maps = None
    kq_khung = {"bo": k["bo"], "tep": k["tep"], "cap": k["cap"], "co_bong": co, "khoi_v2": KHOI_V2, "soi": soi, "anh_do": str(p), "px_dung_lai": nguon_px,
                "so_box": {l: sum(1 for b in boxes if b["lop"] == l) for l in sorted({b["lop"] for b in boxes})},
                "vet_toi_ro": len(toi), "vet_toi_ro_ngoai_box": len(ngoai),
                "vet_toi_ro_ngoai_box_to": sum(1 for v in ngoai if v["so_px"] / soi ** 2 >= 0.014), "box": []}
    for b in boxes:
        if (b["lop"] != lop and b["lop"] not in LOP_LV.get(lop, ())) or b["vet"] != k["vet"]:   # LineVue tên nhóm khác tên Hydro
            continue
        x, y, w, h = b["box"]
        o = {"vet": b["vet"], "muc": b["muc"], "box": [round(v, 1) for v in b["box"]], "box_soi2": round(w * h / soi ** 2, 3)}
        if KHOI_V2:   # phiên 34 (Andy "ok làm lại hết"): khối = VÙNG PIXEL trong box (EXP-068 §4c — sửa A / B / C / D')
            if maps is None:
                maps = KV.v4_maps(p, mk, soi, ROOT / "runs/ALN-EXP-067_khoiv2/_maps_v4")   # dùng chung bản đồ v4 (QĐ 227)
            kh, _, _ = KV.vung_box(maps, im_do, mk, b["box"], soi)
            if kh:
                o["so_manh"] = kh["so_manh"]
                o["toi_sang_mau_soi2"] = [round(v / soi ** 2, 4) for v in kh["toi_sang_mau_px"]]
        else:
            tv = [v for v in toi if trong(v, b["box"], soi)]
            kh = khoi(tv, soi, H, W, bo_vach=(lop == "deposit"))
        o["co_vet_ro"] = kh is not None
        if kh:
            xx, yy, ww, hh = kh["x"]
            o["khoi"] = kh["x"]
            o |= {"dien_tich_toi_soi2": round(kh["so_px"] / soi ** 2, 4), "rong_soi": round(min(ww, hh) / soi, 3),
                  "dai_soi": round(max(ww, hh) / soi, 3), "tl_tb": round(kh["tl_tb"], 3),
                  "vet_tren_box": round(kh["so_px"] / max(1.0, w * h), 4)}
            o |= dac_tinh(im_do, kh["x"], soi, path=p)
            # nền: 3 cửa sổ cùng cỡ khối, trong mask, ngoài mọi box (nới 0,5 sợi)
            cam = np.zeros((H, W), bool)
            pp = int(0.5 * soi)
            for bb in boxes:
                bx, by, bw, bh = [int(v) for v in bb["box"]]
                cam[max(0, by - pp):by + bh + pp, max(0, bx - pp):bx + bw + pp] = True
            ok = mk & ~cam
            ys, xs = np.nonzero(ok)
            nen = []
            for _ in range(60):
                if len(nen) >= N_NEN or not len(ys):
                    break
                i = rng.integers(len(ys))
                nx, ny = int(xs[i] - ww / 2), int(ys[i] - hh / 2)
                if nx < 0 or ny < 0 or nx + ww > W or ny + hh > H or not ok[ny:ny + hh, nx:nx + ww].mean() > 0.9:
                    continue
                f = dac_tinh(im_do, [nx, ny, ww, hh], soi, path=p)
                if f:
                    nen.append(f)
            o["nen"] = nen
        kq_khung["box"].append(o)
    luu.mkdir(parents=True, exist_ok=True)
    fk.write_text(json.dumps(kq_khung, ensure_ascii=False), encoding="utf-8")
    return kq_khung, None


# ---------------------------------------------------------------- tổng hợp
def auc(p, n):
    p, n = np.asarray(p, float), np.asarray(n, float)
    if len(p) < 3 or len(n) < 3:
        return None
    return float((p[:, None] > n[None, :]).mean() + 0.5 * (p[:, None] == n[None, :]).mean())


def gom_vet_lv(khung, gap=30):
    """QĐ 227 (Andy: box / frame trùng phải lọc trước): LineVue không có mã vết → cùng video, số frame cách ≤ gap = CÙNG vết.
    Ảnh không có số frame (thư mục cũ idx…) = 1 vết / ảnh. Đổi b['vet'] tại chỗ; trả số vết."""
    import re
    theo = defaultdict(list)
    for k in khung:
        if k["bo"] != "LineVue":
            continue
        m = re.search(r"_f(\d+)_", k["tep"])
        theo[k["cap"] if m else k["tep"]].append((int(m.group(1)) if m else 0, k))
    n = 0
    for v, L in theo.items():
        L.sort(key=lambda t: t[0])
        cum, truoc = 0, None
        for f, k in L:
            if truoc is not None and f - truoc > gap:
                cum += 1
            truoc = f
            for b in k["box"]:
                b["vet_box"] = b["vet"]
                b["vet"] = f"LV:{v}#{cum}"
        n += cum + 1
    return n


def tong(khung):
    """Gộp theo VẾT: trung vị đặc tính các khung của vết; nền = trung vị các cửa sổ của vết."""
    V = defaultdict(lambda: {"f": defaultdict(list), "n": defaultdict(list), "muc": None, "bo": None, "co_vet": [], "cap": None})
    for k in khung:
        for b in k["box"]:
            v = V[b["vet"]]
            v["bo"], v["muc"], v["cap"] = k["bo"], b["muc"], k["cap"]
            v["co_vet"].append(b["co_vet_ro"])
            for d in DTS_VET + DTS_SO:
                if d in b:
                    v["f"][d].append(b[d])
            for w in b.get("nen", []):
                for d in DTS_SO:
                    if d in w:
                        v["n"][d].append(w[d])
    out = {}
    for vid, v in V.items():
        out[vid] = {"bo": v["bo"], "muc": v["muc"], "cap": v["cap"], "co_vet_ro": float(np.mean(v["co_vet"])),
                    "f": {d: float(np.median(x)) for d, x in v["f"].items()}, "n": {d: float(np.median(x)) for d, x in v["n"].items()}}
    return out


def thong_ke(V, rng):
    ket = {}
    for bo in ("Hydro", "LineVue"):
        L = [v for v in V.values() if v["bo"] == bo]
        Lf = [v for v in L if v["f"]]
        s = {"n_vet": len(L), "vet_co_vet_ro": len(Lf), "mo_ta": {}, "auc_vet_nen": {}, "auc_important_light": {}}
        for d in DTS_VET + DTS_SO:
            x = np.asarray([v["f"][d] for v in Lf if d in v["f"]], float)
            if len(x):
                s["mo_ta"][d] = {q: round(float(np.percentile(x, p)), 3) for q, p in
                                 (("min", 0), ("p10", 10), ("trung_vi", 50), ("p90", 90), ("max", 100))} | {"n": len(x)}
        for d in DTS_SO:
            P = [(v["f"][d], v["n"][d]) for v in Lf if d in v["f"] and d in v["n"]]
            if len(P) < 5:
                continue
            a = auc([p for p, _ in P], [n for _, n in P])
            bs = []
            for _ in range(2000):
                idx = rng.integers(len(P), size=len(P))
                b = auc([P[i][0] for i in idx], [P[i][1] for i in idx])
                if b is not None:
                    bs.append(b)
            s["auc_vet_nen"][d] = {"auc": round(a, 3), "ktc95": [round(float(np.percentile(bs, 2.5)), 3), round(float(np.percentile(bs, 97.5)), 3)], "n": len(P)}
        if bo == "Hydro":
            for d in DTS_VET + DTS_SO:
                im_ = [v["f"][d] for v in Lf if v["muc"] == "important" and d in v["f"]]
                li = [v["f"][d] for v in Lf if v["muc"] == "light" and d in v["f"]]
                a = auc(im_, li)
                if a is not None:
                    s["auc_important_light"][d] = {"auc": round(a, 3), "n": [len(im_), len(li)]}
        ket[bo] = s
    # kết luận theo tiêu chí README §2
    kl = {}
    for d in DTS_SO:
        h, l = ket["Hydro"]["auc_vet_nen"].get(d), ket["LineVue"]["auc_vet_nen"].get(d)
        if not h or not l:
            kl[d] = "THIẾU"
            continue
        def manh(a):   # quy về "tách" bất kể chiều: |AUC − 0,5| + 0,5, cận dưới cùng chiều
            ch = 1 if a["auc"] >= 0.5 else -1
            return ch, (a["auc"] if ch > 0 else 1 - a["auc"]), (a["ktc95"][0] if ch > 0 else 1 - a["ktc95"][1])
        ch_h, m_h, lo_h = manh(h)
        ch_l, m_l, lo_l = manh(l)
        dat_h, dat_l = m_h >= 0.70 and lo_h > 0.60, m_l >= 0.70 and lo_l > 0.60
        if dat_h and dat_l and ch_h == ch_l:
            kl[d] = "CHUẨN CHUNG"
        elif dat_h or dat_l:
            kl[d] = "RIÊNG " + ("Hydro" if dat_h else "LineVue") + (" (ngược chiều)" if dat_h and dat_l else "")
        elif m_h < 0.60 and m_l < 0.60:
            kl[d] = "KHÔNG DÙNG"
        else:
            kl[d] = "YẾU"
    ket["ket_luan"] = kl
    return ket


# ---------------------------------------------------------------- hình
def ve(khung, V, ket, lop, fig):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    fig.mkdir(parents=True, exist_ok=True)
    for bo in ("Hydro", "LineVue"):
        L = [(k, b) for k in khung if k["bo"] == bo for b in k["box"] if b.get("khoi")]
        L = [L[i] for i in np.linspace(0, len(L) - 1, min(20, len(L))).astype(int)] if L else []
        if not L:
            continue
        f, ax = plt.subplots(4, 5, figsize=(17, 14))
        for a, (k, b) in zip(ax.ravel(), L):
            im = cv2.cvtColor(cv2.imread(k["anh_do"]), cv2.COLOR_BGR2RGB)
            s = k["soi"]
            x, y, w, h = [int(v) for v in b["box"]]
            p = int(2 * s)
            X0, Y0 = max(0, x - p), max(0, y - p)
            a.imshow(im[Y0:y + h + p, X0:x + w + p])
            a.add_patch(plt.Rectangle((x - X0, y - Y0), w, h, fill=False, ec="deepskyblue", lw=1.2))
            kx, ky, kw, kh = b["khoi"]
            a.add_patch(plt.Rectangle((kx - X0, ky - Y0), kw, kh, fill=False, ec="red", lw=1.2))
            a.set_title(f"{b['vet']} {b['muc'] or ''}\nvết/box {b['vet_tren_box']:.2f} · {b['dien_tich_toi_soi2']:.3f} s²", fontsize=8)
            a.set_xticks([]); a.set_yticks([])
        for a in ax.ravel()[len(L):]:
            a.axis("off")
        f.suptitle(f"EXP-067 {lop} — {bo}: XANH = box người vẽ · ĐỎ = khối vết máy đo bên trong (Hydro đã xoay cáp dọc)", fontsize=12)
        f.tight_layout()
        f.savefig(fig / f"tam_kiem_{bo}.png", dpi=75)
        plt.close(f)
    # so phân bố vết Hydro ↔ LineVue
    ds = ["dien_tich_toi_soi2", "rong_soi", "dai_soi", "tl_tb", "vet_tren_box", "dL", "C_vet", "coh"]
    f, ax = plt.subplots(2, 4, figsize=(16, 7.5))
    for a, d in zip(ax.ravel(), ds):
        for bo, c in (("Hydro", "tab:green"), ("LineVue", "tab:brown")):
            x = [v["f"][d] for v in V.values() if v["bo"] == bo and d in v["f"]]
            if x:
                a.hist(np.log10(np.maximum(x, 1e-4)) if d in ("dien_tich_toi_soi2", "vet_tren_box") else x, bins=15, alpha=0.55, color=c, label=f"{bo} ({len(x)})")
        a.set_title(d + (" (log10)" if d in ("dien_tich_toi_soi2", "vet_tren_box") else ""), fontsize=9)
        a.legend(fontsize=7)
    f.suptitle(f"EXP-067 {lop} — đặc tính VẾT (1 điểm / vết) Hydro ↔ LineVue, cùng thước pixel", fontsize=12)
    f.tight_layout()
    f.savefig(fig / "so_sanh.png", dpi=85)
    plt.close(f)


def main():
    global OUT_TMP
    ap = argparse.ArgumentParser()
    ap.add_argument("--lop", default="deposit")
    ap.add_argument("--khoi_v2", action="store_true")
    ap.add_argument("--khoi_v3", action="store_true")
    a = ap.parse_args()
    rng = np.random.default_rng(SEED)
    OUT_TMP = ROOT / ("runs/ALN-EXP-067_khoiv3" if a.khoi_v3 else "runs/ALN-EXP-067_khoiv2" if a.khoi_v2 else "runs/ALN-EXP-067") / a.lop.replace(" ", "_")
    OUT_TMP.mkdir(parents=True, exist_ok=True)
    fig = HERE / ("figs_khoiv3" if a.khoi_v3 else "figs_khoiv2" if a.khoi_v2 else "figs") / a.lop.replace(" ", "_")
    ds = hydro(a.lop, rng) + linevue(a.lop)
    print("khung:", sum(k["bo"] == "Hydro" for k in ds), "Hydro ·", sum(k["bo"] == "LineVue" for k in ds), "LineVue", flush=True)
    # sợi LineVue theo video (bảng EXP-044 trong stage1_nhap.yaml)
    import yaml
    cf = yaml.safe_load((ROOT / "configs/stage1_nhap.yaml").read_text(encoding="utf-8"))["gop_vet_dai"]
    bang = json.loads((ROOT / cf["bang_soi"]).read_text(encoding="utf-8"))["video"]
    for k in ds:
        if k["bo"] == "LineVue":
            k["soi"] = (bang.get(k["cap"]) or {}).get("soi_px", 69.3)
    # chạy song song (Andy phiên 34): 8 tiến trình; rng nền mỗi khung = SEED + chỉ số khung (tái lập được, không phụ thuộc thứ tự)
    from concurrent.futures import ProcessPoolExecutor
    khung, loi = [], defaultdict(int)
    with ProcessPoolExecutor(max_workers=8) as ex:
        kq = list(ex.map(_lam, [(i, k, a.lop, str(OUT_TMP)) for i, k in enumerate(ds)], chunksize=1))
    for r, e in kq:
        if e:
            loi[e] += 1
        else:
            khung.append(r)
    n_vet_lv = gom_vet_lv(khung)   # QĐ 227: LineVue gộp frame ≤ 30 = cùng vết
    V = tong(khung)
    ket = thong_ke(V, rng)
    bk = []
    for k in khung:
        for b in k["box"]:
            bk.append({"bo": k["bo"], "tep": k["tep"], "cap": k["cap"], "so_box_moi_lop": json.dumps(k["so_box"], ensure_ascii=False),
                       "vet": b["vet"], "muc": b["muc"] or "", "gold": "", "co_bong": k["co_bong"], "co_vet_ro": b["co_vet_ro"],
                       "vet_tren_box": b.get("vet_tren_box", ""), "vet_toi_ro_ngoai_box": k["vet_toi_ro_ngoai_box"]})
    with open(OUT_TMP / f"bang_ke_{a.lop.replace(' ', '_')}.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(bk[0]))
        w.writeheader(); w.writerows(bk)
    bon = {}
    for bo in ("Hydro", "LineVue"):
        K = [k for k in khung if k["bo"] == bo]
        B = [b for k in K for b in k["box"]]
        bon[bo] = {"khung": len(K), "box": len(B),
                   "a_vet_tren_box_trung_vi": round(float(np.median([b["vet_tren_box"] for b in B if "vet_tren_box" in b])), 4) if B else None,
                   "c_vet_toi_ro_ngoai_box_trung_vi": float(np.median([k["vet_toi_ro_ngoai_box"] for k in K])) if K else None,
                   "c_vet_ngoai_box_to_trung_vi": float(np.median([k["vet_toi_ro_ngoai_box_to"] for k in K])) if K else None,
                   "d_box_khong_vet_ro": round(float(np.mean([not b["co_vet_ro"] for b in B])), 3) if B else None,
                   "khung_co_bong": sum(k["co_bong"] for k in K)}
    ket = {"lop": a.lop, "loi": dict(loi), "bon_so": bon} | ket
    (OUT_TMP / "ket_qua.json").write_text(json.dumps(ket | {"vet": V, "khung": khung}, ensure_ascii=False, indent=1, default=str), encoding="utf-8")
    print(json.dumps(ket, ensure_ascii=False, indent=1))
    ve(khung, V, ket, a.lop, fig)


def _lam(arg):
    global OUT_TMP
    i, k, lop, out = arg
    OUT_TMP = Path(out)
    try:
        r = mot_khung(k, lop, np.random.default_rng(SEED + i))
    except Exception as e:   # một khung lỗi không làm hỏng cả lượt — ghi lý do
        r = (None, f"loi:{type(e).__name__}")
    print(i, k["bo"], Path(k["tep"]).name[-30:], r[1] or "ok", flush=True)
    return r


KHOI_V2 = "--khoi_v2" in sys.argv or "--khoi_v3" in sys.argv   # phiên 34: đo lại bằng khối vùng pixel (EXP-068 §4c)
KHOI_V3 = "--khoi_v3" in sys.argv   # phiên 34 (Andy chấm tấm kiểm): khối cắt ĐÚNG box (không nới) + lan viền (trễ) + QĐ 231
if KHOI_V2:
    sys.path.insert(0, str(ROOT / "experiments/ALN-EXP-068_20261110_DO_PIXEL_V4_MANG_TO"))
    import khoi_v2 as KV  # noqa: E402
    if KHOI_V3:
        KV.TRE, KV.NOI = True, 0.0
OUT_TMP = None
if __name__ == "__main__":
    main()
