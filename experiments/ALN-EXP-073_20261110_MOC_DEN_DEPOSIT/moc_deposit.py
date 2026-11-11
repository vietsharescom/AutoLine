"""ALN-EXP-073 (QĐ 229): MỐC / BỤI ĐEN ↔ DEPOSIT trên MẪU MỚI — kiểm lại ngưỡng T2-S16, đặc trưng tách, tên lớp cảnh báo.

Dương = vết đại diện deposit EXP-067 (khối tối lớn nhất trong box chuyên gia / Andy, gộp theo VẾT — QĐ 227):
        runs/ALN-EXP-067/deposit/ket_qua.json → "vet".
Âm (a) = vết tối RÕ (tỉ lệ tương phản ≥ 0,30) NGOÀI mọi box (box mọi lớp, nới 0,5 sợi), cùng khung EXP-067:
        đọc từ runs/ALN-EXP-067/deposit/px/<key>.json (không đo lại pixel); khung có bóng: bỏ vết chạm ranh giới bóng như EXP-067.
        ≤ 5 vết / khung (seed 20261110), mỗi khung duy nhất 1 lần. Màu: deposit_mau.do trên ảnh đã chuẩn hoá, cửa sổ nới ≥ 1 sợi
        (cùng luật do_vet_box.dac_tinh). Thống kê theo KHUNG (bootstrap theo khung).
        Hai bản âm: (a1) mọi vết ngoài box · (a2) bỏ vết dạng VẠCH (rộng < 0,25 sợi và dài / rộng ≥ 3 — cùng luật khối deposit EXP-067).
Âm (b) = mẫu mốc / bụi cũ kho_ve 18 vết (runs/ALN-EXP-065/deposit_vs_moc.json) — CHỈ SO, không chọn ngưỡng.
Ra: runs/ALN-EXP-073/ket_qua.json · figs/tam_kiem_am.png · figs/deposit_vs_moc_moi.png. CPU, 2 tiến trình, 0 USD, không train.
"""
import json
import sys
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import cv2
import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
E67 = ROOT / "experiments/ALN-EXP-067_20261110_DAC_TINH_VET_TRONG_BOX_CHUYEN_GIA"
E65 = ROOT / "experiments/ALN-EXP-065_20261109_KHAO_SAT_TINH_HUONG_BE_MAT"
sys.path.insert(0, str(E67))
sys.path.insert(0, str(E65))
import deposit_mau as DM  # noqa: E402

V3K = "--khoiv3" in sys.argv  # phiên 35: dương = khối v3 (QĐ 231)
V2 = "--khoiv2" in sys.argv or V3K   # phiên 34: dương = khối vùng pixel (EXP-068 §4c); px vết ngoài box vẫn từ lượt cũ
R67 = ROOT / "runs/ALN-EXP-067/deposit"
HT = "_khoiv3" if V3K else "_khoiv2" if V2 else ""
R67K = ROOT / f"runs/ALN-EXP-067{HT}/deposit"
OUT = ROOT / f"runs/ALN-EXP-073{HT}"
FIG = HERE / (f"figs{HT}" if HT else "figs")
SEED, TL, NOI, N_AM = 20261110, 0.30, 0.5, 5
DT_DEP, RONG_DEP = 0.014, 0.07           # T2-S16 (1)
DTS = ["dien_tich_soi2", "rong_soi", "dai_soi", "tl", "dL", "C_vet", "da", "db"]


def boxes_tat_ca():
    """Box MỌI lớp mỗi khung, cùng toạ độ đo (Hydro đã chuyển vị như EXP-067)."""
    import do_vet_box as D
    out = {}
    for k in D.hydro("deposit", np.random.default_rng(D.SEED)):
        out[("Hydro", k["tep"])] = [[b["box"][1], b["box"][0], b["box"][3], b["box"][2]] for b in k["box_tat_ca"]]
    for k in D.linevue("deposit"):
        out[("LineVue", k["tep"])] = [b["box"] for b in k["box_tat_ca"]]
    return out


def mau(path, x, soi, H, W):
    cx, cy = x[0] + x[2] / 2, x[1] + x[3] / 2
    w2, h2 = max(x[2], soi), max(x[3], soi)
    x0, y0 = int(max(0, cx - w2 / 2)), int(max(0, cy - h2 / 2))
    m = DM.do(path, [x0, y0, int(min(W - x0, w2)), int(min(H - y0, h2))], soi) or {}
    return {k: round(float(m[k]), 2) for k in ("dL", "C_vet", "da", "db") if k in m}


