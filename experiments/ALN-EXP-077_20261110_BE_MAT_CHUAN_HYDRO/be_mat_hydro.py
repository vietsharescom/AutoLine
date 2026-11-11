"""ALN-EXP-077 (QĐ 233): BỀ MẶT CHUẨN HYDRO — T2-S0 cột Hydro + màu chấm nền Hydro ↔ LineVue.

Hydro: 120 khung chia đều theo cáp × lượt quay (C0x_A01 …), seed 20261110. Ảnh cáp nằm ngang trên nền xanh → mask không-xanh
(như EXP-067 do_vet_box.mask_hydro) → chuyển vị cho cáp DỌC như LineVue. Sợi 33 px (T1-04, TẠM).
Mỗi khung ≤ 5 cửa sổ 1,2 × 5 sợi trong 60 % giữa dải cáp, ≥ 95 % trong mask, KHÔNG chạm box chuyên gia mọi lớp (nới 1 sợi).
Đặc tính = ALN-REF-018/dac_tinh_be_mat.do_vung (đúng hàm đã đo T2-S0 LineVue, QĐ 227).
Chấm nền: trong cửa sổ, đúng luật mat_do_cham của do_moi (tối < trung vị vành − 2,5 MAD; 4 px ≤ diện tích ≤ π(0,15 sợi)²) → mỗi chấm:
diện tích (sợi²) · tỉ lệ tương phản · ΔL* · Δa* · Δb* · C* (Lab, so phần cửa sổ không chấm).
LineVue so cùng cách: cửa sổ nền T2-S0 (dac_tinh_be_mat.gom_nen, 25 ảnh pilot) → đo lại chấm + màu.
Ra runs/ALN-EXP-077/ket_qua.json · figs/*.png. CPU, 0 USD, không train / GPT. Chỉ mô tả (gold Hydro chưa chia, ALN-025).
"""
import ast
import json
import sys
from collections import defaultdict
from pathlib import Path

import cv2
import numpy as np
from scipy import ndimage as ndi

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "docs/records/references/ALN-REF-018"))
sys.path.insert(0, str(ROOT / "src"))
import dac_tinh_be_mat as BM  # noqa: E402

HY = ROOT / "data/raw/cableinspect_ad"
OUT = ROOT / "runs/ALN-EXP-077"
FIG = HERE / "figs"
SEED, SOI_HY, N_KHUNG, N_CUA_SO = 20261110, 33.0, 120, 5
DAC_S0 = ["coh", "canh", "chenh_sang", "bong_min", "mat_do_cham", "do_nham", "khoi_toi", "sang_deu", "bao_hoa", "do_do"]


def mask_hydro(im):
    hsv = cv2.cvtColor(im, cv2.COLOR_BGR2HSV)
    xanh = (hsv[..., 0] >= 35) & (hsv[..., 0] <= 90) & (hsv[..., 1] >= 60)
    m = ndi.binary_opening(~xanh, iterations=3)
    lab, n = ndi.label(m)
    if not n:
        return None
    m = lab == (1 + int(np.argmax(np.bincount(lab.ravel())[1:])))
    return ndi.binary_fill_holes(ndi.binary_closing(m, iterations=5))


def chon_khung(rng):
    nhom, box = defaultdict(list), {}
    for cap in (1, 2, 3):
        d = json.loads((HY / f"cable_{cap}.json").read_text(encoding="utf-8"))
        fn = {i["id"]: i["file_name"] for i in d["images"]}
        bx = defaultdict(list)
        for a in d["annotations"]:
            b = a["bbox"] if isinstance(a["bbox"], list) else ast.literal_eval(str(a["bbox"]))
            bx[fn[a["image_id"]]].append([float(v) for v in b])
        for f in fn.values():
            nhom[Path(f).stem.split("_frame")[0]].append(f)
            box[f] = bx.get(f, [])
    g = sorted(nhom)
    moi = int(np.ceil(N_KHUNG / len(g)))
    out = []
    for k in g:
        fs = sorted(nhom[k])
        out += [fs[i] for i in sorted(rng.permutation(len(fs))[:moi])]
    out = [out[i] for i in sorted(rng.permutation(len(out))[:N_KHUNG])]
    return out, box, g


