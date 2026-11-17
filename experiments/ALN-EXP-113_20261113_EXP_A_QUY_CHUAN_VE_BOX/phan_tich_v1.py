"""Stage 0 lượt 1 (QĐ 363) — phân tích kết quả Andy duyệt nhanh 20 ảnh LineVue (`verify_ket_qua.json`): nháp B đúng bao nhiêu,
đổi lớp / sửa box, công người, cờ máy (EXP-081) đúng không, và NGƯỠNG "vết nhỏ không lỗi" (Andy Tin #2024) rút từ quyết định
Andy: điểm RF · cỡ box (sợi). Chỉ đọc tệp đã lưu — 0 USD, không model.
    python experiments/ALN-EXP-113_…/phan_tich_v1.py
"""
import json
import sys
from collections import Counter
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path[:0] = [str(ROOT / "experiments/ALN-EXP-138_20261115_GOI_LOP_KHOI_PIXEL_LV")]
OUT = ROOT / "runs/ALN-EXP-113/verify_v1"
LO = ROOT / "runs/STAGE1/lo_X113V1"


def iou(a, b):
    ix = max(0, min(a[0] + a[2], b[0] + b[2]) - max(a[0], b[0]))
    iy = max(0, min(a[1] + a[3], b[1] + b[3]) - max(a[1], b[1]))
    i = ix * iy
    return i / (a[2] * a[3] + b[2] * b[3] - i)


def auc(pos, neg):
    if not pos or not neg:
        return None
    return float(np.mean([(p > n) + 0.5 * (p == n) for p in pos for n in neg]))


def main():
    import goi_lop_khoi as K
    kq = json.loads((OUT / "verify_ket_qua.json").read_text(encoding="utf-8"))
    goi = {r["ma"]: r for r in json.loads((OUT / "goi_verify.json").read_text(encoding="utf-8"))["roi"]}
    rf = json.loads((LO / "preds_rf.json").read_text(encoding="utf-8"))["anh"]
    ds = {a["ma"]: a for a in json.loads((LO / "danh_sach.json").read_text(encoding="utf-8"))["anh"]}
    rows = []
    for ma, r in kq["roi"].items():
        so = K.soi_px(ds[ma]["run"])
        g = {d["id"]: d for d in goi[ma]["de_xuat"]}
        for d in r["de_xuat"]:
            b = d["box_may"]
            sc = max((x["score"] for x in rf[ma] if iou(x["box"], b) > 0.9), default=None)
            rows.append({"ma": ma, "id": d["id"], "qd": d["qd"], "nguon_qd": d.get("nguon_qd"), "co": g[d["id"]].get("co_may", []),
                         "lop_may": d["lop_may"], "lop": d.get("lop") or d["lop_may"], "doi_lop": bool(d.get("lop")) and d["lop"] != d["lop_may"],
                         "sua_box": bool(d.get("box")), "score": sc, "dai_soi": max(b[2], b[3]) / so, "rong_soi": min(b[2], b[3]) / so,
                         "dien_tich_soi2": b[2] * b[3] / so ** 2})
    xet = [x for x in rows if x["qd"]]
    dung = [x for x in xet if x["qd"] == "giu"]
    sai = [x for x in xet if x["qd"] == "bo"]
    out = {"n_de_xuat": len(rows), "n_da_xet": len(xet), "n_chua_xet": len(rows) - len(xet), "dung": len(dung), "sai": len(sai),
           "ti_le_dung": len(dung) / len(xet) if xet else None,
           "doi_lop": sum(x["doi_lop"] for x in dung), "sua_box": sum(x["sua_box"] for x in dung),
           "lop_may_to_andy": dict(Counter(f"{x['lop_may']}→{x['lop']}" for x in dung if x["doi_lop"])),
           "lop_andy": dict(Counter(x["lop"] for x in dung)),
           "anh_con_sot": sum(bool(r.get("con_vet_sot")) for r in kq["roi"].values()),
           "giay_tong": sum(r["active_seconds"] for r in kq["roi"].values()),
           "giay_moi_anh": sum(r["active_seconds"] for r in kq["roi"].values()) / len(kq["roi"])}
    co = [x for x in xet if x["co"]]
    out["co_may"] = {"n_bi_co_da_xet": len(co), "andy_sai": sum(x["qd"] == "bo" for x in co), "andy_dung": sum(x["qd"] == "giu" for x in co),
                     "giu_mac_dinh_may": sum(x["nguon_qd"] == "may_co" for x in co)}
    nguong = {}
    for k in ("score", "dai_soi", "rong_soi", "dien_tich_soi2"):
        p = [x[k] for x in dung if x[k] is not None]
        n = [x[k] for x in sai if x[k] is not None]
        best = None
        for t in sorted(set(p + n)):
            giu_dung = sum(v >= t for v in p)
            bo_sai = sum(v < t for v in n)
            mat = len(p) - giu_dung
            if mat <= 0.05 * len(p):                       # chỉ ngưỡng làm mất ≤ 5 % box Đúng
                if best is None or bo_sai > best["loai_sai"]:
                    best = {"nguong": t, "loai_sai": bo_sai, "trong_so_sai": len(n), "mat_dung": mat, "trong_so_dung": len(p)}
        nguong[k] = {"auc_dung_vs_sai": auc(p, n), "p50_dung": float(np.median(p)) if p else None, "p50_sai": float(np.median(n)) if n else None,
                     "nguong_mat_toi_da_5pct_dung": best}
    out["nguong"] = nguong
    (OUT / "phan_tich_v1.json").write_text(json.dumps({"tong": out, "hang": rows}, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(out, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