def mot_khung(arg):
    i, kh, boxes = arg
    soi = float(kh["soi"])
    key = Path(kh["anh_do"]).stem
    fpx = R67 / "px" / f"{key}.json"
    if not fpx.exists():
        return {"key": key, "loi": "khong_px"}
    vet = [v for v in json.loads(fpx.read_text(encoding="utf-8"))["vet"] if v["loai"] == "toi" and v["ti_le_tuong_phan"] >= TL]
    im = cv2.imread(kh["anh_do"])
    H, W = im.shape[:2]
    if kh["co_bong"]:   # bỏ vết chạm ranh giới bóng, như mot_khung EXP-067
        import do_vet_box as D
        import deposit_andy1011 as DA
        import quet_nau_do as Q
        mk = Q.mask_sam(kh["tep"])
        im0 = cv2.imread(str(ROOT / "data/raw/linevue" / kh["tep"])) if kh["bo"] == "LineVue" else None
        if mk is not None and im0 is not None:
            _, _, _, _, rg = DA.bong_anh(im0, mk, soi)
            if rg is not None:
                vet = [v for v in vet if not rg[v["x"][1]:v["x"][1] + v["x"][3], v["x"][0]:v["x"][0] + v["x"][2]].any()]
    p = NOI * soi
    ngoai = []
    for v in vet:
        cx, cy = v["tam_xy"]
        if any(x - p <= cx <= x + w + p and y - p <= cy <= y + h + p for x, y, w, h in boxes):
            continue
        w, h = v["x"][2], v["x"][3]
        rong, dai = min(w, h) / soi, max(w, h) / soi
        ngoai.append({"x": v["x"], "dien_tich_soi2": round(v["so_px"] / soi ** 2, 4), "rong_soi": round(rong, 3), "dai_soi": round(dai, 3),
                      "tl": v["ti_le_tuong_phan"], "vach": bool(rong < 0.25 and dai / max(rong, 1e-6) >= 3.0)})
    rng = np.random.default_rng(SEED + i)
    out = {"key": key, "bo": kh["bo"], "tep": kh["tep"], "soi": soi, "anh_do": kh["anh_do"], "n_ngoai": len(ngoai),
           "n_ngoai_vach": sum(v["vach"] for v in ngoai)}
    chon = {}
    for ten, L in (("a1", ngoai), ("a2", [v for v in ngoai if not v["vach"]])):
        idx = rng.permutation(len(L))[:N_AM]
        chon[ten] = [L[j] | mau(kh["anh_do"], L[j]["x"], soi, H, W) for j in sorted(idx)]
    out["am"] = chon
    return out


def auc(p, n):
    p, n = np.asarray(p, float), np.asarray(n, float)
    if len(p) < 3 or len(n) < 3:
        return None
    return float((p[:, None] > n[None, :]).mean() + 0.5 * (p[:, None] == n[None, :]).mean())


def auc_bs(dg, am_theo_khung, d, rng, n=2000):
    """AUC dương (theo vết) vs âm (vết, bootstrap theo khung)."""
    p = [v[d] for v in dg if d in v]
    nk = [[a[d] for a in L if d in a] for L in am_theo_khung]
    nk = [x for x in nk if x]
    if len(p) < 3 or len(nk) < 3:
        return None
    a0 = auc(p, sum(nk, []))
    bs = []
    for _ in range(n):
        ip = rng.integers(len(p), size=len(p))
        ik = rng.integers(len(nk), size=len(nk))
        b = auc([p[j] for j in ip], sum([nk[j] for j in ik], []))
        if b is not None:
            bs.append(b)
    return {"auc": round(a0, 3), "ktc95": [round(float(np.percentile(bs, 2.5)), 3), round(float(np.percentile(bs, 97.5)), 3)],
            "n": [len(p), sum(len(x) for x in nk)]}


