"""So nhãn Andy (tấm chấm mù mở rộng, Tin #1531) ↔ nhóm máy theo cây gom QĐ 302. Ra: runs/ALN-EXP-072/so_tam_mo_rong.json + figs/tam_mo_rong_ket_qua.csv
  python experiments/ALN-EXP-072_20261110_VUNG_SCRATCH_DAY_DAC/so_tam_mo_rong.py
"""
import csv
import json
from collections import Counter
from pathlib import Path

import openpyxl

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]


def ma(s):
    s = (s or "").strip().lower()
    if s.startswith("v nhưng"):
        return "R_gop"          # thấy li ti nhưng mắt người gộp 1 vết (QĐ 300)
    if s == "v":
        return "V"
    if s in ("r", "xước hơn bình thường") or "lũng hõm" in s:
        return "R"
    if "nhô" in s:
        return "N"
    if "dộp" in s or "deposit" in s:
        return "DEP"
    if "abrassion" in s:
        return "ABR"
    return "K"


def main():
    M = {u["o"]: u for u in json.loads((ROOT / "runs/ALN-EXP-072/tam_cham_mo_rong_may.json").read_text(encoding="utf-8"))}
    ws = openpyxl.load_workbook(HERE / "figs/tam_cham_mo_rong_ANDY.xlsx")["Chấm"]
    rows = []
    for r in ws.iter_rows(min_row=3, values_only=True):
        if r[0]:
            u = M[int(r[0])]
            rows.append({"o": int(r[0]), "id": u["id"], "andy_nguyen_van": r[3], "andy": ma(r[3]), "may": u["may"], "nhom_v5": u["nhom_v5"],
                         "rong_soi": u["rong_soi"], "dai_soi": u["dai_soi"], "toi_so_vet": u["toi_so_vet"], "tp_max_toi": u["tp_max_toi"]})
    with open(HERE / "figs/tam_mo_rong_ket_qua.csv", "w", newline="", encoding="utf-8-sig") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    ket = {"andy": dict(Counter(r["andy"] for r in rows)), "may_x_andy": {f"{k[0]} → {k[1]}": v for k, v in sorted(Counter((r["may"], r["andy"]) for r in rows).items())}}
    (ROOT / "runs/ALN-EXP-072/so_tam_mo_rong.json").write_text(json.dumps({"ket": ket, "o": rows}, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(ket, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
