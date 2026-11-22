#!/usr/bin/env python3
"""Khảo sát `anomaly/Deposit 2` (19 ảnh) — VẬT BỌC trên cáp: băng keo / cao su đen quấn · sơn / cao su cam đỏ chảy · màng xám mờ phủ
(Andy Tin #2828: "vết bọc cao su, cao su bị chảy, hay tấm metal cover cable"). CHỈ LINEVUE · 0 USD · EXPLORATORY.

Khác deposit v0 (`configs/deposit_v0.yaml`: mảng TỐI cục bộ + vân phá): vật bọc là một ĐAI NGANG phủ hết bề rộng cáp, đồng màu,
che vân sợi → nền median lớn bám theo nó nên "mảng tối cục bộ" lại THẤP. Đo theo ĐAI: cửa sổ ngang cao 1 sợi trượt dọc dải cáp
(dải trung vị mask cùng video — V và R CÙNG mask, như CUNG_MASK của khao_sat_mau_andy), mỗi ảnh lấy cửa sổ cực trị:
  cam_max   % pixel cam / đỏ (a* ≥ 20 và chroma ≥ 30) của đai nhiều nhất
  den_max   % pixel rất tối (L* < 20) của đai nhiều nhất
  van_min   năng lượng vân (trung bình |∇L| ) của đai phẳng nhất ÷ trung vị cả dải ảnh đó (≤ 1; thấp = đai bị che vân)
  deu_min   độ lệch chuẩn L* của đai đồng đều nhất ÷ trung vị cả dải ảnh đó
  coh       độ nhất quán hướng vân cả dải (khao_sat_vung_day_dac) — để so với deposit v0
Dạng (Claude nhìn ảnh, CHƯA Andy xác nhận): DEN = băng / cao su đen (inspection_40) · CAM = sơn / cao su cam đỏ · XAM = màng xám mờ.

    python scripts/khao_sat_deposit2.py → runs/STAGE1/khao_sat_mau_andy/deposit2_dai/{do.csv, auc.csv, hinh.jpg}
"""
import json
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import cv2
import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import khao_sat_mau_andy as MA  # noqa: E402
import khao_sat_vung_day_dac as KV  # noqa: E402

KHO = ROOT / "data" / "raw" / "linevue"
X140F = ROOT / "runs" / "STAGE1" / "lo_X140F"
OUT = ROOT / "runs" / "STAGE1" / "khao_sat_mau_andy" / "deposit2_dai"
SOI = MA.SOI
DANG = {  # khung → dạng (Claude nhìn, chưa Andy xác nhận)
    "f00011165": "CAM", "f00011168": "CAM", "f00067349": "CAM", "f00067352": "CAM", "f00067355": "CAM",
}


def dang(t: str) -> str:
    if "inspection_40" in t:
        return "DEN"
    return next((v for k, v in DANG.items() if k in t), "XAM")


