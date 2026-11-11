"""ALN-EXP-072 (QĐ 230 — Andy: vùng scratch dày đặc "cực quan trọng", làm cả LineVue + Hydro): mật độ vết, khoảng cách, hướng,
phủ ngang trong box long scratch (+ gouge, QĐ 213) → ngưỡng "dày đặc" ↔ "vết rời" (chỉ mô tả, Andy quyết quy ước box vùng QĐ 174).

QĐ 227: KHÔNG đo pixel lại — đọc số đo pixel v3 cả dải đã có (EXP-069 `do_vet_box.py --lop "long scratch"` → runs/ALN-EXP-067/
long_scratch/px/<key>.json; hoặc kho cũ: runs/ALN-EXP-067/*/px · runs/ALN-EXP-065/andy1011/px · deposit_andy1011/px). Khung chưa
có số đo → ghi "chua_do", bỏ qua (chạy lại sau khi EXP-069 xong).

Nhãn vùng / rời ĐỘC LẬP với số đo (README §2 bước 3): tên GPT cột `ten_gpt` — số nhiều ("…scratches", "…gouges", "scraped strands")
= VÙNG; số ít ("long scratch", "gouge", "nick", "scrape", "dent" …) = RỜI; danh động từ / chung chung ("scraping", "gouging",
"strand damage", trống …) = KHÔNG RÕ (loại khỏi AUC).
Đặc trưng mỗi box (nới 0,25 sợi), vết rõ = tỉ lệ tương phản ≥ 0,30 (QĐ 217); vết TỐI là chính, vết SÁNG ghi riêng (V0, ALN-228):
  mat_do      = số vết rõ / (diện tích box ∩ mask, sợi²)
  phu_dt      = tổng pixel vết / pixel box ∩ mask
  kc_nn       = trung vị khoảng cách tâm–tâm tới vết gần nhất (sợi) — < 2 vết → NaN
  huong_tb    = trung vị |góc trục dài khung vết so trục cáp| (độ; 0 = dọc cáp) — khung vết [w, h] → atan2(w, h)
  phan_tan    = 1 − R của góc nhân đôi (dữ liệu trục, 0 = cùng hướng · 1 = tản mát) — < 2 vết → NaN
  phu_ngang   = số "làn sợi" khác nhau có vết (floor((cx − x_box) / sợi)) / (bề rộng box / sợi)
Ra: runs/ALN-EXP-072/eda.json · ket_qua.json · figs/tam_kiem_sat_nguong.png + .csv · figs/phan_bo.png. CPU, 0 USD.
"""
import argparse
import ast
import csv
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
E65 = ROOT / "experiments/ALN-EXP-065_20261109_KHAO_SAT_TINH_HUONG_BE_MAT"
E67 = ROOT / "experiments/ALN-EXP-067_20261110_DAC_TINH_VET_TRONG_BOX_CHUYEN_GIA"
OUT = ROOT / "runs/ALN-EXP-072"
FIG = HERE / "figs"
SEED, TL, NOI, GAP = 20261110, 0.30, 0.25, 30
DT = ["mat_do", "phu_dt", "kc_nn", "huong_tb", "phan_tan", "phu_ngang"]

VUNG = re.compile(r"(scratches|gouges|scrapes|strands|multiple|several|cluster)\b", re.I)
ROI = re.compile(r"\b(scratch|gouge|nick|scrape|dent|abrasion|strand gouge|scoring)\s*$", re.I)


def nhan(ten):
    t = (ten or "").strip()
    if not t:
        return "khong_ro"
    if VUNG.search(t):
        return "vung"
    if ROI.search(t):
        return "roi"
    return "khong_ro"


