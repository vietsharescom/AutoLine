"""ALN-EXP-094 v0.2 (QĐ 255) — bản đồ đặc trưng deposit LineVue từ 431 điểm Andy (CVAT task 61).
Mỗi điểm → khối tối rõ (tl ≥ 0,30, bỏ vạch khe) chạm điểm ±0,25 sợi → gộp điểm cùng khối = 1 vùng; không có → vùng "mờ" (cửa sổ 1 × 1 sợi).
Đối chứng: khối tối rõ trong cùng ảnh cách mọi điểm > 0,5 sợi (≤ 8 / ảnh). Đặc tính = dac_tinh EXP-067 (cùng cách đo). Nhóm: mảng (rộng ≥ 0,5 và dài ≥ 1 sợi) / chấm.
Chia chọn / kiểm theo video (seed 20261112, 2/3 chọn). Dùng lại số đo pixel v3 + mask SAM 3 (QĐ 227). CPU, 0 USD.
  python experiments/ALN-EXP-094_20261112_BAN_DO_DAC_TRUNG_DEPOSIT_LV/ban_do_deposit.py → runs/ALN-EXP-094/ket_qua.json + figs/"""
import json, os, sys
from pathlib import Path
import cv2
import numpy as np
from scipy import ndimage as ndi
HERE = Path(__file__).resolve().parent; ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "experiments/ALN-EXP-067_20261110_DAC_TINH_VET_TRONG_BOX_CHUYEN_GIA"))
import do_vet_box as DV  # noqa: E402
OUT = ROOT / "runs/ALN-EXP-094" / ("v03" if os.environ.get("EXP094_BAN") == "v03" else ""); OUT.mkdir(parents=True, exist_ok=True); DV.OUT_TMP = OUT
FIG = HERE / "figs"; FIG.mkdir(exist_ok=True)
SEED, TL, VR, VTL, NOI, N_AM = 20261112, 0.30, 0.25, 3.0, 0.25, 8
import os
BAN = os.environ.get("EXP094_BAN", "v02")                     # v03 (Tin #1083): Andy chấm CẠNH deposit, không chấm tâm
R_TIM = 1.0 if BAN == "v03" else NOI                           # bán kính tìm khối quanh điểm (sợi)
R_AM = 1.5 if BAN == "v03" else 0.5                            # đối chứng cách mọi điểm > R_AM sợi
DTS = ["dien_tich_toi_soi2", "rong_soi", "dai_soi", "tl_tb", "dL", "C_vet", "coh", "canh", "bong_min", "do_sang_noi", "do_toi_lom", "do_nham", "da", "db"]
D = json.loads((ROOT / "docs/records/Andy_Note/Main reports/figs/SC-20261112-15_Q23/dep_diem_andy.json").read_text(encoding="utf-8"))
V = {Path(v["anh"]).name: v for v in json.loads((ROOT / "runs/ALN-EXP-065/deposit_khoi.json").read_text(encoding="utf-8"))["vet"]}
rng = np.random.default_rng(SEED)


def nap(d):
    n = Path(d["path"]).name; v = V[n]; st = Path(n).stem
    fpx = (ROOT / "runs/ALN-EXP-065/deposit_andy1011/px" / f"{st}_chuan.json") if v["co_bong"] else (ROOT / "runs/ALN-EXP-065/andy1011/px" / f"{st}.json")
    p_do = Path(v["anh_do"]) if v["co_bong"] and Path(v["anh_do"]).exists() else Path(d["path"])
    return v, json.loads(fpx.read_text(encoding="utf-8")), p_do, DV.Q.mask_sam(v["anh"])


def khoi_map(vet, soi, H, W):
    giu = [x for x in vet if x["ti_le_tuong_phan"] >= TL and x["loai"] == "toi"
           and not (min(x["x"][2], x["x"][3]) / soi < VR and max(x["x"][2], x["x"][3]) / max(1, min(x["x"][2], x["x"][3])) >= VTL)]
    M = np.zeros((H, W), np.int32)
    for i, x in enumerate(giu, 1):
        a, b, c, e = x["x"]; M[b:b + e, a:a + c] = i
    lab, n = ndi.label(ndi.binary_dilation(M > 0, iterations=max(1, int(NOI * soi))))
    K = {}
    for j in range(1, n + 1):
        mem = [giu[i - 1] for i in set(np.unique(M[(lab == j) & (M > 0)])) - {0}]
        if not mem: continue
        xs = [m["x"][0] for m in mem] + [m["x"][0] + m["x"][2] for m in mem]; ys = [m["x"][1] for m in mem] + [m["x"][1] + m["x"][3] for m in mem]
        K[j] = {"x": [min(xs), min(ys), max(xs) - min(xs), max(ys) - min(ys)], "so_px": sum(m["so_px"] for m in mem),
                "tl_tb": float(np.mean([m["ti_le_tuong_phan"] for m in mem])), "so_vet": len(mem)}
    return lab, K


