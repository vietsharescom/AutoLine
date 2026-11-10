"""ALN-EXP-065 — bộ ảnh CẮT SẠCH + CHUẨN CỠ cho Andy gom nhóm khó (phiên 32).

Cắt từ ẢNH GỐC, KHÔNG vẽ box / nét. Cửa sổ vuông quanh tâm box, cạnh = max(4 sợi, cạnh box dài nhất + 1 sợi),
đổi cỡ về 256 × 256. Xếp thư mục theo lớp Andy v3 (RPT-030) + các ô F EXP-045 Andy đã chỉ.
CPU, 0 USD. Không dùng nhãn LineVue v1.5 (QĐ 92).

Chạy: python experiments/ALN-EXP-065_20261109_KHAO_SAT_TINH_HUONG_BE_MAT/cat_chuan.py
Ra:   runs/ALN-EXP-065/cat_chuan/<lớp>/<ID>.png + chi_muc.csv
"""
from __future__ import annotations

import csv
import importlib.util
import json
import re
import sys
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[2]
EXP = Path(__file__).resolve().parent
OUT = ROOT / "runs/ALN-EXP-065/cat_chuan"
RPT030 = ROOT / "docs/records/reports/ALN-RPT-030_20261106_BANG_QUAN_SAT_TEN_GPT"
CO = 256
SOI_MAC_DINH = 69.3
O_F = ["F023", "F082", "F038", "F048", "F066", "F073", "F076", "F079", "F109", "F117", "F118", "F120",
       "F124", "F126", "F136", "F137", "F138", "F141", "F142", "F144", "F145", "F146", "F147"]


def _ten_thu_muc(lop: str) -> str:
    s = lop.lower().split("(")[0].strip()
    return re.sub(r"[^0-9a-zà-ỹđ]+", "_", s).strip("_") or "khac"


def cat(im: Image.Image, box, soi: float) -> tuple[Image.Image, float]:
    x, y, w, h = box
    canh = max(4 * soi, max(w, h) + soi)
    cx, cy = x + w / 2, y + h / 2
    l, t = cx - canh / 2, cy - canh / 2
    c = im.crop((round(l), round(t), round(l + canh), round(t + canh)))   # ngoài ảnh → đen
    return c.resize((CO, CO), Image.LANCZOS), CO / canh * soi            # px / sợi sau chuẩn


def main():
    sys.path.insert(0, str(ROOT / "docs/records/references/ALN-REF-018"))
    import dac_tinh_be_mat as BM  # noqa: E402
    soi_f = BM._soi()
    sp = importlib.util.spec_from_file_location("hinh_ten", ROOT / "experiments/ALN-EXP-039_20261106_GPT_GOI_TEN_HYDRO/hinh_ten.py")
    HT = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(HT)
    kho = Path(HT.KS.KHO)
    with open(RPT030 / "danh_dau_andy_v3_20261107.csv", encoding="utf-8-sig") as f:
        lop = {r["ID"]: r for r in csv.DictReader(f) if r["bo"] == "LineVue"}

    dong = []
    anh_cache: dict[str, Image.Image] = {}

    def mo(p):
        if p not in anh_cache:
            anh_cache.clear()
            anh_cache[p] = Image.open(p).convert("RGB")
        return anh_cache[p]

    bs = sorted((b for b in HT.nap_lv() if b["id"] in lop), key=lambda b: b["tep"])
    for b in bs:
        tep = Path(b["tep"])
        rel = str(tep.relative_to(kho)).replace("\\", "/") if tep.is_relative_to(kho) else tep.name
        s = soi_f(rel) or SOI_MAC_DINH
        r = lop[b["id"]]
        thu = OUT / _ten_thu_muc(r["lop_andy"])
        thu.mkdir(parents=True, exist_ok=True)
        c, px_soi = cat(mo(str(tep)), (b["x"], b["y"], b["w"], b["h"]), s)
        ra = thu / f"{b['id']}.png"
        c.save(ra)
        dong.append({"tep": str(ra.relative_to(ROOT)).replace("\\", "/"), "id": b["id"], "nguon": "RPT-030 v3",
                     "lop_andy": r["lop_andy"], "ten_gpt": r["ten_gpt_goc"], "anh_goc": rel,
                     "box": json.dumps([round(v, 1) for v in (b["x"], b["y"], b["w"], b["h"])]),
                     "soi_px_goc": round(s, 1), "px_moi_soi_sau_chuan": round(px_soi, 1)})

    # ô F EXP-045 Andy đã chỉ (mã đã xáo → ma_hoa)
    sys.path.insert(0, str(ROOT / "experiments/ALN-EXP-045_20261107_F1_NGUYEN_NHAN_FP_FN_AUDIT"))
    import f1  # noqa: E402
    o = json.loads((ROOT / "runs/ALN-EXP-045/o.json").read_text(encoding="utf-8"))
    _, bang = f1.ma_hoa(o["o_luot1"], f1.SEED, "F")
    theo = {x["id_noi"]: x for x in o["o_luot1"]}
    with open(ROOT / "runs/ALN-EXP-045/f1_andy_v1_20261108_sua1.csv", encoding="utf-8-sig") as f:
        gc = {r["ma_o"]: r["ghi_chu"] for r in csv.DictReader(f)}
    thu = OUT / "o_F_EXP045"
    thu.mkdir(parents=True, exist_ok=True)
    for ma in O_F:
        c0 = theo[bang[ma][1]]
        c, px_soi = cat(Image.open(ROOT / "data/raw/linevue" / c0["path"]).convert("RGB"), c0["box"], c0["soi"])
        ra = thu / f"{ma}_{c0['bo']}.png"
        c.save(ra)
        dong.append({"tep": str(ra.relative_to(ROOT)).replace("\\", "/"), "id": ma, "nguon": f"EXP-045 ({c0['bo']})",
                     "lop_andy": gc.get(ma, ""), "ten_gpt": "", "anh_goc": c0["path"], "box": json.dumps(c0["box"]),
                     "soi_px_goc": c0["soi"], "px_moi_soi_sau_chuan": round(px_soi, 1)})

    with open(OUT / "chi_muc.csv", "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(dong[0]))
        w.writeheader()
        w.writerows(dong)
    from collections import Counter
    print(len(dong), "ảnh →", OUT)
    print(Counter(Path(d["tep"]).parent.name for d in dong))


if __name__ == "__main__":
    main()
