"""ALN-EXP-042 — lọc nhãn GPT nghi lẫn (LineVue) bằng DINOv2 + số đo (README v0.1 — chạy SAU khi Andy APPROVE, QĐ 109). 0 USD.

    python scripts/run_exp.py ALN-EXP-042 -- python experiments/ALN-EXP-042_20261106_LOC_NHAN_GPT_NGHI_LAN/loc.py
Ra: kiem_tra_nhan.xlsx · ket_qua.json · figs/nghi_lan_<nhóm>.png · runs/ALN-EXP-042/emb.npy
"""
import collections
import importlib.util
import json
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
RUNS = ROOT / "runs" / "ALN-EXP-042"
FIG = HERE / "figs"
NHOM = ["scratch (xước)", "gouge (khoét / rãnh)", "scrape (cạo)", "abrasion (mài mòn)", "dent / crush (dập / lõm)", "hư sợi (đứt / nứt / tách / sứt)"]
NGAN = {n: n.split(" (")[0] for n in NHOM}
K_LANG_GIENG, NGUONG_CUNG_TEN = 10, 0.30
ANDY_GACH = ["A3-033", "A3-039", "A3-045", "A3-061", "A3-066", "A3-072", "A3-074", "A3-075", "A3-076", "A3-080", "A3-084"]   # README §2 (V1)


def _mod(ten, tep):
    sp = importlib.util.spec_from_file_location(ten, tep)
    m = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)
    return m


def nap():
    rows = [r for r in json.loads((ROOT / "runs/ALN-EXP-040/do.json").read_text(encoding="utf-8"))
            if r["nhom_box"] == "gpt" and r["bo"] == "linevue" and r["nhan"] in NHOM]
    return rows


def goi_y_so_do(d):
    if d["dai"] > 200 or d["ti_le"] >= 5:
        return "giống scratch"
    if d["rong"] >= 60:
        return "giống vùng rộng (abrasion)"
    if d["dai"] <= 130 and d["ti_le"] <= 3.5:
        return "giống vết ngắn (gouge / nick / crushed)"
    return ""


def main():
    rows = nap()
    DT = _mod("dt", ROOT / "docs/records/reports/ALN-RPT-031_20261106_BAN_DO_DAC_TRUNG_TEN_GPT/dt.py")
    E = DT.embed(rows)
    RUNS.mkdir(parents=True, exist_ok=True)
    np.save(RUNS / "emb.npy", E)
    nh = np.array([r["nhan"] for r in rows])
    tong = {n: E[nh == n].sum(0) for n in NHOM}
    dem = collections.Counter(nh)
    S = E @ E.T
    np.fill_diagonal(S, -9)
    for i, r in enumerate(rows):
        cos = {}
        for n in NHOM:
            if dem[n] - (r["nhan"] == n) < 1:
                continue
            t = tong[n] - (E[i] if r["nhan"] == n else 0)                  # bỏ chính box đó
            cos[n] = float(E[i] @ t / (np.linalg.norm(t) + 1e-9))
        minh = cos.get(r["nhan"], -1)
        khac = max((n for n in cos if n != r["nhan"]), key=cos.get)
        lg = np.argsort(-S[i])[:K_LANG_GIENG]
        cung = float(np.mean(nh[lg] == r["nhan"]))
        ly_do = []
        if cos[khac] > minh:
            ly_do.append("a")
        if cung < NGUONG_CUNG_TEN:
            ly_do.append("b")
        r.update(cos_minh=round(minh, 4), nhom_gan=khac, cos_gan=round(cos[khac], 4), cung_ten_lg=round(cung, 2),
                 lg_dong=collections.Counter(nh[lg]).most_common(1)[0][0], nghi="a" in ly_do or "b" in ly_do, ly_do="+".join(ly_do),
                 goi_y_dino=NGAN[khac] if "a" in ly_do else (NGAN[collections.Counter(nh[lg]).most_common(1)[0][0]] if "b" in ly_do else ""),
                 goi_y_so=goi_y_so_do(r["dac"]))
    kq = {"box": len(rows), "theo_nhom": {}, "andy_gach": {}}
    for n in NHOM:
        g = [r for r in rows if r["nhan"] == n]
        kq["theo_nhom"][NGAN[n]] = {"box": len(g), "nghi": sum(r["nghi"] for r in g),
                                    "goi_y_dino": dict(collections.Counter(r["goi_y_dino"] for r in g if r["nghi"])),
                                    "goi_y_so": dict(collections.Counter(r["goi_y_so"] for r in g))}
    byid = {r["id"]: r for r in rows}
    for i in ANDY_GACH:
        r = byid.get(i)
        kq["andy_gach"][i] = None if r is None else {"nghi": r["nghi"], "goi_y_dino": r["goi_y_dino"], "goi_y_so": r["goi_y_so"],
                                                       "rong_dai": [round(r["dac"]["rong"]), round(r["dac"]["dai"])]}
    co = [v for v in kq["andy_gach"].values() if v]
    kq["andy_gach_khop"] = {"co_trong_du_lieu": len(co), "nghi_hoac_giong_scratch": sum(v["nghi"] or v["goi_y_so"] == "giống scratch" for v in co)}
    (HERE / "ket_qua.json").write_text(json.dumps(kq, ensure_ascii=False, indent=1), encoding="utf-8")
    excel(rows)
    ve(rows)
    for k, v in kq["theo_nhom"].items():
        print(k, v["box"], "nghi", v["nghi"], v["goi_y_dino"])
    print("Andy gạch:", kq["andy_gach_khop"])


