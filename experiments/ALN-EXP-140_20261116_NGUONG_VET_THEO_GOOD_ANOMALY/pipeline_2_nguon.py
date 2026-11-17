"""Andy Tin #2167: 10 mẫu (5 Hydro + 5 LineVue, trộn) qua CÙNG MỘT pipeline; ô 09 nhận dạng hồ sơ cáp → áp chuẩn ngưỡng RIÊNG của nguồn
(Sổ V3 `configs/ref018_v3/ma_tran_chuan.yaml`: chỉ tiêu tách nền theo nguồn × lớp, đơn vị z = (vết − trung vị nền) ÷ MAD nền).
 01 nhận ảnh (thứ tự trộn, không biết nguồn)
 09 hồ sơ cáp: tỉ lệ pixel NỀN XANH (màn chụp Hydro) ≥ 0,25 → HYDRO, ngược lại → LINEVUE (đo, không đọc tên tệp)
 02b chuẩn hoá: HYDRO → bản FID-003 có sẵn (tô nền xám 128, PASS, kiểm sha) · LINEVUE → mask dải cáp lô (Qwen + SAM 3); cả hai: xoay DỌC,
     sợi → 69,3 px, cắt dải
 nháp B: RF-DETR (p23_hydro1_s0, ô 512) top 7 trong dải · SAM 3 crop_zoom P1 → vết · đặc tính Sổ (EXP-094 ban_do + EXP-095 _vung_do)
 nền: 40 ô 1 × 1 sợi ngẫu nhiên trên thân cáp, ngoài box (cùng ảnh) → trung vị + MAD từng đặc tính → z vết
 luật (Sổ): với mỗi lớp CỦA NGUỒN, chỉ tiêu tách nền tốt nhất (AUC cao nhất, `tach_nen`) — chiều '>' : z vết > nền p90; '<' : z vết < nền p10.
   Vết là LỖI khi ≥ 1 lớp của nguồn có chỉ tiêu chính vượt mốc; tên lớp = lớp có độ vượt (z − mốc) lớn nhất. 0 USD, GPU local.
→ RPT-049 figs/pipeline_2_nguon.jpg + runs/ALN-EXP-140/pipeline_2_nguon.json
"""
import hashlib
import json
import random
import sys
from pathlib import Path

import cv2
import numpy as np
import yaml
from PIL import Image
from scipy import ndimage as ndi

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
for p in ("src", "experiments/ALN-EXP-021_20261103_A_RFDETR_TILE_PILOT_CHUAN_HYDRO", "experiments/ALN-EXP-094_20261112_BAN_DO_DAC_TRUNG_DEPOSIT_LV",
          "experiments/ALN-EXP-095_20261112_BAN_DO_DAC_TRUNG_DEPOSIT_HYDRO", "experiments/ALN-EXP-138_20261115_GOI_LOP_KHOI_PIXEL_LV", str(HERE.relative_to(ROOT))):
    sys.path.insert(0, str(ROOT / p))
import hydro_kien_truc_moi as HK  # noqa: E402

SOI = 69.3
KHO_LV = ROOT / "data/raw/linevue"
OUT = ROOT / "docs/records/reports/ALN-RPT-049_20261117_KIEM_TRA_GOOD_ANOMALY_LINEVUE/figs/pipeline_2_nguon.jpg"
TEN = {"LONG_SCRATCH": "SCR", "DEPOSIT": "DEP", "ABRASION": "ABR", "CRUSHED": "CRU", "BENT_STRAND": "BEN", "BROKEN_STRAND": "BRO",
       "SPACED_STRAND": "SPA", "WELDED_STRAND": "WEL"}


def luat_nguon():
    d = yaml.safe_load((ROOT / "configs/ref018_v3/ma_tran_chuan.yaml").read_text(encoding="utf-8"))
    L = {"LineVue": {}, "Hydro": {}}
    for c in d["cot"]:
        if c["nguon"] == "LineVue" and c["n_vet"] < 10:
            continue                                            # welded LineVue n 4 — không đủ
        if c["nguon"] == "LineVue" and c["node"] == "ABRASION":
            continue                                            # QĐ 372: abrasion LineVue lấy theo VÙNG (vung_abrasion), không theo box
        best = [(v["auc"], k, v) for k, v in c["o"].items() if isinstance(v, dict) and v.get("tach_nen") and k not in ("vien", "rong_box", "dai_box", "dai_rong_box")]
        if best:
            a, k, v = max(best, key=lambda t: t[0])
            L[c["nguon"]][c["node"]] = {"chi_tieu": k, "chieu": v["chieu"], "moc": v["nen_p10_50_90"][2] if v["chieu"] == ">" else v["nen_p10_50_90"][0], "auc": a}
    return L


def ho_so(im_raw):
    hsv = cv2.cvtColor(im_raw, cv2.COLOR_BGR2HSV)
    xanh = ((hsv[..., 0] >= 35) & (hsv[..., 0] <= 90) & (hsv[..., 1] >= 60)).mean()
    return ("HYDRO" if xanh >= 0.25 else "LINEVUE"), float(xanh)