def do(arg):
    p, band, nhom = arg
    im = cv2.imdecode(np.fromfile(str(p), np.uint8), cv2.IMREAD_COLOR)
    H, W = im.shape[:2]
    x0, x1 = band
    c = int(0.15 * (x1 - x0))                       # bỏ mép cáp (nền đất / bóng)
    lab = cv2.cvtColor(im.astype(np.float32) / 255, cv2.COLOR_BGR2Lab)
    L, a, b = (lab[:, x0 + c:x1 - c, i] for i in range(3))
    g = np.hypot(cv2.Sobel(L, cv2.CV_32F, 1, 0, ksize=3), cv2.Sobel(L, cv2.CV_32F, 0, 1, ksize=3))
    cam = ((a >= 20) & (np.hypot(a, b) >= 30)).astype(np.float32)
    den = (L < 20).astype(np.float32)
    h, buoc = int(SOI), int(SOI / 4)
    cs = range(0, H - h + 1, buoc)
    rc = [cam[y:y + h].mean() * 100 for y in cs]
    rd = [den[y:y + h].mean() * 100 for y in cs]
    rv = [g[y:y + h].mean() for y in cs]
    rs = [L[y:y + h].std() for y in cs]
    # VẾT KEO sau bóc băng (Andy Tin #2829): đai đổi màu / xỉn so với phần cáp còn lại của chính ảnh
    p90 = np.percentile(L, 90)
    rl = np.array([L[y:y + h].mean() for y in cs])
    rb = np.array([b[y:y + h].mean() for y in cs])
    rp = np.array([(L[y:y + h] >= p90).mean() * 100 for y in cs])     # % pixel bóng (sáng nhất 10 % của dải)
    keo = {"keo_L": float(np.median(rl) - rl.min()),                  # đai tối hơn trung vị (L*)
           "keo_b": float(np.abs(rb - np.median(rb)).max()),          # đai lệch vàng / xanh (b*)
           "keo_bong": float(np.median(rp) - rp.min()),               # đai mất bóng (điểm %)
           "y_keo": int(cs[int(np.argmin(rl))])}
    # MÉP BĂNG CŨ (Andy Tin #2829, Claude nhìn cận cảnh): mép thẳng NGANG cắt qua sợi xoắn → trung bình L theo hàng nhảy BẬC.
    # Sợi xoắn chéo nên trung bình hàng của cáp lành gần phẳng. bac = |TB(L) nửa sợi dưới − TB(L) nửa sợi trên| lớn nhất.
    prof = L.mean(1)
    hh = h // 2
    cum = np.concatenate([[0], np.cumsum(prof)])
    ys = np.arange(hh, H - hh)
    bac = np.abs((cum[ys + hh] - cum[ys]) - (cum[ys] - cum[ys - hh])) / hh
    keo |= {"bac": float(bac.max()), "y_bac": int(ys[int(np.argmax(bac))] - h // 2)}
    m = np.zeros((H, W), bool)
    m[:, x0:x1] = True
    kv = KV.dac_trung(p, m)
    return {"anh": p.name, "video": MA.video(p.name), "nhom": nhom, "dang": dang(p.name) if nhom == "V" else "good",
            "cam_max": round(max(rc), 2), "den_max": round(max(rd), 2),
            "van_min": round(min(rv) / (np.median(rv) + 1e-6), 3), "deu_min": round(min(rs) / (np.median(rs) + 1e-6), 3),
            "coh": round(float(kv["coh"]), 4), "y_cam": int(cs[int(np.argmax(rc))]), "y_den": int(cs[int(np.argmax(rd))]),
            "y_van": int(cs[int(np.argmin(rv))])} | {k: (round(v, 3) if isinstance(v, float) else v) for k, v in keo.items()}


def main() -> int:
    import pandas as pd
    import yaml
    vdir = KHO / "anomaly" / "Deposit 2"
    v_ten = sorted(p.name for p in vdir.glob("*.jpg"))
    vids = {MA.video(t) for t in v_ten}
    ds_mau = yaml.safe_load((ROOT / "configs" / "mau_andy_v0.yaml").read_text(encoding="utf-8"))["nhom"]
    bo = set().union(*[set(v["anh"]) for v in ds_mau.values()])
    bo |= set().union(*[{p.name for p in (KHO / d).glob("*.jpg")} for d in MA.THU_MUC_MAU if (KHO / d).exists()])
    ds = json.loads((X140F / "danh_sach.json").read_text(encoding="utf-8"))["anh"]
    band = {}
    for v in vids:   # dải trung vị mask SAM cùng video (như khao_sat_mau_andy)
        xs = []
        for a in ds:
            if MA.video(a["path"]) == v:
                mk = cv2.imread(str(X140F / "dai_cap" / "mask" / f"{a['ma']}.png"), 0)
                if mk is not None:
                    cc = np.where((mk > 0).mean(0) > 0.5)[0]
                    if len(cc):
                        xs.append((cc.min(), cc.max()))
        band[v] = (int(np.median([x[0] for x in xs])), int(np.median([x[1] for x in xs])))
    viec = [(vdir / t, band[MA.video(t)], "V") for t in v_ten]
    viec += [(KHO / a["path"], band[MA.video(a["path"])], "R") for a in ds
             if a["thu_muc"] == "good" and MA.video(a["path"]) in vids and Path(a["path"]).name not in bo]
    with ProcessPoolExecutor() as ex:
        df = pd.DataFrame(list(ex.map(do, viec, chunksize=4)))
    OUT.mkdir(parents=True, exist_ok=True)
    df.to_csv(OUT / "do.csv", index=False, encoding="utf-8")
    R = df[df.nhom == "R"]
    res = []
    for d in ("DEN", "CAM", "XAM", "TAT_CA"):
        V = df[df.nhom == "V"] if d == "TAT_CA" else df[df.dang == d]
        Rv = R[R.video.isin(V.video.unique())]   # good CÙNG video với nhóm
        for c in ("cam_max", "den_max", "van_min", "deu_min", "coh", "keo_L", "keo_b", "keo_bong", "bac"):
            res.append({"dang": d, "n_V": len(V), "n_R": len(Rv), "dac_tinh": c, "auc": round(KV.auc(V[c], Rv[c]), 3),
                        "V_min": V[c].min(), "V_p50": round(float(V[c].median()), 3), "V_max": V[c].max(),
                        "R_p50": round(float(Rv[c].median()), 3), "R_p01": round(float(Rv[c].quantile(0.01)), 3),
                        "R_p99": round(float(Rv[c].quantile(0.99)), 3), "R_max": Rv[c].max(), "R_min": Rv[c].min()})
    pd.DataFrame(res).to_csv(OUT / "auc.csv", index=False, encoding="utf-8")
    print(df[df.nhom == "V"][["anh", "dang", "den_max", "cam_max", "keo_L", "bac"]].to_string())
    print(pd.DataFrame(res).to_string())
    return 0


if __name__ == "__main__":
    sys.exit(main())
