"""ALN-224 / 229 — phân tích bộ Andy1011 (Andy tự phân loại toàn LineVue) sau do_andy1011.py.

Câu hỏi:
 1. DEPOSIT (354): quy tắc T2-S16 (vết tối rõ ≥ 0,30 + diện tích ≥ 0,014 sợi²) bắt được bao nhiêu % ảnh deposit?
 2. SHADOW (389, không lỗi): quy tắc T2-S16 báo nhầm deposit bao nhiêu %? Vết "deposit" báo nhầm trong shadow khác deposit thật ở đâu?
    Đặc trưng thêm cho mỗi vết tối rõ lớn nhất: PHỦ NGANG = bề rộng vết / bề rộng dải cáp tại hàng tâm vết (shadow phủ ngang cả cáp,
    deposit cục bộ) · màu Δb* (bóng nắng ngả xanh) · ΔL* · độ màu C*.
 3. DISCOLORATION (40): sàng lọc nâu đỏ (Δb* ≥ 10, Δa* ≥ 2) bắt bao nhiêu %, báo nhầm ở deposit / shadow bao nhiêu %?
 4. Spaced (2): chỉ mô tả.
Ngưỡng mới CHỈ chọn trên ảnh KHÔNG để dành (bỏ E3 · Q4 · _09 · _14); số trên ảnh để dành báo riêng.
Ra: runs/ALN-EXP-065/andy1011_phan_tich.json + figs/andy1011/*.png. CPU, 0 USD.
"""
import json
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np

EXP = Path(__file__).resolve().parent
ROOT = EXP.parents[1]
sys.path.insert(0, str(EXP))
import quet_nau_do as Q  # noqa: E402

D = ROOT / "runs/ALN-EXP-065/andy1011"
FIG = EXP / "figs/andy1011"
TL, DT_DEP, RONG_DEP = 0.30, 0.014, 0.07


def nhom_chinh(ns):
    for k in ("space strand", "Discloration", "Deposit"):
        if k in ns:
            return k
    return "Shadow"