def do_vung(im, p_do, x, soi, so_px, tl):
    w, h = max(x[2], 1), max(x[3], 1)
    o = {"x": [int(t) for t in x], "dien_tich_toi_soi2": round(so_px / soi ** 2, 4), "rong_soi": round(min(w, h) / soi, 3),
         "dai_soi": round(max(w, h) / soi, 3), "tl_tb": round(tl, 3)}
    o |= DV.dac_tinh(im, [int(t) for t in x], soi, path=p_do)
    return o


def main():
    vung, am, bo = [], [], []
    for d in D:
        if not d["diem"]: continue
        v, kq, p_do, mk = nap(d)
        im = cv2.imread(str(p_do)); H, W = im.shape[:2]; soi = v.get("soi_px") or 69.3
        if mk is None: bo.append(d["path"]); continue
        lab, K = khoi_map(kq["vet"], soi, H, W)
        r = int(R_TIM * soi); gom = {}
        for (px, py) in d["diem"]:
            def kc(j):
                a, b, c, e = K[j]["x"]
                return float(np.hypot(max(0, a - px, px - (a + c)), max(0, b - py, py - (b + e))))
            ids = [j for j in K if kc(j) <= r]
            if ids:
                j = min(ids, key=kc) if BAN == "v03" else max(ids, key=lambda j: K[j]["so_px"])
                gom.setdefault(("k", j), []).append([px, py])
            else:
                gom.setdefault(("m", len(gom)), []).append([px, py])
        for (loai, j), pts in gom.items():
            if loai == "k":
                k = K[j]; o = do_vung(im, p_do, k["x"], soi, k["so_px"], k["tl_tb"]); o["mo"] = False
            else:
                cx, cy = pts[0]; o = do_vung(im, p_do, [cx - soi / 2, cy - soi / 2, soi, soi], soi, 0, 0.0); o["mo"] = True
            o |= {"anh": d["path"], "video": d["video"], "so_diem": len(pts), "diem": pts,
                  "nhom": "mang" if (o["rong_soi"] >= 0.5 and o["dai_soi"] >= 1.0 and not o["mo"]) else ("mo" if o["mo"] else "cham")}
            vung.append(o)
        # đối chứng: khối không gần điểm nào
        P = np.array(d["diem"]); cand = []
        for j, k in K.items():
            a, b, c, e = k["x"]
            dx = np.maximum(0, np.maximum(a - P[:, 0], P[:, 0] - (a + c))); dy = np.maximum(0, np.maximum(b - P[:, 1], P[:, 1] - (b + e)))
            if (np.hypot(dx, dy) > R_AM * soi).all(): cand.append(k)
        for i in rng.permutation(len(cand))[:N_AM]:
            k = cand[i]; o = do_vung(im, p_do, k["x"], soi, k["so_px"], k["tl_tb"])
            o |= {"anh": d["path"], "video": d["video"], "nhom": "doi_chung"}; am.append(o)
        print(Path(d["path"]).name[:60], "vùng", len(gom), "đối chứng", min(len(cand), N_AM), flush=True)
    vids = sorted({o["video"] for o in vung}); p = rng.permutation(len(vids)); n_c = int(round(len(vids) * 2 / 3))
    chon = {vids[i] for i in p[:n_c]}
    if BAN == "v03":                                           # cân tập kiểm ≈ 1/3 số vùng (bài học Tin #1080)
        dem = {v: sum(1 for o in vung if o["video"] == v) for v in vids}; kiem, s = set(), 0
        for i in p:
            if s < len(vung) / 3 and s + dem[vids[i]] <= len(vung) / 2: kiem.add(vids[i]); s += dem[vids[i]]
        chon = set(vids) - kiem
    for o in vung + am: o["tap"] = "chon" if o["video"] in chon else "kiem"
    ket = {"n_diem": sum(len(d["diem"]) for d in D), "n_anh": sum(1 for d in D if d["diem"]), "n_vung": len(vung), "n_doi_chung": len(am),
           "ban": BAN, "r_tim_soi": R_TIM, "r_am_soi": R_AM, "bo_anh_khong_mask": bo, "video_chon": sorted(chon), "video_kiem": sorted(set(vids) - chon), "vung": vung, "doi_chung": am}
    (OUT / "ket_qua.json").write_text(json.dumps(ket, ensure_ascii=False, indent=1, default=float), encoding="utf-8")
    print("XONG", {k: ket[k] for k in ("n_diem", "n_anh", "n_vung", "n_doi_chung")})


if __name__ == "__main__":
    main()
