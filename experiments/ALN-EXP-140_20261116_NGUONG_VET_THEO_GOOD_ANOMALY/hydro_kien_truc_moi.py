"""Andy Tin #2158–#2161: thử chuẩn khoá v0.2 (QĐ 372) trên Hydro bằng ĐÚNG KIẾN TRÚC MỚI, sau khi QUY VỀ CHUẨN ảnh:
 1) đầu vào theo pipeline: ảnh ALN-DS-002 → bản chuẩn hoá FID-003 (tách vùng cáp, TÔ NỀN xám 128, PASS, kiểm sha) → xoay DỌC · sợi 69,3 px · cắt dải
 2) RF-DETR nháp B (p23_hydro1_s0, ô 512, như stage1_lo) trên ảnh chuẩn → box (top 7 theo điểm, trong dải cáp)
 3) SAM 3 crop_zoom P1 trong box ∩ dải cáp → vết · đặc tính Sổ (EXP-094 ban_do + EXP-095 _vung_do, vết − vành 1 sợi) → năng lượng cạnh
 4) box máy XANH = cạnh ≥ 88 (LỖI theo chuẩn khoá) · ĐỎ = dưới ngưỡng · box chuyên gia Hydro VÀNG mảnh (chỉ để đối chiếu, không dùng đo)
→ RPT-049 figs/hydro_kien_truc_moi.jpg + runs/ALN-EXP-140/hydro_kien_truc_moi.json. 0 USD, GPU local.
    python experiments/ALN-EXP-140_…/hydro_kien_truc_moi.py
"""
import json
import random
import sys
from collections import defaultdict
from pathlib import Path

import cv2
import numpy as np
from PIL import Image
from scipy import ndimage as ndi

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
for p in ("src", "experiments/ALN-EXP-021_20261103_A_RFDETR_TILE_PILOT_CHUAN_HYDRO", "experiments/ALN-EXP-067_20261110_DAC_TINH_VET_TRONG_BOX_CHUYEN_GIA",
          "experiments/ALN-EXP-094_20261112_BAN_DO_DAC_TRUNG_DEPOSIT_LV", "experiments/ALN-EXP-095_20261112_BAN_DO_DAC_TRUNG_DEPOSIT_HYDRO", str(HERE.relative_to(ROOT))):
    sys.path.insert(0, str(ROOT / p))
H = ROOT / "data/raw/cableinspect_ad"
SOI_CHUAN, SOI_HY, T_CANH = 69.3, 34.4, 88
OUT = ROOT / "docs/records/reports/ALN-RPT-049_20261117_KIEM_TRA_GOOD_ANOMALY_LINEVUE/figs/hydro_kien_truc_moi.jpg"


def chon_khung():
    random.seed(372)
    d = json.loads((H / "cable_1.json").read_text(encoding="utf-8"))
    cat = {c["id"]: c["name"] for c in d["categories"]}; im_ = {i["id"]: i for i in d["images"]}; by = defaultdict(list)
    for a in d["annotations"]:
        by[a["image_id"]].append(a)
    chon, da = [], set()
    for cid in range(1, 8):
        ids = [i for i, A in by.items() if any(a["category_id"] == cid for a in A) and i not in da]
        random.shuffle(ids)
        for i in ids[:2 if cid in (4, 7, 5) else 1]:
            chon.append(i); da.add(i)
    return [(im_[i]["file_name"], [(cat[a["category_id"]], a["bbox"]) for a in by[i]]) for i in chon[:10]]


DER = ROOT / "data/derived/cableinspect_ad_nen_v1_xam128"
SOI_VIDEO = {"C1:01": 34.4, "C1:02": 35.3, "C1:03": 35.4, "C2:01": 33.8, "C2:02": 34.9, "C2:03": 33.9, "C3:01": 34.2, "C3:02": 34.1, "C3:03": 34.2}  # EXP-095 đo


