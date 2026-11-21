#!/usr/bin/env python3
"""10 ảnh XƯỚC (mẫu Andy) qua technical spec xước mới nhất — TRƯỚC (gốc) ↔ SAU (máy) cho Andy đánh giá (Tin #2777).

Ảnh: ngẫu nhiên seed 2777 từ (a) thư mục `anomaly/Srcatch` (mẫu xước Andy) + (b) 12 ảnh Y143 Andy đã chấm ở CVAT task 62
(không ảnh vẽ mù — CA-061 / CA-062, không inspection_14).
Spec: defect_spec LONG_SCRATCH `nguong_chot_qd400` (phiên bản đọc từ YAML; vai theo QĐ 402, cáp B / C tắt box nổi / lõm theo QĐ 403):
  PHỤ (cờ người xem): vùng dày đặc (cả ảnh ≥ vs · box ô ≥ o_vs) · nổi / lõm (cả ảnh ≥ ct · box ô ≥ ct)
  THAM KHẢO (không cờ): xước nặng (box ô ≥ o_pxs %)
  CHÍNH (gom lại ≥ 7,8 sợi · gộp box · rời < 3 sợi) cần box đã lọc (ALN-376) → KHÔNG chạy được ở đây, ghi rõ.
  A2 vệt sáng mảnh liền (đang ở spec mài mòn — Andy Tin #2770–#2776 đề xuất chuyển sang xước, CHƯA QĐ) → vẽ riêng, không vào kết luận.

    python scripts/hinh_xuoc_10_mau_andy.py          → runs/STAGE1/ap_spec_xuoc/hinh_10_mau_andy.{jpg,csv}
    python scripts/hinh_xuoc_10_mau_andy.py --chi-a2 → TOÀN BỘ mẫu, CHỈ chỉ tiêu A2 (Andy Tin #2779) → hinh_a2_toan_bo.{jpg,csv}
"""
import json
import random
import sys
from pathlib import Path

import cv2
import numpy as np
import pandas as pd
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import khao_sat_vung_day_dac as KS  # noqa: E402
from ap_spec_xuoc import OUT, co, nguong  # noqa: E402
from cvat_spec_xuoc import SOI_CAP, vung  # noqa: E402
from cvat_xuoc_v0 import du_lieu  # noqa: E402
from hinh_mai_mon_10_mau import dai_video, mask as mask_dai, mep_bong, spec_a, video  # noqa: E402
from kiem_k_mai_mon_theo_video import anh_ve_mu  # noqa: E402

RAW = ROOT / "data/raw/linevue"
X140F = ROOT / "runs/STAGE1/lo_X140F"
FONT, FB = "C:/Windows/Fonts/arial.ttf", "C:/Windows/Fonts/arialbd.ttf"
SEED, N = 2777, 10
CHI_A2 = "--chi-a2" in sys.argv
DEP_NL = "--deposit-nl" in sys.argv     # QĐ 404 (Tin #2782): thử NL trên 10 ảnh anomaly/Deposit
TW, TH, CHU = 240, 560, 215
MAU = {"SPEC_DAY_DAC": (0, 200, 200), "SPEC_NOI_LOM": (60, 200, 0), "SPEC_XUOC_NANG": (255, 0, 255), "A2": (255, 140, 0)}
NHAN = {"SPEC_DAY_DAC": "DĐ", "SPEC_NOI_LOM": "NL", "SPEC_XUOC_NANG": "XN", "A2": "A2"}


