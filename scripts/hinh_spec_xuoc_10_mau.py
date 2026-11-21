#!/usr/bin/env python3
"""10 mẫu bất kỳ qua bộ lọc technical spec XƯỚC (defect_spec v0.14, QĐ 400 + phân vai QĐ 402) — Andy Tin #2751.

Lấy ngẫu nhiên (seed cố định 2751) 5 anomaly + 5 good của khách trong tập ĐỘC LẬP (ảnh chưa dùng đặt ngưỡng,
`runs/STAGE1/ap_spec_xuoc/do.csv` — đã loại ảnh vẽ mù). Mỗi ô: ảnh gốc (trái, sạch) + ảnh có box máy (phải),
dưới là số đo, cờ theo vai, kết luận máy và so với thư mục khách.
Tiêu chí CHÍNH (gom lại ≥ 7,8 sợi) cần box đã lọc (ALN-376) → chưa chạy trên các ảnh này, ghi rõ trên hình.

    python scripts/hinh_spec_xuoc_10_mau.py   → runs/STAGE1/ap_spec_xuoc/hinh_10_mau.jpg
"""
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
from ap_spec_xuoc import OUT, X140F, nguong  # noqa: E402
from cvat_spec_xuoc import vung  # noqa: E402

KHO = ROOT / "data" / "raw" / "linevue"
FONT, FB = "C:/Windows/Fonts/arial.ttf", "C:/Windows/Fonts/arialbd.ttf"
MAU = {"SPEC_DAY_DAC": (0, 200, 200), "SPEC_NOI_LOM": (60, 200, 0), "SPEC_XUOC_NANG": (255, 0, 255)}
TEN = {"SPEC_DAY_DAC": "dày đặc (phụ)", "SPEC_NOI_LOM": "nổi / lõm (phụ)", "SPEC_XUOC_NANG": "xước nặng (tham khảo)"}
SEED, N_MOI = 2751, 5
TW, TH, CHU = 230, 560, 200          # mỗi nửa ô: rộng × cao ảnh (cắt sát dải cáp) · cao vùng chữ


def chon(d: pd.DataFrame) -> pd.DataFrame:
    t = d[(d.tap == "doc_lap") & ~d.ve_mu.astype(bool)]
    return pd.concat([t[t.thu_muc == m].sample(N_MOI, random_state=SEED) for m in ("anomaly", "good")])


def ket_luan(r, box) -> tuple[str, bool]:
    phu = bool(r.co_day_dac or r.co_o_day_dac or r.co_noi_lom or box["SPEC_DAY_DAC"] or box["SPEC_NOI_LOM"])
    return ("NGƯỜI XEM" if phu else "KHÔNG CỜ"), phu


