"""ALN-EXP-075 (QĐ 229) — welded (kim loại CHẢY, QĐ 220) ↔ deposit overheat / khối thô: đặc trưng tách thay T2-S17 chỉ dùng phá vân.

QĐ 227: DÙNG LẠI khối + 18 đặc tính đã đo ở EXP-067 (deposit) / EXP-069 (welded) — runs/ALN-EXP-067/<lop>/ket_qua.json.
Chỉ đo THÊM 4 đặc trưng trên khung khối nới ≥ 1 sợi (cùng luật do_vet_box.dac_tinh), trên ảnh đã chuẩn hoá (anh_do):
  sang_kl   — tỉ lệ pixel PHẢN XẠ SÁNG trong khung (L > p90 vành 0,5 sợi) — kim loại chảy bóng / xám sáng
  so_manh   — số mảnh tối (g < trung vị vành − 2,5 MAD, ≥ 4 px) / sợi² — cặn rời rạc vs khối liền
  khoi_lon  — mảnh tối lớn nhất / diện tích khung — độ liền khối
  mat_khe   — mật độ điểm khe / hàng TRONG khung ÷ cùng hàng NGOÀI khung (trong mask) — sợi dính liền (chảy) → khe mất → < 1
(Màu C* / Δa* / Δb* đã có sẵn.) Thống kê theo VẾT (trung vị khung). AUC welded ↔ deposit (Hydro), bootstrap theo vết 2.000.
Luật 2 điều kiện: coh ≤ 0,79 VÀ đặc trưng tốt nhất (Youden, chỉ mô tả) → ca nhầm. Ca khó Andy1011 inspection_22 f00081435…636
(5 frame, 1 vết khối thô deposit) đo cùng hàm trên vết tối rõ lớn nhất. LineVue chỉ mô tả. CPU, ≤ 2 tiến trình, 0 USD.
Ra: runs/ALN-EXP-075/ket_qua.json · figs/*.png
"""
import csv
import json
import sys
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import cv2
import numpy as np
from scipy import ndimage as ndi

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
E65 = ROOT / "experiments/ALN-EXP-065_20261109_KHAO_SAT_TINH_HUONG_BE_MAT"
E67 = ROOT / "experiments/ALN-EXP-067_20261110_DAC_TINH_VET_TRONG_BOX_CHUYEN_GIA"
E70 = ROOT / "experiments/ALN-EXP-070_20261110_LOP_HINH_DANG"
for p in (E65, E67, E70, ROOT / "src", ROOT / "docs/records/references/ALN-REF-018"):
    sys.path.insert(0, str(p))
V2 = "--khoiv2" in sys.argv   # phiên 34: khối vùng pixel (EXP-068 §4c)
V3K = "--khoiv3" in sys.argv  # phiên 35: khối v3 (lan viền + cắt đúng box, QĐ 231)
HT = "_khoiv3" if V3K else "_khoiv2" if V2 else ""
OUT = ROOT / f"runs/ALN-EXP-075{HT}"
FIG = HERE / (f"figs{HT}" if HT else "figs")
SEED, COH = 20261110, 0.79
CA_KHO = ["f00081435", "f00081495", "f00081546", "f00081597", "f00081636"]   # inspection_22
CU = ["coh", "canh", "do_nham", "dL", "bong_min", "chenh_sang", "C_vet", "da", "db", "bao_hoa", "do_sang_noi", "do_toi_lom",
      "khoi_toi", "dien_tich_toi_soi2", "rong_soi", "dai_soi"]
MOI = ["sang_kl", "so_manh", "khoi_lon", "mat_khe"]


def khung_noi(x, soi, H, W):
    cx, cy = x[0] + x[2] / 2, x[1] + x[3] / 2
    w2, h2 = max(x[2], soi), max(x[3], soi)
    x0, y0 = int(max(0, cx - w2 / 2)), int(max(0, cy - h2 / 2))
    return [x0, y0, int(min(W - x0, w2)), int(min(H - y0, h2))]