def dau_vao(fn):
    """Bước 01–02b pipeline (Andy Tin #2163 / #2164): ảnh gốc ALN-DS-002 (kiểm sha manifest) → bản CHUẨN HOÁ FID-003 đã có
    (`data/derived/cableinspect_ad_nen_v1_xam128`: tách 4 vùng, TÔ NỀN xám 128, status PASS, kiểm sha output + mask) → (ảnh, mask cáp > 0, sợi px)."""
    import hashlib
    stem = Path(fn).stem
    rec = next(r for r in json.loads((DER / "manifest.json").read_text(encoding="utf-8"))["records"] if r["parent_image_id"] == stem)
    assert rec["status"] == "PASS", stem
    p, q = DER / rec["output_file"], DER / rec["mask_id"]
    assert hashlib.sha256(p.read_bytes()).hexdigest() == rec["output_sha256"], f"sha output lệch {stem}"
    assert hashlib.sha256(q.read_bytes()).hexdigest() == rec["mask_sha256"], f"sha mask lệch {stem}"
    cap, video = stem.split("_")[0], stem.split("_")[1]           # C01_B01 → C1:01 (soi theo cáp:video EXP-095)
    soi = SOI_VIDEO.get(f"C{int(cap[1:])}:{int(video[1:]):02d}", SOI_HY)
    lab = np.asarray(Image.open(q))
    return cv2.imread(str(p)), (lab == 1) | (lab == 2), soi            # thân cáp = M_CORE + M_EXT (U giữ trong ảnh, không dùng làm dải)


def quy_chuan(im, mk, soi):
    """Bước 02b tiếp (QĐ 14 · huong_cap): xoay cáp về DỌC + phóng sợi về 69,3 px (= LineVue) + cắt dải cáp. → (ảnh chuẩn, mask, ma trận 2×3)."""
    ys, xs = np.nonzero(mk)
    c = np.cov(np.vstack([xs, ys]).astype(float))
    w, v = np.linalg.eigh(c); vx, vy = v[:, 1]
    goc = np.degrees(np.arctan2(vy, vx))                       # hướng trục dài cáp
    s = SOI_CHUAN / soi
    cx, cy = xs.mean(), ys.mean()
    M = cv2.getRotationMatrix2D((cx, cy), goc - 90, s)          # đưa trục cáp về dọc
    Wn, Hn = int(im.shape[1] * s * 1.2), int(im.shape[0] * s * 2.2)
    M[0, 2] += Wn / 2 - cx; M[1, 2] += Hn / 2 - cy
    imn = cv2.warpAffine(im, M, (Wn, Hn), flags=cv2.INTER_LINEAR, borderValue=(128, 128, 128))     # nền xám 128 như FID-003
    mkn = cv2.warpAffine(mk.astype(np.uint8), M, (Wn, Hn), flags=cv2.INTER_NEAREST) > 0
    ys, xs = np.nonzero(mkn)
    x0, x1, y0, y1 = max(0, xs.min() - 60), min(Wn, xs.max() + 60), max(0, ys.min()), min(Hn, ys.max())
    M[0, 2] -= x0; M[1, 2] -= y0
    return imn[y0:y1, x0:x1].copy(), mkn[y0:y1, x0:x1].copy(), M


def doi_box(M, b):
    x, y, w, h = b
    p = np.array([[x, y, 1], [x + w, y, 1], [x, y + h, 1], [x + w, y + h, 1]], float) @ M.T
    return [float(p[:, 0].min()), float(p[:, 1].min()), float(p[:, 0].max()), float(p[:, 1].max())]


