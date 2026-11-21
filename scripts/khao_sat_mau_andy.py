#!/usr/bin/env python3
"""Khảo sát đặc tính nổi bật cho MỘT THƯ MỤC MẪU Andy chỉ (dùng chung — Andy Tin #2686 trở đi).

    python scripts/khao_sat_mau_andy.py "Suoc noi gan"     → runs/STAGE1/khao_sat_mau_andy/<tên>/{do.csv, auc.csv}

V = ảnh trong data/raw/linevue/<tên> · R = ảnh good CÙNG VIDEO (tự nhận từ tên tệp) còn lại, bỏ mọi thư mục mẫu Andy khác.
Mask cáp SAM (lo_X140F/dai_cap); ảnh không mask → dải cột trung vị mask cùng video. Đặc tính = khao_sat_vung_day_dac.dac_trung
(vạch sáng / tối · chấm sáng / tối · nhám · p90 · coh · ô lớn nhất) + thêm cho vết NỔI / LÕM nhỏ:
  cap_st     CẶP chấm sáng + chấm tối cách nhau ≤ 8 px / sợi² (bóng đổ của chỗ gồ / lõm dưới ánh sáng xiên)
  log_dom    đốm LoG (σ 2–4 px, |phản hồi| ≥ 6) / sợi² — đốm tròn nhỏ bất kể sáng / tối
  log_manh   trung vị |phản hồi| LoG của đốm (độ rõ)
"""
import json
import re
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import cv2
import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import khao_sat_vung_day_dac as KV  # noqa: E402

KHO = ROOT / "data" / "raw" / "linevue"
X140F = ROOT / "runs" / "STAGE1" / "lo_X140F"
THU_MUC_MAU = ("Vung day dac", "Suoc doc", "Big cable", "Little cable", "Abrassion", "Suoc noi gan", "Crush")
SOI = 69.3


def video(ten: str) -> str:
    m = re.search(r"(inspection_\d+|old_old_video_\d+|old_defect_folder)", ten)
    return m.group(1) if m else "?"


def tam_cham(L, m, sang: bool):
    L8 = np.clip(L * 2.55, 0, 255).astype(np.uint8)
    nen = cv2.medianBlur(L8, 15).astype(np.float32) / 2.55
    b = (((L - nen) if sang else (nen - L)) >= 12) & m
    n, lb, st, ct = cv2.connectedComponentsWithStats(b.astype(np.uint8), 8)
    ok = [(ct[i][0], ct[i][1]) for i in range(1, n) if 3 <= st[i, 4] <= 150 and max(st[i, 2], st[i, 3]) <= 25]
    return np.array(ok) if ok else np.zeros((0, 2))


def them(p: Path, m: np.ndarray) -> dict:
    L = cv2.GaussianBlur(cv2.cvtColor(cv2.imread(str(p)).astype(np.float32) / 255, cv2.COLOR_BGR2Lab)[:, :, 0], (0, 0), 0.8)
    m = cv2.erode(m.astype(np.uint8), np.ones((21, 21), np.uint8)).astype(bool)
    dt = m.sum() / SOI ** 2
    s, t = tam_cham(L, m, True), tam_cham(L, m, False)
    cap = 0
    if len(s) and len(t):
        d = np.sqrt(((s[:, None, :] - t[None, :, :]) ** 2).sum(-1))
        cap = int((d.min(1) <= 8).sum())
    best = np.zeros_like(L)
    for sg in (2, 3, 4):
        r = np.abs(cv2.Laplacian(cv2.GaussianBlur(L, (0, 0), sg), cv2.CV_32F)) * sg ** 2
        best = np.maximum(best, r)
    pk = (best == cv2.dilate(best, np.ones((7, 7), np.uint8))) & (best >= 6) & m
    return {"cap_st": cap / dt, "log_dom": pk.sum() / dt, "log_manh": float(np.median(best[pk])) if pk.any() else 0.0}


def deposit(p: Path, m: np.ndarray) -> dict:
    """Đặc tính DEPOSIT (Andy Tin #2696): MẢNG TỐI = tối hơn nền lớn (median 41 px) ≥ 15 L*, mảng ≥ 0,05 sợi² · màu trong mảng."""
    lab = cv2.cvtColor(cv2.imread(str(p)).astype(np.float32) / 255, cv2.COLOR_BGR2Lab)
    L, a, b = lab[:, :, 0], lab[:, :, 1], lab[:, :, 2]
    m = cv2.erode(m.astype(np.uint8), np.ones((21, 21), np.uint8)).astype(bool)
    nen = cv2.medianBlur(np.clip(L * 2.55, 0, 255).astype(np.uint8), 41).astype(np.float32) / 2.55
    toi = ((nen - L) >= 15) & m
    n, lb, st, _ = cv2.connectedComponentsWithStats(toi.astype(np.uint8), 8)
    nho = 0.05 * SOI ** 2
    giu = [i for i in range(1, n) if st[i, 4] >= nho]
    mang = np.isin(lb, giu) if giu else np.zeros_like(toi)
    dt = m.sum() / SOI ** 2
    ngoai = m & ~mang
    r = {"mang_toi_ti": float(mang.sum() / max(m.sum(), 1) * 100), "mang_toi_so": len(giu) / dt,
         "mang_toi_max_soi2": float(max([st[i, 4] for i in giu], default=0) / SOI ** 2),
         "L_p10": float(np.percentile(L[m], 10)), "C_p90": float(np.percentile(np.hypot(a, b)[m], 90))}
    if mang.any():
        r |= {"mang_b": float(b[mang].mean() - b[ngoai].mean()), "mang_a": float(a[mang].mean() - a[ngoai].mean()),
              "mang_do_toi": float((nen - L)[mang].mean())}
    else:
        r |= {"mang_b": 0.0, "mang_a": 0.0, "mang_do_toi": 0.0}
    return r


