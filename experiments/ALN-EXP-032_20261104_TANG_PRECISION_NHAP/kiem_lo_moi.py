"""EXP-032 bước 4 chuẩn bị (QĐ 124): kiểm gần trùng giữa lô quyết định `old_old_defect_folder` (39 ảnh) và phần còn lại của kho LineVue
bằng dHash 16×16 (256 bit) trên ảnh xám thu nhỏ; báo khoảng cách Hamming nhỏ nhất của từng ảnh lô mới tới ảnh khác nguồn + ảnh pilot / E2 / E3.
Không đọc nhãn, không đọc gold. Ghi runs/ALN-EXP-032/lo_moi_trung.json + kiem_lo_moi.json.
    python experiments/ALN-EXP-032_20261104_TANG_PRECISION_NHAP/kiem_lo_moi.py
"""
import json
import re
from pathlib import Path

import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
KHO = ROOT / "data/raw/linevue"
LO = "old_old_defect_folder"


def dhash(p, n=16):
    a = np.asarray(Image.open(p).convert("L").resize((n + 1, n), Image.BILINEAR), dtype=np.int16)
    return (a[:, 1:] > a[:, :-1]).flatten()


def nguon(name):
    m = re.search(r"(new_inspection_\d+|old_old_video_\d|old_old_defect_folder)", name)
    return m.group(1) if m else "?"


tep = sorted(KHO.rglob("*.jpg"))
H = {p: dhash(p) for p in tep}
lo = [p for p in tep if nguon(p.name) == LO]
khac = [p for p in tep if nguon(p.name) != LO]
M = np.stack([H[p] for p in khac])
dung = set()
for f in ("runs/ALN-044/pilot/danh_sach.json", "runs/ALN-135/e2_e3_danh_sach.json"):
    d = json.loads((ROOT / f).read_text(encoding="utf-8"))
    for v in (d.get("anh") or []) + (d.get("e2") or []) + (d.get("e3") or []):
        dung.add(Path(v["path"]).name)
rows = []
for p in lo:
    dist = (M != H[p]).sum(1)
    j = int(dist.argmin())
    du = [int(dist[i]) for i, q in enumerate(khac) if q.name in dung]
    rows.append({"anh": p.name, "gan_nhat": khac[j].name, "nguon_gan_nhat": nguon(khac[j].name), "hamming_min": int(dist[j]),
                 "hamming_min_toi_pilot_e2_e3": min(du) if du else None})
noi = []                                              # gần trùng trong chính lô
for i, p in enumerate(lo):
    for q in lo[i + 1:]:
        h = int((H[p] != H[q]).sum())
        if h <= 20:
            noi.append([p.name, q.name, h])
ham = [r["hamming_min"] for r in rows]
out = {"loai": "dHash 16×16 (256 bit), Hamming; ≤ 20 ≈ gần trùng (V3 ngưỡng tham khảo)", "so_anh_lo": len(lo), "so_anh_khac": len(khac),
       "so_anh_pilot_e2_e3_tim_thay": len(dung), "hamming_min": {"min": min(ham), "trung_vi": float(np.median(ham)), "max": max(ham)},
       "so_anh_gan_trung_kho_le20": sum(h <= 20 for h in ham), "so_anh_gan_trung_kho_le40": sum(h <= 40 for h in ham),
       "nguon_gan_nhat": {k: sum(r["nguon_gan_nhat"] == k for r in rows) for k in sorted({r["nguon_gan_nhat"] for r in rows})},
       "cap_gan_trung_trong_lo": noi, "anh": rows}
(ROOT / "runs/ALN-EXP-032").mkdir(parents=True, exist_ok=True)
for p in (ROOT / "runs/ALN-EXP-032/lo_moi_trung.json", HERE / "kiem_lo_moi.json"):
    p.write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps({k: v for k, v in out.items() if k not in ("anh", "cap_gan_trung_trong_lo")}, ensure_ascii=False, indent=1))
print("cặp gần trùng trong lô (≤ 20):", len(noi))
