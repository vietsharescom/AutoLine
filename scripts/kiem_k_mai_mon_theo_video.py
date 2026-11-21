#!/usr/bin/env python3
"""Mài mòn KHÔNG ĐẠT theo QĐ 401: điểm k_v chuẩn hoá theo good CÙNG VIDEO, 2 mức (defect_spec ABRASION.nguong_chot_qd399.nang_theo_video_qd401).

Áp lên 2 bộ mẫu Andy đã đo (cùng mask, `khao_sat_vung_day_dac.dac_trung`):
  Abrassion  : runs/STAGE1/so_sanh_nhom_mau/anomaly_Abrassion__Abrassion/do_cung_mask.csv  (A 17 lỗi ↔ B 82 mài mòn good)
  Abrasion 3 : runs/STAGE1/khao_sat_mau_andy/anomaly_Abrasion_3_cung_mask/do.csv           (V 34 lỗi ↔ R good cùng video)
Ra: bảng mức từng ảnh + tấm ảnh minh hoạ (đỏ = vạch tối mảnh · khung vàng = ô vạch sáng dày nhất · nhãn k_v / mức).

    python scripts/kiem_k_mai_mon_theo_video.py   → runs/STAGE1/k_mai_mon_video/{muc.csv, minh_hoa.jpg}
"""
import sys
from pathlib import Path

import cv2
import numpy as np
import pandas as pd
import yaml

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
OUT = ROOT / "runs/STAGE1/k_mai_mon_video"
KHO = ROOT / "data/raw/linevue"
MU: set = set()
BO = {"Abrassion": ("so_sanh_nhom_mau/anomaly_Abrassion__Abrassion/do_cung_mask.csv", "A", "B"),
      "Abrasion 3": ("khao_sat_mau_andy/anomaly_Abrasion_3_cung_mask/do.csv", "V", "R"),
      # Tin #2737: nền good inspection_14 (106 ảnh good/) đo bổ sung — scripts/bo_sung_nen_mai_mon.py; inspection_09 loại (dải cáp dò màu lệch 309 ↔ 178 px)
      "Abrasion 3 (nền bổ sung)": ("k_mai_mon_video/bo_sung_nen.csv", "V", "R")}
LOAI_VIDEO = {"Abrasion 3 (nền bổ sung)": {"inspection_09", "inspection_14"}}   # _14 = video Gold vẽ mù (G14V1 / GE20) — KHÔNG hiệu chỉnh ngưỡng (CA-062)


def anh_ve_mu() -> set:
    """Tên ảnh thuộc lô vẽ mù / Gold _14 (runs/STAGE1/lo_*G14* · lo_GE20) — không tính, không hiện (CA-061 / CA-062)."""
    import glob, json
    out = set()
    for f in glob.glob(str(ROOT / "runs/STAGE1/lo_*/danh_sach.json")):
        lo = Path(f).parent.name
        if "G14" in lo or lo == "lo_GE20":
            out |= {Path(a["path"]).name for a in json.loads(Path(f).read_text(encoding="utf-8"))["anh"]}
    return out


def nguong() -> dict:
    s = yaml.safe_load((ROOT / "configs/ref018_v3/defect_spec.yaml").read_text(encoding="utf-8"))
    return next(t for t in s["thang_muc"] if t["node"] == "ABRASION")["nguong_chot_qd399"]["nang_theo_video_qd401"]


def k_theo_video(d: pd.DataFrame, loi: str, good: str, n: dict) -> pd.DataFrame:
    """Thêm cột k_v (NaN khi video < good_cung_video_min ảnh good)."""
    d = d.copy()
    d["video"] = d["video"] if "video" in d else d.anh.str.extract(r"(inspection_\d+|old\w*video_\d)", expand=False)
    d["k_v"] = np.nan
    for v, g in d.groupby("video"):
        R = g[g.nhom == good]
        if len(R) < n["good_cung_video_min"]:
            continue
        z = 0.0
        for c, s in n["thanh_phan"].items():
            iqr = (R[c].quantile(.75) - R[c].quantile(.25)) / 1.349 or 1e-6
            z = z + s * (g[c] - R[c].median()) / iqr
        d.loc[g.index, "k_v"] = z
    return d


def muc(k: float, n: dict) -> str:
    if np.isnan(k):
        return "nguoi_xem (thiếu good cùng video)"
    return "khong_dat" if k >= n["khong_dat_min"] else ("nguoi_xem" if k >= n["nguoi_xem_min"] else "cho_qua")


def tim_anh(ten: str) -> Path | None:
    for p in (KHO / "good" / ten, KHO / "anomaly" / ten, KHO / "anomaly/Abrassion" / ten, KHO / "anomaly/Abrasion 3" / ten):
        if p.exists():
            return p
    return None


