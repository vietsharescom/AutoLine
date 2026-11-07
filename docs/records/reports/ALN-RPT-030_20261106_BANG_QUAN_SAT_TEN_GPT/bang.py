#!/usr/bin/env python3
"""ALN-RPT-030 — bảng quan sát so sánh bằng mắt: nhóm lỗi · tên con GPT · nguồn (Hydro / LineVue) · TẤT CẢ ảnh GPT đã detect
(mã ảnh gốc + tên GPT nguyên văn + cỡ; Hydro thêm lớp chuyên gia tại box). Ảnh trong ô xếp nét → mờ. 0 USD — chỉ đọc box đã lưu.

  python docs/records/reports/ALN-RPT-030_20261106_BANG_QUAN_SAT_TEN_GPT/bang.py
Ra: bang_quan_sat.html · bang_quan_sat.xlsx · crop/<ID>.jpg · ket_qua.json"""
import collections
import html
import importlib.util
import json
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
EXP039 = ROOT / "experiments/ALN-EXP-039_20261106_GPT_GOI_TEN_HYDRO"


def _mod(ten, tep):
    sp = importlib.util.spec_from_file_location(ten, tep)
    m = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)
    return m


HT = _mod("hinh_ten", EXP039 / "hinh_ten.py")      # nap_hy / nap_lv / Anh — cùng ID với figs/ten
TG = HT.TG
NHOM = HT.NHOM


def do_net(im, b):
    """Độ nét = phương sai Laplacian trong box (ảnh xám)."""
    import cv2
    a = np.asarray(im.convert("L"))
    x, y, w, h = (int(round(v)) for v in (b["x"], b["y"], b["w"], b["h"]))
    r = a[max(0, y):y + max(h, 2), max(0, x):x + max(w, 2)]
    return float(cv2.Laplacian(r, cv2.CV_64F).var()) if r.size else 0.0