def luat_t2s16(v):
    """→ 'deposit' / 'moc' / 'nguoi_xem' theo T2-S16."""
    dt, r = v.get("dien_tich_soi2", 0), v.get("rong_soi", 0)
    if dt < 0.01 or r < 0.07:
        return "moc"
    if 0.01 <= dt <= 0.03:
        if v.get("dL", 0) <= -35 and v.get("C_vet", 99) <= 6:
            return "deposit"
        if v.get("C_vet", 0) >= 10:
            return "moc"
        return "nguoi_xem" if dt < DT_DEP else "deposit"
    return "deposit"


def qua(v):
    return v.get("dien_tich_soi2", 0) >= DT_DEP and v.get("rong_soi", 0) >= RONG_DEP


def tk(x):
    x = np.asarray([a for a in x if a is not None and np.isfinite(a)], float)
    if not len(x):
        return None
    return {"trung_vi": round(float(np.median(x)), 3), "p10": round(float(np.percentile(x, 10)), 3), "p90": round(float(np.percentile(x, 90)), 3), "n": len(x)}


def main():
    k67 = json.loads((R67K / "ket_qua.json").read_text(encoding="utf-8"))
    bx = boxes_tat_ca()
    # mỗi khung duy nhất 1 lần (Hydro: 1 khung có thể thuộc nhiều vết)
    seen, viec = set(), []
    for kh in k67["khung"]:
        kk = (kh["bo"], kh["tep"])
        if kk in seen or kk not in bx:
            continue
        seen.add(kk)
        viec.append((len(viec), kh, bx[kk]))
    print("khung duy nhất:", len(viec), flush=True)
    with ProcessPoolExecutor(max_workers=2) as ex:
        res = list(ex.map(mot_khung, viec, chunksize=4))
    res = [r for r in res if "loi" not in r]
    # dương: vết đại diện deposit EXP-067 (theo vết)
    duong = {b: [dict(v["f"], dien_tich_soi2=v["f"].get("dien_tich_toi_soi2"), tl=v["f"].get("tl_tb"))
                 for v in k67["vet"].values() if v["bo"] == b and v["f"]] for b in ("Hydro", "LineVue")}
    rng = np.random.default_rng(SEED)
    ket = {"khung": len(res), "phan_bo_ngoai_box": {}, "nguong_cu_T2S16": {}, "auc": {}, "mo_ta": {}}
    for b in ("Hydro", "LineVue"):
        R = [r for r in res if r["bo"] == b]
        ket["phan_bo_ngoai_box"][b] = {"khung": len(R), "vet_ngoai_box_trung_vi": tk([r["n_ngoai"] for r in R]),
                                       "ti_le_vach": round(sum(r["n_ngoai_vach"] for r in R) / max(1, sum(r["n_ngoai"] for r in R)), 3)}
        for ten in ("a1", "a2"):
            am = [r["am"][ten] for r in R]
            phang = sum(am, [])
            dg = duong[b]
            ket["nguong_cu_T2S16"][f"{b}|{ten}"] = {
                "deposit_qua": round(float(np.mean([qua(v) for v in dg])), 3) if dg else None,
                "am_qua": round(float(np.mean([qua(v) for v in phang])), 3) if phang else None,
                "luat_day_du_deposit": dict(zip(*np.unique([luat_t2s16(v) for v in dg], return_counts=True))) if dg else {},
                "luat_day_du_am": dict(zip(*np.unique([luat_t2s16(v) for v in phang], return_counts=True))) if phang else {},
                "n": [len(dg), len(phang)]}
            ket["auc"][f"{b}|{ten}"] = {d: auc_bs(dg, am, d, rng) for d in DTS}
            ket["mo_ta"][f"{b}|{ten}"] = {"deposit": {d: tk([v.get(d) for v in dg]) for d in DTS},
                                          "am": {d: tk([v.get(d) for v in phang]) for d in DTS}}
    cu = json.loads((ROOT / "runs/ALN-EXP-065/deposit_vs_moc.json").read_text(encoding="utf-8"))
    ket["mau_cu_kho_ve"] = {"n": [cu["n_deposit_co_vet"], cu["n_moc"]], "auc": cu["auc_deposit_gt_moc"],
                            "nguong_0014": {k: cu["youden"]["dien_tich_soi2"][k] for k in ("deposit_qua", "moc_qua")},
                            "moc_trung_vi": cu["trung_vi"]["moc"]}
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "ket_qua.json").write_text(json.dumps(ket | {"khung_chi_tiet": res}, ensure_ascii=False, indent=1, default=str), encoding="utf-8")
    print(json.dumps(ket, ensure_ascii=False, indent=1, default=str))
    ve(res, duong, cu)


