#!/usr/bin/env python3
"""10 ảnh bất kỳ qua technical spec MÀI MÒN (ABRASION) — ảnh TRƯỚC (gốc) ↔ SAU (máy áp spec) cho Andy đánh giá (Tin #2758).

Hai tầng spec áp trên mỗi ảnh (ngưỡng ĐỌC TỪ YAML, không chép tay):
  1. TÌM VẾT — machine_spec ABRASION.z_canh / z_nham `chung.nguong_z` (1,0): ô 1,5 × 4 sợi trên dải cáp, đo cạnh (mag) + nhám (lap)
     bằng bản đồ EXP-094 `ban_do` (cùng thước EXP-095); z = (ô − trung vị) ÷ MAD·1,4826 của ô trên ảnh GOOD CÙNG VIDEO (≤ 8 ảnh,
     không ảnh vẽ mù, không ảnh trong mẫu). Ô có CẢ HAI z ≥ ngưỡng → box xanh "nghi mài mòn" (nối ô liền). Chỉ đề xuất, không kết luận.
  2. KẾT LUẬN — defect_spec ABRASION `nang_theo_video_qd401` (QĐ 401): k_v ≥ 6 không đạt · 4–6 người xem · < 4 cho qua
     (k_v đã tính ở runs/STAGE1/k_mai_mon_video/muc.csv — `kiem_k_mai_mon_theo_video.py`).
Mẫu: ngẫu nhiên seed 2758 — 5 ảnh thư mục lỗi mài mòn (Abrassion / Abrasion 3) + 5 ảnh good cùng video; loại inspection_14 + ảnh vẽ mù (CA-062).
Andy Tin #2759 "áp cả hai A + B": thêm đủ 5 chỉ tiêu A (defect_spec nguong_chot_qd399, đọc YAML):
  A1 biên cáp: dải 1,25 sợi trong mép trái / phải, đoạn 4 sợi; so ĐOẠN SẠCH cùng bên cùng ảnh (đoạn L* p90 thấp nhất):
     L* p90 hơn ≥ L_p90_hon_doan_sach_min VÀ vạch sáng ≥ vach_sang_ti_doan_sach_min × → box vàng "nhẹ biên" (tự động hoá vùng Andy khoanh — XẤP XỈ)
  A2 vệt mép sợi bóng: `vet_mai_bong.do_anh` ô 44 × 470 px · tương phản / liền / rộng theo spec → box hồng "nhẹ"
  A3 vùng vân còn: coh trong box tìm vết ≥ coh_min → box đó "nhẹ"
  A4 lốm đốm: số box tìm vết (đốm) ≥ so_dom_min → KHÔNG ĐẠT (XẤP XỈ: QĐ 396 đếm đốm trên box người, ở đây đếm box tìm vết)
  A5 k_v theo video (QĐ 401).
Kết luận ảnh: KHÔNG ĐẠT nếu A5 ≥ 6 hoặc A4 · NGƯỜI XEM nếu 4 ≤ k_v < 6 hoặc thiếu nền · còn lại CHO QUA (kèm ghi nhận nhẹ A1–A3).

    python scripts/hinh_mai_mon_10_mau.py   → runs/STAGE1/k_mai_mon_video/hinh_10_mau.{jpg,csv}
"""
import json
import sys
from pathlib import Path

import cv2
import numpy as np
import pandas as pd
import yaml
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
sys.path.insert(0, str(ROOT / "experiments/ALN-EXP-094_20261112_BAN_DO_DAC_TRUNG_DEPOSIT_LV"))
import khao_sat_v04 as K94  # noqa: E402
import khao_sat_vung_day_dac as KV  # noqa: E402
import vet_mai_bong as VB  # noqa: E402
from kiem_k_mai_mon_theo_video import OUT, anh_ve_mu, nguong as nguong_k, tim_anh  # noqa: E402

