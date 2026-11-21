#!/usr/bin/env python3
"""Hình ĐƠN GIẢN cho Andy (Tin #2738 "hình dạng này tôi không nhìn không hiểu"): ảnh gốc sạch, không vẽ đè;
mỗi hàng 1 câu tiêu đề tiếng Việt; dưới mỗi ảnh: Andy nói gì · máy nói gì · điểm k · đúng / sai.
Đọc runs/STAGE1/k_mai_mon_video/muc.csv (scripts/kiem_k_mai_mon_theo_video.py) — đã lọc ảnh vẽ mù.

    python scripts/hinh_k_mai_mon_don_gian.py   → runs/STAGE1/k_mai_mon_video/hinh_don_gian.jpg
"""
import sys
from pathlib import Path

import pandas as pd
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
from kiem_k_mai_mon_theo_video import OUT, anh_ve_mu, tim_anh  # noqa: E402

FONT = "C:/Windows/Fonts/arial.ttf"
FB = "C:/Windows/Fonts/arialbd.ttf"
W, H, N = 340, 560, 4
HANG = [
    ("1. MÁY BẮT ĐÚNG — Andy: lỗi · Máy: KHÔNG ĐẠT", "loi", "khong_dat", (200, 30, 30)),
    ("2. MÁY CHUYỂN NGƯỜI XEM — Andy: lỗi · Máy: chưa chắc", "loi", "nguoi_xem", (220, 130, 0)),
    ("3. MÁY BỎ SÓT — Andy: lỗi · Máy: cho qua", "loi", "cho_qua", (110, 110, 110)),
    ("4. MÁY BÁO NHẦM — Andy: tốt · Máy: KHÔNG ĐẠT / người xem", "good", "co", (120, 60, 160)),
]


def main() -> int:
    d = pd.read_csv(OUT / "muc.csv").dropna(subset=["k_v"])
    mu = anh_ve_mu()
    d = d[~d.anh.map(lambda x: Path(x).name).isin(mu)]
    f, fb, ft = ImageFont.truetype(FONT, 19), ImageFont.truetype(FB, 21), ImageFont.truetype(FB, 26)
    rows = []
    for tieu_de, andy, may, mau in HANG:
        g = d[d.andy == andy]
        g = g[g.muc_may != "cho_qua"] if may == "co" else g[g.muc_may == may]
        g = g.sort_values("k_v", ascending=(may == "cho_qua")).groupby("bo", group_keys=False).head(2).head(N)
        tam = Image.new("RGB", (W * N, 50 + H + 90), "white")
        dr = ImageDraw.Draw(tam)
        dr.rectangle([0, 0, W * N, 46], fill=mau)
        dr.text((12, 9), tieu_de, font=ft, fill="white")
        for i, (_, r) in enumerate(g.iterrows()):
            p = tim_anh(Path(r.anh).name)
            if p is None:
                continue
            im = Image.open(p).convert("RGB")
            w0, h0 = im.size
            im = im.crop((w0 // 2 - 300, 0, w0 // 2 + 300, h0)).resize((W - 10, H))
            tam.paste(im, (i * W + 5, 50))
            ket = "ĐÚNG" if (andy == "loi") == (r.muc_may != "cho_qua") else "SAI"
            y = 50 + H + 6
            ten = {"khong_dat": "KHÔNG ĐẠT", "nguoi_xem": "NGƯỜI XEM", "cho_qua": "CHO QUA"}[r.muc_may]
            dr.text((i * W + 10, y), f"Andy: {'LỖI' if andy == 'loi' else 'TỐT'}  ·  Máy: {ten}", font=fb, fill="black")
            dr.text((i * W + 10, y + 28), f"điểm mòn k = {r.k_v:.1f}", font=f, fill="black")
            dr.text((i * W + 10, y + 54), f"{r.video} · {ket}", font=f, fill=(0, 130, 0) if ket == "ĐÚNG" else (200, 0, 0))
        rows.append(tam)
    chu = Image.new("RGB", (W * N, 70), "white")
    ImageDraw.Draw(chu).text((12, 8), "k = mức mòn so với ảnh tốt CÙNG video (vạch tối vụn + vạch sáng dày + vân sợi bị phá). "
                                      "k càng cao → càng mòn.\nMáy: k ≥ 6 → KHÔNG ĐẠT · k 4–6 → NGƯỜI XEM · k < 4 → CHO QUA.   Ảnh gốc, không vẽ đè. Ảnh vẽ mù đã loại.", font=f, fill="black")
    tong = Image.new("RGB", (W * N, sum(r.height for r in rows) + chu.height), "white")
    tong.paste(chu, (0, 0))
    y = chu.height
    for r in rows:
        tong.paste(r, (0, y)); y += r.height
    tong.save(OUT / "hinh_don_gian.jpg", quality=85)
    print(OUT / "hinh_don_gian.jpg", tong.size)
    return 0


if __name__ == "__main__":
    sys.exit(main())
