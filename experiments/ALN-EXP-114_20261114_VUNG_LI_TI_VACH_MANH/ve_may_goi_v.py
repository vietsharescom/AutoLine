"""EXP-114 — hình: những ô MÁY gọi là vùng li ti (giao cắt sáng / sợi² ≥ ngưỡng Youden) + thông số từng ô (Andy Tin #1506).

  python experiments/ALN-EXP-114_20261114_VUNG_LI_TI_VACH_MANH/ve_may_goi_v.py
"""
import csv
import json
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import do_vach_manh as D  # noqa: E402

KEY = "sang.M3_giao_cat"


def main():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    sys.path.insert(0, str(D.E65))
    sys.path.insert(0, str(D.ROOT / "src"))
    import quet_nau_do as Q
    from autoline import be_rong_soi as BR
    d = json.loads((D.OUT / "ket_qua.json").read_text(encoding="utf-8"))
    bo = set(d["ket"]["n"]["bo_trung"])
    t = d["ket"]["so_do"][KEY]["nguong_youden"]
    nh, dd = KEY.split(".")
    may = [m for m in d["mau"] if m["o"] not in bo and m[nh][dd] not in (None, "None") and float(m[nh][dd]) >= t]
    may.sort(key=lambda m: -float(m[nh][dd]))
    rows = {int(r["o"]): r for r in csv.DictReader(open(D.E72 / "figs/andy_cham_vung_roi.csv", encoding="utf-8"))}
    bang = json.loads((D.ROOT / "experiments/ALN-EXP-044_20261107_BE_RONG_SOI_LUAT_GOP_VET_DAI/soi_px.json").read_text(encoding="utf-8"))["video"]
    cot = 6
    hang = (len(may) + cot - 1) // cot
    f, ax = plt.subplots(hang, cot, figsize=(cot * 3.4, hang * 4.4))
    for a in np.atleast_1d(ax).flat:
        a.axis("off")
    for a, m in zip(np.atleast_1d(ax).flat, may):
        r = rows[m["o"]]
        soi = (bang.get(BR.khoa_video(r["anh"])) or {}).get("soi_px", 69.3)
        _, (rgb, sk), _ = D.do_o(r, soi, Q)
        im = rgb.copy()
        im[sk["sang"][:im.shape[0], :im.shape[1]]] = (255, 0, 0)
        im[sk["toi"][:im.shape[0], :im.shape[1]]] = (0, 120, 255)
        a.imshow(np.hstack([rgb, np.full((rgb.shape[0], 3, 3), 255, np.uint8), im]))
        dung = m["nhan"] == "V"
        a.set_title(f"ô {m['o']} · {m['id']}\nAndy: {m['nhan']} → máy V {'✓ ĐÚNG' if dung else '✗ SAI'}\n"
                    f"giao cắt {float(m[nh][dd]):.2f} / sợi² = {m[nh]['giao_cat']} điểm ÷ {m['dien_tich_soi2']} sợi²\n"
                    f"đoạn sáng {m['sang']['so_doan']} · tối {m['toi']['so_doan']} · lệch sợi > 10°: {m['gop']['so_doan_lech']}",
                    fontsize=8.5, color="green" if dung else "red")
    tp = sum(m["nhan"] == "V" for m in may)
    f.suptitle(f"EXP-114 — {len(may)} ô MÁY gọi vùng li ti (giao cắt sáng ≥ {t} / sợi²): đúng {tp} · sai {len(may) - tp} "
               f"(P {tp / len(may):.2f}) · Andy V bị sót {d['ket']['n']['V'] - tp}\nmỗi ô: trái ảnh trong box | phải vạch máy bắt (đỏ sáng · xanh tối)", fontsize=11)
    f.tight_layout(rect=(0, 0, 1, 0.93))
    f.savefig(HERE / "figs/may_goi_vung_li_ti.png", dpi=80)
    print(len(may), tp, [m["o"] for m in may])


if __name__ == "__main__":
    main()