def ve(res, duong, cu):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    FIG.mkdir(parents=True, exist_ok=True)
    # 1. tấm kiểm 20 vết âm (a2) TO nhất
    L = sorted([(a, r) for r in res for a in r["am"]["a2"]], key=lambda t: -t[0]["dien_tich_soi2"])[:20]
    fig, ax = plt.subplots(4, 5, figsize=(17, 14))
    for i, (a, (v, r)) in enumerate(zip(ax.ravel(), L), 1):
        im = cv2.cvtColor(cv2.imread(r["anh_do"]), cv2.COLOR_BGR2RGB)
        s = r["soi"]
        x, y, w, h = v["x"]
        p = int(2.5 * s)
        X0, Y0 = max(0, x - p), max(0, y - p)
        a.imshow(im[Y0:y + h + p, X0:x + w + p])
        a.add_patch(plt.Rectangle((x - X0, y - Y0), w, h, fill=False, ec="red", lw=1.3))
        a.set_title(f"{i}. {r['bo']} {Path(r['tep']).stem[-16:]}\n{v['dien_tich_soi2']:.3f} s² · ΔL {v.get('dL', np.nan):.0f} · C* {v.get('C_vet', np.nan):.0f}", fontsize=8)
        a.set_xticks([]); a.set_yticks([])
    for a in ax.ravel()[len(L):]:
        a.axis("off")
    fig.suptitle("EXP-073 TẤM KIỂM — 20 vết tối rõ NGOÀI mọi box (bỏ vạch), to nhất. Andy ghi SỐ Ô là LỖI THẬT (chuyên gia / Andy chưa vẽ) để loại khỏi nhóm mốc / bụi.", fontsize=11)
    fig.tight_layout()
    fig.savefig(FIG / "tam_kiem_am.png", dpi=75)
    plt.close(fig)
    # 2. phân bố deposit vs âm mới vs mốc cũ
    fig, ax = plt.subplots(2, 4, figsize=(17, 8))
    for col, b in enumerate(("Hydro", "LineVue")):
        am = sum([r["am"]["a2"] for r in res if r["bo"] == b], [])
        for row, (d, lg) in enumerate((("dien_tich_soi2", True), ("rong_soi", False))):
            a = ax[row, col]
            for L, c, t in ((duong[b], "tab:brown", "deposit"), (am, "tab:blue", "vết ngoài box (bỏ vạch)")):
                x = np.asarray([v.get(d, np.nan) for v in L], float)
                x = x[np.isfinite(x)]
                a.hist(np.log10(np.maximum(x, 1e-4)) if lg else x, bins=20, alpha=0.55, color=c, label=f"{t} ({len(x)})", density=True)
            if col == 1:
                xs = [m[d] for m in cu["moc"]]
                a.hist(np.log10(np.maximum(xs, 1e-4)) if lg else xs, bins=10, alpha=0.5, color="tab:gray", label=f"mốc cũ kho_ve ({len(xs)})", density=True)
            ng = DT_DEP if d == "dien_tich_soi2" else RONG_DEP
            a.axvline(np.log10(ng) if lg else ng, ls=":", color="k")
            a.set_title(f"{b} — {d}{' (log10)' if lg else ''}", fontsize=9)
            a.legend(fontsize=7)
        for row, d in enumerate(("dL", "C_vet")):
            a = ax[row, 2 + col]
            for L, c, t in ((duong[b], "tab:brown", "deposit"), (am, "tab:blue", "ngoài box")):
                x = np.asarray([v.get(d, np.nan) for v in L], float)
                x = x[np.isfinite(x)]
                a.hist(x, bins=20, alpha=0.55, color=c, label=f"{t} ({len(x)})", density=True)
            a.set_title(f"{b} — {d}", fontsize=9)
            a.legend(fontsize=7)
    fig.suptitle("EXP-073 — deposit (vết đại diện EXP-067) ↔ vết tối rõ ngoài box (mẫu mới) · vạch chấm = ngưỡng T2-S16 (0,014 sợi² · rộng 0,07 sợi)", fontsize=11)
    fig.tight_layout()
    fig.savefig(FIG / "deposit_vs_moc_moi.png", dpi=80)
    plt.close(fig)


if __name__ == "__main__":
    main()