def o_tile(p: Path, k: float, m: str, nhan: str) -> np.ndarray:
    """Cắt dải cáp giữa ảnh · đỏ = vạch tối mảnh (black-hat ≥ 8 L*, dạng vạch) · vàng = ô 1,5 × 4 sợi nhiều vạch sáng nhất."""
    import khao_sat_vung_day_dac as KS
    im = cv2.imread(str(p))
    lab = cv2.cvtColor(im.astype(np.float32) / 255, cv2.COLOR_BGR2Lab)
    L = cv2.GaussianBlur(lab[:, :, 0], (0, 0), 0.8)
    H, W = L.shape
    x0, x1 = W // 2 - 300, W // 2 + 300
    m_ = np.zeros(L.shape, bool); m_[:, x0:x1] = True
    toi = ((cv2.morphologyEx(L, cv2.MORPH_CLOSE, KS.K) - L) >= 8) & m_
    sang = ((L - cv2.morphologyEx(L, cv2.MORPH_OPEN, KS.K)) >= 8) & m_
    n, lb, st, _ = cv2.connectedComponentsWithStats(toi.astype(np.uint8), 8)
    vach = np.zeros_like(toi)
    for i in range(1, n):
        x, y, w, h, a = st[i]
        if a >= 6 and max(w, h) >= 3 * min(w, h):
            vach |= lb == i
    ov = im.copy(); ov[vach] = (0, 0, 255)
    soi = KS.SOI; w, h = int(1.5 * soi), int(4 * soi)
    ii = cv2.integral(sang.astype(np.float64)); best, bxy = -1, (x0, 0)
    for y in range(0, H - h + 1, h // 4):
        for x in range(x0, x1 - w + 1, w // 4):
            s = ii[y + h, x + w] - ii[y, x + w] - ii[y + h, x] + ii[y, x]
            if s > best:
                best, bxy = s, (x, y)
    cv2.rectangle(ov, bxy, (bxy[0] + w, bxy[1] + h), (0, 255, 255), 4)
    t = cv2.resize(ov[:, x0:x1], (300, 540))
    mau = {"khong_dat": (0, 0, 255), "nguoi_xem": (0, 165, 255), "cho_qua": (0, 200, 0)}.get(m.split()[0], (200, 200, 200))
    cv2.rectangle(t, (0, 0), (299, 539), mau, 6)
    for i, s in enumerate((nhan, f"k_v {k:.1f}", m.split()[0].upper())):
        cv2.putText(t, s, (8, 28 + 26 * i), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 0), 4)
        cv2.putText(t, s, (8, 28 + 26 * i), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
    return t


def main() -> int:
    global MU
    MU = anh_ve_mu()
    n = nguong()
    rows = []
    for ten, (f, loi, good) in BO.items():
        d = pd.read_csv(ROOT / "runs/STAGE1" / f)
        d = d[~d.anh.map(lambda x: Path(x).name).isin(MU)]
        d = d[~d.video.isin(LOAI_VIDEO.get(ten, set()))] if "video" in d else d
        if ten == "Abrasion 3":   # ảnh đã có nền ở bộ bổ sung → không tính 2 lần
            bs = ROOT / "runs/STAGE1" / BO["Abrasion 3 (nền bổ sung)"][0]
            if bs.exists():
                d = d[~d.anh.isin(set(pd.read_csv(bs).query("nhom == 'V' and video not in @LOAI_VIDEO['Abrasion 3 (nền bổ sung)']").anh))]
        d = k_theo_video(d, loi, good, n)
        d["bo"] = ten
        d["andy"] = np.where(d.nhom == loi, "loi", "good")
        rows.append(d[["bo", "anh", "video", "andy", "vt", "o_vs", "coh", "k_v"]])
    d = pd.concat(rows, ignore_index=True)
    d["muc_may"] = [muc(k, n) for k in d.k_v]
    OUT.mkdir(parents=True, exist_ok=True)
    d.to_csv(OUT / "muc.csv", index=False, encoding="utf-8-sig")
    bang = pd.crosstab([d.bo, d.andy], d.muc_may)
    print(f"ngưỡng (defect_spec): không đạt ≥ {n['khong_dat_min']} · người xem ≥ {n['nguoi_xem_min']}")
    print(bang.to_string())
    # tấm minh hoạ: 4 hàng — lỗi máy gọi không đạt · lỗi người xem · lỗi máy cho qua (sót) · good bị cờ
    c = d.dropna(subset=["k_v"])
    hang = [("BAT DUNG", c[(c.andy == "loi") & (c.muc_may == "khong_dat")].sort_values("k_v", ascending=False)),
            ("NGUOI XEM", c[(c.andy == "loi") & (c.muc_may == "nguoi_xem")]),
            ("SOT", c[(c.andy == "loi") & (c.muc_may == "cho_qua")].sort_values("k_v")),
            ("GOOD BI CO", c[(c.andy == "good") & (c.muc_may != "cho_qua")].sort_values("k_v", ascending=False))]
    anh = []
    for nhan, g in hang:
        g = g.groupby("bo", group_keys=False).head(2).head(4)
        tiles = []
        for _, r in g.iterrows():
            p = tim_anh(Path(r.anh).name)
            if p is not None:
                tiles.append(o_tile(p, r.k_v, r.muc_may, f"{nhan} {r.video[-13:]}"))
        while len(tiles) < 4:
            tiles.append(np.full((540, 300, 3), 255, np.uint8))
        anh.append(np.hstack(tiles))
        print(nhan, len(g), "ảnh:", ", ".join(f"{Path(a).name[-30:-4]} ({k:.1f})" for a, k in zip(g.anh, g.k_v)))
    cv2.imwrite(str(OUT / "minh_hoa.jpg"), np.vstack(anh), [cv2.IMWRITE_JPEG_QUALITY, 85])
    return 0


if __name__ == "__main__":
    sys.exit(main())