def mask_cua(bo, tep, shape):
    import quet_nau_do as Q
    import do_vet_box as D
    if bo == "Hydro":
        im = cv2.imread(str(D.HY / tep))
        m = D.mask_hydro(im)
        return None if m is None else np.ascontiguousarray(m.T)
    m = Q.mask_sam(tep)
    return m


def dac_moi(G, L, mk, x, soi, kh_diem):
    H, W = G.shape
    x0, y0, w, h = khung_noi(x, soi, H, W)
    p = int(0.5 * soi)
    X0, Y0, X1, Y1 = max(0, x0 - p), max(0, y0 - p), min(W, x0 + w + p), min(H, y0 + h + p)
    trong = np.zeros((H, W), bool)
    trong[y0:y0 + h, x0:x0 + w] = True
    vanh = np.zeros((H, W), bool)
    vanh[Y0:Y1, X0:X1] = True
    vanh &= ~trong
    if mk is not None:
        vanh &= mk
    if trong.sum() < 30 or vanh.sum() < 30:
        return None
    f = {"sang_kl": float((L[trong] > np.percentile(L[vanh], 90)).mean())}
    gv = G[vanh]
    med, mad = float(np.median(gv)), 1.4826 * float(np.median(np.abs(gv - np.median(gv)))) + 1e-6
    toi = trong & (G < med - 2.5 * mad)
    lab, n = ndi.label(toi)
    dt = np.bincount(lab.ravel())[1:] if n else np.array([])
    dt = dt[dt >= 4]
    f["so_manh"] = float(len(dt) / (trong.sum() / soi ** 2))
    f["khoi_lon"] = float(dt.max() / trong.sum()) if len(dt) else 0.0
    if kh_diem is not None and len(kh_diem):
        ys = np.arange(y0, y0 + h)
        d = kh_diem
        sel = np.isin(d[:, 0], ys)
        dr = d[sel]
        tr = ((dr[:, 1] >= x0) & (dr[:, 1] < x0 + w)).sum()
        ng = len(dr) - tr
        wid_mk = (mk[y0:y0 + h].sum() if mk is not None else W * h)
        w_tr = (mk[y0:y0 + h, x0:x0 + w].sum() if mk is not None else w * h)
        w_ng = max(1, wid_mk - w_tr)
        f["mat_khe"] = float((tr / max(1, w_tr)) / max(1e-6, ng / w_ng)) if ng > 0 else np.nan
    else:
        f["mat_khe"] = np.nan
    return f


def mot_khung(arg):
    bo, tep, anh_do, soi, boxes = arg
    import hinh_hoc_khe as HK
    im = cv2.imread(anh_do)
    if im is None:
        return []
    G = im.astype(np.float32).mean(2)
    L = cv2.cvtColor(im, cv2.COLOR_BGR2LAB)[..., 0].astype(np.float32)
    mk = mask_cua(bo, tep, G.shape)
    if mk is not None and mk.shape != G.shape:
        mk = None
    kh = HK.do_khe(G, mk, soi) if mk is not None else None
    out = []
    for b in boxes:
        f = dac_moi(G, L, mk, b["khoi"], soi, kh["diem"] if kh else None)
        if f:
            out.append({"vet": b["vet"], "vet_box": b.get("vet_box"), "f": f})
    return out