def do(arg):
    p, mp, band, nhom = arg
    H, W = cv2.imread(str(p), 0).shape
    mk = cv2.imread(str(mp), 0) if mp else None
    if mk is not None and mk.shape != (H, W):
        mk = None
    if mk is None and band is not None and band[1] > W:
        band = None
    if mk is None and band is None:  # video không có mask SAM nào → dò dải cáp theo màu (dải gần giữa ảnh)
        from khao_sat_mau_soi import dai_cap
        d = dai_cap(cv2.cvtColor(cv2.imread(str(p)).astype(np.float32) / 255, cv2.COLOR_BGR2Lab))
        band = d if d else (int(W * 0.42), int(W * 0.6))
    if mk is None:
        mk = np.zeros((H, W), np.uint8)
        mk[:, band[0]:band[1]] = 1
    m = mk > 0
    r = {"anh": p.name, "video": video(p.name), "nhom": nhom} | KV.dac_trung(p, m) | them(p, m) | deposit(p, m)
    return {k: (round(v, 4) if isinstance(v, float) else v) for k, v in r.items()}


def main():
    import pandas as pd
    ten = sys.argv[1]
    vdir = KHO / ten
    out = ROOT / "runs" / "STAGE1" / "khao_sat_mau_andy" / ten.replace(" ", "_").replace("/", "_")
    # danh sách mẫu lưu (configs/mau_andy_v0.yaml) — thư mục mẫu Andy có thể đã dọn; ảnh là bản sao good/
    import yaml
    ds_mau = yaml.safe_load((ROOT / "configs" / "mau_andy_v0.yaml").read_text(encoding="utf-8"))["nhom"]
    if vdir.exists():
        v_ten = {p.name for p in vdir.glob("*.jpg")}
    else:
        v_ten, vdir = set(ds_mau[ten]["anh"]), KHO / "good"
    if not v_ten:
        raise SystemExit(f"[khao_sat_mau_andy] {ten}: không có ảnh")
    vids = {video(t) for t in v_ten}
    bo = set().union(*[set(v["anh"]) for k, v in ds_mau.items() if k != ten])
    bo |= set().union(*[{p.name for p in (KHO / d).glob("*.jpg")} for d in THU_MUC_MAU if d != ten and (KHO / d).exists()])
    ds = json.loads((X140F / "danh_sach.json").read_text(encoding="utf-8"))["anh"]
    band, viec = {}, []
    for v in vids:
        xs = []
        for a in ds:
            if video(a["path"]) != v:
                continue
            mk = cv2.imread(str(X140F / "dai_cap" / "mask" / f"{a['ma']}.png"), 0)
            if mk is not None:
                c = np.where((mk > 0).mean(0) > 0.5)[0]
                if len(c):
                    xs.append((c.min(), c.max()))
        band[v] = (int(np.median([x[0] for x in xs])), int(np.median([x[1] for x in xs]))) if xs else None
    co = set()
    for a in ds:
        t = Path(a["path"]).name
        if a["thu_muc"] != "good" or video(t) not in vids or t in bo:
            continue
        viec.append((KHO / a["path"], X140F / "dai_cap" / "mask" / f"{a['ma']}.png", None, "V" if t in v_ten else "R"))
        co.add(t)
    ma_anh = {Path(x["path"]).name: x["ma"] for x in ds}   # ảnh V (kể cả anomaly) có mask SAM thì dùng
    viec += [(vdir / t, (X140F / "dai_cap" / "mask" / f"{ma_anh[t]}.png") if t in ma_anh else None, band.get(video(t)), "V")
             for t in sorted(v_ten - co)]
    import os
    if os.environ.get("CUNG_MASK"):  # mọi ảnh (V + R) cùng một kiểu mask: dải trung vị video / dò theo màu — khử lệch mask SAM ↔ dự phòng
        viec = [(p_, None, band.get(video(p_.name)), n_) for p_, _, _, n_ in viec]
        out = out.parent / (out.name + "_cung_mask")
    with ProcessPoolExecutor() as ex:
        rows = list(ex.map(do, viec, chunksize=4))
    df = pd.DataFrame(rows)
    out.mkdir(parents=True, exist_ok=True)
    df.to_csv(out / "do.csv", index=False, encoding="utf-8")
    V, R = df[df.nhom == "V"], df[df.nhom == "R"]
    res = []
    for c in [c for c in df.columns if c not in ("anh", "video", "nhom")]:
        row = {"dac_tinh": c, "auc": round(KV.auc(V[c], R[c]), 3), "V_p10": round(float(V[c].quantile(0.1)), 3), "V_p50": round(float(V[c].median()), 3),
               "R_p50": round(float(R[c].median()), 3), "R_p90": round(float(R[c].quantile(0.9)), 3)}
        for v in sorted(vids):  # AUC trong từng video (khử ánh sáng video)
            Vv, Rv = V[V.video == v], R[R.video == v]
            row[f"auc_{v}"] = round(KV.auc(Vv[c], Rv[c]), 3) if len(Vv) and len(Rv) else None
        res.append(row)
    res = sorted(res, key=lambda r: -abs(r["auc"] - 0.5))
    pd.DataFrame(res).to_csv(out / "auc.csv", index=False, encoding="utf-8")
    print(f"{ten}: V {len(V)} ({len(v_ten - co)} mask trung vị) · R {len(R)} good cùng video {sorted(vids)} · theo video V/R:",
          {v: (int((V.video == v).sum()), int((R.video == v).sum())) for v in sorted(vids)})
    for r in res:
        print(r)
    return 0


if __name__ == "__main__":
    sys.exit(main())