# ---------------------------------------------------------------- hàm đặc trưng (có test)
def dac_trung_box(vet, box, soi, dien_tich_px):
    """vet: list {tam_xy, x [x, y, w, h], so_px, ti_le_tuong_phan}; box [x, y, w, h] (đã nới); dien_tich_px = pixel box ∩ mask."""
    x0, y0, w, h = box
    v = [u for u in vet if x0 <= u["tam_xy"][0] <= x0 + w and y0 <= u["tam_xy"][1] <= y0 + h]
    dt_soi2 = max(dien_tich_px, 1) / soi ** 2
    f = {"so_vet": len(v), "mat_do": len(v) / dt_soi2, "phu_dt": sum(u["so_px"] for u in v) / max(dien_tich_px, 1)}
    if len(v) >= 2:
        c = np.array([u["tam_xy"] for u in v], float)
        d = np.sqrt(((c[:, None] - c[None]) ** 2).sum(-1))
        np.fill_diagonal(d, np.inf)
        f["kc_nn"] = float(np.median(d.min(1)) / soi)
    else:
        f["kc_nn"] = np.nan
    if v:
        g = np.array([np.arctan2(u["x"][2], u["x"][3]) for u in v])     # 0 = dọc cáp (h ≫ w)
        f["huong_tb"] = float(np.degrees(np.median(np.abs(g))))
        f["phan_tan"] = float(1 - abs(np.mean(np.exp(2j * g)))) if len(v) >= 2 else np.nan
        lan = {int((u["tam_xy"][0] - x0) // soi) for u in v}
        f["phu_ngang"] = len(lan) / max(w / soi, 1.0)
    else:
        f.update(huong_tb=np.nan, phan_tan=np.nan, phu_ngang=0.0)
    return f


def auc(p, n):
    p, n = np.asarray(p, float), np.asarray(n, float)
    p, n = p[np.isfinite(p)], n[np.isfinite(n)]
    if len(p) < 3 or len(n) < 3:
        return None
    return float((p[:, None] > n[None, :]).mean() + 0.5 * (p[:, None] == n[None, :]).mean())


def youden(p, n, chieu):
    p, n = np.asarray(p, float), np.asarray(n, float)
    p, n = p[np.isfinite(p)] * chieu, n[np.isfinite(n)] * chieu
    best = (np.nan, -1.0)
    for t in np.unique(np.r_[p, n]):
        j = (p >= t).mean() - (n >= t).mean()
        if j > best[1]:
            best = (float(t * chieu), float(j))
    return best


# ---------------------------------------------------------------- dữ liệu
def tim_px(key, stem, co_px_cu=True):
    ung = list((ROOT / "runs/ALN-EXP-067").glob(f"*/px/{key}.json"))
    if co_px_cu:
        ung += [ROOT / "runs/ALN-EXP-065/andy1011/px" / f"{stem}.json", ROOT / "runs/ALN-EXP-065/deposit_andy1011/px" / f"{stem}_chuan.json"]
    for f in ung:
        if f.exists():
            return json.loads(f.read_text(encoding="utf-8")), str(f.relative_to(ROOT))
    return None, None


def linevue():
    sys.path.insert(0, str(E65))
    import quet_nau_do as Q
    import nhom_andy as N
    import yaml
    sys.path.insert(0, str(ROOT / "src"))
    from autoline import be_rong_soi as BR
    cf = yaml.safe_load((ROOT / "configs/stage1_nhap.yaml").read_text(encoding="utf-8"))["gop_vet_dai"]
    bang = json.loads((ROOT / cf["bang_soi"]).read_text(encoding="utf-8"))["video"]
    e3, q4 = Q.tap_cam()
    kho = N._kho()
    rows = [x for x in csv.DictReader(open(E65 / "nhom_andy_v2_20261110.csv", encoding="utf-8"))
            if x["nhom_andy"] in ("long_scratch", "gouge_nick") and "q4" not in x["nguon"].lower()
            and x["anh_goc"] not in q4 and x["anh_goc"] not in e3]
    out = []
    for x in rows:
        vid = BR.khoa_video(x["anh_goc"])
        out.append({"bo": "LineVue", "id": x["id"], "anh": x["anh_goc"], "video": vid, "ten_gpt": x["ten_gpt"], "nhan": nhan(x["ten_gpt"]),
                    "lop": x["nhom_andy"], "box": [float(v) for v in ast.literal_eval(x["box"])],
                    "soi": (bang.get(vid) or {}).get("soi_px", 69.3),
                    "path": str((LVP / x["anh_goc"]) if x["nguon"].startswith("EXP-045") else (kho / x["anh_goc"]))})
    return out, Q


LVP = ROOT / "data/raw/linevue"


def eda(L, H):
    fr = defaultdict(list)
    for b in L:
        m = re.search(r"_f(\d+)_", b["anh"])
        fr[b["video"] if m else b["anh"]].append(int(m.group(1)) if m else 0)
    so_cum = 0
    for v, fs in fr.items():
        fs = sorted(set(fs))
        so_cum += 1 + sum(1 for a, c in zip(fs, fs[1:]) if c - a > GAP)
    return {"linevue": {"box": len(L), "anh": len({b["anh"] for b in L}), "cum_frame_le_30": so_cum,
                        "theo_lop": dict(Counter(b["lop"] for b in L)), "theo_nhan": dict(Counter(b["nhan"] for b in L)),
                        "ten_gpt_theo_nhan": {n: dict(Counter(b["ten_gpt"] for b in L if b["nhan"] == n)) for n in ("vung", "roi", "khong_ro")}},
            "hydro": {"khung": len(H), "vet": len({k["vet"] for k in H}), "box": sum(1 for k in H for b in k["box_tat_ca"] if b["lop"] == "long scratch")}}


def do_linevue(L, Q):
    px_cache, kq = {}, []
    for b in L:
        stem = Path(b["anh"]).stem
        key = "Li_" + stem
        if key not in px_cache:
            px_cache[key] = tim_px(key, stem)
        px, nguon = px_cache[key]
        if px is None:
            kq.append(b | {"loi": "chua_do"})
            continue
        mk = Q.mask_sam(b["anh"])
        s = b["soi"]
        x, y, w, h = b["box"]
        p = NOI * s
        bx = [x - p, y - p, w + 2 * p, h + 2 * p]
        X0, Y0, X1, Y1 = int(max(0, bx[0])), int(max(0, bx[1])), int(min(mk.shape[1], bx[0] + bx[2])), int(min(mk.shape[0], bx[1] + bx[3]))
        dt = int(mk[Y0:Y1, X0:X1].sum()) if mk is not None else (X1 - X0) * (Y1 - Y0)
        vt = [v for v in px["vet"] if v["ti_le_tuong_phan"] >= TL]
        f_toi = dac_trung_box([v for v in vt if v["loai"] == "toi"], bx, s, dt)
        f_sang = dac_trung_box([v for v in vt if v["loai"] == "sang"], bx, s, dt)
        kq.append(b | {"px": nguon, "toi": f_toi, "sang_V0": f_sang})
    return kq


def do_hydro():
    sys.path.insert(0, str(E67))
    import do_vet_box as D
    import cv2
    H = D.hydro("long scratch", np.random.default_rng(SEED))
    kq = []
    for k in H:
        stem = Path(k["tep"]).stem
        key = ("Hy_" + stem).replace(" ", "_")
        px, nguon = tim_px(key, stem, co_px_cu=False)
        if px is None:
            kq.append({"vet": k["vet"], "tep": k["tep"], "loi": "chua_do"})
            continue
        im = cv2.imread(str(k["path"]))
        mk = D.mask_hydro(im)
        mk = mk.T if mk is not None else None
        for b in k["box_tat_ca"]:
            if b["lop"] != "long scratch" or b["vet"] != k["vet"]:
                continue
            x, y, w, h = b["box"][1], b["box"][0], b["box"][3], b["box"][2]   # chuyển vị như EXP-067
            p = NOI * D.SOI_HY
            bx = [x - p, y - p, w + 2 * p, h + 2 * p]
            X0, Y0 = int(max(0, bx[0])), int(max(0, bx[1]))
            X1, Y1 = int(min(mk.shape[1], bx[0] + bx[2])), int(min(mk.shape[0], bx[1] + bx[3]))
            dt = int(mk[Y0:Y1, X0:X1].sum())
            vt = [v for v in px["vet"] if v["ti_le_tuong_phan"] >= TL]
            kq.append({"bo": "Hydro", "vet": k["vet"], "tep": k["tep"], "muc": b["muc"], "box": b["box"], "px": nguon,
                       "box_soi": [round(w / D.SOI_HY, 2), round(h / D.SOI_HY, 2)],
                       "toi": dac_trung_box([v for v in vt if v["loai"] == "toi"], bx, D.SOI_HY, dt),
                       "sang_V0": dac_trung_box([v for v in vt if v["loai"] == "sang"], bx, D.SOI_HY, dt)})
    return H, kq


def thong_ke(kq, rng):
    ok = [b for b in kq if "toi" in b and b["nhan"] in ("vung", "roi")]
    anh = sorted({b["anh"] for b in ok})
    idx = {a: [i for i, b in enumerate(ok) if b["anh"] == a] for a in anh}
    ket = {"n": {"vung": sum(b["nhan"] == "vung" for b in ok), "roi": sum(b["nhan"] == "roi" for b in ok), "anh": len(anh)}, "dac_trung": {}}
    for d in DT:
        pv = [b["toi"][d] for b in ok if b["nhan"] == "vung"]
        pr = [b["toi"][d] for b in ok if b["nhan"] == "roi"]
        a = auc(pv, pr)
        if a is None:
            continue
        bs = []
        for _ in range(2000):
            s = rng.choice(anh, size=len(anh))
            ii = [i for x in s for i in idx[x]]
            b_ = auc([ok[i]["toi"][d] for i in ii if ok[i]["nhan"] == "vung"], [ok[i]["toi"][d] for i in ii if ok[i]["nhan"] == "roi"])
            if b_ is not None:
                bs.append(b_)
        ch = 1 if a >= 0.5 else -1
        t, j = youden(pv, pr, ch)
        m = (lambda x: float(np.nanpercentile(x, 50)) if np.isfinite(x).any() else None)
        ket["dac_trung"][d] = {"auc": round(a, 3), "ktc95": [round(float(np.percentile(bs, 2.5)), 3), round(float(np.percentile(bs, 97.5)), 3)],
                               "chieu": "vùng ≥" if ch > 0 else "vùng ≤", "nguong_youden": round(t, 4), "J": round(j, 3),
                               "trung_vi_vung": m(np.asarray(pv, float)), "trung_vi_roi": m(np.asarray(pr, float)),
                               "roi_thanh_vung": int(sum(1 for x in pr if np.isfinite(x) and x * ch >= t * ch)),
                               "vung_thanh_roi": int(sum(1 for x in pv if np.isfinite(x) and x * ch < t * ch))}
    # kết luận README: mật độ hoặc khoảng cách
    def manh(d):
        a = ket["dac_trung"].get(d)
        if not a:
            return 0, 0
        return (a["auc"], a["ktc95"][0]) if a["auc"] >= 0.5 else (1 - a["auc"], 1 - a["ktc95"][1])
    best = max(("mat_do", "kc_nn", "phu_dt"), key=lambda d: manh(d)[0])
    m_, lo = manh(best)
    ket["ket_luan"] = {"dac_trung_tot": best, "auc_quy_doi": round(m_, 3), "can_duoi": round(lo, 3),
                       "ket_luan": "CÓ NGƯỠNG ĐỀ XUẤT" if m_ >= 0.80 and lo > 0.70 else ("MỘT PHẦN" if m_ >= 0.65 else "KHÔNG")}
    return ket, ok, best


def mo_ta(vals):
    x = np.asarray([v for v in vals if v is not None and np.isfinite(v)], float)
    if not len(x):
        return None
    return {q: round(float(np.percentile(x, p)), 4) for q, p in (("min", 0), ("p10", 10), ("trung_vi", 50), ("p90", 90), ("max", 100))} | {"n": len(x)}


def ve(ok, best, ket, hy):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import cv2
    FIG.mkdir(parents=True, exist_ok=True)
    f, ax = plt.subplots(2, 3, figsize=(14, 7.5))
    for a, d in zip(ax.ravel(), DT):
        for n, c in (("vung", "tab:red"), ("roi", "tab:blue")):
            x = [b["toi"][d] for b in ok if b["nhan"] == n and np.isfinite(b["toi"][d])]
            a.hist(x, bins=20, alpha=0.5, color=c, label=f"LineVue {n} ({len(x)})")
        x = [b["toi"][d] for b in hy if "toi" in b and np.isfinite(b["toi"][d])]
        if x:
            a.hist(x, bins=20, alpha=0.5, color="tab:green", label=f"Hydro ({len(x)})")
        dd = ket["dac_trung"].get(d)
        if dd:
            a.axvline(dd["nguong_youden"], ls=":", color="k")
            a.set_title(f"{d} · AUC vùng↔rời {dd['auc']}", fontsize=9)
        else:
            a.set_title(d, fontsize=9)
        a.legend(fontsize=7)
    f.suptitle("EXP-072 — vùng long scratch dày đặc ↔ vết rời (LineVue, nhãn tên GPT) + Hydro (mô tả)", fontsize=11)
    f.tight_layout()
    f.savefig(FIG / "phan_bo.png", dpi=85)
    plt.close(f)
    dd = ket["dac_trung"].get(best)
    if not dd:
        return
    t = dd["nguong_youden"]
    sat = sorted([b for b in ok if np.isfinite(b["toi"][best])], key=lambda b: abs(b["toi"][best] - t))[:20]
    with open(FIG / "tam_kiem_sat_nguong.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["o", "id", "anh", "ten_gpt", "nhan_gpt", best, "andy_vung_hay_roi", "ghi_chu"])
        for i, b in enumerate(sat, 1):
            w.writerow([i, b["id"], b["anh"], b["ten_gpt"], b["nhan"], round(b["toi"][best], 4), "", ""])
    f, ax = plt.subplots(4, 5, figsize=(17, 14))
    for i, (a, b) in enumerate(zip(ax.ravel(), sat), 1):
        im = cv2.imread(b["path"])
        if im is None:
            a.axis("off")
            continue
        im = cv2.cvtColor(im, cv2.COLOR_BGR2RGB)
        x, y, w, h = [int(v) for v in b["box"]]
        p = int(1.5 * b["soi"])
        X0, Y0 = max(0, x - p), max(0, y - p)
        a.imshow(im[Y0:y + h + p, X0:x + w + p])
        a.add_patch(plt.Rectangle((x - X0, y - Y0), w, h, fill=False, ec="red" if b["nhan"] == "vung" else "deepskyblue", lw=1.3))
        a.set_title(f"{i}. {b['id']} · {b['ten_gpt'][:18]}\n{best} {b['toi'][best]:.3f} · {b['toi']['so_vet']} vết", fontsize=8)
        a.set_xticks([]); a.set_yticks([])
    for a in ax.ravel()[len(sat):]:
        a.axis("off")
    f.suptitle(f"TẤM KIỂM 20 box sát ngưỡng {best} = {t:.3f} (đỏ = GPT gọi vùng · xanh = rời). Andy ghi: vùng hay rời?", fontsize=12)
    f.tight_layout()
    f.savefig(FIG / "tam_kiem_sat_nguong.png", dpi=75)
    plt.close(f)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--khong_hydro", action="store_true")
    a = ap.parse_args()
    rng = np.random.default_rng(SEED)
    OUT.mkdir(parents=True, exist_ok=True)
    L, Q = linevue()
    H, hy = ([], []) if a.khong_hydro else do_hydro()
    e = eda(L, H)
    (OUT / "eda.json").write_text(json.dumps(e, ensure_ascii=False, indent=1), encoding="utf-8")
    print("EDA", json.dumps(e, ensure_ascii=False)[:900], flush=True)
    kq = do_linevue(L, Q)
    ket, ok, best = thong_ke(kq, rng)
    hy_ok = [b for b in hy if "toi" in b]
    ket["do_phu"] = {"linevue_box_co_so_do": sum("toi" in b for b in kq), "linevue_box_chua_do": sum(b.get("loi") == "chua_do" for b in kq),
                     "hydro_box_co_so_do": len(hy_ok), "hydro_khung_chua_do": sum(1 for b in hy if b.get("loi") == "chua_do")}
    ket["mo_ta"] = {"LineVue_vung": {d: mo_ta([b["toi"][d] for b in ok if b["nhan"] == "vung"]) for d in DT},
                    "LineVue_roi": {d: mo_ta([b["toi"][d] for b in ok if b["nhan"] == "roi"]) for d in DT},
                    "Hydro": {d: mo_ta([b["toi"][d] for b in hy_ok]) for d in DT},
                    "Hydro_box_soi_rong_dai": mo_ta([max(b["box_soi"]) for b in hy_ok])}
    ket["ghi_chu"] = "Vết SÁNG (sang_V0) lưu từng box, chưa vào kết luận (ngưỡng sáng chưa kiểm, ALN-228). Không lọc vết chạm ranh giới bóng (số đo dùng lại)."
    (OUT / "ket_qua.json").write_text(json.dumps(ket | {"box_linevue": kq, "box_hydro": hy}, ensure_ascii=False, indent=1, default=str), encoding="utf-8")
    print(json.dumps(ket, ensure_ascii=False, indent=1, default=str)[:3500])
    ve(ok, best, ket, hy_ok)


if __name__ == "__main__":
    main()