def main() -> int:
    n = nguong()
    d = pd.read_csv(OUT / "do.csv")
    ds = {a["ma"]: a for a in json.loads((X140F / "danh_sach.json").read_text(encoding="utf-8"))["anh"]}
    m = chon(d)
    f, fb, ft = ImageFont.truetype(FONT, 15), ImageFont.truetype(FB, 16), ImageFont.truetype(FB, 24)
    W = 2 * TW + 20
    cot, hang = 5, 2
    top = 120
    can = Image.new("RGB", (cot * W + 20, top + hang * (TH + CHU + 20)), "white")
    dr = ImageDraw.Draw(can)
    dr.text((14, 10), f"10 mẫu bất kỳ qua technical spec XƯỚC (defect_spec v{n['phien_ban']} · QĐ 400 / 402) — tập độc lập, chọn ngẫu nhiên seed {SEED}", font=ft, fill="black")
    dr.text((14, 44), "Hàng trên: khách để thư mục ANOMALY · Hàng dưới: khách để thư mục GOOD. Mỗi ô: trái = ảnh gốc (cắt sát cáp), phải = box máy. Box = ô 1,5 × 4 sợi vượt ngưỡng; số dưới ảnh = cả ảnh.", font=fb, fill="black")
    x = 14
    for k, c in MAU.items():
        dr.rectangle([x, 76, x + 22, 92], outline=c, width=3)
        dr.text((x + 28, 75), TEN[k], font=f, fill="black")
        x += 230
    dr.text((x, 75), "· Tiêu chí CHÍNH (gom lại ≥ 7,8 sợi) chưa chạy ở đây — cần box đã lọc (ALN-376)", font=f, fill=(150, 0, 0))
    bang = []
    for i, (_, r) in enumerate(m.iterrows()):
        a = ds[r.ma]
        _, box = vung({"path": a["path"], "cap": r.cap, "ma_goc": r.ma}, n)
        so = {k: len(v) for k, v in box.items()}
        kl, phu = ket_luan(r, so)
        im = Image.open(KHO / a["path"]).convert("RGB")
        mk = np.array(Image.open(X140F / "dai_cap" / "mask" / f"{r.ma}.png").convert("L")) > 0
        xs = np.where(mk.any(0))[0]
        le = int(0.35 * (xs[-1] - xs[0]))
        x0, x1 = max(0, xs[0] - le), min(im.width, xs[-1] + le)        # cắt sát dải cáp, đủ cao ảnh
        im = im.crop((x0, 0, x1, im.height))
        s = min(TW / im.width, TH / im.height)
        g = im.resize((int(im.width * s), int(im.height * s)), Image.LANCZOS)
        b = g.copy()
        db = ImageDraw.Draw(b)
        for k, L in box.items():
            for xyxy, _ in L:
                db.rectangle([(xyxy[0] - x0) * s, xyxy[1] * s, (xyxy[2] - x0) * s, xyxy[3] * s], outline=MAU[k], width=3)
        ox, oy = 10 + (i % cot) * W, top + (i // cot) * (TH + CHU + 20)
        can.paste(g, (ox, oy))
        can.paste(b, (ox + TW + 6, oy))
        dung = phu == (r.thu_muc == "anomaly")
        mau = (0, 130, 0) if dung else (200, 0, 0)
        y = oy + TH + 6
        dong = [(f"{i + 1}. {r.ma} · {r.video} · cáp {r.cap}", fb, "black"),
                (f"Khách: {r.thu_muc.upper()}", fb, "black"),
                (f"dày đặc cả ảnh {r.vs:.2f} (≥ {n['vs']}) · ô {r.o_vs:.1f} (≥ {n['o_vs']})", f, "black"),
                (f"nổi / lõm {r.ct:.2f} (≥ {n['ct']}) · box {so['SPEC_NOI_LOM']}", f, "black"),
                (f"xước nặng {r.o_pxs:.1f} % (≥ {n['o_pxs']}, tham khảo) · box {so['SPEC_XUOC_NANG']}", f, "black"),
                (f"Máy: {kl}", fb, "black"),
                (("KHỚP khách" if dung else ("SÓT (khách: anomaly)" if r.thu_muc == "anomaly" else "BÁO NHẦM (khách: good)")), fb, mau)]
        for t, ff, c in dong:
            dr.text((ox, y), t, font=ff, fill=c)
            y += 24
        dr.rectangle([ox - 4, oy - 4, ox + W - 12, oy + TH + CHU], outline=mau, width=2)
        bang.append({"stt": i + 1, "ma": r.ma, "anh": r.anh, "video": r.video, "khach": r.thu_muc, "vs": r.vs, "o_vs": r.o_vs,
                     "ct": r.ct, "o_pxs": r.o_pxs, **{f"box_{k}": v for k, v in so.items()}, "may": kl, "khop": dung})
    can.save(OUT / "hinh_10_mau.jpg", quality=90)
    pd.DataFrame(bang).to_csv(OUT / "hinh_10_mau.csv", index=False, encoding="utf-8-sig")
    print(pd.DataFrame(bang)[["stt", "ma", "video", "khach", "may", "khop", "box_SPEC_DAY_DAC", "box_SPEC_NOI_LOM", "box_SPEC_XUOC_NANG"]].to_string(index=False))
    print(f"→ {OUT / 'hinh_10_mau.jpg'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
