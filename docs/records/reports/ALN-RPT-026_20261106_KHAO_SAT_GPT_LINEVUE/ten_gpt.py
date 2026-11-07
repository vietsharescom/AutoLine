#!/usr/bin/env python3
"""ALN-RPT-026 Phụ lục A — thống kê MỌI tên GPT tự đặt trên ảnh LineVue theo nhóm tên + ảnh cắt đủ từng box (có ID) + Excel để Andy
kiểm lại "đúng loại không". Dùng lại `khao_sat.gom()` (chỉ đọc log, 0 USD).

  python docs/records/reports/ALN-RPT-026_20261106_KHAO_SAT_GPT_LINEVUE/ten_gpt.py
Ra: phu_luc_a.json · kiem_tra_ten_gpt.xlsx · figs/ten/<nhóm>_<trang>.png"""
import collections
import importlib.util
import json
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sp = importlib.util.spec_from_file_location("ks", HERE / "khao_sat.py")
KS = importlib.util.module_from_spec(sp)
sp.loader.exec_module(KS)

# nhóm tên (Claude gom theo nghĩa từ — Andy sửa được); thứ tự = thứ tự kiểm
NHOM = (("scratch (xước)", r"scratch"),
        ("abrasion (mài mòn)", r"abras"),
        ("gouge (khoét / rãnh)", r"goug"),
        ("scrape (cạo)", r"scrap"),
        ("dent / crush (dập / lõm)", r"dent|crush"),
        ("hư sợi (đứt / nứt / tách / sứt)", r"broken|crack|separat|nick|strand damage"),
        ("ăn mòn / bẩn / vật lạ", r"corros|oxid|stain|dirt|pitting|foreign"),
        ("khác", r"."))
MA = {n: f"A{i + 1}" for i, (n, _) in enumerate(NHOM)}


def nhom_ten(t):
    import re
    return next(n for n, rx in NHOM if re.search(rx, t))