def auc(p, n):
    p, n = np.asarray(p, float), np.asarray(n, float)
    p, n = p[np.isfinite(p)], n[np.isfinite(n)]
    if len(p) < 3 or len(n) < 3:
        return None
    return float((p[:, None] > n[None, :]).mean() + 0.5 * (p[:, None] == n[None, :]).mean())


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    FIG.mkdir(parents=True, exist_ok=True)
    nhom = {}
    for x in csv.DictReader(open(E65 / "nhom_andy_v2_20261110.csv", encoding="utf-8")):
        nhom[f"LV:{x['id']}"] = "overheat" if (x["nhom_andy"] == "deposit" and x["nhom_andy_v1"] == "welded_strand") else x["nhom_andy"]
    data, viec = {}, []
    for lop, ten in (("deposit", "deposit"), ("welded_strand", "welded")):
        k = json.loads((ROOT / f"runs/ALN-EXP-067{HT}/{lop}/ket_qua.json").read_text(encoding="utf-8"))
        data[ten] = k
        for kh in k["khung"]:
            bx = [b for b in kh["box"] if b.get("khoi")]
            if bx:
                viec.append((ten, (kh["bo"], kh["tep"], kh["anh_do"], kh["soi"], bx)))
    # EDA (QĐ 227)
    eda = {}
    for ten, k in data.items():
        for bo in ("Hydro", "LineVue"):
            V = [v for v in k["vet"].values() if v["bo"] == bo]
            eda[f"{ten}|{bo}"] = {"vet": len(V), "vet_co_khoi": sum(1 for v in V if v["f"]),
                                  "khung": sum(1 for kh in k["khung"] if kh["bo"] == bo)}
    lv_dep = [b for kh in data["deposit"]["khung"] if kh["bo"] == "LineVue" for b in kh["box"]]
    eda["deposit|LineVue|overheat_box"] = sum(1 for b in lv_dep if nhom.get(b.get("vet_box", b["vet"])) == "overheat")
    eda["deposit|LineVue|goc_box"] = sum(1 for b in lv_dep if nhom.get(b.get("vet_box", b["vet"])) == "deposit")
    (OUT / "eda.json").write_text(json.dumps(eda, ensure_ascii=False, indent=1), encoding="utf-8")
    print("EDA", json.dumps(eda, ensure_ascii=False), flush=True)
    # đo 4 đặc trưng mới (≤ 2 tiến trình)
    with ProcessPoolExecutor(max_workers=2) as ex:
        res = list(ex.map(mot_khung, [a for _, a in viec], chunksize=2))
    moi = defaultdict(lambda: defaultdict(list))
    for (ten, _), R in zip(viec, res):
        for r in R:
            for d, v in r["f"].items():
                moi[(ten, r["vet"])][d].append(v)
            if r.get("vet_box"):
                moi[(ten, r["vet"])]["_box"].append(r["vet_box"])
    # gộp theo vết
    vet = []
    for ten, k in data.items():
        for vid, v in k["vet"].items():
            if not v["f"]:
                continue
            m = moi.get((ten, vid), {})
            f = dict(v["f"]) | {d: float(np.nanmedian(m[d])) if m.get(d) and np.isfinite(m[d]).any() else np.nan for d in MOI}
            nh = None
            if v["bo"] == "LineVue" and ten == "deposit":
                tags = {nhom.get(b) for b in m.get("_box", [])}
                nh = "overheat" if "overheat" in tags and "deposit" not in tags else ("goc" if "overheat" not in tags else "tron")
            vet.append({"lop": ten, "bo": v["bo"], "vet": vid, "muc": v["muc"], "nhom_lv": nh, "f": f})
    # ca khó Andy1011 (1 vết, 5 frame)
    import do_vet_box as D
    import quet_nau_do as Q
    import hinh_hoc_khe as HK
    D.OUT_TMP = OUT
    rows = json.loads((ROOT / "runs/ALN-EXP-065/deposit_andy1011.json").read_text(encoding="utf-8"))["anh"]
    ca = []
    for r in rows:
        if "inspection_22" in r["anh"] and any(c in r["anh"] for c in CA_KHO) and r["lon"]:
            im = cv2.imread(r["anh_do"])
            soi = r["soi_px"]
            x = r["lon"]["x"]
            f = D.dac_tinh(im, x, soi, path=r["anh_do"])
            G = im.astype(np.float32).mean(2)
            L = cv2.cvtColor(im, cv2.COLOR_BGR2LAB)[..., 0].astype(np.float32)
            mk = Q.mask_sam(r["anh"])
            kh = HK.do_khe(G, mk, soi) if mk is not None else None
            f |= dac_moi(G, L, mk, x, soi, kh["diem"] if kh else None) or {}
            f |= {"dien_tich_toi_soi2": r["lon"]["dien_tich_soi2"], "rong_soi": r["lon"]["rong_soi"], "dai_soi": r["lon"]["dai_soi"]}
            ca.append({"anh": r["anh"], "f": f})
    # AUC welded ↔ deposit Hydro
    rng = np.random.default_rng(SEED)
    W = [v for v in vet if v["lop"] == "welded" and v["bo"] == "Hydro"]
    Dp = [v for v in vet if v["lop"] == "deposit" and v["bo"] == "Hydro"]
    bang = {}
    for d in CU + MOI:
        p = [v["f"].get(d, np.nan) for v in W]
        n = [v["f"].get(d, np.nan) for v in Dp]
        a = auc(p, n)
        if a is None:
            continue
        bs = []
        for _ in range(2000):
            i = rng.integers(len(W), size=len(W))
            j = rng.integers(len(Dp), size=len(Dp))
            b = auc([p[t] for t in i], [n[t] for t in j])
            if b is not None:
                bs.append(b)
        lo, hi = float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5))
        ch = 1 if a >= 0.5 else -1
        bang[d] = {"auc": round(a, 3), "ktc95": [round(lo, 3), round(hi, 3)], "chieu": "welded >" if ch > 0 else "welded <",
                   "manh": round(a if ch > 0 else 1 - a, 3), "can_duoi": round(lo if ch > 0 else 1 - hi, 3),
                   "trung_vi_welded": round(float(np.nanmedian(p)), 3), "trung_vi_deposit": round(float(np.nanmedian(n)), 3),
                   "moi": d in MOI}
    tot = sorted([d for d in bang if d != "coh"], key=lambda d: -bang[d]["manh"])
    best = tot[0]
    # ngưỡng Youden (mô tả) cho đặc trưng tốt nhất
    ch = 1 if bang[best]["auc"] >= 0.5 else -1
    pv = np.array([v["f"].get(best, np.nan) for v in W]) * ch
    nv = np.array([v["f"].get(best, np.nan) for v in Dp]) * ch
    tt = np.unique(np.r_[pv[np.isfinite(pv)], nv[np.isfinite(nv)]])
    J = [((pv >= t).mean() - (nv >= t).mean(), t) for t in tt]
    jbest, tbest = max(J)
    nguong = float(tbest * ch)

    def la_welded(f, chi_coh=False):
        c = f.get("coh", np.nan) <= COH
        if chi_coh:
            return bool(c)
        v = f.get(best, np.nan)
        return bool(c and np.isfinite(v) and (v * ch >= tbest))

    def bang_nham(L):
        return {"chi_coh": int(sum(la_welded(v["f"], True) for v in L)), "luat_2dk": int(sum(la_welded(v["f"]) for v in L)), "n": len(L)}
    luat = {"dac_trung_tot": best, "nguong_mo_ta": round(nguong, 4), "chieu": bang[best]["chieu"], "J": round(float(jbest), 3),
            "Hydro_welded": bang_nham(W), "Hydro_deposit": bang_nham(Dp),
            "LV_welded": bang_nham([v for v in vet if v["lop"] == "welded" and v["bo"] == "LineVue"]),
            "LV_deposit_goc": bang_nham([v for v in vet if v["lop"] == "deposit" and v["bo"] == "LineVue" and v["nhom_lv"] == "goc"]),
            "LV_deposit_overheat": bang_nham([v for v in vet if v["lop"] == "deposit" and v["bo"] == "LineVue" and v["nhom_lv"] == "overheat"]),
            "LV_deposit_tron": bang_nham([v for v in vet if v["lop"] == "deposit" and v["bo"] == "LineVue" and v["nhom_lv"] == "tron"]),
            "ca_kho_khoi_tho": [{"anh": c["anh"][-45:], "coh": round(c["f"].get("coh", np.nan), 3),
                                 best: round(c["f"].get(best, np.nan), 4), "chi_coh_welded": la_welded(c["f"], True),
                                 "luat_2dk_welded": la_welded(c["f"])} for c in ca]}
    lv_mo_ta = {}
    for nhan, L in (("welded", [v for v in vet if v["lop"] == "welded" and v["bo"] == "LineVue"]),
                    ("deposit_goc", [v for v in vet if v["lop"] == "deposit" and v["bo"] == "LineVue" and v["nhom_lv"] == "goc"]),
                    ("deposit_overheat", [v for v in vet if v["lop"] == "deposit" and v["bo"] == "LineVue" and v["nhom_lv"] == "overheat"])):
        lv_mo_ta[nhan] = {"n": len(L)} | {d: round(float(np.nanmedian([v["f"].get(d, np.nan) for v in L])), 3) if L else None
                                         for d in ["coh", best, "sang_kl", "khoi_lon", "mat_khe", "dL", "bong_min"]}
    ket = {"eda": eda, "n_vet": {"Hydro_welded": len(W), "Hydro_deposit": len(Dp)}, "auc_welded_deposit_hydro": bang,
           "xep_hang": tot[:8], "luat": luat, "linevue_mo_ta": lv_mo_ta}
    (OUT / "ket_qua.json").write_text(json.dumps(ket | {"vet": vet, "ca_kho": ca}, ensure_ascii=False, indent=1, default=float), encoding="utf-8")
    print(json.dumps(ket, ensure_ascii=False, indent=1, default=float))
    ve(W, Dp, vet, ca, bang, best, nguong)