def cham(rgb, box, soi):
    """Chấm nền theo đúng luật do_moi.mat_do_cham → danh sách chấm có màu Lab."""
    x, y, w, h = box
    g = cv2.cvtColor(rgb, cv2.COLOR_RGB2GRAY).astype(np.float32)
    H, W = g.shape
    p = 0.5 * soi
    X0, Y0, X1, Y1 = int(max(0, x - p)), int(max(0, y - p)), int(min(W, x + w + p)), int(min(H, y + h + p))
    c = g[Y0:Y1, X0:X1]
    m = np.zeros(c.shape, bool)
    m[int(y - Y0):int(y - Y0 + h), int(x - X0):int(x - X0 + w)] = True
    va = c[~m]
    med = float(np.median(va))
    mad = 1.4826 * float(np.median(np.abs(va - med))) + 1e-6
    toi = m & (c < med - 2.5 * mad)
    lab, n = ndi.label(toi)
    if not n:
        return []
    dt = np.bincount(lab.ravel())
    nho = np.pi * (0.15 * soi) ** 2
    L = cv2.cvtColor(rgb[Y0:Y1, X0:X1], cv2.COLOR_RGB2LAB).astype(np.float32)
    Ls, As, Bs = L[..., 0] * 100 / 255, L[..., 1] - 128, L[..., 2] - 128
    nen = m & ~toi
    l0, a0, b0 = float(np.median(Ls[nen])), float(np.median(As[nen])), float(np.median(Bs[nen]))
    out = []
    for j in range(1, n + 1):
        if not (4 <= dt[j] <= nho):
            continue
        q = lab == j
        out.append({"dt_soi2": round(float(dt[j] / soi ** 2), 4), "tl": round(float((med - c[q].mean()) / max(med, 1)), 3),
                    "dL": round(float(Ls[q].mean() - l0), 2), "da": round(float(As[q].mean() - a0), 2),
                    "db": round(float(Bs[q].mean() - b0), 2), "C": round(float(np.hypot(As[q].mean(), Bs[q].mean())), 2)})
    return out


def mot_khung_hydro(f, boxes, rng):
    im = cv2.imread(str(HY / f))
    if im is None:
        return None
    mk = mask_hydro(im)
    if mk is None:
        return None
    im, mk = np.ascontiguousarray(im.transpose(1, 0, 2)), np.ascontiguousarray(mk.T)
    bt = [[b[1], b[0], b[3], b[2]] for b in boxes]
    rgb = cv2.cvtColor(im, cv2.COLOR_BGR2RGB)
    g = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY).astype(np.float32)
    H, W = mk.shape
    s = SOI_HY
    cot = mk.mean(0)
    xs = np.nonzero(cot > 0.5)[0]
    if len(xs) < 3 * s:
        return None
    x0, x1 = xs.min(), xs.max()
    bw, bh = 1.2 * s, 5 * s
    cx0, cx1 = x0 + 0.2 * (x1 - x0), x1 - 0.2 * (x1 - x0) - bw
    out = []
    for _ in range(200):
        if len(out) >= N_CUA_SO or cx1 <= cx0:
            break
        x, y = rng.uniform(cx0, cx1), rng.uniform(s, H - bh - s)
        if any(x < gx + gw + s and x + bw > gx - s and y < gy + gh + s and y + bh > gy - s for gx, gy, gw, gh in bt):
            continue
        if mk[int(y):int(y + bh), int(x):int(x + bw)].mean() < 0.95:
            continue
        fv = BM.do_vung(g, rgb, (x, y, bw, bh), s)
        if fv:
            out.append({"tep": f, "box": [round(x, 1), round(y, 1), round(bw, 1), round(bh, 1)], "f": fv, "cham": cham(rgb, (x, y, bw, bh), s)})
    return out


def linevue():
    nen, mau = BM.gom_nen(BM._soi())
    out = []
    for (tep, box, fv), r in zip(mau, nen):
        rgb = cv2.cvtColor(cv2.imread(tep), cv2.COLOR_BGR2RGB)
        s = box[3] / 5
        out.append({"tep": tep, "box": [round(v, 1) for v in box], "f": fv, "cham": cham(rgb, box, s), "soi": s})
    return out