def main():
    import a as A
    import rfdetr
    import khao_sat_v04 as K94
    import do_dac_trung as E95
    import do_vet_v4 as D4
    from PIL import Image
    from autoline import mask_obb as MO
    info = json.loads((ROOT / "runs/ALN-EXP-027/models/p23_hydro1_s0/train_info.json").read_text(encoding="utf-8"))
    rf = rfdetr.RFDETRSmall(pretrain_weights=str(ROOT / info["last"]))
    seg = MO.Sam3Seg(ROOT / "models" / "sam3")
    o, ket = [], []
    for fn, gts in chon_khung():
        im, mk0, soi = dau_vao(fn)
        imn, cap, M = quy_chuan(im, mk0, soi)
        Hh, Ww = imn.shape[:2]
        pil = Image.fromarray(imn[:, :, ::-1])
        ys, xs = np.nonzero(cap)
        got = []
        for t in A.square_tiles([float(xs.min()), float(ys.min()), float(xs.max()), float(ys.max())], Ww, Hh, A.C["tile"]["size"], A.C["tile"]["overlap"]):
            dd = rf.predict(pil.crop(tuple(int(round(v)) for v in t)), threshold=A.C["predict"]["min_score"])
            for (x1, y1, x2, y2), sc in zip(dd.xyxy, dd.confidence):
                got.append({"box": [float(x1) + t[0], float(y1) + t[1], float(x2 - x1), float(y2 - y1)], "score": float(sc)})
        got = A.nms_keep(got, A.C["predict"]["nms_iou"])
        got = [g for g in got if cap[int(min(Hh - 1, g["box"][1] + g["box"][3] / 2)), int(min(Ww - 1, g["box"][0] + g["box"][2] / 2))]]
        got = sorted(got, key=lambda g: -g["score"])[:7]
        ve = imn.copy()
        for _, b in gts:
            x1, y1, x2, y2 = map(int, doi_box(M, b)); cv2.rectangle(ve, (x1, y1), (x2, y2), (0, 230, 255), 2)
        if got:
            Bd = K94.ban_do(imn, cap, SOI_CHUAN)
            ja, jb, jc = Bd["jxx"][cap].sum(), Bd["jyy"][cap].sum(), Bd["jxy"][cap].sum()
            g_toan = 0.5 * np.degrees(np.arctan2(2 * jc, ja - jb)) + 90
            dx = [{"id": str(i), "xyxy": (g["box"][0], g["box"][1], g["box"][0] + g["box"][2], g["box"][1] + g["box"][3])} for i, g in enumerate(got)]
            _, masks = MO.xu_ly(imn[:, :, ::-1].copy(), dx, "crop_zoom", "P1", {"s_min": 256, "k_le": 1.2}, seg)
            Lm = cv2.cvtColor(imn, cv2.COLOR_BGR2LAB)[:, :, 0].astype(np.float32) * 100 / 255
            for i, g in enumerate(got):
                mb = masks[str(i)].astype(bool) & cap
                lab, n = ndi.label(mb, structure=np.ones((3, 3))); canh = -999.0
                for c in range(1, n + 1):
                    mi = lab == c
                    v = D4.do_vet(mi, SOI_CHUAN, Lm, cap)
                    if not v or v[0]["dt"] < 0.02:
                        continue
                    vanh = ndi.binary_dilation(mi, iterations=int(SOI_CHUAN)) & cap & ~mb
                    fv, fr = E95._vung_do(Bd, mi, SOI_CHUAN, g_toan), E95._vung_do(Bd, vanh, SOI_CHUAN, g_toan)
                    if fv and fr:
                        canh = max(canh, fv["canh"] - fr["canh"])
                x, y, w, h = map(int, g["box"]); mau = (40, 190, 40) if canh >= T_CANH else (40, 40, 220)
                cv2.rectangle(ve, (x, y), (x + w, y + h), mau, 4)
                cv2.putText(ve, f"c{canh:.0f}", (x, max(25, y - 6)), cv2.FONT_HERSHEY_SIMPLEX, 1.0, mau, 3)
                ket.append({"anh": fn, "box": g["box"], "score": g["score"], "canh": canh, "loi": canh >= T_CANH})
        t = cv2.resize(ve, (int(ve.shape[1] * 900 / ve.shape[0]), 900))
        tile = np.full((940, 420, 3), 255, np.uint8); tile[:900, :min(420, t.shape[1])] = t[:, :420]
        cv2.putText(tile, f"{Path(fn).stem[-14:]} · GT {len(gts)} · may {len(got)}", (4, 928), cv2.FONT_HERSHEY_SIMPLEX, .5, (0, 0, 0), 1)
        o.append(tile); print(fn, "GT", len(gts), "máy", len(got), "· lỗi", sum(k["loi"] for k in ket if k["anh"] == fn), flush=True)
    hd = np.full((40, 420 * 10, 3), 255, np.uint8)
    cv2.putText(hd, "Hydro QUY VE CHUAN (cat · doc · soi 69,3 px) -> nhap B -> SAM 3 -> canh: XANH >= 88 (loi) · DO < 88 · VANG = box chuyen gia (doi chieu)", (8, 28),
                cv2.FONT_HERSHEY_SIMPLEX, .8, (0, 0, 0), 2)
    cv2.imwrite(str(OUT), np.vstack([hd, np.hstack(o)]), [cv2.IMWRITE_JPEG_QUALITY, 82])
    (ROOT / "runs/ALN-EXP-140/hydro_kien_truc_moi.json").write_text(json.dumps(ket, ensure_ascii=False, indent=1), encoding="utf-8")
    print("→", OUT, "· box máy", len(ket), "· lỗi", sum(k["loi"] for k in ket))


if __name__ == "__main__":
    main()
