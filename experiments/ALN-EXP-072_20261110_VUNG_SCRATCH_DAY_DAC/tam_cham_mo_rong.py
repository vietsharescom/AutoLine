"""Tấm chấm MÙ mở rộng (QĐ 302, Andy Tin #1529 "ok"): máy tìm ứng viên VÙNG LI TI + NHÔ trên box LineVue nhóm Andy v5
(ngoài 40 ô EXP-072, trừ E3 / Q4 / video nghiệm thu _09 _14) theo cây gom 4 bước + đối chứng ngẫu nhiên → trộn thứ tự,
KHÔNG in nhãn máy lên tấm (CA-050). Dùng số px đã đo (EXP-067 / 065) — không đo mới.

  python experiments/ALN-EXP-072_20261110_VUNG_SCRATCH_DAY_DAC/tam_cham_mo_rong.py
Ra: figs/tam_cham_mo_rong.png · figs/tam_cham_mo_rong_ANDY.xlsx (Andy ghi) · runs/ALN-EXP-072/tam_cham_mo_rong_may.json (nhãn máy, Andy KHÔNG xem)
"""
import ast
import csv
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
E65 = ROOT / "experiments/ALN-EXP-065_20261109_KHAO_SAT_TINH_HUONG_BE_MAT"
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(E65))
sys.path.insert(0, str(ROOT / "src"))
import vung_day_dac as V  # noqa: E402
import quet_nau_do as Q  # noqa: E402
import nhom_andy as N  # noqa: E402
from autoline import be_rong_soi as BR  # noqa: E402

SEED = 20261114
CAM = ("inspection_09", "inspection_14")
N_V, N_NHO, N_DC = 20, 20, 10


def iou(a, b):
    ix = max(0, min(a[0] + a[2], b[0] + b[2]) - max(a[0], b[0]))
    iy = max(0, min(a[1] + a[3], b[1] + b[3]) - max(a[1], b[1]))
    i = ix * iy
    return i / (a[2] * a[3] + b[2] * b[3] - i + 1e-9)