KHO = ROOT / "data/raw/linevue"
X140F = ROOT / "runs/STAGE1/lo_X140F"
FONT, FB = "C:/Windows/Fonts/arial.ttf", "C:/Windows/Fonts/arialbd.ttf"
SEED, N_MOI, NEN_MAX, SOI = 2766, 10, 8, 69.3   # Tin #2765 / #2766: 10 ảnh CHỈ thư mục lỗi mài mòn
LOAI_VIDEO = {"inspection_14"}          # video Gold vẽ mù (CA-062)
TW, TH, CHU = 240, 560, 215
MAU_MUC = {"khong_dat": (200, 0, 0), "nguoi_xem": (230, 130, 0), "cho_qua": (0, 150, 0)}
TEN_MUC = {"khong_dat": "CÁP LỖI MÀI MÒN", "nguoi_xem": "CẦN NGƯỜI XEM", "cho_qua": "CÁP TỐT (máy cho qua)"}


def nguong_z() -> float:
    m = yaml.safe_load((ROOT / "configs/ref018_v3/machine_spec.yaml").read_text(encoding="utf-8"))
    m = m["features"]
    z = {f["feature_id"]: (f.get("chung") or {}).get("nguong_z") for f in m if f.get("feature_id", "").startswith("ABRASION.z_")}
    assert z["ABRASION.z_canh"] is not None and z["ABRASION.z_nham"] is not None
    return float(z["ABRASION.z_canh"]), float(z["ABRASION.z_nham"])


def video(t: str) -> str:
    import re
    m = re.search(r"(inspection_\d+|old_video_\d)", t)
    return m.group(1) if m else "khac"


def dai_video() -> dict:
    """Dải cáp trung vị mask SAM theo video (cùng cách khao_sat_mau_andy CUNG_MASK)."""
    xs = {}
    for a in json.loads((X140F / "danh_sach.json").read_text(encoding="utf-8"))["anh"]:
        mk = cv2.imread(str(X140F / "dai_cap/mask" / f"{a['ma']}.png"), 0)
        if mk is not None:
            c = np.where((mk > 0).mean(0) > 0.5)[0]
            if len(c):
                xs.setdefault(video(a["path"]), []).append((c.min(), c.max()))
    return {v: (int(np.median([x[0] for x in L])), int(np.median([x[1] for x in L]))) for v, L in xs.items()}


def mask(p: Path, band) -> np.ndarray:
    im = cv2.imread(str(p))
    H, W = im.shape[:2]
    if band is None or band[1] > W:
        from khao_sat_mau_soi import dai_cap
        band = dai_cap(cv2.cvtColor(im.astype(np.float32) / 255, cv2.COLOR_BGR2Lab)) or (int(W * .42), int(W * .6))
    m = np.zeros((H, W), bool)
    m[:, band[0]:band[1]] = True
    return m


