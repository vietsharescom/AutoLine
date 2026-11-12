"""ALN-EXP-094 v0.4 (QĐ 257) — khảo sát TOÀN BỘ: cửa sổ quanh mỗi điểm Andy (bán kính 1 sợi, trong dải cáp SAM 3) ↔ cửa sổ nền cùng ảnh
(cách mọi điểm > 2 sợi, ≤ 12 / ảnh). 4 nhóm chỉ tiêu theo giai đoạn deposit LineVue (QĐ 256): tối · màu nâu · rãnh dọc sợi · mặt sợi sần / phồng rộp
+ kết cấu. Ảnh đã chuẩn hoá bóng nếu có (EXP-065). Thống kê: AUC gộp (tập kiểm cân ≈ 1/3 cửa sổ theo video, KTC bootstrap video) ·
% ảnh lệch đúng chiều · dải p10–p90. CPU, 0 USD.  python …/khao_sat_v04.py → runs/ALN-EXP-094/v04/ + thong_ke_v04.json + figs/khao_sat_v04.png"""
import json, sys
from pathlib import Path
import cv2
import numpy as np
from scipy import ndimage as ndi
HERE = Path(__file__).resolve().parent; ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "experiments/ALN-EXP-065_20261109_KHAO_SAT_TINH_HUONG_BE_MAT")); sys.path.insert(0, str(ROOT / "src"))
import quet_nau_do as Q  # noqa: E402
OUT = ROOT / "runs/ALN-EXP-094/v04"; OUT.mkdir(parents=True, exist_ok=True)
SEED = 20261112; rng = np.random.default_rng(SEED)
D = json.loads((ROOT / "docs/records/Andy_Note/Main reports/figs/SC-20261112-15_Q23/dep_diem_andy.json").read_text(encoding="utf-8"))
V = {Path(v["anh"]).name: v for v in json.loads((ROOT / "runs/ALN-EXP-065/deposit_khoi.json").read_text(encoding="utf-8"))["vet"]}
TEN = {"L_tb": "L* trung bình (thấp = tối)", "L_p10": "L* p10 (chỗ tối nhất)", "ti_toi": "tỉ lệ pixel tối", "a": "a* (đỏ)", "b": "b* (vàng-nâu)",
       "C": "C* độ màu", "dai_toi": "tỉ lệ dải tối dọc sợi", "rong_dai": "bề rộng dải tối lớn nhất (sợi)", "nham": "độ nhám chi tiết |Laplace|",
       "cham": "mật độ chấm tối nhỏ (/sợi²)", "sang_noi": "tỉ lệ pixel sáng nổi", "coh": "coh (đồng hướng vân)", "canh": "năng lượng cạnh"}