def mau():
    random.seed(2167)
    hy = [fn for fn, _ in HK.chon_khung()[:5]]
    ds = json.loads((ROOT / "runs/STAGE1/lo_X113V2/danh_sach.json").read_text(encoding="utf-8"))["anh"]
    lv = [a for a in ds if a["thu_muc"] == "anomaly"][:5]
    M = [("hy", fn) for fn in hy] + [("lv", a) for a in lv]
    random.shuffle(M)
    return M


def chuan_hoa(loai, x, hs):
    """→ (ảnh chuẩn BGR, mask cáp, tên)."""
    if hs == "HYDRO":
        im, mk, soi = HK.dau_vao(x)
        imn, cap, _ = HK.quy_chuan(im, mk, soi)
        return imn, cap, Path(x).stem
    import goi_lop_khoi as K
    p = KHO_LV / x["path"]
    assert hashlib.sha256(p.read_bytes()).hexdigest() == x["sha256"]
    im = cv2.imread(str(p))
    mk = cv2.imread(str(ROOT / "runs/STAGE1/lo_X113V2/dai_cap/mask" / f"{x['ma']}.png"), 0) > 0
    s = SOI / K.soi_px(x["run"])
    from autoline import huong_cap as HC
    if HC.can_xoay_doc(mk):
        im, mk = np.rot90(im).copy(), np.rot90(mk).copy()
    if abs(s - 1) > 0.03:
        im = cv2.resize(im, None, fx=s, fy=s); mk = cv2.resize(mk.astype(np.uint8), (im.shape[1], im.shape[0]), interpolation=cv2.INTER_NEAREST) > 0
    xs = np.nonzero(mk.any(0))[0]
    x0, x1 = max(0, xs.min() - 60), min(im.shape[1], xs.max() + 60)
    return im[:, x0:x1].copy(), mk[:, x0:x1].copy(), x["stem"]


