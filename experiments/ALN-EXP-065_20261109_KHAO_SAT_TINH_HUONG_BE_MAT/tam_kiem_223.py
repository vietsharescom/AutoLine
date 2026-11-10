"""ALN-223 / CT-028 — tấm kiểm ngưỡng đo pixel: Andy chấm bằng mắt ~40 vết trải đều tỉ lệ tương phản.

Nguồn vết: đo pixel v3 với ứng viên z ≥ 2,0 (hạ từ 2,5 — vết 5 F082 rớt ở v3) trên pilot T11 23 ảnh (mask SAM EXP-019)
+ F023 + ảnh Andy f00082426. KHÔNG dùng E3 / Q4 (F082 thuộc Q4 → không đưa vào tấm kiểm).
Chọn: chỉ vết TỐI · 8 ngăn tỉ lệ tương phản 0,10–0,90 × 5 vết · tối đa 3 vết / ảnh · seed 20261110 · thứ tự xáo.
Mỗi ô: crop ±1,5 sợi quanh vết, phóng to; trái = ảnh gốc màu không dấu; phải = cùng chỗ + khung rỗng đỏ (không dấu +).
Hình KHÔNG ghi số đo (Andy chấm mù). Khoá ô → số đo: runs/ALN-EXP-065/tam_kiem_223/khoa.json.
Ra: figs/tam_kiem_223/trang_1…4.png + tam_kiem_223_phieu.csv (Andy điền). CPU, 0 USD.
"""
from __future__ import annotations

import csv
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image

EXP = Path(__file__).resolve().parent
ROOT = EXP.parents[1]
sys.path.insert(0, str(EXP))
sys.path.insert(0, str(ROOT / "src"))
import nen_theo_soi_v3 as V3  # noqa: E402
import pixel_vet as PV  # noqa: E402

OUT = ROOT / "runs/ALN-EXP-065/tam_kiem_223"
FIG = EXP / "figs/tam_kiem_223"
K_UNG_VIEN = 2.0
NGAN = np.linspace(0.10, 0.90, 9)
MOI_NGAN, MOI_ANH, SEED = 5, 3, 20261110
MEP_SOI = 0.25   # bỏ vết có pixel cách mép mask dải cáp < 0,25 sợi (lượt 1 xem hình: 6 / 10 ô trang 1 nằm trên đường mép cáp ↔ nền)


def _mod(glob, ten):
    import importlib.util
    p = next((ROOT / "experiments").glob(glob))
    s = importlib.util.spec_from_file_location(ten, p)
    m = importlib.util.module_from_spec(s)
    sys.modules[ten] = m
    s.loader.exec_module(m)
    return m


def do_tat_ca():
    import yaml
    from autoline import be_rong_soi as BR
    V3.K = K_UNG_VIEN
    cf = yaml.safe_load((ROOT / "configs/stage1_nhap.yaml").read_text(encoding="utf-8"))["gop_vet_dai"]
    bang = json.loads((ROOT / cf["bang_soi"]).read_text(encoding="utf-8"))["video"]
    G6 = _mod("ALN-EXP-046_*/g.py", "g046")
    anh, *_r, mdir, _s, _n = G6.nap_tap("pilot")
    ds = []
    for a in anh:
        soi = (bang.get(BR.khoa_video(a["path"])) or {}).get("soi_px")
        if soi:
            ds.append((a["ma"], {"path": a["path"], "box": None, "soi": soi}, np.asarray(Image.open(mdir / f"{a['ma']}.png")) > 0))
    c = PV.o_tu_ma("F023")
    ds.append(("F023", c, None))
    soi = (bang.get(BR.khoa_video(V3.ANDY)) or {}).get("soi_px", 69.3)
    ds.append(("ANDY_f00082426", {"path": V3.ANDY, "box": None, "soi": soi}, None))
    from scipy import ndimage as ndi
    vet, bo_mep = [], 0
    for ma, c, mk in ds:
        fj = OUT / "pixel" / f"{ma}.json"
        if fj.exists():
            k = json.loads(fj.read_text(encoding="utf-8"))
        else:
            k = V3.do(ma, dict(c), mask=mk, out=OUT / "pixel", ve_hinh=False)
        if not k:
            continue
        mk = mk if mk is not None else V3.mask_cap(k["anh"])
        d_mep = ndi.distance_transform_edt(mk)          # px tới mép mask dải cáp
        for v in k["vet"]:
            if v["loai"] != "toi":
                continue
            bx, by, bw, bh = v["x"]
            d = float(d_mep[by:by + bh, bx:bx + bw].min()) / k["soi_px"]
            if d < MEP_SOI:      # vết nằm trên đường mép cáp ↔ nền (bóng mép mặt trụ) — không đưa vào tấm kiểm
                bo_mep += 1
                continue
            vet.append({**v, "nguon": ma, "anh": k["anh"], "soi_px": k["soi_px"], "mep_soi": round(d, 3)})
        print(ma, k["so_vet_toi"], "vết tối", flush=True)
    print("bỏ vì sát mép cáp <", MEP_SOI, "sợi:", bo_mep)
    return vet, bo_mep


