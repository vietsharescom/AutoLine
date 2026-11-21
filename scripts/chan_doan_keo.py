#!/usr/bin/env python3
"""Chẩn đoán "cáp biến màu do keo cao su" v0 (Andy Tin #2656) — ngưỡng ở configs/chan_doan_keo_v0.yaml.

Dấu hiệu (đo trên Y143-02): mặt cáp TỐI ĐI đột ngột qua một ranh ngang (vuông góc trục cáp), sắc màu a* / b* gần như
không đổi, vân sợi vẫn còn. Chỉ xử lý cáp dọc ảnh (cáp ngang → xoay 90°).

    python scripts/chan_doan_keo.py anh1.jpg [anh2.jpg ...]
    python scripts/chan_doan_keo.py --kho          # toàn bộ data/raw/linevue/{good,anomaly} → runs/STAGE1/chan_doan_keo/ket_qua.json
"""
import argparse
import json
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import cv2
import numpy as np
import yaml

ROOT = Path(__file__).resolve().parent.parent
CFG = ROOT / "configs" / "chan_doan_keo_v0.yaml"
KHO = ROOT / "data" / "raw" / "linevue"
OUT = ROOT / "runs" / "STAGE1" / "chan_doan_keo"


def nap():
    return yaml.safe_load(CFG.read_text(encoding="utf-8"))


def vung_cap(lab: np.ndarray, v: dict):
    """Dải cột cáp: chạy dài nhất có trung vị b* < b_max, thu vào mỗi mép. None nếu không thấy."""
    b = np.convolve(np.median(lab[:, :, 2], 0), np.ones(15) / 15, "same")
    ok = b < v["b_max"]
    tot, cur, s0 = (0, 0), 0, 0
    for x, o in enumerate(list(ok) + [False]):
        if o:
            if cur == 0:
                s0 = x
            cur += 1
        else:
            if cur > tot[1] - tot[0]:
                tot = (s0, s0 + cur)
            cur = 0
    x0, x1 = tot
    if x1 - x0 < v["rong_min"]:
        return None
    t = int((x1 - x0) * v["thu_vao"])
    return x0 + t, x1 - t


def _canh(L):
    gy, gx = np.gradient(L)
    return float(np.hypot(gx, gy).mean())


def chan_doan_lab(lab: np.ndarray, cfg: dict) -> dict:
    n, v = cfg["nguong"], cfg["vung_cap"]
    vc = vung_cap(lab, v)
    if vc is None:
        return {"cap": None, "nghi_keo": False, "ly_do": "không tìm thấy dải cáp dọc"}
    x0, x1 = vc
    S = lab[:, x0:x1]
    Lr, ar, br = (S[:, :, k].mean(1) for k in range(3))
    W, K, H = n["W"], n["KHE"], lab.shape[0]
    tot = None
    for y in range(W + K, H - W - K, 5):
        tr, du = slice(y - K - W, y - K), slice(y + K, y + K + W)
        dL = Lr[du].mean() - Lr[tr].mean()
        if tot is None or abs(dL) > abs(tot[1]):
            tot = (y, dL, tr, du)
    if tot is None:
        return {"cap": [x0, x1], "nghi_keo": False, "ly_do": "ảnh quá thấp"}
    y, dL, tr, du = tot
    sang, toi = (tr, du) if dL < 0 else (du, tr)
    dab = float(np.hypot(ar[du].mean() - ar[tr].mean(), br[du].mean() - br[tr].mean()))
    ti_canh = _canh(S[toi, :, 0]) / max(_canh(S[sang, :, 0]), 1e-6)
    # bề rộng ranh: từ tâm y đi ra hai phía tới khi đường L (làm mượt 31 hàng) đạt 80 % mức sáng / 20 % mức tối
    Ls = np.convolve(Lr, np.ones(31) / 31, "same")
    lo, hi = Lr[sang].mean(), Lr[toi].mean()
    t = (Ls - hi) / (lo - hi + 1e-6)  # 1 = sáng, 0 = tối
    huong_sang = -1 if dL < 0 else 1  # phía sáng ở trên (dL < 0) → đi lên
    a_, b_ = y, y
    while 0 < a_ < H - 1 and abs(a_ - y) < 200 and t[a_] < 0.8:
        a_ += huong_sang
    while 0 < b_ < H - 1 and abs(b_ - y) < 200 and t[b_] > 0.2:
        b_ -= huong_sang
    rong = abs(a_ - b_)
    # độ đều theo bề ngang: tỉ lệ cột (khối 10 px) cùng chiều tối đi ≥ 50 % bước chung — keo phủ cả vòng, deposit chỉ là cục
    cot = S[du, :, 0].mean(0) - S[tr, :, 0].mean(0)
    k = max(1, len(cot) // 10)
    cot = cot[: k * 10].reshape(k, 10).mean(1)
    deu = float(np.mean(np.sign(dL) * cot >= 0.5 * abs(dL)))
    dat = {"deu": bool(deu >= n["deu_min"]), "dL": bool(abs(dL) >= n["dL_min"]), "dab": bool(dab <= n["dab_max"]), "ti_canh": bool(ti_canh >= n["ti_canh_min"]),
           "ranh": bool(rong <= n["ranh_rong_max"])}
    return {"cap": [int(x0), int(x1)], "ranh_y": int(y), "dL": round(float(abs(dL)), 2), "dab": round(dab, 2),
            "ti_canh": round(float(ti_canh), 2), "ranh_rong": rong, "deu": round(deu, 2), "dat": dat, "nghi_keo": all(dat.values())}


def chan_doan(p, cfg=None) -> dict:
    cfg = cfg or nap()
    bgr = cv2.imread(str(p))
    if bgr is None:
        return {"anh": str(p), "loi": "không đọc được"}
    lab = cv2.cvtColor(bgr.astype(np.float32) / 255, cv2.COLOR_BGR2Lab)
    r = chan_doan_lab(lab, cfg)
    if r["cap"] is None:  # thử cáp ngang
        r2 = chan_doan_lab(np.ascontiguousarray(np.rot90(lab)), cfg)
        if r2["cap"] is not None:
            r = r2 | {"xoay": 90}
    return {"anh": str(Path(p).relative_to(ROOT)) if Path(p).is_absolute() else str(p)} | r


def _mot(p):
    return chan_doan(p, nap())


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("anh", nargs="*")
    ap.add_argument("--kho", action="store_true")
    a = ap.parse_args(argv)
    cfg = nap()
    if a.kho:
        ds = sorted(KHO.glob("good/*.jpg")) + sorted(KHO.glob("anomaly/*.jpg"))
        with ProcessPoolExecutor() as ex:
            kq = list(ex.map(_mot, ds, chunksize=16))
        OUT.mkdir(parents=True, exist_ok=True)
        (OUT / "ket_qua.json").write_text(json.dumps({"cau_hinh": str(CFG.relative_to(ROOT)), "phien_ban": cfg["phien_ban"], "anh": kq},
                                                     ensure_ascii=False, indent=1), encoding="utf-8")
        for th in ("good", "anomaly"):
            k = [r for r in kq if f"/{th}/" in r["anh"].replace("\\", "/")]
            print(f"[chan_doan_keo v{cfg['phien_ban']}] {th}: {len(k)} ảnh · không thấy cáp {sum(r.get('cap') is None for r in k)} · "
                  f"NGHI KEO {sum(bool(r.get('nghi_keo')) for r in k)}")
        return 0
    for p in a.anh:
        print(json.dumps(chan_doan(p, cfg), ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