def ban_do(im, mk, soi):
    lab = cv2.cvtColor(im, cv2.COLOR_BGR2LAB).astype(np.float32)
    L, A, B = lab[..., 0] * 100 / 255, lab[..., 1] - 128, lab[..., 2] - 128
    g = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY).astype(np.float32)
    med = np.median(L[mk]); mad = np.median(np.abs(L[mk] - med)) + 1e-6
    toi = (L < med - 2 * mad) & mk; sang = (L > med + 2 * mad) & mk
    lap = np.abs(cv2.Laplacian(cv2.GaussianBlur(g, (0, 0), 1.0), cv2.CV_32F))
    # chấm tối nhỏ: thành phần tối diện tích < 0,02 sợi²
    lb, n = ndi.label(toi); sz = ndi.sum(np.ones_like(L), lb, range(1, n + 1)) if n else np.array([])
    nho = np.isin(lb, 1 + np.where(sz < 0.02 * soi * soi)[0]) if n else np.zeros_like(toi)
    # dải tối dọc sợi: tối giữ lại sau mở hình thái dạng thanh (dài 0,5 sợi) theo hướng sợi chủ đạo của ảnh
    gx, gy = cv2.Sobel(g, cv2.CV_32F, 1, 0), cv2.Sobel(g, cv2.CV_32F, 0, 1)
    jxx, jyy, jxy = (cv2.GaussianBlur(v, (0, 0), 2.0) for v in (gx * gx, gy * gy, gx * gy))
    a, b_, c = jxx[mk].sum(), jyy[mk].sum(), jxy[mk].sum()
    goc = 0.5 * np.degrees(np.arctan2(2 * c, a - b_)) + 90          # hướng sợi (vuông góc gradient chủ đạo)
    k = max(5, int(0.5 * soi)); kern = np.zeros((k, k), np.uint8); cv2.line(kern, (0, k // 2), (k - 1, k // 2), 1, 1)
    M = cv2.getRotationMatrix2D((k / 2, k / 2), -goc, 1.0); kern = (cv2.warpAffine(kern.astype(np.float32), M, (k, k)) > 0.3).astype(np.uint8)
    dai = cv2.morphologyEx(toi.astype(np.uint8), cv2.MORPH_OPEN, kern) > 0
    dt = ndi.distance_transform_edt(dai)
    return {"L": L, "A": A, "B": B, "Lmed": med, "Amed": np.median(A[mk]), "Bmed": np.median(B[mk]), "toi": toi, "sang": sang, "lap": lap,
            "nho": nho, "dai": dai, "dt": dt, "jxx": jxx, "jyy": jyy, "jxy": jxy, "mag": np.hypot(gx, gy), "mk": mk}


def do_cs(Bd, cx, cy, r, soi):
    H, W = Bd["mk"].shape
    yy, xx = np.ogrid[:H, :W]
    m = ((xx - cx) ** 2 + (yy - cy) ** 2 <= r * r) & Bd["mk"]
    n = m.sum()
    if n < 0.5 * np.pi * r * r: return None
    a, b, c = Bd["jxx"][m].sum(), Bd["jyy"][m].sum(), Bd["jxy"][m].sum()
    C = np.hypot(Bd["A"][m], Bd["B"][m])
    return {"L_tb": float(Bd["L"][m].mean() - Bd["Lmed"]), "L_p10": float(np.percentile(Bd["L"][m], 10) - Bd["Lmed"]), "ti_toi": float(Bd["toi"][m].mean()),
            "a": float(Bd["A"][m].mean() - Bd["Amed"]), "b": float(Bd["B"][m].mean() - Bd["Bmed"]), "C": float(C.mean()),
            "dai_toi": float(Bd["dai"][m].mean()), "rong_dai": float(2 * Bd["dt"][m].max() / soi), "nham": float(Bd["lap"][m].mean()),
            "cham": float(ndi.label(Bd["nho"] & m)[1] / (n / soi ** 2)), "sang_noi": float(Bd["sang"][m].mean()),
            "coh": float(np.sqrt((a - b) ** 2 + 4 * c * c) / max(a + b, 1e-9)), "canh": float(Bd["mag"][m].mean())}


def main():
    P, N = [], []
    for d in D:
        if not d["diem"]: continue
        v = V[Path(d["path"]).name]; soi = v.get("soi_px") or 69.3
        p_do = Path(v["anh_do"]) if v["co_bong"] and Path(v["anh_do"]).exists() else Path(d["path"])
        im = cv2.imread(str(p_do)); mk = Q.mask_sam(v["anh"])
        if mk is None or im is None: continue
        Bd = ban_do(im, mk, soi); r = soi
        for (x, y) in d["diem"]:
            f = do_cs(Bd, x, y, r, soi)
            if f: P.append(f | {"video": d["video"], "anh": d["path"]})
        ys, xs = np.nonzero(mk); pts = np.array(d["diem"]); got = 0
        for i in rng.permutation(len(ys))[:3000]:
            if got >= 12: break
            x, y = xs[i], ys[i]
            if (np.hypot(pts[:, 0] - x, pts[:, 1] - y) > 2 * soi).all():
                f = do_cs(Bd, x, y, r, soi)
                if f: N.append(f | {"video": d["video"], "anh": d["path"]}); got += 1
        print(Path(d["path"]).name[:55], len(d["diem"]), "điểm ·", got, "nền", flush=True)
    vids = sorted({o["video"] for o in P}); dem = {v: sum(1 for o in P if o["video"] == v) for v in vids}
    kiem, s = set(), 0
    for i in rng.permutation(len(vids)):
        if s < len(P) / 3 and s + dem[vids[i]] <= len(P) / 2: kiem.add(vids[i]); s += dem[vids[i]]
    for o in P + N: o["tap"] = "kiem" if o["video"] in kiem else "chon"
    (OUT / "cua_so.json").write_text(json.dumps({"diem": P, "nen": N, "video_kiem": sorted(kiem)}, ensure_ascii=False), encoding="utf-8")
    # thống kê
    def auc(p, n):
        p, n = np.asarray(p), np.asarray(n); r = (p[:, None] > n[None]).mean() + 0.5 * (p[:, None] == n[None]).mean(); return float(r)
    out = {"n_diem": len(P), "n_nen": len(N), "n_anh": len({o["anh"] for o in P}), "video_kiem": sorted(kiem), "chi_tieu": []}
    anh = sorted({o["anh"] for o in P})
    for k in TEN:
        pk = [o[k] for o in P if o["tap"] == "kiem"]; nk = [o[k] for o in N if o["tap"] == "kiem"]
        a = auc(pk, nk); chieu = ">" if a >= 0.5 else "<"; a2 = max(a, 1 - a)
        bs = []
        kv = sorted(kiem)
        for _ in range(500):
            sv = rng.choice(kv, len(kv)); pp = [o[k] for v in sv for o in P if o["video"] == v and o["tap"] == "kiem"]
            nn = [o[k] for v in sv for o in N if o["video"] == v and o["tap"] == "kiem"]
            if pp and nn: x = auc(pp, nn); bs.append(x if chieu == ">" else 1 - x)
        ok = 0; tong = 0
        for an in anh:
            pp = [o[k] for o in P if o["anh"] == an]; nn = [o[k] for o in N if o["anh"] == an]
            if pp and nn:
                tong += 1; ok += (np.mean(pp) > np.mean(nn)) if chieu == ">" else (np.mean(pp) < np.mean(nn))
        out["chi_tieu"].append({"ma": k, "ten": TEN[k], "chieu": chieu, "auc_kiem": round(a2, 3), "ktc": [round(float(np.percentile(bs, 2.5)), 3), round(float(np.percentile(bs, 97.5)), 3)],
                                "auc_chon": round(max(auc([o[k] for o in P if o["tap"] == "chon"], [o[k] for o in N if o["tap"] == "chon"]), 1 - auc([o[k] for o in P if o["tap"] == "chon"], [o[k] for o in N if o["tap"] == "chon"])), 3),
                                "nhat_quan": round(ok / max(tong, 1), 3), "diem": [round(float(np.percentile([o[k] for o in P], q)), 3) for q in (10, 50, 90)],
                                "nen": [round(float(np.percentile([o[k] for o in N], q)), 3) for q in (10, 50, 90)],
                                "dac_trung": bool(a2 >= 0.70 and ok / max(tong, 1) >= 0.70)})
    out["chi_tieu"].sort(key=lambda r: -r["auc_kiem"])
    (HERE / "thong_ke_v04.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print("điểm", len(P), "· nền", len(N), "· kiểm", sorted(kiem))
    for r in out["chi_tieu"]: print(f"{r['ten']:34s} {r['chieu']} AUC kiểm {r['auc_kiem']} {r['ktc']} · chọn {r['auc_chon']} · nhất quán {r['nhat_quan']} · điểm {r['diem']} · nền {r['nen']} · {'ĐẶC TRƯNG' if r['dac_trung'] else ''}")
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
    ks = [r["ma"] for r in out["chi_tieu"]][:8]
    fig, ax = plt.subplots(2, 4, figsize=(16, 7))
    for a_, k in zip(ax.ravel(), ks):
        r = next(x for x in out["chi_tieu"] if x["ma"] == k)
        bp = a_.boxplot([[o[k] for o in P], [o[k] for o in N]], showfliers=False, patch_artist=True)
        for pt, col in zip(bp["boxes"], ("#8c564b", "#9e9e9e")): pt.set_facecolor(col); pt.set_alpha(0.6)
        a_.set_xticks([1, 2], [f"quanh điểm Andy\n(n={len(P)})", f"nền cùng ảnh\n(n={len(N)})"], fontsize=8)
        a_.set_title(f"{TEN[k]}\nAUC kiểm {r['auc_kiem']} · nhất quán {int(100 * r['nhat_quan'])} %", fontsize=9)
    fig.suptitle("ALN-EXP-094 v0.4 — khảo sát toàn bộ deposit LineVue (112 ảnh): chỉ tiêu xếp theo AUC", fontsize=11)
    fig.tight_layout(); fig.savefig(HERE / "figs" / "khao_sat_v04.png", dpi=110)


if __name__ == "__main__":
    main()