def chon(vet):
    rng = np.random.default_rng(SEED)
    chon_, dem_anh = [], {}
    for lo, hi in zip(NGAN[:-1], NGAN[1:]):
        nhom = [v for v in vet if lo <= v["ti_le_tuong_phan"] < hi]
        rng.shuffle(nhom)
        n = 0
        for v in nhom:
            if dem_anh.get(v["nguon"], 0) >= MOI_ANH:
                continue
            chon_.append(v)
            dem_anh[v["nguon"]] = dem_anh.get(v["nguon"], 0) + 1
            n += 1
            if n == MOI_NGAN:
                break
    rng.shuffle(chon_)
    for i, v in enumerate(chon_, 1):
        v["o"] = f"K{i:02d}"
    return chon_


def ve(chon_):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    FIG.mkdir(parents=True, exist_ok=True)
    for t in range(0, len(chon_), 10):
        nhom = chon_[t:t + 10]
        fig, ax = plt.subplots(4, 5, figsize=(17, 15))
        for j in range(20):
            ax.flat[j].axis("off")
        for j, v in enumerate(nhom):
            im = np.asarray(Image.open(PV.ANH / v["anh"]).convert("RGB"))
            H, W = im.shape[:2]
            bx, by, bw, bh = v["x"]
            m = int(1.5 * v["soi_px"])
            cx, cy = bx + bw / 2, by + bh / 2
            r = max(m, int(max(bw, bh) / 2 + 0.5 * v["soi_px"]))
            x0, x1 = int(max(0, cx - r)), int(min(W, cx + r))
            y0, y1 = int(max(0, cy - r)), int(min(H, cy + r))
            crop = im[y0:y1, x0:x1]
            hang, cot = (j // 5) * 2, j % 5
            a1, a2 = ax[hang, cot], ax[hang + 1, cot]
            a1.imshow(crop, interpolation="lanczos"); a1.set_title(f"{v['o']} — gốc", fontsize=11, fontweight="bold")
            a2.imshow(crop, interpolation="lanczos"); a2.set_title(f"{v['o']} — khung = vết máy chọn", fontsize=9)
            a2.add_patch(plt.Rectangle((bx - x0 - 3, by - y0 - 3), bw + 6, bh + 6, fill=False, ec="red", lw=1.4))
        fig.suptitle(f"Tấm kiểm ALN-223 — trang {t // 10 + 1}: mỗi ô chấm (1) RÕ / MỜ / KHÔNG THẤY · (2) LỖI / KHÔNG / KHÔNG CHẮC\n"
                     "so mốc mắt: vết 5 F082 = RÕ · vết 6 F082 = MỜ. Không ghi số đo trên hình (chấm mù).", fontsize=12)
        fig.tight_layout()
        fig.savefig(FIG / f"trang_{t // 10 + 1}.png", dpi=80)
        plt.close(fig)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "pixel").mkdir(exist_ok=True)
    vet, bo_mep = do_tat_ca()
    chon_ = chon(vet)
    (OUT / "khoa.json").write_text(json.dumps({"k_ung_vien": K_UNG_VIEN, "seed": SEED, "tong_vet_toi": len(vet),
                                               "bo_sat_mep": bo_mep, "mep_soi": MEP_SOI,
                                               "o": chon_}, ensure_ascii=False, indent=1), encoding="utf-8")
    ve(chon_)
    with open(EXP / "tam_kiem_223_phieu.csv", "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(["o", "thay (ro / mo / khong)", "loi (co / khong / khong_chac)", "ghi_chu"])
        for v in chon_:
            w.writerow([v["o"], "", "", ""])
    hist = np.histogram([v["ti_le_tuong_phan"] for v in chon_], NGAN)[0].tolist()
    print("tổng vết tối", len(vet), "· chọn", len(chon_), "· theo ngăn", hist)


if __name__ == "__main__":
    main()
