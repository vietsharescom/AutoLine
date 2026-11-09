"""ALN-REF-018 — đo NỘI DUNG pixel bên trong box: crushed (dập / lõm) có khác long scratch (vạch dọc sợi) không?
So bên TRONG box với VÀNH quanh box (nới 0,5 sợi) trên ảnh xám. Nhãn thật: LineVue (pilot · E2 · E3 · Q4 · L01; E3 chỉ thống kê)
+ Hydro (3 cáp). CHỈ ĐO — 0 USD, CPU, không đổi vận hành.

Đặc trưng (đều là tỉ số trong / vành để bớt phụ thuộc ánh sáng):
  coh      độ đồng hướng vân (structure tensor) — sợi song song = cao; dập / gãy sợi = thấp
  goc      lệch hướng vân trong box so với vành (độ) — sợi bị bẻ cong = lớn
  toi      tỉ lệ điểm tối hơn vành (trung vị − 2·MAD) — lõm / bóng dập
  sang     tỉ lệ điểm sáng hơn vành (trung vị + 2·MAD) — vạch sáng phản xạ của scratch
  tuong_phan  độ lệch chuẩn trong / vành
  canh     mật độ cạnh (Sobel) trong / vành

    python docs/records/references/ALN-REF-018/do_noi_dung_crushed.py → do_noi_dung_crushed.json + hinh/noi_dung_crushed.png
"""
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage as ndi

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import khao_sat_toan_bo as KS  # noqa: E402
import tach_crushed_scratch as TC  # noqa: E402

ROOT = KS.ROOT
DT = ("coh", "goc", "toi", "sang", "tuong_phan", "canh")


def _tensor(g):
    gx, gy = ndi.sobel(g, 1), ndi.sobel(g, 0)
    jxx, jyy, jxy = (ndi.gaussian_filter(v, 2.0) for v in (gx * gx, gy * gy, gx * gy))
    return jxx, jyy, jxy, np.hypot(gx, gy)


def _coh_goc(jxx, jyy, jxy, m):
    a, b, c = jxx[m].sum(), jyy[m].sum(), jxy[m].sum()
    coh = np.sqrt((a - b) ** 2 + 4 * c * c) / max(a + b, 1e-9)
    return float(coh), float(0.5 * np.degrees(np.arctan2(2 * c, a - b)))


def dac_trung(g, box, soi):
    """g = ảnh xám float; box xywh; soi px → dict đặc trưng hoặc None nếu box quá sát biên / quá nhỏ."""
    H, W = g.shape
    x, y, w, h = box
    p = 0.5 * soi
    X0, Y0, X1, Y1 = int(max(0, x - p)), int(max(0, y - p)), int(min(W, x + w + p)), int(min(H, y + h + p))
    if X1 - X0 < 8 or Y1 - Y0 < 8:
        return None
    c = g[Y0:Y1, X0:X1]
    trong = np.zeros(c.shape, bool)
    trong[int(y - Y0):int(y - Y0 + h), int(x - X0):int(x - X0 + w)] = True
    vanh = ~trong
    if trong.sum() < 20 or vanh.sum() < 20:
        return None
    jxx, jyy, jxy, mag = _tensor(c)
    ci, gi = _coh_goc(jxx, jyy, jxy, trong)
    cv, gv = _coh_goc(jxx, jyy, jxy, vanh)
    med, mad = np.median(c[vanh]), np.median(np.abs(c[vanh] - np.median(c[vanh]))) + 1e-6
    d = abs(gi - gv) % 180
    return {"coh": ci / max(cv, 1e-6), "goc": min(d, 180 - d), "toi": float((c[trong] < med - 2 * mad).mean()),
            "sang": float((c[trong] > med + 2 * mad).mean()), "tuong_phan": float(c[trong].std() / max(c[vanh].std(), 1e-6)),
            "canh": float(mag[trong].mean() / max(mag[vanh].mean(), 1e-6))}


def gom_lv():
    import yaml
    from autoline import be_rong_soi as BR
    cf = yaml.safe_load((ROOT / "configs/stage1_nhap.yaml").read_text(encoding="utf-8"))["gop_vet_dai"]
    soi = {k: v["soi_px"] for k, v in KS._r(cf["bang_soi"])["video"].items()}
    out = {"crushed": [], "long scratch": []}
    for ten, f_nhan, f_ds, k in KS.LV:
        path = {a["ma"]: a["path"] for a in KS._r(f_ds)[k]}
        for ma, v in KS._r(f_nhan)["anh"].items():
            s = soi.get(BR.khoa_video(path[ma]))
            bx = [b for b in v["box"] if b["lop"] in out]
            if not s or not bx:
                continue
            g = np.asarray(Image.open(ROOT / "data/raw/linevue" / path[ma]).convert("L"), dtype=np.float32)
            for b in bx:
                f = dac_trung(g, b["bbox"], s)
                if f:
                    out[b["lop"]].append(f)
    return out


def gom_hy():
    out = {"crushed": [], "long scratch": []}
    for cap in (1, 2, 3):
        d = json.loads((ROOT / f"data/raw/cableinspect_ad/cable_{cap}.json").read_text(encoding="utf-8"))
        cat = {c["id"]: c["name"] for c in d["categories"]}
        im = {i["id"]: i for i in d["images"]}
        theo = {}
        for a in d["annotations"]:
            if cat[a["category_id"]] in out:
                theo.setdefault(a["image_id"], []).append((cat[a["category_id"]], a["bbox"]))
        for iid, bx in theo.items():
            g = np.asarray(Image.open(ROOT / "data/raw/cableinspect_ad" / im[iid]["file_name"]).convert("L"), dtype=np.float32)
            for lop, b in bx:
                f = dac_trung(g, b, KS.HY_SOI)
                if f:
                    out[lop].append(f)
    return out


def tom(g):
    ket = {"so_box": {k: len(v) for k, v in g.items()}}
    for t in DT:
        c = [x[t] for x in g["crushed"]]
        s = [x[t] for x in g["long scratch"]]
        a = TC.auc(c, s)
        ket[t] = {"trung_vi_crushed": round(float(np.median(c)), 3), "trung_vi_scratch": round(float(np.median(s)), 3),
                  "auc": a, "do_tach": round(max(a, 1 - a), 3)}
    return ket


def ve(lv, hy, ket):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    fig, axs = plt.subplots(2, len(DT), figsize=(18, 6))
    for r, (ten, g) in enumerate((("LineVue", lv), ("Hydro", hy))):
        for j, t in enumerate(DT):
            ax = axs[r, j]
            ax.boxplot([[x[t] for x in g["crushed"]], [x[t] for x in g["long scratch"]]], tick_labels=["crushed", "scratch"], showfliers=False)
            ax.set_title(f"{ten} · {t}\nđộ tách {ket[ten.lower()][t]['do_tach']}", fontsize=9)
    fig.suptitle("Nội dung trong box: crushed vs long scratch (tỉ số trong / vành; độ tách 0,5 = không tách · 1 = tách hết)", fontsize=11)
    fig.tight_layout()
    fig.savefig(HERE / "hinh" / "noi_dung_crushed.png", dpi=110)


def main():
    lv, hy = gom_lv(), gom_hy()
    ket = {"linevue": tom(lv), "hydro": tom(hy)}
    ve(lv, hy, ket)
    (HERE / "do_noi_dung_crushed.json").write_text(json.dumps(ket, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(ket, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