def excel(rows):
    from openpyxl import Workbook
    from openpyxl.styles import Font, PatternFill
    from openpyxl.worksheet.datavalidation import DataValidation
    wb = Workbook()
    ws = wb.active
    ws.title = "kiem_tra_nhan"
    cot = ["ID", "Tên GPT", "Nhóm GPT", "Nghi lẫn", "Lý do (a = gần tâm nhóm khác · b = láng giềng khác tên)", "Gợi ý DINOv2",
           "Gợi ý số đo", "Rộng px", "Dài px", "Dài / rộng", "Mã ảnh gốc", "Ảnh crop (RPT-030)", "Andy: lớp đúng", "Ghi chú"]
    ws.append(cot)
    for c in ws[1]:
        c.font = Font(bold=True)
    vang = PatternFill("solid", fgColor="FFF2CC")
    for r in sorted(rows, key=lambda r: (not r["nghi"], NHOM.index(r["nhan"]), r["id"])):
        d = r["dac"]
        ws.append([r["id"], r["ten"], NGAN[r["nhan"]], "có" if r["nghi"] else "", r["ly_do"], r["goi_y_dino"], r["goi_y_so"],
                   round(d["rong"]), round(d["dai"]), round(d["ti_le"], 1), r["anh"],
                   f"docs/records/reports/ALN-RPT-030_20261106_BANG_QUAN_SAT_TEN_GPT/crop/{r['id']}.jpg", "", ""])
        if r["nghi"]:
            for c in ws[ws.max_row][:4]:
                c.fill = vang
    dv = DataValidation(type="list", formula1='"scratch,gouge-nick,crushed,abrasion-vung rong,khong loi,khac"', allow_blank=True)
    ws.add_data_validation(dv)
    dv.add(f"M2:M{ws.max_row}")
    for col, w in zip("ABCDEFGHIJKLMN", (9, 22, 12, 9, 14, 14, 30, 8, 8, 9, 55, 30, 18, 25)):
        ws.column_dimensions[col].width = w
    ws.freeze_panes = "B2"
    ws.auto_filter.ref = ws.dimensions
    wb.save(HERE / "kiem_tra_nhan.xlsx")


def ve(rows, n_cot=8):
    from PIL import Image, ImageDraw, ImageFont
    f, fb = ImageFont.truetype("arial.ttf", 12), ImageFont.truetype("arialbd.ttf", 14)
    FIG.mkdir(exist_ok=True)
    for p in FIG.glob("nghi_lan_*.png"):
        p.unlink()
    crop = ROOT / "docs/records/reports/ALN-RPT-030_20261106_BANG_QUAN_SAT_TEN_GPT/crop"
    o, cao = 166, 166 + 34
    for n in NHOM:
        g = [r for r in rows if r["nhan"] == n and r["nghi"]]
        if not g:
            continue
        can = Image.new("RGB", (n_cot * o, 30 + ((len(g) - 1) // n_cot + 1) * cao), "white")
        d = ImageDraw.Draw(can)
        d.text((6, 6), f"GPT gọi '{NGAN[n]}' (LineVue) — {len(g)} box NGHI LẪN · dòng 2 = gợi ý DINOv2 / số đo", fill="black", font=fb)
        for j, r in enumerate(g):
            X, Y = (j % n_cot) * o, 30 + (j // n_cot) * cao
            p = crop / f"{r['id']}.jpg"
            if p.exists():
                can.paste(Image.open(p).resize((o - 4, o - 4)), (X + 2, Y))
            d.text((X + 3, Y + o - 4), f"{r['id']} {r['ten'][:15]}", fill="black", font=f)
            d.text((X + 3, Y + o + 10), f"→ {r['goi_y_dino'] or '-'} · {r['goi_y_so'].replace('giống ', '')[:16] or '-'}", fill=(150, 0, 0), font=f)
        can.save(FIG / f"nghi_lan_{NGAN[n].split()[0].replace('/', '')}.png")


if __name__ == "__main__":
    main()