def mau_anh() -> list[dict]:
    mu = anh_ve_mu()
    sam = {Path(a["path"]).name: a["ma"] for a in json.loads((X140F / "danh_sach.json").read_text(encoding="utf-8"))["anh"]}
    tao = json.loads((OUT / "cvat_spec_xuoc_tao.json").read_text(encoding="utf-8"))["anh"]
    pool = [{"path": f"anomaly/Srcatch/{p.name}", "nguon": "Srcatch", "cap": "A", "ma_goc": sam.get(p.name), "andy": "thư mục xước"}
            for p in sorted((RAW / "anomaly/Srcatch").glob("*.jpg")) if p.name not in mu and video(p.name) != "inspection_14"]
    anh, _ = du_lieu()
    pool += [{"path": a["path"], "nguon": f"Y143 {a['ma']}", "cap": a.get("cap") or "A", "ma_goc": a.get("ma_goc"),
              "andy": {"khong_dat": "Andy: KHÔNG ĐẠT", "dat": "Andy: ĐẠT", "chua_cham": "Andy: chưa chấm"}.get(tao.get(a["ma"], {}).get("andy_task62"), "?")}
             for a in anh]
    if DEP_NL:
        pool = [{"path": f"anomaly/Deposit/{p.name}", "nguon": "Deposit", "cap": "A", "ma_goc": sam.get(p.name), "andy": "thư mục deposit"}
                for p in sorted((RAW / "anomaly/Deposit").glob("*.jpg")) if p.name not in mu and video(p.name) != "inspection_14"]
        random.seed(2782)
        return random.sample(pool, N)
    if CHI_A2:
        return pool
    random.seed(SEED)
    return random.sample(pool, N)