def main():
    box, _ = KS.gom()
    co_ten = [b for b in box if b["ten"]]
    for b in co_ten:
        b["chuan"] = KS._chuan(b["ten"])
        b["nhom"] = nhom_ten(b["chuan"])
        b["prompt_loai"] = "tự do" if b["nguon"] in ("LVL-EXP-037", "LVL-EXP-038", "LVL-EXP-053 N1-P0") else "có gợi tên"
    co_ten.sort(key=lambda b: ([n for n, _ in NHOM].index(b["nhom"]), b["chuan"], b["rong"]))
    dem = collections.Counter()
    for b in co_ten:
        dem[b["nhom"]] += 1
        b["id"] = f"{MA[b['nhom']]}-{dem[b['nhom']]:03d}"

    def tk(bs):
        r, d = [b["rong"] for b in bs], [b["dai"] for b in bs]
        return {"box": len(bs), "rong_tv": round(float(np.median(r))), "rong_min": round(min(r)), "rong_max": round(max(r)),
                "dai_tv": round(float(np.median(d))), "dai_min": round(min(d)), "dai_max": round(max(d)),
                "hinh": {h: sum(b["hinh"] == h for b in bs) for h in KS.HINH},
                "good": sum(b["thu_muc"] == "good" for b in bs), "tu_do": sum(b["prompt_loai"] == "tự do" for b in bs)}
    out = []
    for n, _ in NHOM:
        bs = [b for b in co_ten if b["nhom"] == n]
        if not bs:
            continue
        ten = [{"ten": t, **tk([b for b in bs if b["chuan"] == t])} for t, _ in collections.Counter(b["chuan"] for b in bs).most_common()]
        out.append({"nhom": n, "ma": MA[n], **tk(bs), "ten": ten, "id_dau": bs[0]["id"], "id_cuoi": bs[-1]["id"]})
    trang = ve(co_ten)
    excel(co_ten)
    for x in out:
        x["trang"] = trang[x["nhom"]]
    (HERE / "phu_luc_a.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    for x in out:
        print(x["ma"], x["nhom"], x["box"], f"rộng {x['rong_tv']} ({x['rong_min']}–{x['rong_max']}) dài {x['dai_tv']} ({x['dai_min']}–{x['dai_max']})",
              x["hinh"], "good", x["good"], "trang", x["trang"])
        for t in x["ten"]:
            print("   ", t["ten"], t["box"], f"rộng {t['rong_tv']} ({t['rong_min']}–{t['rong_max']}) dài {t['dai_tv']} ({t['dai_min']}–{t['dai_max']})",
                  t["hinh"], "good", t["good"], "tự do", t["tu_do"])


def excel(co_ten):
    from openpyxl import Workbook
    from openpyxl.styles import Font, PatternFill
    from openpyxl.worksheet.datavalidation import DataValidation
    wb = Workbook()
    ws = wb.active
    ws.title = "kiem_tra"
    cot = ["ID", "Nhóm tên", "Tên GPT (gốc)", "Tên chuẩn hoá", "Hình box", "Rộng px", "Dài px", "Thư mục", "Nguồn lượt", "Prompt",
           "Ảnh", "x", "y", "w", "h", "Hình cắt (trang)", "Andy: đúng loại? (đúng / sai / không phải lỗi / không rõ)", "Andy: loại đúng là", "Ghi chú"]
    ws.append(cot)
    for c in ws[1]:
        c.font = Font(bold=True)
    vang = PatternFill("solid", fgColor="FFF2CC")
    for b in co_ten:
        ws.append([b["id"], b["nhom"], b["ten"], b["chuan"], b["hinh"], round(b["rong"]), round(b["dai"]), b["thu_muc"], b["nguon"], b["prompt"],
                   b["anh"], round(b["x"]), round(b["y"]), round(b["w"]), round(b["h"]), b.get("trang", ""), "", "", ""])
        for c in ws[ws.max_row][16:19]:
            c.fill = vang
    dv = DataValidation(type="list", formula1='"đúng,sai,không phải lỗi,không rõ"', allow_blank=True)
    ws.add_data_validation(dv)
    dv.add(f"Q2:Q{ws.max_row}")
    for col, w in zip("ABCDEFGHIJKLMNOPQRS", (9, 30, 22, 20, 11, 8, 8, 9, 18, 30, 60, 6, 6, 6, 6, 18, 30, 22, 25)):
        ws.column_dimensions[col].width = w
    ws.freeze_panes = "B2"
    wb.save(HERE / "kiem_tra_ten_gpt.xlsx")


def ve(co_ten, n_cot=8, n_hang=6):
    from PIL import Image, ImageDraw, ImageFont
    font = ImageFont.truetype("arial.ttf", 12)
    fontb = ImageFont.truetype("arialbd.ttf", 14)
    d = HERE / "figs" / "ten"
    d.mkdir(parents=True, exist_ok=True)
    for f in d.glob("*.png"):
        f.unlink()
    o, cao = 170, 170 + 46
    trang = {}
    cache = {}
    for n, _ in NHOM:
        bs = [b for b in co_ten if b["nhom"] == n]
        per = n_cot * n_hang
        trang[n] = []
        for p in range(0, len(bs), per):
            chunk = bs[p:p + per]
            so = p // per + 1
            ten_tep = f"{MA[n]}_{so:02d}.png"
            trang[n].append(ten_tep)
            canvas = Image.new("RGB", (n_cot * o, 34 + ((len(chunk) - 1) // n_cot + 1) * cao), "white")
            dr = ImageDraw.Draw(canvas)
            dr.text((6, 8), f"{n} — trang {so} / {(len(bs) - 1) // per + 1} · {len(bs)} box · khung cam = box GPT · ID dùng trong kiem_tra_ten_gpt.xlsx",
                    fill=(0, 0, 0), font=fontb)
            for j, b in enumerate(chunk):
                b["trang"] = ten_tep
                if b["anh"] not in cache:
                    cache.clear()
                    cache[b["anh"]] = Image.open(KS.KHO / b["anh"]).convert("RGB")
                im = cache[b["anh"]]
                cx, cy = b["x"] + b["w"] / 2, b["y"] + b["h"] / 2
                s = max(b["w"], b["h"]) * 1.35 + 30
                x0, y0 = max(0, cx - s / 2), max(0, cy - s / 2)
                cr = im.crop((int(x0), int(y0), int(min(KS.W, x0 + s)), int(min(KS.H, y0 + s)))).copy()
                ImageDraw.Draw(cr).rectangle([b["x"] - x0, b["y"] - y0, b["x"] - x0 + b["w"], b["y"] - y0 + b["h"]], outline=(255, 140, 0),
                                             width=max(2, int(s / 110)))
                cr = cr.resize((o - 6, o - 6))
                X, Y = (j % n_cot) * o, 34 + (j // n_cot) * cao
                canvas.paste(cr, (X + 3, Y))
                dr.text((X + 4, Y + o - 4), f"{b['id']}  {b['chuan'][:20]}", fill=(0, 0, 0), font=font)
                dr.text((X + 4, Y + o + 12), f"{round(b['rong'])}×{round(b['dai'])} px · {b['hinh']} · {b['thu_muc']}", fill=(90, 90, 90), font=font)
            canvas.save(d / ten_tep)
    return trang


if __name__ == "__main__":
    main()