def tk(x):
    x = np.asarray([v for v in x if v is not None and np.isfinite(v)], float)
    if not len(x):
        return None
    return {"trung_vi": round(float(np.median(x)), 3), "p10": round(float(np.percentile(x, 10)), 3), "p90": round(float(np.percentile(x, 90)), 3), "n": len(x)}


def auc_bs(p_nhom, n_nhom, rng, B=2000):
    """AUC chấm Hydro vs chấm LineVue, bootstrap theo ẢNH."""
    def a(p, n):
        p, n = np.asarray(p, float), np.asarray(n, float)
        return float((p[:, None] > n[None, :]).mean() + 0.5 * (p[:, None] == n[None, :]).mean())
    P, N = sum(p_nhom, []), sum(n_nhom, [])
    if len(P) < 5 or len(N) < 5:
        return None
    a0 = a(P, N)
    bs = []
    for _ in range(B):
        pp = sum([p_nhom[i] for i in rng.integers(len(p_nhom), size=len(p_nhom))], [])
        nn = sum([n_nhom[i] for i in rng.integers(len(n_nhom), size=len(n_nhom))], [])
        if pp and nn:
            bs.append(a(pp, nn))
    lo, hi = np.percentile(bs, [2.5, 97.5])
    m = max(a0, 1 - a0)
    return {"auc": round(a0, 3), "manh": round(m, 3), "can_duoi": round(float(lo if a0 >= 0.5 else 1 - hi), 3),
            "huong": "Hydro >" if a0 >= 0.5 else "Hydro <", "n_cham": [len(P), len(N)]}


