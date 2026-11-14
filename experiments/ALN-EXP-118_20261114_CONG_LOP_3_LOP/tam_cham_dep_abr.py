"""Hướng (2) EXP-118 (Andy Tin #1536 "2"): thêm mẫu deposit / abrasion. Máy (DINOv2 logistic C2 học trên 223 box có nhãn) chấm điểm
box nháp RF ALN-282 (10.249 box / 1.408 ảnh cắt LineVue, chưa nhãn) → chọn ứng viên deposit / abrasion + ca không chắc → tấm chấm MÙ
(không in nhãn máy — CA-050). Trừ video nghiệm thu _09 / _14, ảnh E3 / Q4, ảnh đã có nhãn.

  python experiments/ALN-EXP-118_20261114_CONG_LOP_3_LOP/tam_cham_dep_abr.py
Ra: figs/tam_cham_dep_abr.png · figs/tam_cham_dep_abr_ANDY.xlsx · runs/ALN-EXP-118/tam_cham_dep_abr_may.json
"""
import csv
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
import cong_lop as C  # noqa: E402

THU = ROOT / "Andy1011/KHAO_SAT_DAC_TINH/00_LINEVUE_CHUA_PHAN_NHOM"
SEED = 20261114
MAX_UNG = 1600
N_DEP, N_ABR, N_KC = 20, 20, 10


def iou(a, b):
    return C.iou(a, b)


def main():
    rng = np.random.default_rng(SEED)
    X = C.tap()
    E = C.nhung(X)
    y = np.array([x["lop"] for x in X])
    from sklearn.linear_model import LogisticRegression
    from sklearn.preprocessing import StandardScaler
    sc = StandardScaler().fit(E)
    lr = LogisticRegression(C=1.0, class_weight="balanced", max_iter=3000).fit(sc.transform(E), y)
    da_co = {Path(x["anh"]).name for x in X}
    e3, q4 = C.Q.tap_cam()
    cam = {Path(a).name for a in e3 | q4}
    goc = {}
    for r in csv.DictReader(open(THU / "chi_muc.csv", encoding="utf-8-sig")):
        if r["ten_track"]:
            goc[r["ten_track"]] = r
    bang = json.loads((ROOT / "experiments/ALN-EXP-044_20261107_BE_RONG_SOI_LUAT_GOP_VET_DAI/soi_px.json").read_text(encoding="utf-8"))["video"]
    rf = json.loads((THU / "rf_nhap.json").read_text(encoding="utf-8"))["anh"]
    ung = []
    for k, L in rf.items():
        ten = Path(k).name
        r = goc.get(ten)
        if r is None:
            continue
        vid = r["video"]
        if vid in C.CAM or r["anh"] in da_co or r["anh"] in cam:
            continue
        L = sorted([b for b in L if b["score"] >= 0.2], key=lambda b: -b["score"])[:3]
        for b in L:
            ung.append({"anh_cat": str(THU / "anh_cat" / k), "anh_goc": r["anh"], "video": vid, "box": b["bbox"], "score_rf": b["score"],
                        "soi": (bang.get(vid) or {}).get("soi_px", 69.3)})
    by_v = defaultdict(list)
    for u in ung:
        by_v[u["video"]].append(u)
    chon = []
    per = max(1, MAX_UNG // max(1, len(by_v)))
    for v, L in by_v.items():
        chon += [L[i] for i in rng.permutation(len(L))[:per]]
    print("box RF ứng viên:", len(ung), "· chấm điểm:", len(chon), "· video", len(by_v), flush=True)
    for u in chon:
        u["path"] = u["anh_cat"]
    Eu = C.nhung(chon)
    P = lr.predict_proba(sc.transform(Eu))
    cls = list(lr.classes_)
    for u, p in zip(chon, P):
        u["p"] = {c: round(float(v), 3) for c, v in zip(cls, p)}

    def lay(key, n, loai):
        out = []
        for u in sorted(chon, key=key):
            if len(out) >= n:
                break
            if any(o["anh_goc"] == u["anh_goc"] for o in out + sel):
                continue
            if sum(o["video"] == u["video"] for o in out) >= 4:
                continue
            out.append(u | {"may": loai})
        return out
    sel = []
    sel += lay(lambda u: -u["p"]["deposit"], N_DEP, "nghi_deposit")
    sel += lay(lambda u: -u["p"]["abrasion"], N_ABR, "nghi_abrasion")
    sel += lay(lambda u: max(u["p"].values()), N_KC, "khong_chac")
    sel = [sel[i] for i in rng.permutation(len(sel))]
    for i, u in enumerate(sel, 1):
        u["o"] = i
        u["id"] = f"RF{i:02d}_{Path(u['anh_cat']).stem}"
    out = ROOT / "runs/ALN-EXP-118"
    out.mkdir(parents=True, exist_ok=True)
    (out / "tam_cham_dep_abr_may.json").write_text(json.dumps(sel, ensure_ascii=False, indent=1, default=str), encoding="utf-8")
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.patches import Rectangle
    cot = 10
    hang = (len(sel) + cot - 1) // cot
    f, ax = plt.subplots(hang, cot, figsize=(cot * 2.6, hang * 3.3))
    for a_ in ax.flat:
        a_.axis("off")
    for a_, u in zip(ax.flat, sel):
        im = Image.open(u["anh_cat"])
        x, y_, w, h = u["box"]
        pad = max(w, h) * 0.8 + 40
        x0, y0 = max(0, x - pad), max(0, y_ - pad)
        x1, y1 = min(im.width, x + w + pad), min(im.height, y_ + h + pad)
        a_.imshow(im.crop((int(x0), int(y0), int(x1), int(y1))))
        a_.add_patch(Rectangle((x - int(x0), y_ - int(y0)), w, h, fill=False, ec="red", lw=1.3))
        a_.set_title(f"{u['o']} · {u['video'][:18]}", fontsize=10, fontweight="bold")
    f.suptitle("Tấm chấm deposit / abrasion (EXP-118 hướng 2) — box đỏ là gì? sheet 'Chấm': S scratch · D deposit · A abrasion · K khác / không lỗi", fontsize=13)
    f.tight_layout(rect=(0, 0, 1, 0.97))
    png = HERE / "figs/tam_cham_dep_abr.png"
    f.savefig(png, dpi=80)
    plt.close(f)
    from openpyxl import Workbook
    from openpyxl.drawing.image import Image as XLImage
    from openpyxl.styles import Font
    wb = Workbook()
    ws = wb.active
    ws.title = "Chấm"
    ws.append(["Tấm chấm deposit / abrasion (EXP-118 hướng 2) — Andy ghi cột andy: S scratch · D deposit · A abrasion · K khác / không lỗi. Xem sheet 'Hình'."])
    ws.append(["o", "video", "anh_goc", "andy (S / D / A / K)", "ghi_chu_andy"])
    for u in sel:
        ws.append([u["o"], u["video"], u["anh_goc"], None, None])
    for c in ws[2]:
        c.font = Font(bold=True)
    ws.column_dimensions["C"].width = 60
    ws.column_dimensions["D"].width = 22
    ws.column_dimensions["E"].width = 50
    w2 = wb.create_sheet("Hình")
    w2.add_image(XLImage(str(png)), "A1")
    wb.save(HERE / "figs/tam_cham_dep_abr_ANDY.xlsx")
    print("chọn:", Counter(u["may"] for u in sel), "· video", len({u["video"] for u in sel}))


if __name__ == "__main__":
    main()
