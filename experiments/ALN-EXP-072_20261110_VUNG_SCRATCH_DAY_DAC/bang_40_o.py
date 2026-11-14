"""Bảng 40 ô EXP-072: mô tả Andy (Tin #1498–#1525) · số đo (EXP-072 vết tối / sáng · EXP-114 vạch mảnh · EXP-116 S / B2 · cỡ box theo sợi)
· đề xuất từng ô + thống kê theo nhóm Andy (Andy Tin #1525). Dùng lại số đã đo; S / B2 tính bằng hàm EXP-116 (tham số khoá, QĐ 301).

  python experiments/ALN-EXP-072_20261110_VUNG_SCRATCH_DAY_DAC/bang_40_o.py
Ra: figs/bang_40_o.csv · figs/bang_40_o.xlsx · runs/ALN-EXP-072/bang_40_o.json
"""
import csv
import json
import sys
from pathlib import Path

import cv2
import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "experiments/ALN-EXP-116_20261114_NHO_LEN_HAY_LOM_XUONG"))
import do_nho_lom as E116  # noqa: E402

NHOM = {1: "1 vùng li ti vân mây", 2: "2 xước dài li ti", 3: "3 hõm / khoét / ngấn (gouge → scratch, QĐ 213 / 214)",
        4: "4 khá nhỏ — chưa gọi xước", 5: "nhô (OTHER)",
        6: "3b ngấn nhẹ giữa scratch – gouge", 7: "rộp nhô nhẹ (vật liệu đổi theo thời gian)"}
NHO = {9, 20, 29, 36}
MOTA = {
    1: "V rõ (#1498) · đúng mắt Andy (#1500) · nhóm 1 vân mây (#1522)",
    22: "V rõ (#1498) · đúng mắt Andy (#1500) · nhóm 1 vân mây (#1522) · cùng ảnh ô 1",
    24: "V — nhóm > 6 vết li ti (#1498) · đúng mắt Andy (#1500) → ngấn nhẹ giữa scratch và gouge (#1526)",
    10: "ngấn nhẹ giữa scratch và gouge (#1526)",
    11: "giống 2, 4 — nhỏ, chưa gọi xước (#1526)",
    19: "giống 2, 4 — nhỏ, chưa gọi xước (#1526)",
    21: "giống 2, 4 — nhỏ, chưa gọi xước (#1526)",
    14: "giống 3, 23 — khoét / ngấn (#1526)",
    27: "V; bản chất deposit overheating / bỏng rộp, hiện scratch (#1498, #1504) → rộp NHÔ lên, không phải lõm, do vật liệu thay đổi theo thời gian, rất nhẹ (#1526)",
    29: "V (#1498) → nhô lên, nhiều chấm li ti nhô (#1518) → OTHER tới khi khảo sát loại nhô (#1521, QĐ 301)",
    20: "không phải scratch: vật liệu dư nhô / rỗ, chấm nhô dọc cạnh cáp (#1508) → OTHER (#1513) · nhô (#1519)",
    9: "nhô lên (#1519)",
    36: "nhô lên — 2 biên có bóng (#1517, #1519)",
    35: "lõm xuống — scratch (#1517) · nhóm 2 (#1522)",
    28: "lõm (#1518) · nhóm 2 (#1522)",
    12: "nhiều chấm chân li ti nhưng hội tụ 1 vết → R (#1507) · xước dọc đặc trưng = 1 vết (QĐ 300) · nhóm 4 khá nhỏ (#1523)",
    17: "máy không sai khi nhìn kỹ, mắt người gom 1 vết (#1507) · xước dọc LineVue thường (#1509) · nhóm 2",
    33: "máy không sai khi nhìn kỹ, mắt người gom 1 vết (#1507) · xước dọc LineVue thường (#1509) · nhóm 2",
    6: "xước dọc LineVue thường, phóng to thấy li ti, mắt gom lại (#1509) · nhóm 2",
    25: "xước dọc đặc trưng = 1 vết (QĐ 300) · nhóm 2",
    34: "xước dọc đặc trưng = 1 vết (QĐ 300) · nhóm 2",
    3: "cùng vết với 23, 31 (#1498) · nhóm 3 khoét / ngấn",
    23: "cùng vết với 3, 31 · nhóm 3",
    31: "cùng vết với 3, 23 · nhóm 3",
}


