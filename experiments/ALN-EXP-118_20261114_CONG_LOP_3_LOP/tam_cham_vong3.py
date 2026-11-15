"""EXP-118 hướng 2 — VÒNG 3 (ALN-312, Andy Tin #1550): học trên 306 box (223 gốc + vòng 1 + vòng 2), chấm điểm box nháp RF còn lại
(trừ ảnh đã dùng ở tập học / vòng 1 / vòng 2 / E3 / Q4), chọn nghi abrasion 20 · nghi deposit 15 · không chắc 15 → tấm mù.
Mã chấm: S scratch · D deposit · A abrasion · C crushed · K khác.

  python experiments/ALN-EXP-118_20261114_CONG_LOP_3_LOP/tam_cham_vong3.py
Ra: figs/tam_cham_vong3.png · figs/tam_cham_vong3_ANDY.xlsx · runs/ALN-EXP-118/tam_cham_vong3_may.json
"""
import csv
import json
import sys
from collections import Counter
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
import cong_lop as C  # noqa: E402
import hoc_lai as HL  # noqa: E402
import hoc_lai_vong2 as H2  # noqa: E402
import tam_cham_dep_abr as V1  # noqa: E402

SEED = 20261116
TEN = "vong3"


def main():
    rng = np.random.default_rng(SEED)
    r1 = H2.doc("tam_cham_dep_abr_ANDY.xlsx", "tam_cham_dep_abr_may.json", HL.ma)
    r2 = H2.doc("tam_cham_vong2_ANDY.xlsx", "tam_cham_vong2_may.json", H2.ma)
    X = C.tap() + H2.sang_mau(r1, "RF") + H2.sang_mau(r2, "V2_")
    E = C.nhung(X)
    y = np.array([x["lop"] for x in X])
    print("tập học:", len(X), dict(Counter(y)), flush=True)
    from sklearn.linear_model import LogisticRegression
    from sklearn.preprocessing import StandardScaler
    sc = StandardScaler().fit(E)
    lr = LogisticRegression(C=1.0, class_weight="balanced", max_iter=3000).fit(sc.transform(E), y)
    da_dung = {Path(x["anh"]).name for x in X} | {Path(u["anh_goc"]).name for u in r1 + r2}
    e3, q4 = C.Q.tap_cam()
    cam = {Path(a).name for a in e3 | q4}
    goc = {r["ten_track"]: r for r in csv.DictReader(open(V1.THU / "chi_muc.csv", encoding="utf-8-sig")) if r["ten_track"]}
    bang = json.loads((ROOT / "experiments/ALN-EXP-044_20261107_BE_RONG_SOI_LUAT_GOP_VET_DAI/soi_px.json").read_text(encoding="utf-8"))["video"]
    rf = json.loads((V1.THU / "rf_nhap.json").read_text(encoding="utf-8"))["anh"]
    ung = []
    for k, L in rf.items():
        r = goc.get(Path(k).name)
        if r is None or r["video"] in C.CAM or Path(r["anh"]).name in da_dung or Path(r["anh"]).name in cam:
            continue
        for b in sorted([b for b in L if b["score"] >= 0.2], key=lambda b: -b["score"])[:3]:
            ung.append({"anh_cat": str(V1.THU / "anh_cat" / k), "path": str(V1.THU / "anh_cat" / k), "anh_goc": r["anh"], "video": r["video"],
                        "box": b["bbox"], "score_rf": b["score"], "soi": (bang.get(r["video"]) or {}).get("soi_px", 69.3)})
    by_v = {}
    for u in ung:
        by_v.setdefault(u["video"], []).append(u)
    chon = []
    for v, L in by_v.items():
        chon += [L[i] for i in rng.permutation(len(L))[:30]]
    from PIL import Image as _I
    co = {}

    def hop_le(u):
        if u["anh_cat"] not in co:
            with _I.open(u["anh_cat"]) as im_:
                co[u["anh_cat"]] = im_.size
        W, H = co[u["anh_cat"]]
        x, y_, w, h = u["box"]
        return w > 2 and h > 2 and 0 <= x < W - 2 and 0 <= y_ < H - 2
    chon = [u for u in chon if hop_le(u)]
    print("ứng viên:", len(ung), "· chấm điểm (box hợp lệ):", len(chon), flush=True)
    P = lr.predict_proba(sc.transform(C.nhung(chon)))
    for u, p in zip(chon, P):
        u["p"] = {c: round(float(v), 3) for c, v in zip(lr.classes_, p)}
    sel = []

    def lay(key, n, loai):
        out = []
        for u in sorted(chon, key=key):
            if len(out) >= n:
                break
            if any(o["anh_goc"] == u["anh_goc"] for o in out + sel) or sum(o["video"] == u["video"] for o in out) >= 4:
                continue
            out.append(u | {"may": loai})
        return out
    sel += lay(lambda u: -u["p"]["abrasion"], 20, "nghi_abrasion")
    sel += lay(lambda u: -u["p"]["deposit"], 15, "nghi_deposit")
    sel += lay(lambda u: max(u["p"].values()), 15, "khong_chac")
    sel = [sel[i] for i in rng.permutation(len(sel))]
    for i, u in enumerate(sel, 1):
        u["o"] = i
    (ROOT / f"runs/ALN-EXP-118/tam_cham_{TEN}_may.json").write_text(json.dumps(sel, ensure_ascii=False, indent=1, default=str), encoding="utf-8")
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.patches import Rectangle
    from PIL import Image
    cot, hang = 10, (len(sel) + 9) // 10
    f, ax = plt.subplots(hang, cot, figsize=(cot * 2.6, hang * 3.3))
    for a_ in ax.flat:
        a_.axis("off")
    for a_, u in zip(ax.flat, sel):
        im = Image.open(u["anh_cat"])
        x, y_, w, h = u["box"]
        pad = max(w, h) * 0.8 + 40
        x0, y0 = max(0, x - pad), max(0, y_ - pad)
        a_.imshow(im.crop((int(x0), int(y0), int(min(im.width, x + w + pad)), int(min(im.height, y_ + h + pad)))))
        a_.add_patch(Rectangle((x - int(x0), y_ - int(y0)), w, h, fill=False, ec="red", lw=1.3))
        a_.set_title(f"{u['o']} · {u['video'][:18]}", fontsize=10, fontweight="bold")
    f.suptitle("Tấm chấm VÒNG 3 (EXP-118) — box đỏ là gì? sheet 'Chấm': S scratch · D deposit · A abrasion · C crushed · K khác / không lỗi (ghi chữ tự do cũng được)", fontsize=13)
    f.tight_layout(rect=(0, 0, 1, 0.97))
    png = HERE / f"figs/tam_cham_{TEN}.png"
    f.savefig(png, dpi=80)
    from openpyxl import Workbook
    from openpyxl.drawing.image import Image as XLImage
    from openpyxl.styles import Font
    wb = Workbook()
    ws = wb.active
    ws.title = "Chấm"
    ws.append(["Tấm chấm VÒNG 3 — cột andy: S scratch · D deposit · A abrasion · C crushed · K khác / không lỗi (chữ tự do cũng được). Xem sheet 'Hình'."])
    ws.append(["o", "video", "anh_goc", "andy (S / D / A / C / K)", "ghi_chu_andy"])
    for u in sel:
        ws.append([u["o"], u["video"], u["anh_goc"], None, None])
    for c in ws[2]:
        c.font = Font(bold=True)
    ws.column_dimensions["C"].width = 60
    ws.column_dimensions["D"].width = 24
    ws.column_dimensions["E"].width = 50
    wb.create_sheet("Hình").add_image(XLImage(str(png)), "A1")
    wb.save(HERE / f"figs/tam_cham_{TEN}_ANDY.xlsx")
    print("chọn:", Counter(u["may"] for u in sel), "· video", len({u["video"] for u in sel}))


if __name__ == "__main__":
    main()
