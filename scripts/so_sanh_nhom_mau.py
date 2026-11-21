#!/usr/bin/env python3
"""So 2 nhóm ảnh mẫu Andy chỉ (Andy Tin #2691 trở đi — nhóm lỗi tách từ ANOMALY ↔ cùng dạng ở GOOD): đặc tính nào làm ảnh
bị xếp anomaly (không đạt) thay vì good (đạt) → ngưỡng đạt / không đạt.

    python scripts/so_sanh_nhom_mau.py anomaly/Abrassion Abrassion      # A = thư mục (tương đối data/raw/linevue) · B = nhóm trong mau_andy_v0.yaml
    → runs/STAGE1/so_sanh_nhom_mau/<A>__<B>/{do.csv, auc.csv}

Đặc tính = khao_sat_abrasion_bien.do (hai biên: sáng · vạch · rãnh · nhám) + khao_sat_vung_day_dac.dac_trung (toàn dải)
+ khao_sat_mau_andy.them (cặp sáng–tối · đốm LoG). Mask SAM (lo_X140F) hoặc dải trung vị mask cùng video.
"""
import json
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import cv2
import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import khao_sat_abrasion_bien as AB  # noqa: E402
import khao_sat_mau_andy as MA  # noqa: E402
import khao_sat_vung_day_dac as KV  # noqa: E402
import mau_andy  # noqa: E402

KHO = ROOT / "data" / "raw" / "linevue"
X140F = ROOT / "runs" / "STAGE1" / "lo_X140F"


def _mot(arg):
    p, mp, band, nhom = arg
    r = AB.do((p, mp, band, nhom))
    if "loi" in r:
        return r
    mk = cv2.imread(str(mp), 0) if mp else None
    if mk is None:
        mk = np.zeros((1080, 1920), np.uint8)
        mk[:, band[0]:band[1]] = 1
    m = mk > 0
    g = KV.dac_trung(p, m) | MA.them(p, m)
    return r | {k: round(float(v), 4) for k, v in g.items()}


def main():
    import pandas as pd
    a_dir, b_ten = sys.argv[1], sys.argv[2]
    A = sorted((KHO / a_dir).glob("*.jpg"))
    B = mau_andy.duong(b_ten)
    ds = json.loads((X140F / "danh_sach.json").read_text(encoding="utf-8"))["anh"]
    ma = {Path(a["path"]).name: a["ma"] for a in ds}
    vids = {MA.video(p.name) for p in A + B}
    band = {}
    for v in vids:
        xs = []
        for a in ds:
            if MA.video(a["path"]) == v:
                mk = cv2.imread(str(X140F / "dai_cap" / "mask" / f"{a['ma']}.png"), 0)
                if mk is not None:
                    c = np.where((mk > 0).mean(0) > 0.5)[0]
                    if len(c):
                        xs.append((c.min(), c.max()))
        band[v] = (int(np.median([x[0] for x in xs])), int(np.median([x[1] for x in xs]))) if xs else (830, 1120)
    viec = []
    for nhom, ds_p in (("A", A), ("B", B)):
        for p in ds_p:
            mp = X140F / "dai_cap" / "mask" / f"{ma[p.name]}.png" if p.name in ma else None
            viec.append((p, mp, band[MA.video(p.name)], nhom))
    with ProcessPoolExecutor() as ex:
        rows = list(ex.map(_mot, viec, chunksize=4))
    df = pd.DataFrame(rows)
    if "loi" in df:
        df = df[df["loi"].isna()].drop(columns="loi")
    out = ROOT / "runs" / "STAGE1" / "so_sanh_nhom_mau" / f"{a_dir.replace('/', '_').replace(' ', '_')}__{b_ten.replace(' ', '_')}"
    out.mkdir(parents=True, exist_ok=True)
    df.to_csv(out / "do.csv", index=False, encoding="utf-8")
    VA, VB = df[df.nhom == "A"], df[df.nhom == "B"]
    res = []
    for c in [c for c in df.columns if c not in ("anh", "nhom", "rong_cap")]:
        res.append({"dac_tinh": c, "auc_A_hon_B": round(KV.auc(VA[c], VB[c]), 3), "A_p10": round(float(VA[c].quantile(0.1)), 3),
                    "A_p50": round(float(VA[c].median()), 3), "B_p50": round(float(VB[c].median()), 3), "B_p90": round(float(VB[c].quantile(0.9)), 3)})
    res = sorted(res, key=lambda r: -abs(r["auc_A_hon_B"] - 0.5))
    pd.DataFrame(res).to_csv(out / "auc.csv", index=False, encoding="utf-8")
    print(f"A {a_dir}: {len(VA)} ảnh · B {b_ten}: {len(VB)} ảnh · mask SAM A {sum(p.name in ma for p in A)} / {len(A)}")
    for r in res[:14]:
        print(r)
    return 0


if __name__ == "__main__":
    sys.exit(main())