def o_vung(p: Path, mk: np.ndarray):
    """→ list ô (x, y, w, h, canh, nham) trên dải cáp."""
    im = cv2.imread(str(p))
    Bd = K94.ban_do(im, mk, SOI)
    w, h = int(1.5 * SOI), int(4 * SOI)
    I = lambda a: cv2.integral(a.astype(np.float64))  # noqa: E731
    iM, iC, iN = I(mk), I(np.where(mk, Bd["mag"], 0)), I(np.where(mk, Bd["lap"], 0))
    s = lambda ii, x, y: ii[y + h, x + w] - ii[y, x + w] - ii[y + h, x] + ii[y, x]  # noqa: E731
    out = []
    xs = np.where(mk.any(0))[0]
    for y in range(0, mk.shape[0] - h + 1, h // 2):            # Tin #2773: bước nửa ô dọc, ô ngang KHÔNG chồng
        for x in range(int(xs[0]), int(xs[-1]) - w + 2, w):
            n = s(iM, x, y)
            if n >= 0.8 * w * h:
                out.append((x, y, w, h, s(iC, x, y) / n, s(iN, x, y) / n))
    o_vung.Bd = Bd
    return out


def spec_a() -> dict:
    s = yaml.safe_load((ROOT / "configs/ref018_v3/defect_spec.yaml").read_text(encoding="utf-8"))
    return next(t for t in s["thang_muc"] if t["node"] == "ABRASION")["nguong_chot_qd399"]


def bien(p: Path, mk: np.ndarray, q: dict) -> list:
    """A1 — đoạn biên trái / phải vượt đoạn sạch cùng bên. → [(x, y, w, h)]"""
    L = cv2.GaussianBlur(cv2.cvtColor(cv2.imread(str(p)).astype(np.float32) / 255, cv2.COLOR_BGR2Lab)[:, :, 0], (0, 0), 0.8)
    th = (L - cv2.morphologyEx(L, cv2.MORPH_OPEN, KV.K)) >= 8
    xs = np.where(mk.any(0))[0]
    b, d = int(1.25 * SOI), int(4 * SOI)
    out = []
    for xa in (xs[0], xs[-1] - b):
        seg = []
        for y in range(0, mk.shape[0] - d + 1, d // 2):
            m = np.zeros_like(mk); m[y:y + d, xa:xa + b] = True; m &= mk
            if m.sum() < 0.8 * b * d:
                continue
            seg.append((y, float(np.percentile(L[m], 90)), KV._thanh(th & m, True).sum() / (m.sum() / SOI ** 2)))
        if len(seg) < 3:
            continue
        y0, p0, v0 = min(seg, key=lambda t: t[1])
        for y, p90, vs in seg:
            if p90 - p0 >= q["L_p90_hon_doan_sach_min"] and vs >= q["vach_sang_ti_doan_sach_min"] * max(v0, 1e-6):
                out.append((int(xa), y, b, d))
    return out


def mep_bong(p: Path, q: dict) -> list:
    """A2 — ô 44 × 470 vệt mép sợi bóng theo spec. → [(x, y, w, h)]"""
    return [(r["x"], r["y"], VB.O_NGANG, VB.O_DOC) for r in VB.do_anh(p)
            if r["nen_ti"] <= 0.02 and r["tuong_phan"] >= q["tuong_phan_min"] and r["lien"] >= q["lien_min"] and r["rong"] <= q["rong_max_px"]]


def coh_box(Bd, mk, x, y, w, h) -> float:
    m = np.zeros_like(mk); m[y:y + h, x:x + w] = True; m &= mk
    a, b, c = Bd["jxx"][m].sum(), Bd["jyy"][m].sum(), Bd["jxy"][m].sum()
    return float(np.sqrt((a - b) ** 2 + 4 * c * c) / max(a + b, 1e-9))


def thang(L):
    x = np.asarray(L, float)
    med = np.median(x)
    return med, max(np.median(np.abs(x - med)) * 1.4826, 1e-9)


def main() -> int:
    zc, zn = nguong_z()
    nk = nguong_k()
    qa = spec_a()
    mu = anh_ve_mu()
    d = pd.read_csv(OUT / "muc.csv").drop_duplicates("anh")
    d = d[~d.video.isin(LOAI_VIDEO) & ~d.anh.isin(mu)]
    m = d[d.andy == "loi"].sample(N_MOI, random_state=SEED)
    band = dai_video()
    # nền: ô trên ảnh good cùng video (X140F good/, không vẽ mù, không trong mẫu)
    ds = json.loads((X140F / "danh_sach.json").read_text(encoding="utf-8"))["anh"]
    nen = {}
    for v in sorted(set(m.video)):
        g = [a for a in ds if a["thu_muc"] == "good" and video(a["path"]) == v and Path(a["path"]).name not in mu
             and Path(a["path"]).name not in set(m.anh)]
        g = pd.DataFrame(g).sample(min(NEN_MAX, len(g)), random_state=SEED).to_dict("records") if g else []
        oo = [o for a in g for o in o_vung(KHO / a["path"], mask(KHO / a["path"], band.get(v)))]
        nen[v] = (thang([o[4] for o in oo]), thang([o[5] for o in oo]), len(g)) if oo else None
        print(f"nền {v}: {len(g)} ảnh good · {len(oo)} ô")
    f, fb, ft = ImageFont.truetype(FONT, 15), ImageFont.truetype(FB, 16), ImageFont.truetype(FB, 24)
    W, cot, top = 2 * TW + 20, 5, 120
    can = Image.new("RGB", (cot * W + 20, top + 2 * (TH + CHU + 20) + 50), "white")
    dr = ImageDraw.Draw(can)
    dr.text((14, 10), f"CHỈ TIÊU MÀI MÒN (ABRASION) — 10 ảnh bất kỳ trong thư mục lỗi mài mòn (Abrassion · Abrasion 3) · trái = ảnh gốc · phải = máy · seed {SEED}", font=ft, fill="black")
    dr.text((14, 44), f"Viền ảnh phải = máy kết luận: ĐỎ = cáp lỗi mài mòn (k_v ≥ {nk['khong_dat_min']} hoặc ≥ {qa['lom_dom_khong_dat']['so_dom_min']} đốm) · CAM = cần người xem (k_v {nk['nguoi_xem_min']}–{nk['khong_dat_min']}) · XANH LÁ = máy cho qua (= SÓT) · XÁM = chưa đo được.",
            font=f, fill="black")
    dr.text((14, 72), f"Box trên ảnh: VÀNG A1 = mài mòn biên · HỒNG A2 = vệt mép sợi bóng · XANH DƯƠNG B = tìm vết (cạnh + nhám z ≥ {zc}). Ngưỡng đọc từ defect_spec / machine_spec.",
            font=f, fill="black")
    bang = []
    for i, (_, r) in enumerate(m.iterrows()):
        p = tim_anh(r.anh)
        mk = mask(p, band.get(r.video))
        boxes, o_n = [], 0
        if nen.get(r.video):
            (mc, sc), (mn, sn), _ = nen[r.video]
            hit = np.zeros(mk.shape, np.uint8)
            boxes = []
            for x, y, w, h, c, n in o_vung(p, mk):
                o_n += 1
                if (c - mc) / sc >= zc and (n - mn) / sn >= zn:
                    hit[y:y + h, x:x + w] = 1
                    boxes.append([x, y, w, h])                     # từng ô riêng (không gộp)
            phu = float(hit[mk].mean())
            nhe_coh = sum(coh_box(o_vung.Bd, mk, *bx) >= qa["vung_nhe"]["coh_min"] for bx in boxes)
        else:
            phu, nhe_coh = float("nan"), 0
        b_bien = bien(p, mk, qa["nhan_dien_bien"])
        b_bong = mep_bong(p, qa["vet_mep_soi_bong"])
        so_dom = len(boxes)
        dom_kd = False   # Tin #2773 / #2774: A4 đếm đốm trên box NGƯỜI (QĐ 396) — đếm ô B tự động không hợp lệ → không dùng kết luận
        kv = r.k_v
        if (not np.isnan(kv) and kv >= nk["khong_dat_min"]) or dom_kd:
            mk_ = "khong_dat"
        elif np.isnan(kv) or kv >= nk["nguoi_xem_min"]:
            mk_ = "nguoi_xem"
        else:
            mk_ = "cho_qua"
        im = Image.open(p).convert("RGB")
        xs = np.where(mk.any(0))[0]
        le = int(0.35 * (xs[-1] - xs[0]))
        x0, x1 = max(0, xs[0] - le), min(im.width, xs[-1] + le)
        im = im.crop((x0, 0, x1, im.height))
        s = min(TW / im.width, TH / im.height)
        g = im.resize((int(im.width * s), int(im.height * s)), Image.LANCZOS)
        b = g.copy()
        db = ImageDraw.Draw(b)
        def gop(L_):
            hm = np.zeros(mk.shape, np.uint8)
            for x, y, w, h in L_:
                hm[y:y + h, x:x + w] = 1
            k_, _, st_, _ = cv2.connectedComponentsWithStats(hm, 8)
            return [st_[j, :4].tolist() for j in range(1, k_)]
        for L_, c_, t_ in ((gop(b_bien), (255, 210, 0), "A1"), (gop(b_bong), (255, 0, 200), "A2"), (boxes, (0, 120, 255), "B")):
            for x, y, w, h in L_:
                db.rectangle([(x - x0) * s, y * s, (x + w - x0) * s, (y + h) * s], outline=c_, width=3)
                db.rectangle([(x - x0) * s, y * s, (x - x0) * s + 26, y * s + 18], fill=c_)
                db.text(((x - x0) * s + 3, y * s + 1), t_, font=fb, fill="black")
        db.rectangle([0, 0, b.width - 1, b.height - 1], outline=MAU_MUC.get(mk_, (150, 150, 150)) if not (np.isnan(kv) and not dom_kd) else (150, 150, 150), width=7)
        ox, oy = 10 + (i % cot) * W, top + (i // cot) * (TH + CHU + 20)
        can.paste(g, (ox, oy))
        can.paste(b, (ox + TW + 6, oy))
        loi = r.andy == "loi"
        bat = mk_ in ("khong_dat", "nguoi_xem")
        # Tin #2769: video không có ảnh good → máy KHÔNG ĐO được (không phải "bắt được")
        chua_do = np.isnan(kv) and not dom_kd
        if chua_do:
            mk_, dg, mau = "chua_do", "MÁY CHƯA ĐO ĐƯỢC (không tính)", (120, 120, 120)
        else:
            dg = "MÁY BẮT ĐƯỢC" if bat else "MÁY SÓT"
            mau = (0, 130, 0) if bat else (200, 0, 0)
        y = oy + TH + 6
        for t, ff, c in [(f"{i + 1}. {r.video} · {r.bo}", fb, "black"),
                         (r.anh[-22:-4], f, (90, 90, 90)),
                         (f"B tìm vết: {len(boxes)} box · phủ {phu:.0%}" if not np.isnan(phu) else "B tìm vết: không có nền good cùng video", f, "black"),
                         (f"A1 biên {len(b_bien)} · A2 mép bóng {len(b_bong)} · A3 vân còn {nhe_coh}/{len(boxes)}", f, "black"),
                         (f"A4 đốm {so_dom} (≥ {qa['lom_dom_khong_dat']['so_dom_min']}: {'CÓ' if dom_kd else 'không'}) · A5 k_v " + (f"{kv:.1f}" if not np.isnan(kv) else "—"), f, "black"),
                         (f"Máy: {TEN_MUC.get(mk_, 'video không có ảnh good để so → chưa đo')}", fb, "black"),
                         (dg, fb, mau)]:
            dr.text((ox, y), t, font=ff, fill=c)
            y += 24
        bang.append({"stt": i + 1, "anh": r.anh, "bo": r.bo, "video": r.video, "thu_muc": "loi" if loi else "good",
                     "so_box_tim_vet": len(boxes), "phu_tim_vet": round(phu, 3), "A1_bien": len(b_bien), "A2_mep_bong": len(b_bong),
                     "A3_van_con": nhe_coh, "A4_dom_khong_dat": dom_kd, "k_v": r.k_v, "may": mk_, "danh_gia_may": dg,
                     "andy_danh_gia": ""})
    B_ = pd.DataFrame(bang)
    T_ = B_[B_.may != "chua_do"]
    dr.text((14, can.height - 34), f"TỔNG (ảnh máy đo được {len(T_)} / {len(B_)}): bắt {int(T_.may.isin(['khong_dat', 'nguoi_xem']).sum())} (lỗi {int((T_.may == 'khong_dat').sum())} · người xem {int((T_.may == 'nguoi_xem').sum())}) · sót {int((T_.may == 'cho_qua').sum())} · chưa đo được {int((B_.may == 'chua_do').sum())} (video không có ảnh good)",
            font=ft, fill="black")
    can.save(OUT / "hinh_10_mau.jpg", quality=90)
    pd.DataFrame(bang).to_csv(OUT / "hinh_10_mau.csv", index=False, encoding="utf-8-sig")
    print(pd.DataFrame(bang)[["stt", "video", "thu_muc", "so_box_tim_vet", "A1_bien", "A2_mep_bong", "A3_van_con", "A4_dom_khong_dat", "k_v", "may", "danh_gia_may"]].to_string(index=False))
    print(f"→ {OUT / 'hinh_10_mau.jpg'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