def main() -> int:
    n = nguong()
    qa = spec_a()["vet_mep_soi_bong"]
    band = dai_video()
    m_ = mau_anh()
    f, fb, ft = ImageFont.truetype(FONT, 15), ImageFont.truetype(FB, 16), ImageFont.truetype(FB, 24)
    W, cot, top = 2 * TW + 20, 5, 120
    CH = 120 if (CHI_A2 or DEP_NL) else CHU
    hang = -(-len(m_) // cot)
    can = Image.new("RGB", (cot * W + 20, top + hang * (TH + CH + 20) + 50), "white")
    dr = ImageDraw.Draw(can)
    if DEP_NL:
        dr.text((14, 10), f"THỬ NL (nổi / lõm lấm chấm — chấm tối nhỏ) trên DEPOSIT — QĐ 404 · defect_spec v{n['phien_ban']} · 10 ảnh anomaly/Deposit · trái = gốc · phải = máy · seed 2782", font=ft, fill="black")
        dr.text((14, 44), f"NL = chấm tối nhỏ (tối hơn nền median 15 px ≥ 12 L*) / sợi² — box xanh lá = ô 1,5 × 4 sợi ≥ {n['ct']} · cả ảnh ≥ {n['ct']}. Không áp chỉ tiêu nào khác.", font=f, fill="black")
        dr.text((14, 72), "Viền ảnh phải: CAM = NL có cờ (nghi deposit quá nhiệt) · XANH LÁ = không. Số toàn thư mục: deposit 59 / 230 · good cùng video 4 / 280 (cả ảnh ≥ 2,0).", font=f, fill=(150, 0, 0))
    elif CHI_A2:
        dr.text((14, 10), f"CHỈ A2 (vệt mép sợi bóng — defect_spec ABRASION vet_mep_soi_bong, v{n['phien_ban']}) · TOÀN BỘ {len(m_)} ảnh mẫu xước Andy (Srcatch + Y143 task 62) · trái = gốc · phải = máy", font=ft, fill="black")
        q_ = spec_a()["vet_mep_soi_bong"]
        dr.text((14, 44), f"A2 = ô 44 × 470 px trên thân cáp (bỏ 15 % mỗi mép): vệt sáng nhất mỗi hàng — tương phản ≥ {q_['tuong_phan_min']} L* · liền ≥ {q_['lien_min']} hàng · rộng ≤ {q_['rong_max_px']} px · nền màu ≤ 2 %.", font=f, fill="black")
        dr.text((14, 72), "Viền ảnh phải: CAM = có ô A2 · XANH LÁ = không có. Không áp chỉ tiêu nào khác.", font=f, fill=(150, 0, 0))
    else:
        dr.text((14, 10), f"CHỈ TIÊU XƯỚC (SCRATCH) — defect_spec v{n['phien_ban']} · 10 ảnh mẫu xước Andy (Srcatch + Y143 task 62) · trái = ảnh gốc · phải = máy · seed {SEED}", font=ft, fill="black")
        dr.text((14, 44), f"Box: DĐ xanh ngọc = vùng dày đặc (ô ≥ {n['o_vs']}) · NL xanh lá = nổi / lõm (ô ≥ {n['ct']}, tắt cáp {'/'.join(n['o_noi_lom_tat_cap'])}) · XN tím = xước nặng ≥ {n['o_pxs']} % (tham khảo, không cờ) · "
                          "A2 cam = vệt sáng mảnh liền (đề xuất, chưa QĐ — không vào kết luận).", font=f, fill="black")
        dr.text((14, 72), "Viền ảnh phải: CAM = máy cờ CẦN NGƯỜI XEM (chỉ tiêu PHỤ) · XANH LÁ = máy không cờ. Chỉ tiêu CHÍNH (gom lại ≥ 7,8 sợi) cần box đã lọc (ALN-376) — chưa chạy ở đây.",
                font=f, fill=(150, 0, 0))
    bang = []
    for i, a in enumerate(m_):
        p = RAW / a["path"]
        mk = None
        if a["ma_goc"]:
            mp = X140F / "dai_cap/mask" / f"{a['ma_goc']}.png"
            if mp.exists():
                mk = cv2.imread(str(mp), 0) > 0
        if mk is None:
            mk = mask_dai(p, band.get(video(p.name)))
        r, box = vung(a, n, mk)
        if CHI_A2:
            box = {k: [] for k in box}
        if DEP_NL:
            box = {k: (v if k == "SPEC_NOI_LOM" else []) for k, v in box.items()}
        c = co(r, n)
        b2 = [] if DEP_NL else mep_bong(p, qa)
        so = {k: len(v) for k, v in box.items()}
        phu = bool(c["co_day_dac"] or c["co_o_day_dac"] or c["co_noi_lom"] or so["SPEC_DAY_DAC"] or so["SPEC_NOI_LOM"])
        if CHI_A2:
            phu = len(b2) > 0
        if DEP_NL:
            phu = bool(c["co_noi_lom"] or so["SPEC_NOI_LOM"])
        im = Image.open(p).convert("RGB")
        xs = np.where(mk.any(0))[0]
        le = int(0.35 * (xs[-1] - xs[0]))
        x0, x1 = max(0, xs[0] - le), min(im.width, xs[-1] + le)
        im = im.crop((x0, 0, x1, im.height))
        s = min(TW / im.width, TH / im.height)
        g = im.resize((int(im.width * s), int(im.height * s)), Image.LANCZOS)
        b = g.copy()
        db = ImageDraw.Draw(b)
        ve = [(k, xyxy) for k, L in box.items() for xyxy, _ in L] + [("A2", [x, y, x + w, y + h]) for x, y, w, h in b2]
        for k, xyxy in ve:
            X0, Y0, X1, Y1 = (xyxy[0] - x0) * s, xyxy[1] * s, (xyxy[2] - x0) * s, xyxy[3] * s
            db.rectangle([X0, Y0, X1, Y1], outline=MAU[k], width=3)
            db.rectangle([X0, Y0, X0 + 26, Y0 + 18], fill=MAU[k])
            db.text((X0 + 2, Y0 + 1), NHAN[k], font=fb, fill="black")
        db.rectangle([0, 0, b.width - 1, b.height - 1], outline=(230, 130, 0) if phu else (0, 150, 0), width=7)
        ox, oy = 10 + (i % cot) * W, top + (i // cot) * (TH + CH + 20)
        can.paste(g, (ox, oy))
        can.paste(b, (ox + TW + 6, oy))
        y = oy + TH + 6
        dong = [(f"{i + 1}. {a['nguon']} · {video(p.name)} · cáp {a['cap']}", fb, "black"), (a["andy"], fb, "black"),
                (f"A2: {len(b2)} ô", fb, (200, 100, 0)), (f"Máy (A2): {'CÓ VỆT XƯỚC DÀI' if b2 else 'không thấy'}", fb, (230, 130, 0) if b2 else (0, 130, 0))]
        if DEP_NL:
            dong = [(f"{i + 1}. {a['nguon']} · {video(p.name)}", fb, "black"), (a["andy"], fb, "black"),
                    (f"NL cả ảnh {r['ct']:.2f} (≥ {n['ct']}) · box NL {so['SPEC_NOI_LOM']}", f, "black"),
                    (f"Máy (NL): {'CÓ CHẤM TỐI — nghi deposit' if phu else 'không thấy'}", fb, (230, 130, 0) if phu else (0, 130, 0))]
        for t, ff, cl in dong if (CHI_A2 or DEP_NL) else [(f"{i + 1}. {a['nguon']} · {video(p.name)} · cáp {a['cap']}", fb, "black"),
                          (a["andy"], fb, "black"),
                          (f"dày đặc cả ảnh {r['vs']:.2f} (≥ {n['vs']}) · box DĐ {so['SPEC_DAY_DAC']}", f, "black"),
                          (f"nổi / lõm cả ảnh {r['ct']:.2f} (≥ {n['ct']}) · box NL {so['SPEC_NOI_LOM']}", f, "black"),
                          (f"xước nặng {r['o_pxs']:.1f} % (tham khảo) · box XN {so['SPEC_XUOC_NANG']}", f, "black"),
                          (f"A2 (đề xuất): {len(b2)} ô", f, (200, 100, 0)),
                          (f"Máy (spec): {'CẦN NGƯỜI XEM' if phu else 'không cờ'}", fb, (230, 130, 0) if phu else (0, 130, 0))]:
            dr.text((ox, y), t, font=ff, fill=cl)
            y += 24
        bang.append({"stt": i + 1, "anh": p.name, "nguon": a["nguon"], "cap": a["cap"], "andy": a["andy"], "vs": r["vs"], "ct": r["ct"], "o_pxs": r["o_pxs"],
                     **{f"box_{k}": v for k, v in so.items()}, "A2_o": len(b2), "may_spec": "nguoi_xem" if phu else "khong_co", "andy_danh_gia": ""})
    B_ = pd.DataFrame(bang)
    tong = f"TỔNG NL: có cờ {int((B_.may_spec == 'nguoi_xem').sum())} / {len(B_)} ảnh deposit" if DEP_NL else ((f"TỔNG A2: có ô ở {int((B_.A2_o > 0).sum())} / {len(B_)} ảnh — " + " · ".join(f"{k}: {int(((B_.andy == k) & (B_.A2_o > 0)).sum())} / {int((B_.andy == k).sum())}" for k in sorted(B_.andy.unique()))) if CHI_A2 else \
        f"TỔNG: spec xước cờ {int((B_.may_spec == 'nguoi_xem').sum())} / {len(B_)} ảnh · A2 (đề xuất) có ô ở {int((B_.A2_o > 0).sum())} / {len(B_)} ảnh")
    dr.text((14, can.height - 34), tong,
            font=ft, fill="black")
    ten = "hinh_deposit_nl_10" if DEP_NL else ("hinh_a2_toan_bo" if CHI_A2 else "hinh_10_mau_andy")
    can.save(OUT / f"{ten}.jpg", quality=90)
    B_.to_csv(OUT / f"{ten}.csv", index=False, encoding="utf-8-sig")
    print(B_[["stt", "nguon", "cap", "andy", "vs", "ct", "box_SPEC_DAY_DAC", "box_SPEC_NOI_LOM", "box_SPEC_XUOC_NANG", "A2_o", "may_spec"]].to_string(index=False))
    print(f"→ {OUT / ten}.jpg")
    return 0


if __name__ == "__main__":
    sys.exit(main())
