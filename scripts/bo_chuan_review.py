#!/usr/bin/env python3
"""BỘ CHUẨN REVIEW LINEVUE v1 — theo ranh giới GOOD / ANOMALY của khách (James) (Andy Tin #2857, QĐ 410).
Sinh bảng hình đối chiếu cho từng lớp: hàng trên = GOOD (khách chấp nhận, trông giống lỗi) · hàng dưới = ANOMALY (không đạt).
Ảnh lấy từ thư mục khách (`data/raw/linevue/good/<nhóm>` · nhóm mẫu `configs/mau_andy_v0.yaml` · `anomaly/<nhóm>`); bỏ inspection_14 + ảnh lô vẽ mù / Gold
(CA-061 / 062); chọn ngẫu nhiên hạt giống cố định → chạy lại ra đúng ảnh. CHỈ LINEVUE · 0 USD.

    python scripts/bo_chuan_review.py → docs/records/reports/ALN-RPT-059_…/figs/<LOP>.jpg + mau.json
"""
import json
import random
import sys
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import mau_andy  # noqa: E402
from kiem_k_mai_mon_theo_video import anh_ve_mu  # noqa: E402

KHO = ROOT / "data" / "raw" / "linevue"
OUT = ROOT / "docs" / "records" / "reports" / "ALN-RPT-059_20261121_BO_CHUAN_REVIEW_LINEVUE_V1" / "figs"
SEED = 2857
N = 4

# lớp → (nhóm GOOD [(nhãn, nguồn)], nhóm ANOMALY [(nhãn, thư mục)])
BO = {
    "1_XUOC": ([("xước dọc trục", "mau:Suoc doc"), ("xước nổi / lõm nhỏ", "mau:Suoc noi gan"), ("xước li ti dày đặc", "mau:Vung day dac")],
               [("xước nặng (búi vạch rối)", "anomaly/Srcatch")]),
    "2_MAI_MON": ([("mài mòn hai biên", "mau:Abrassion")],
                  [("mài mòn lan vào giữa", "anomaly/Abrassion"), ("mài mòn", "anomaly/Abrasion 3")]),
    "3_DEPOSIT": ([("cáp nhỏ biến màu / rỗ", "mau:Little cable"), ("cáp lớn chấm / mốc biên-khe", "mau:Big cable")],
                  [("deposit", "anomaly/Deposit"), ("băng keo (đen · chảy đỏ · vết keo)", "anomaly/Deposit 2"), ("sủi bọt", "anomaly/Deposit 3")]),
    "4_WELDED": ([("crush nhỏ (good)", "mau:Crush")],
                 [("kim loại chảy tràn (QĐ 407)", "anomaly/Welded")]),
}


def anh(nguon: str, bo: set) -> list[Path]:
    if nguon.startswith("mau:"):
        L = mau_andy.duong(nguon[4:])
    else:
        L = sorted((KHO / nguon).glob("*.jpg"))
    return [p for p in L if p.exists() and "inspection_14" not in p.name and p.name not in bo]


def o(p: Path, nhan: str, mau) -> Image.Image:
    im = cv2.imdecode(np.fromfile(str(p), np.uint8), cv2.IMREAD_COLOR)
    H, W = im.shape[:2]
    c = im[:, int(W * 0.3): int(W * 0.7)]                    # giữa ảnh (dải cáp)
    c = cv2.resize(c, (360, int(360 * H / c.shape[1])))
    t = Image.fromarray(cv2.cvtColor(c, cv2.COLOR_BGR2RGB)).resize((360, 470))
    d = ImageDraw.Draw(t)
    f = ImageFont.truetype("C:/Windows/Fonts/arial.ttf", 17)
    d.rectangle([0, 0, 360, 46], fill="white")
    d.text((4, 2), nhan[:40], font=f, fill=mau)
    v = p.name.split("inspection_")[1][:2] if "inspection_" in p.name else "old"
    d.text((4, 23), f"video {v} · {p.name[-14:-4]}", font=f, fill="black")
    return t


def main() -> int:
    bo = anh_ve_mu()
    OUT.mkdir(parents=True, exist_ok=True)
    ft = ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", 26)
    ghi = {}
    for lop, (good, ano) in BO.items():
        rng = random.Random(f"{SEED}-{lop}")
        hang = []
        for nhom, mau, ten in ((good, "green", "GOOD — khách chấp nhận (KHÔNG vẽ lỗi)"), (ano, "red", "ANOMALY — không đạt (vẽ box + lớp)")):
            chon = []
            k = max(1, N // len(nhom))
            for nhan, ng in nhom:
                L = anh(ng, bo)
                chon += [(nhan, p) for p in rng.sample(L, min(k, len(L)))]
            if len(chon) < N:                                       # chia đều làm tròn xuống → bù từ cả các nhóm
                du = [(nhan, p) for nhan, ng in nhom for p in anh(ng, bo) if (nhan, p) not in chon]
                chon += rng.sample(du, min(N - len(chon), len(du)))
            chon = chon[:N]
            ghi.setdefault(lop, {})[mau] = [{"nhom": n, "anh": str(p.relative_to(ROOT)).replace("\\", "/")} for n, p in chon]
            hang.append((ten, mau, [o(p, n, mau) for n, p in chon]))
        can = Image.new("RGB", (360 * N, 2 * (470 + 40) + 10), "white")
        d = ImageDraw.Draw(can)
        y = 0
        for ten, mau, tiles in hang:
            d.text((6, y + 4), f"{lop[2:]} · {ten}", font=ft, fill=mau)
            for i, t in enumerate(tiles):
                can.paste(t, (360 * i, y + 40))
            y += 470 + 50
        can.save(OUT / f"{lop}.jpg", quality=85)
    (OUT / "mau.json").write_text(json.dumps({"seed": SEED, "bo_gold_14_ve_mu": True, "lop": ghi}, ensure_ascii=False, indent=1), encoding="utf-8")
    print({k: {m: len(v) for m, v in x.items()} for k, x in ghi.items()})
    return 0


if __name__ == "__main__":
    sys.exit(main())