def main():
    rng = np.random.default_rng(SEED)
    khung, box, nhom = chon_khung(rng)
    hy = []
    for i, f in enumerate(khung):
        r = mot_khung_hydro(f, box[f], rng)
        if r:
            hy += r
        if i % 20 == 0:
            print(i, len(hy), flush=True)
    lv = linevue()
    ket = {"n_khung_hydro": len({w["tep"] for w in hy}), "n_cua_so": {"Hydro": len(hy), "LineVue": len(lv)}, "luot_quay_hydro": nhom,
           "T2_S0": {}, "cham_nen": {}, "mau_cham_Hydro_vs_LineVue": {}}
    for ten, W in (("Hydro", hy), ("LineVue", lv)):
        ket["T2_S0"][ten] = {d: tk([w["f"].get(d) for w in W]) for d in DAC_S0}
        C = sum([w["cham"] for w in W], [])
        ket["cham_nen"][ten] = {"so_cham": len(C), "cham_tren_cua_so": tk([len(w["cham"]) for w in W])} | \
                               {d: tk([c[d] for c in C]) for d in ("dt_soi2", "tl", "dL", "da", "db", "C")}
    def theo_anh(W, d):
        g = defaultdict(list)
        for w in W:
            g[w["tep"]] += [c[d] for c in w["cham"]]
        return [v for v in g.values() if v]
    for d in ("dL", "da", "db", "C", "tl", "dt_soi2"):
        ket["mau_cham_Hydro_vs_LineVue"][d] = auc_bs(theo_anh(hy, d), theo_anh(lv, d), rng)
    mau = [d for d in ("da", "db", "C") if ket["mau_cham_Hydro_vs_LineVue"][d]]
    tot = [d for d in mau if ket["mau_cham_Hydro_vs_LineVue"][d]["manh"] >= 0.75 and ket["mau_cham_Hydro_vs_LineVue"][d]["can_duoi"] > 0.65]
    ket["ket_luan_mau"] = "KHÁC MÀU" if tot else ("GIỐNG" if all(ket["mau_cham_Hydro_vs_LineVue"][d]["manh"] < 0.65 for d in mau) else "CHƯA RÕ")
    ket["dac_trung_mau_tach"] = tot
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "ket_qua.json").write_text(json.dumps(ket | {"cua_so_hydro": hy, "cua_so_linevue": lv}, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(ket, ensure_ascii=False, indent=1))
    ve(hy, lv, ket)


def _o(a, tep, box, soi, chamL, transpose):
    im = cv2.imread(str(HY / tep) if transpose else tep)
    if transpose:
        im = np.ascontiguousarray(im.transpose(1, 0, 2))
    rgb = cv2.cvtColor(im, cv2.COLOR_BGR2RGB)
    x, y, w, h = box
    p = int(0.5 * soi)
    X0, Y0 = int(max(0, x - p)), int(max(0, y - p))
    crop = rgb[Y0:int(y + h + p), X0:int(x + w + p)].copy()
    # tô chấm (tính lại mask chấm cho hình)
    g = cv2.cvtColor(crop, cv2.COLOR_RGB2GRAY).astype(np.float32)
    m = np.zeros(g.shape, bool)
    m[int(y - Y0):int(y - Y0 + h), int(x - X0):int(x - X0 + w)] = True
    va = g[~m]
    med = float(np.median(va))
    mad = 1.4826 * float(np.median(np.abs(va - med))) + 1e-6
    lab, n = ndi.label(m & (g < med - 2.5 * mad))
    dt = np.bincount(lab.ravel())
    for j in range(1, n + 1):
        if 4 <= dt[j] <= np.pi * (0.15 * soi) ** 2:
            ys, xs = np.nonzero(lab == j)
            cv2.circle(crop, (int(xs.mean()), int(ys.mean())), max(3, int(0.12 * soi)), (255, 0, 0), 1)
    a.imshow(crop)
    import matplotlib.pyplot as plt
    a.add_patch(plt.Rectangle((x - X0, y - Y0), w, h, fill=False, ec="yellow", lw=1))
    a.set_xticks([]), a.set_yticks([])


def ve(hy, lv, ket):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    FIG.mkdir(parents=True, exist_ok=True)
    rng = np.random.default_rng(SEED)
    H = [hy[i] for i in sorted(rng.permutation(len(hy))[:14])]
    Lw = [lv[i] for i in sorted(rng.permutation(len(lv))[:6])]
    f, ax = plt.subplots(2, 10, figsize=(20, 11))
    for a, w in zip(ax.ravel()[:14], H):
        _o(a, w["tep"], w["box"], SOI_HY, w["cham"], True)
        a.set_title(f"Hydro {Path(w['tep']).stem[:7]}\n{len(w['cham'])} chấm", fontsize=8)
    for a, w in zip(ax.ravel()[14:], Lw):
        _o(a, w["tep"], w["box"], w["soi"], w["cham"], False)
        a.set_title(f"LineVue\n{len(w['cham'])} chấm", fontsize=8)
    f.suptitle("EXP-077 — CỬA SỔ NỀN (vàng, 1,2 × 5 sợi, ngoài box) · vòng đỏ = chấm nền máy đếm · 14 ô Hydro + 6 ô LineVue\n"
               "Andy liếc: đúng là bề mặt lành có chấm (không phải lỗi)?", fontsize=12)
    f.tight_layout()
    f.savefig(FIG / "cua_so_nen.png", dpi=70)
    plt.close(f)
    f, ax = plt.subplots(1, 4, figsize=(18, 4.2))
    for a, d in zip(ax, ("dL", "da", "db", "dt_soi2")):
        for W, c, t in ((hy, "tab:brown", "Hydro"), (lv, "tab:gray", "LineVue")):
            x = np.asarray([ch[d] for w in W for ch in w["cham"]], float)
            a.hist(np.log10(np.maximum(x, 1e-4)) if d == "dt_soi2" else x, bins=30, alpha=0.55, color=c, density=True, label=f"{t} ({len(x)})")
        a.set_title({"dL": "ΔL* (âm = tối)", "da": "Δa* (+ = đỏ)", "db": "Δb* (+ = vàng / nâu)", "dt_soi2": "diện tích chấm (log10 sợi²)"}[d], fontsize=10)
        a.legend(fontsize=8)
    f.suptitle("EXP-077 — CHẤM NỀN Hydro ↔ LineVue (cùng cách đo)", fontsize=12)
    f.tight_layout()
    f.savefig(FIG / "mau_cham.png", dpi=75)
    plt.close(f)


if __name__ == "__main__":
    main()