def nhom_cua(o, g):
    if o in NHO:
        return 5
    return g.get(o)


def main():
    rows = {int(r["o"]): r for r in csv.DictReader(open(HERE / "figs/andy_cham_vung_roi.csv", encoding="utf-8"))}
    g = {int(r["o"]): int(r["nhom_andy_1522"]) for r in csv.DictReader(open(HERE / "figs/andy_nhom_scratch_20261114.csv", encoding="utf-8"))}
    k72 = {b["id"]: b for b in json.loads((ROOT / "runs/ALN-EXP-072/ket_qua.json").read_text(encoding="utf-8"))["box_linevue"]}
    k114 = {m["o"]: m for m in json.loads((ROOT / "runs/ALN-EXP-114/ket_qua.json").read_text(encoding="utf-8"))["mau"]}
    bang = json.loads((ROOT / "experiments/ALN-EXP-044_20261107_BE_RONG_SOI_LUAT_GOP_VET_DAI/soi_px.json").read_text(encoding="utf-8"))["video"]
    from autoline import be_rong_soi as BR
    out = []
    for o, r in sorted(rows.items()):
        x, y, w, h = json.loads(r["box"])
        soi = (bang.get(BR.khoa_video(r["anh"])) or {}).get("soi_px", 69.3)
        im = cv2.imread(str(ROOT / "data/raw/linevue" / r["anh"]))
        gr = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY).astype(np.float64)
        s = E116.do_box(gr, E116.Q.mask_sam(r["anh"]), [x, y, w, h], soi) or {}
        a = k72.get(r["id"], {})
        m = k114.get(o, {})
        f = lambda v: None if v is None or (isinstance(v, float) and not np.isfinite(v)) else (round(float(v), 2) if not isinstance(v, str) else v)
        out.append({"o": o, "id": r["id"], "video": r["video"], "andy_VR": r["andy_V_R"], "nhom": nhom_cua(o, g),
                     "mo_ta_andy": MOTA.get(o, ""), "ten_gpt": r["ten_gpt"],
                     "rong_soi": round(min(w, h) / soi, 2), "dai_soi": round(max(w, h) / soi, 2), "dien_tich_soi2": round(w * h / soi ** 2, 2),
                     "toi_so_vet": f((a.get("toi") or {}).get("so_vet")), "toi_kc_nn": f((a.get("toi") or {}).get("kc_nn")),
                     "sang_so_vet": f((a.get("sang_V0") or {}).get("so_vet")),
                     "manh_sang": (m.get("sang") or {}).get("so_doan"), "manh_toi": (m.get("toi") or {}).get("so_doan"),
                     "giao_cat_sang_soi2": f((m.get("sang") or {}).get("M3_giao_cat")),
                     "S": f(s.get("S")), "B2": f(s.get("B2"))})
    # thống kê nhóm
    tk = {}
    for n in sorted({x["nhom"] for x in out if x["nhom"]}):
        X = [x for x in out if x["nhom"] == n]
        tk[NHOM[n]] = {"n": len(X)} | {c: (round(float(np.nanmedian([x[c] if x[c] is not None else np.nan for x in X])), 2)
                                           if any(x[c] is not None for x in X) else None)
                                       for c in ("rong_soi", "dai_soi", "dien_tich_soi2", "toi_so_vet", "toi_kc_nn", "manh_sang", "giao_cat_sang_soi2", "S", "B2")}
    (ROOT / "runs/ALN-EXP-072/bang_40_o.json").write_text(json.dumps({"o": out, "nhom": tk}, ensure_ascii=False, indent=1), encoding="utf-8")
    cot = list(out[0].keys())
    with open(HERE / "figs/bang_40_o.csv", "w", newline="", encoding="utf-8-sig") as fh:
        wr = csv.DictWriter(fh, fieldnames=cot)
        wr.writeheader()
        wr.writerows(out)
    for k, v in tk.items():
        print(k, v)
    for x in out:
        print(x["o"], x["nhom"], x["andy_VR"], x["rong_soi"], x["dai_soi"], x["dien_tich_soi2"], x["toi_so_vet"], x["toi_kc_nn"], x["manh_sang"], x["giao_cat_sang_soi2"], x["S"], x["B2"])


if __name__ == "__main__":
    sys.path.insert(0, str(ROOT / "src"))
    main()