def phu_ngang(v, mk):
    x, y, w, h = v["x"]
    cy = min(mk.shape[0] - 1, y + h // 2)
    rong_cap = mk[cy].sum()
    return w / max(1, rong_cap)


def auc(p, n):
    p, n = np.asarray(p, float), np.asarray(n, float)
    if not len(p) or not len(n):
        return None
    return round(float(((p[:, None] > n[None, :]).mean() + 0.5 * (p[:, None] == n[None, :]).mean())), 3)


def youden(p, n, chieu):
    p, n = np.asarray(p, float) * chieu, np.asarray(n, float) * chieu
    best = (None, -1.0)
    for t in np.unique(np.r_[p, n]):
        j = (p >= t).mean() - (n >= t).mean()
        if j > best[1]:
            best = (float(t * chieu), float(j))
    return best


def main():
    rows = []
    for f in sorted(D.glob("*.json")):
        r = json.loads(f.read_text(encoding="utf-8"))
        if "vet" not in r:
            continue
        r["chinh"] = nhom_chinh(r["nhom"])
        mk = Q.mask_sam(r["anh"])
        ro = [v for v in r["vet"] if v["loai"] == "toi" and v["tl"] >= TL]
        for v in ro:
            v["phu_ngang"] = round(phu_ngang(v, mk), 3)
        dep = [v for v in ro if v["dien_tich_soi2"] >= DT_DEP and v["rong_soi"] >= RONG_DEP]
        lon = max(ro, key=lambda v: v["dien_tich_soi2"]) if ro else None
        nd = r.get("nau_do") or {}
        rows.append({"anh": r["anh"], "nhom": r["nhom"], "chinh": r["chinh"], "video": r["video"], "de_danh": r["de_danh"],
                     "so_vet_ro": len(ro), "T2S16_deposit": len(dep) > 0, "lon": lon,
                     "nau_do_chat": any(u["db"] >= 10 and u["da"] >= 2 for u in nd.get("ung_vien", []))})
    ket = {"n": defaultdict(int), "ti_le": {}}
    for r in rows:
        ket["n"][r["chinh"] + ("|de_danh" if r["de_danh"] else "")] += 1
    for nh in ("Deposit", "Shadow", "Discloration", "space strand"):
        for dd in (False, True):
            L = [r for r in rows if r["chinh"] == nh and r["de_danh"] == dd]
            if L:
                ket["ti_le"][f"{nh}|{'de_danh' if dd else 'dung'}"] = {
                    "n": len(L), "T2S16_bao_deposit": round(np.mean([r["T2S16_deposit"] for r in L]), 3),
                    "nau_do_chat": round(np.mean([r["nau_do_chat"] for r in L]), 3),
                    "co_vet_ro": round(np.mean([r["so_vet_ro"] > 0 for r in L]), 3)}
    # đặc trưng vết lớn nhất: deposit thật (ảnh Deposit) vs vết lớn trong Shadow — chỉ ảnh KHÔNG để dành, chỉ vết ≥ 0,014 sợi²
    def vets(nh):
        return [r["lon"] for r in rows if r["chinh"] == nh and not r["de_danh"] and r["lon"] and r["lon"]["dien_tich_soi2"] >= DT_DEP]
    vd, vs = vets("Deposit"), vets("Shadow")
    DTS = ["phu_ngang", "dien_tich_soi2", "rong_soi", "dai_soi", "tl", "z", "mep_soi", "dL", "C_vet", "da", "db"]
    ket["deposit_vs_shadow"] = {"n": [len(vd), len(vs)], "trung_vi": {
        "deposit": {d: round(float(np.nanmedian([v.get(d, np.nan) for v in vd])), 3) for d in DTS},
        "shadow": {d: round(float(np.nanmedian([v.get(d, np.nan) for v in vs])), 3) for d in DTS}},
        "auc_deposit_gt_shadow": {d: auc([v[d] for v in vd if d in v], [v[d] for v in vs if d in v]) for d in DTS}}
    ng = {}
    for d in ("phu_ngang", "db", "dL", "C_vet"):
        a = ket["deposit_vs_shadow"]["auc_deposit_gt_shadow"].get(d)
        if a is None:
            continue
        ch = 1 if a >= 0.5 else -1
        t, j = youden([v[d] for v in vd if d in v], [v[d] for v in vs if d in v], ch)
        ng[d] = {"auc": a, "nguong": round(t, 3), "chieu": "deposit ≥" if ch > 0 else "deposit ≤", "J": round(j, 3)}
    ket["nguong_tach_shadow"] = ng
    (ROOT / "runs/ALN-EXP-065/andy1011_phan_tich.json").write_text(json.dumps(ket | {"anh": rows}, ensure_ascii=False, indent=1, default=str), encoding="utf-8")
    print(json.dumps({k: v for k, v in ket.items()}, ensure_ascii=False, indent=1, default=str))
    ve(vd, vs, ng)


def ve(vd, vs, ng):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    FIG.mkdir(parents=True, exist_ok=True)
    fig, ax = plt.subplots(1, 2, figsize=(13, 5.5))
    for L, c, t in ((vd, "tab:brown", f"deposit (Andy) ({len(vd)})"), (vs, "tab:blue", f"shadow (Andy) ({len(vs)})")):
        ax[0].scatter([v["phu_ngang"] for v in L], [v["dien_tich_soi2"] for v in L], color=c, alpha=0.6, s=22, label=t)
        ax[1].scatter([v.get("db", np.nan) for v in L], [v.get("dL", np.nan) for v in L], color=c, alpha=0.6, s=22, label=t)
    if "phu_ngang" in ng:
        ax[0].axvline(ng["phu_ngang"]["nguong"], ls=":", color="k")
    ax[0].set_yscale("log"); ax[0].set_xlabel("phủ ngang = rộng vết / rộng dải cáp"); ax[0].set_ylabel("diện tích vết (sợi², log)")
    ax[0].set_title("Vết tối rõ LỚN NHẤT mỗi ảnh (≥ 0,014 sợi², ảnh không để dành)", fontsize=9)
    ax[1].set_xlabel("Δb* vùng tối so nền (− xanh · + vàng / nâu)"); ax[1].set_ylabel("ΔL* (càng âm càng tối)")
    ax[1].set_title("Màu vết lớn nhất", fontsize=9)
    for a in ax:
        a.legend(fontsize=8)
    fig.suptitle("Andy1011 — deposit (Andy) vs shadow (Andy): vết mà quy tắc T2-S16 coi là deposit", fontsize=11)
    fig.tight_layout()
    fig.savefig(FIG / "deposit_vs_shadow.png", dpi=100)


if __name__ == "__main__":
    main()