def main():
    rng = np.random.default_rng(SEED)
    bang = json.loads((ROOT / "experiments/ALN-EXP-044_20261107_BE_RONG_SOI_LUAT_GOP_VET_DAI/soi_px.json").read_text(encoding="utf-8"))["video"]
    da_co = {r["id"] for r in csv.DictReader(open(HERE / "figs/andy_cham_vung_roi.csv", encoding="utf-8"))}
    e3, q4 = Q.tap_cam()
    kho = N._kho()
    ung = []
    for r in csv.DictReader(open(E65 / "nhom_andy_v5_20261113.csv", encoding="utf-8-sig")):
        a = r["anh_goc"]
        vid = BR.khoa_video(a)
        if r["id"] in da_co or a in e3 or a in q4 or vid in CAM or r["nhom_andy"] in ("không_lỗi", "o_F_EXP045"):
            continue
        stem = Path(a).stem
        px, _ = V.tim_px("Li_" + stem, stem)
        if px is None:
            continue
        x, y, w, h = [float(v) for v in ast.literal_eval(r["box"])]
        soi = (bang.get(vid) or {}).get("soi_px", 69.3)
        v = [u for u in px["vet"] if x <= u["tam_xy"][0] <= x + w and y <= u["tam_xy"][1] <= y + h and u["ti_le_tuong_phan"] >= V.TL]
        toi = [u for u in v if u["loai"] == "toi"]
        rong, dai = min(w, h) / soi, max(w, h) / soi
        tp = max([u["ti_le_tuong_phan"] for u in toi], default=0.0)
        if rong >= 0.8 and len(toi) <= 1:
            may = "V"
        elif rong <= 0.52 and dai >= 1.5 and tp <= 0.67:
            may = "1_vet"
        elif dai < 1.5:
            may = "ngan"
        else:
            may = "nghi_nho"
        p = (ROOT / "data/raw/linevue" / a) if r["nguon"].startswith("EXP-045") else (kho / a)
        ung.append({"id": r["id"], "anh": a, "path": str(p), "video": vid, "box": [x, y, w, h], "nhom_v5": r["nhom_andy"], "may": may,
                    "rong_soi": round(rong, 2), "dai_soi": round(dai, 2), "toi_so_vet": len(toi), "tp_max_toi": round(tp, 2)})
    # lọc trùng: cùng ảnh, box chồng → giữ 1
    giu = []
    for u in ung:
        if not any(g["anh"] == u["anh"] and iou(g["box"], u["box"]) > 0 for g in giu):
            giu.append(u)
    from collections import Counter
    print("ứng viên sau lọc trùng:", Counter(u["may"] for u in giu))
    chon = []
    for loai, n in (("V", N_V), ("nghi_nho", N_NHO)):
        L = [u for u in giu if u["may"] == loai]
        idx = rng.permutation(len(L))[:n]
        chon += [L[i] for i in idx]
    con = [u for u in giu if u not in chon and u["may"] in ("1_vet", "ngan")]
    chon += [con[i] for i in rng.permutation(len(con))[:N_DC]]
    chon = [chon[i] for i in rng.permutation(len(chon))]
    for i, u in enumerate(chon, 1):
        u["o"] = i
    (ROOT / "runs/ALN-EXP-072").mkdir(parents=True, exist_ok=True)
    (ROOT / "runs/ALN-EXP-072/tam_cham_mo_rong_may.json").write_text(json.dumps(chon, ensure_ascii=False, indent=1), encoding="utf-8")
    # tấm hình (không nhãn máy)
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.patches import Rectangle
    cot = 10
    hang = (len(chon) + cot - 1) // cot
    f, ax = plt.subplots(hang, cot, figsize=(cot * 2.6, hang * 3.3))
    for a_ in ax.flat:
        a_.axis("off")
    for a_, u in zip(ax.flat, chon):
        im = Image.open(u["path"])
        x, y, w, h = u["box"]
        pad = max(w, h) * 0.8 + 40
        x0, y0 = max(0, x - pad), max(0, y - pad)
        x1, y1 = min(im.width, x + w + pad), min(im.height, y + h + pad)
        a_.imshow(im.crop((int(x0), int(y0), int(x1), int(y1))))
        a_.add_patch(Rectangle((x - int(x0), y - int(y0)), w, h, fill=False, ec="red", lw=1.3))
        a_.set_title(f"{u['o']} · {u['id']}\n{u['video'][:18]}", fontsize=10, fontweight="bold")
    f.suptitle("Tấm chấm mở rộng (QĐ 302) — box đỏ là gì? ghi vào sheet 'Chấm': V vùng li ti · R 1 vết xước · N nhô · C nhỏ chưa gọi lỗi · K khác", fontsize=13)
    f.tight_layout(rect=(0, 0, 1, 0.97))
    out = HERE / "figs/tam_cham_mo_rong.png"
    f.savefig(out, dpi=80)
    plt.close(f)
    from openpyxl import Workbook
    from openpyxl.drawing.image import Image as XLImage
    from openpyxl.styles import Font
    wb = Workbook()
    ws = wb.active
    ws.title = "Chấm"
    ws.append(["Tấm chấm mở rộng (QĐ 302) — Andy ghi cột andy: V vùng li ti · R 1 vết xước · N nhô · C nhỏ chưa gọi lỗi · K khác. Xem sheet 'Hình' (số ô + mã)."])
    ws.append(["o", "id", "video", "andy (V / R / N / C / K)", "ghi_chu_andy"])
    for u in chon:
        ws.append([u["o"], u["id"], u["video"], None, None])
    for c in ws[2]:
        c.font = Font(bold=True)
    ws.column_dimensions["D"].width = 24
    ws.column_dimensions["E"].width = 50
    w2 = wb.create_sheet("Hình")
    w2.add_image(XLImage(str(out)), "A1")
    wb.save(HERE / "figs/tam_cham_mo_rong_ANDY.xlsx")
    print("chọn:", Counter(u["may"] for u in chon), "· tổng", len(chon))


if __name__ == "__main__":
    main()
