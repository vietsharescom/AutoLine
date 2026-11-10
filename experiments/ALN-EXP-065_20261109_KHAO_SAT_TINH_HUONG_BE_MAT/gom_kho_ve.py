"""ALN-224 (Andy phiên 33): GOM bộ "lỗi khó vẽ" để phân tích tập trung — không làm hết.

Andy: "tập hợp tất cả hình tương tự có defect và khó vẽ như nêu ở trên gom lại và phân tích trên các hình đó thay vì
phải làm hết sẽ không tập trung" (ví dụ F138_q4, F137_q4; trước đó: F082 / F141 / F146 box dài biên, vet_doc_bien,
den_chua_dinh_nghia, abrasion_nhe, bien_bui_den_moc).
Chọn = ô EXP-045 Andy đã gắn ghi chú khó vẽ (bảng f1_andy_v1_20261108_sua1.csv). Nhóm theo ghi chú ưu tiên.
Cắt từ ẢNH GỐC, không nét vẽ, GIỮ TỈ LỆ (box dài dọc biên không bị ép vuông): box + 1 sợi mỗi bên, chuẩn 48 px / sợi.
Ô Q4: chỉ để định nghĩa lớp / chẩn đoán, KHÔNG đặt ngưỡng (EXP-065 §7 câu 3; Andy tự đưa ví dụ Q4 phiên 33).
Ra: runs/ALN-EXP-065/kho_ve/<nhóm>/<F>_<bộ>.png + chi_muc.csv · figs/kho_ve/tong_quan.png. CPU, 0 USD.
"""
from __future__ import annotations

import csv
import json
import sys
from collections import Counter
from pathlib import Path

from PIL import Image

EXP = Path(__file__).resolve().parent
ROOT = EXP.parents[1]
OUT = ROOT / "runs/ALN-EXP-065/kho_ve"
CAT = ROOT / "runs/ALN-EXP-065/cat_chuan"
PX_SOI = 48
# thứ tự ưu tiên khi 1 ô có nhiều ghi chú
NHOM = [("vet_doc_bien", "1_vet_doc_bien"), ("khe_bui", "2_khe_bui"), ("den_chua_dinh_nghia", "3_den_deposit_hay_bui"),
        ("mold", "4_moc_bui_den"), ("abrasion_nhe", "5_abrasion_nhe"), ("mix_chong", "6_mix_day_dac"),
        ("vung_day_dac", "6_mix_day_dac"), ("gt_rong", "7_box_rong_nhieu_vet")]


def main():
    sys.path.insert(0, str(ROOT / "experiments/ALN-EXP-045_20261107_F1_NGUYEN_NHAN_FP_FN_AUDIT"))
    import f1  # noqa: E402
    o = json.loads((ROOT / "runs/ALN-EXP-045/o.json").read_text(encoding="utf-8"))
    _, bang = f1.ma_hoa(o["o_luot1"], f1.SEED, "F")
    theo = {x["id_noi"]: x for x in o["o_luot1"]}
    andy_thu = {p.stem.split("_")[0]: p.parent.name for p in CAT.rglob("F*.png")}   # thư mục Andy đã xếp ô F (phiên 32)
    with open(ROOT / "runs/ALN-EXP-045/f1_andy_v1_20261108_sua1.csv", encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))
    dong = []
    for r in rows:
        nhom = next((n for t, n in NHOM if t in r["ghi_chu"]), None)
        if not nhom:
            continue
        ma = r["ma_o"]
        c0 = theo[bang[ma][1]]
        x, y, w, h = c0["box"]
        s = float(c0["soi"])
        im = Image.open(ROOT / "data/raw/linevue" / c0["path"]).convert("RGB")
        l, t, rr, b = max(0, x - s), max(0, y - s), min(im.width, x + w + s), min(im.height, y + h + s)
        cr = im.crop((round(l), round(t), round(rr), round(b)))
        k = PX_SOI / s
        cr = cr.resize((max(1, round(cr.width * k)), max(1, round(cr.height * k))), Image.LANCZOS)
        thu = OUT / nhom
        thu.mkdir(parents=True, exist_ok=True)
        ra = thu / f"{ma}_{c0['bo']}.png"
        cr.save(ra)
        dong.append({"tep": str(ra.relative_to(ROOT)).replace("\\", "/"), "ma_o": ma, "bo": c0["bo"], "nhom": nhom,
                     "ghi_chu_andy": r["ghi_chu"], "tang2_andy": r["tang2"], "thu_muc_andy_cat_chuan": andy_thu.get(ma, ""),
                     "anh_goc": c0["path"], "box": json.dumps([round(v, 1) for v in c0["box"]]), "soi_px": round(s, 1),
                     "dai_soi": round(max(w, h) / s, 2)})
    with open(OUT / "chi_muc.csv", "w", encoding="utf-8-sig", newline="") as f:
        wr = csv.DictWriter(f, fieldnames=list(dong[0]))
        wr.writeheader()
        wr.writerows(dong)
    print(len(dong), "ô →", OUT)
    print(Counter(d["nhom"] for d in dong))
    print(Counter(d["bo"] for d in dong))
    tong_quan(dong)


def tong_quan(dong):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    nhom = sorted({d["nhom"] for d in dong})
    fig, ax = plt.subplots(len(nhom), 1, figsize=(18, 2.9 * len(nhom)))
    for a, n in zip(ax, nhom):
        ds = [d for d in dong if d["nhom"] == n]
        anh = [Image.open(ROOT / d["tep"]) for d in ds]
        H = 220
        anh = [im.resize((max(1, round(im.width * H / im.height)), H)) for im in anh]   # cùng chiều cao để xem nhanh
        W = sum(im.width for im in anh) + 6 * len(anh)
        nen = Image.new("RGB", (W, H + 18), (30, 30, 30))
        xx = 0
        for im in anh:
            nen.paste(im, (xx, 18))
            xx += im.width + 6
        a.imshow(nen)
        xx = 0
        for d, im in zip(ds, anh):
            a.text(xx + 2, 12, f"{d['ma_o']} {d['bo']}", color="yellow", fontsize=6)
            xx += im.width + 6
        a.set_title(f"{n} — {len(ds)} ô", fontsize=10, loc="left")
        a.axis("off")
    fig.suptitle("Bộ lỗi khó vẽ (ô EXP-045 Andy đã ghi chú) — cắt từ ảnh gốc, không nét vẽ; mỗi hàng 1 nhóm", fontsize=12)
    fig.tight_layout()
    fig.subplots_adjust(top=0.96)
    (EXP / "figs/kho_ve").mkdir(parents=True, exist_ok=True)
    fig.savefig(EXP / "figs/kho_ve/tong_quan.png", dpi=90)


if __name__ == "__main__":
    main()