def main():
    from PIL import Image
    hy, lv = HT.nap_hy(), HT.nap_lv()
    rows = []
    for b in hy:
        rows.append({"id": b["id"], "bo": "Hydro", "nhom": b["nhom"], "ten": b["ten"], "ten_goc": b.get("ten_goc") or b["ten"],
                     "anh_goc": b["khung"], "rong": b["rong"], "dai": b["dai"], "hinh": b["hinh"],
                     "chuyen_gia": "không trúng" if b["trung"].startswith("không") else b["trung"], "b": b})
    for b in lv:
        rows.append({"id": b["id"], "bo": "LineVue", "nhom": b["nhom"], "ten": b["chuan"], "ten_goc": b["ten"],
                     "anh_goc": Path(b["anh"]).stem, "rong": b["rong"], "dai": b["dai"], "hinh": b["hinh"],
                     "chuyen_gia": "", "nguon": b.get("nguon", ""), "b": b})
    cdir = HERE / "crop"
    cdir.mkdir(exist_ok=True)
    for f in cdir.glob("*.jpg"):
        f.unlink()
    A = HT.Anh()
    cache = {}
    for r in rows:
        b = r["b"]
        if b["tep"] not in cache:
            if len(cache) > 30:
                cache.clear()
            cache[b["tep"]] = Image.open(b["tep"]).convert("RGB")
        r["net"] = round(do_net(cache[b["tep"]], b), 1)
        A.cat(b, 166, HT.XANH if r["bo"] == "Hydro" else HT.CAM).save(cdir / f"{r['id']}.jpg", quality=85)
    # nhóm → tên → nguồn
    o = collections.OrderedDict()
    for n in NHOM:
        for bo in ("LineVue", "Hydro"):
            for r in rows:
                if r["nhom"] == n and r["bo"] == bo:
                    o.setdefault((n, r["ten"]), {}).setdefault(bo, []).append(r)
    for v in o.values():
        for bo in v:
            v[bo].sort(key=lambda r: -r["net"])
    html_out(o, rows)
    excel(rows)
    kq = {"lv_box": len(lv), "hy_box": len(hy), "so_ten": len(o),
          "nhom": {n: {"lv": sum(r["bo"] == "LineVue" and r["nhom"] == n for r in rows),
                       "hy": sum(r["bo"] == "Hydro" and r["nhom"] == n for r in rows)} for n in NHOM}}
    (HERE / "ket_qua.json").write_text(json.dumps(kq, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{len(rows)} ảnh crop · {len(o)} tên · LV {len(lv)} · HY {len(hy)}")


def html_out(o, rows):
    e = html.escape
    tong = collections.Counter((r["nhom"], r["bo"]) for r in rows)
    css = """body{font-family:Arial,sans-serif;font-size:13px;margin:12px}table{border-collapse:collapse;width:100%}
td,th{border:1px solid #bbb;padding:4px;vertical-align:top}th{background:#eee;position:sticky;top:0}
.g{background:#f6f6f6;font-weight:bold;font-size:15px}.lv{color:#c06000;font-weight:bold}.hy{color:#0050d0;font-weight:bold}
.f{display:inline-block;width:170px;margin:2px;font-size:11px;line-height:1.25;word-break:break-all;vertical-align:top}.f img{width:166px;height:166px;display:block}
.k{color:#666}.c{color:#0050a0}"""
    h = [f"<!DOCTYPE html><html><head><meta charset='utf-8'><title>ALN-RPT-030 bảng quan sát tên GPT</title><style>{css}</style></head><body>",
         "<h2>ALN-RPT-030 — Bảng quan sát so sánh bằng mắt: GPT zero-shot đặt tên vết trên Hydro và LineVue</h2>",
         "<p>Mỗi ô: <b>tất cả</b> box GPT có tên đó trên bộ đó, xếp <b>nét → mờ</b>. Dưới ảnh: ID (tra ngược figs/ten) · <b>mã ảnh gốc</b> · "
         "<i>tên GPT nguyên văn</i> · rộng × dài px · hình · (Hydro) lớp chuyên gia tại box. Khung cam = LineVue · khung xanh = Hydro.</p>",
         "<table><tr><th style='width:150px'>Nhóm lỗi</th><th style='width:150px'>Tên con (GPT, chuẩn hoá)</th><th style='width:90px'>Nguồn</th>"
         "<th style='width:50px'>Số box</th><th>Ảnh GPT detect</th></tr>"]
    cur = None
    for (n, ten), v in o.items():
        if n != cur:
            cur = n
            h.append(f"<tr><td class='g' colspan='5'>{e(n)} — LineVue {tong[(n, 'LineVue')]} box · Hydro {tong[(n, 'Hydro')]} box</td></tr>")
        bos = [bo for bo in ("LineVue", "Hydro") if bo in v]
        for i, bo in enumerate(bos):
            rs = v[bo]
            cells = []
            for r in rs:
                cg = f"<br><span class='c'>chuyên gia: {e(r['chuyen_gia'])}</span>" if r["bo"] == "Hydro" else ""
                cells.append(f"<div class='f'><img src='crop/{e(r['id'])}.jpg' loading='lazy'><b>{e(r['id'])}</b> · {e(r['anh_goc'])}"
                             f"<br><i>{e(str(r['ten_goc']))}</i><br><span class='k'>{round(r['rong'])}×{round(r['dai'])} px · {e(r['hinh'])}</span>{cg}</div>")
            ten_td = f"<td rowspan='{len(bos)}'><b>{e(ten)}</b></td>" if i == 0 else ""
            h.append(f"<tr><td>{e(n.split(' (')[0])}</td>{ten_td}<td class='{'lv' if bo == 'LineVue' else 'hy'}'>{bo}</td>"
                     f"<td>{len(rs)}</td><td>{''.join(cells)}</td></tr>")
    h.append("</table></body></html>")
    (HERE / "bang_quan_sat.html").write_text("\n".join(h), encoding="utf-8")


def excel(rows):
    from openpyxl import Workbook
    from openpyxl.styles import Font
    wb = Workbook()
    ws = wb.active
    ws.title = "bang_quan_sat"
    cot = ["ID", "Nhóm lỗi", "Tên con (chuẩn hoá)", "Nguồn", "Mã ảnh gốc", "Tên GPT nguyên văn", "Rộng px", "Dài px", "Hình",
           "Lớp chuyên gia tại box (Hydro)", "Độ nét", "Ảnh crop", "Andy: đúng loại? / ghi chú"]
    ws.append(cot)
    for c in ws[1]:
        c.font = Font(bold=True)
    for r in rows:
        ws.append([r["id"], r["nhom"], r["ten"], r["bo"], r["anh_goc"], r["ten_goc"], round(r["rong"]), round(r["dai"]), r["hinh"],
                   r["chuyen_gia"], r["net"], f"crop/{r['id']}.jpg", ""])
    for col, w in zip("ABCDEFGHIJKLM", (10, 30, 22, 9, 60, 24, 8, 8, 11, 22, 9, 18, 30)):
        ws.column_dimensions[col].width = w
    ws.freeze_panes = "B2"
    ws.auto_filter.ref = ws.dimensions
    wb.save(HERE / "bang_quan_sat.xlsx")


if __name__ == "__main__":
    main()