def main():
    import a as A
    import rfdetr
    import khao_sat_v04 as K94
    import do_dac_trung as E95
    import do_vet_v4 as D4
    from autoline import mask_obb as MO
    LU = luat_nguon()
    info = json.loads((ROOT / "runs/ALN-EXP-027/models/p23_hydro1_s0/train_info.json").read_text(encoding="utf-8"))
    rf = rfdetr.RFDETRSmall(pretrain_weights=str(ROOT / info["last"]))
    seg = MO.Sam3Seg(ROOT / "models" / "sam3")
    rng = np.random.default_rng(2167)
    tiles, ket = [], []
    for k, (loai, x) in enumerate(mau(), 1):
        raw = cv2.imread(str(HK.H / x)) if loai == "hy" else cv2.imread(str(KHO_LV / x["path"]))
        hs, tl_xanh = ho_so(raw)
        imn, cap, ten = chuan_hoa(loai, x, hs)
        Hh, Ww = imn.shape[:2]
        luat = LU["Hydro" if hs == "HYDRO" else "LineVue"]
        ys, xs = np.nonzero(cap)
        got = []
        pil = Image.fromarray(imn[:, :, ::-1])
        for t in A.square_tiles([float(xs.min()), float(ys.min()), float(xs.max()), float(ys.max())], Ww, Hh, A.C["tile"]["size"], A.C["tile"]["overlap"]):
            dd = rf.predict(pil.crop(tuple(int(round(v)) for v in t)), threshold=A.C["predict"]["min_score"])
            for (x1, y1, x2, y2), sc in zip(dd.xyxy, dd.confidence):
                got.append({"box": [float(x1) + t[0], float(y1) + t[1], float(x2 - x1), float(y2 - y1)], "score": float(sc)})
        got = A.nms_keep(got, A.C["predict"]["nms_iou"])
        got = sorted([g for g in got if cap[int(min(Hh - 1, g["box"][1] + g["box"][3] / 2)), int(min(Ww - 1, g["box"][0] + g["box"][2] / 2))]],
                     key=lambda g: -g["score"])[:7]
        Bd = K94.ban_do(imn, cap, SOI)
        ja, jb, jc = Bd["jxx"][cap].sum(), Bd["jyy"][cap].sum(), Bd["jxy"][cap].sum()
        g_toan = 0.5 * np.degrees(np.arctan2(2 * jc, ja - jb)) + 90
        # nền: 40 ô 1 × 1 sợi trên thân cáp, ngoài box
        ngoai = cap.copy()
        for g in got:
            x0, y0, w, h = map(int, g["box"]); ngoai[max(0, y0):y0 + h, max(0, x0):x0 + w] = False
        s = int(SOI); nen = []
        for _ in range(400):
            cy, cx = rng.integers(0, Hh - s), rng.integers(0, Ww - s)
            m = np.zeros_like(cap); m[cy:cy + s, cx:cx + s] = ngoai[cy:cy + s, cx:cx + s]
            if m.sum() > 0.8 * s * s:
                f = E95._vung_do(Bd, m, SOI, g_toan)
                if f:
                    nen.append(f)
            if len(nen) >= 40:
                break
        med = {q: float(np.median([f[q] for f in nen])) for q in nen[0]} if nen else {}
        mad = {q: float(np.median([abs(f[q] - med[q]) for f in nen])) * 1.4826 + 1e-6 for q in med}
        ve = imn.copy()
        if got:
            dx = [{"id": str(i), "xyxy": (g["box"][0], g["box"][1], g["box"][0] + g["box"][2], g["box"][1] + g["box"][3])} for i, g in enumerate(got)]
            _, masks = MO.xu_ly(imn[:, :, ::-1].copy(), dx, "crop_zoom", "P1", {"s_min": 256, "k_le": 1.2}, seg)
            Lm = cv2.cvtColor(imn, cv2.COLOR_BGR2LAB)[:, :, 0].astype(np.float32) * 100 / 255
            for i, g in enumerate(got):
                mb = masks[str(i)].astype(bool) & cap
                lab, n = ndi.label(mb, structure=np.ones((3, 3)))
                tot = None
                for c in range(1, n + 1):
                    mi = lab == c
                    v = D4.do_vet(mi, SOI, Lm, cap)
                    if not v or v[0]["dt"] < 0.02:
                        continue
                    fv = E95._vung_do(Bd, mi, SOI, g_toan)
                    if not fv:
                        continue
                    for lop, r in luat.items():
                        q = r["chi_tieu"]
                        if q not in fv or q not in med:
                            continue
                        z = (fv[q] - med[q]) / mad[q]
                        vuot = (z - r["moc"]) if r["chieu"] == ">" else (r["moc"] - z)
                        if tot is None or vuot > tot[0]:
                            tot = (vuot, lop, q, z)
                loi = bool(tot and tot[0] > 0)
                x0, y0, w, h = map(int, g["box"]); mau_ = (40, 190, 40) if loi else (40, 40, 220)
                cv2.rectangle(ve, (x0, y0), (x0 + w, y0 + h), mau_, 4)
                if loi:
                    cv2.putText(ve, TEN.get(tot[1], tot[1][:3]), (x0, max(28, y0 - 8)), cv2.FONT_HERSHEY_SIMPLEX, 1.2, mau_, 3)
                ket.append({"mau": k, "anh": ten, "nguon_that": "Hydro" if loai == "hy" else "LineVue", "ho_so": hs, "box": g["box"], "loi": loi,
                            "lop": tot[1] if loi else None, "chi_tieu": tot[2] if tot else None, "z": round(tot[3], 2) if tot else None})
        if hs == "LINEVUE":                                     # QĐ 372: abrasion theo vùng sáng (chuẩn khoá LineVue)
            sys.argv = ["x", "0.13", "1.0", "2.0"]
            import vung_abrasion as VA
            for (x0, y0, w, h) in VA.vung(imn, cv2.erode(cap.astype(np.uint8), np.ones((15, 15), np.uint8)) > 0):
                cv2.rectangle(ve, (x0, y0), (x0 + w, y0 + h), (230, 120, 30), 5)
                cv2.putText(ve, "ABR", (x0, max(28, y0 - 8)), cv2.FONT_HERSHEY_SIMPLEX, 1.2, (230, 120, 30), 3)
                ket.append({"mau": k, "anh": ten, "nguon_that": "LineVue", "ho_so": hs, "box": [x0, y0, w, h], "loi": True, "lop": "ABRASION", "chi_tieu": "vung_sang"})
        t = cv2.resize(ve, (int(ve.shape[1] * 900 / ve.shape[0]), 900))
        tile = np.full((960, 440, 3), 255, np.uint8); tile[:900, :min(440, t.shape[1])] = t[:, :440]
        dung = (hs == "HYDRO") == (loai == "hy")
        cv2.putText(tile, f"{k}. ho so: {hs} ({'dung' if dung else 'SAI'})", (4, 925), cv2.FONT_HERSHEY_SIMPLEX, .55, (0, 120, 0) if dung else (0, 0, 200), 2)
        cv2.putText(tile, f"loi {sum(r['loi'] for r in ket if r['mau'] == k)} / {len(got)} box", (4, 950), cv2.FONT_HERSHEY_SIMPLEX, .5, (0, 0, 0), 1)
        tiles.append(tile); print(k, loai, hs, f"xanh {tl_xanh:.2f}", ten, "box", len(got), "lỗi", sum(r["loi"] for r in ket if r["mau"] == k), flush=True)
    hd = np.full((40, 440 * 10, 3), 255, np.uint8)
    cv2.putText(hd, "10 mau tron (5 Hydro + 5 LineVue) - 1 pipeline: o 09 nhan ho so cap -> chuan nguon (So V3, z so nen): XANH = loi (+ ten lop) · DO = khong", (8, 28),
                cv2.FONT_HERSHEY_SIMPLEX, .8, (0, 0, 0), 2)
    cv2.imwrite(str(OUT), np.vstack([hd, np.hstack(tiles)]), [cv2.IMWRITE_JPEG_QUALITY, 82])
    (ROOT / "runs/ALN-EXP-140/pipeline_2_nguon.json").write_text(json.dumps({"luat": LU, "ket": ket}, ensure_ascii=False, indent=1), encoding="utf-8")
    print("→", OUT)


if __name__ == "__main__":
    main()