def ve(W, Dp, vet, ca, bang, best, nguong):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    ds = sorted(bang, key=lambda d: -bang[d]["manh"])
    fig, ax = plt.subplots(figsize=(10, 5.5))
    y = np.arange(len(ds))
    m = [bang[d]["manh"] for d in ds]
    lo = [bang[d]["can_duoi"] for d in ds]
    ax.barh(y, m, color=["tab:red" if bang[d]["moi"] else "tab:gray" for d in ds])
    ax.scatter(lo, y, color="k", s=12, zorder=3, label="cận dưới KTC 95 %")
    ax.axvline(0.75, ls=":", color="k")
    ax.axvline(0.65, ls=":", color="gray")
    ax.set_yticks(y)
    ax.set_yticklabels([f"{d} ({bang[d]['chieu']})" for d in ds], fontsize=8)
    ax.invert_yaxis()
    ax.set_xlim(0.4, 1.0)
    ax.set_xlabel("độ tách welded ↔ deposit (AUC quy về ≥ 0,5)")
    ax.set_title(f"EXP-075 Hydro welded ({len(W)}) ↔ deposit ({len(Dp)}) — đỏ = đặc trưng MỚI · vạch 0,75 / 0,65 = ngưỡng tiêu chí", fontsize=9)
    ax.legend(fontsize=8)
    fig.tight_layout()
    fig.savefig(FIG / "auc_welded_deposit.png", dpi=90)
    plt.close(fig)
    fig, ax = plt.subplots(figsize=(8, 6))
    for L, c, t in ((Dp, "tab:brown", "deposit Hydro"), (W, "tab:blue", "welded Hydro"),
                    ([v for v in vet if v["bo"] == "LineVue" and v["lop"] == "welded"], "navy", "welded LineVue"),
                    ([v for v in vet if v["bo"] == "LineVue" and v["lop"] == "deposit"], "orange", "deposit LineVue")):
        ax.scatter([v["f"].get("coh", np.nan) for v in L], [v["f"].get(best, np.nan) for v in L], color=c, s=28, alpha=0.7, label=f"{t} ({len(L)})")
    ax.scatter([c["f"].get("coh", np.nan) for c in ca], [c["f"].get(best, np.nan) for c in ca], marker="*", s=180, color="red",
               label="ca khó khối thô Andy1011 (5 frame)")
    ax.axvline(COH, ls=":", color="k")
    ax.axhline(nguong, ls=":", color="gray")
    ax.set_xlabel("coh (≤ 0,79 = phá vân, T2-S17)")
    ax.set_ylabel(best)
    ax.set_title(f"Luật 2 điều kiện: coh ≤ 0,79 VÀ {best} {bang[best]['chieu'].replace('welded ', '')} {nguong:.3g} (mô tả)", fontsize=9)
    ax.legend(fontsize=7)
    fig.tight_layout()
    fig.savefig(FIG / "luat_2_dieu_kien.png", dpi=90)
    plt.close(fig)


if __name__ == "__main__":
    main()
