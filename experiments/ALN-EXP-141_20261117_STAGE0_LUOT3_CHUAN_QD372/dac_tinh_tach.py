"""ALN-EXP-141 B11 phụ (Andy Tin #2351 "tính toán điều chỉnh ngưỡng"): mỗi đặc tính đã đo (vet_X141.json, gộp theo box:
max cho chỉ tiêu cạnh / rộng / sáng / tối, tổng cho diện tích) tách nhãn Andy LỖI (giu) ↔ KHÔNG LỖI (chap_nhan + bo) tốt cỡ nào — AUC + ngưỡng Youden,
theo lớp Andy. Chỉ là KHẢO SÁT trên 20 ảnh chọn + chấm cùng lô (lạc quan) → ứng viên cho lần sau, không đổi Sổ. 0 USD.
    python experiments/ALN-EXP-141_…/dac_tinh_tach.py
"""
import json
from collections import defaultdict
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
OUT = HERE.parents[1] / "runs/ALN-EXP-141"
TONG = {"dt"}


def doc_nhan(OUT):
    """Nhãn Andy + HỎI LẠI (CA-055, Andy Tin #2372): box ✓ được hỏi lại → loi = giu · chap_nhan = chap_nhan; chưa trả lời giữ ✓ (đánh dấu)."""
    vf = json.loads((OUT / "review/verify_ket_qua.json").read_text(encoding="utf-8"))
    p = OUT / "review/hoi_lai_ket_qua.json"
    tl = json.loads(p.read_text(encoding="utf-8"))["tra_loi"] if p.exists() else {}
    for r in vf["roi"].values():
        for d in r["de_xuat"]:
            if d["qd"] == "giu":
                d["hoi_lai"] = tl.get(d["id"], "chua_tra_loi")
                if tl.get(d["id"]) == "chap_nhan":
                    d["qd"] = "chap_nhan"
    vf["_hoi_lai"] = {"co": bool(tl), "n_tra_loi": len(tl)}
    return vf

def main():
    vet = json.loads((OUT / "vet_X141.json").read_text(encoding="utf-8"))["vet"]
    B = defaultdict(list)
    for r in vet:
        B[r["box"]].append(r)
    vf = doc_nhan(OUT)
    rows = []
    for ma, r in vf["roi"].items():
        for d in r["de_xuat"]:
            if d["qd"] not in ("giu", "chap_nhan", "bo") or "-p" not in d["id"]:
                continue
            ma_, i = d["id"].rsplit("-p", 1)
            vs = B.get(f"{ma_}#{i}", [])
            if not vs:
                continue
            f = {}
            for k in vs[0]:
                if isinstance(vs[0][k], (int, float)) and not isinstance(vs[0][k], bool) and k not in ("vet", "cx", "cy", "xs"):
                    v = [float(x[k]) for x in vs if x.get(k) is not None]
                    if v:
                        f[k] = sum(v) if k in TONG else max(v)
            f["n_vet"] = len(vs)
            rows.append({"loi": d["qd"] == "giu", "lop": d["lop"] or d["lop_may"], "f": f})
    kq = {}
    for lop in ("TAT_CA", "LONG_SCRATCH", "ABRASION"):
        s = [r for r in rows if lop == "TAT_CA" or r["lop"] == lop]
        P = [r for r in s if r["loi"]]
        N = [r for r in s if not r["loi"]]
        bang = []
        for k in sorted({k for r in s for k in r["f"]}):
            p = np.array([r["f"][k] for r in P if k in r["f"]])
            n = np.array([r["f"][k] for r in N if k in r["f"]])
            if len(p) < 3 or len(n) < 3:
                continue
            auc = float(((p[:, None] > n[None, :]).sum() + 0.5 * (p[:, None] == n[None, :]).sum()) / (len(p) * len(n)))
            huong = 1 if auc >= 0.5 else -1
            a2 = max(auc, 1 - auc)
            ts = sorted(set(p) | set(n))
            t = max(ts, key=lambda t: ((huong * p >= huong * t).mean() - (huong * n >= huong * t).mean()))
            bang.append({"dac_tinh": k, "auc": round(a2, 3), "huong": "≥" if huong > 0 else "≤", "nguong": round(float(t), 3),
                         "bat": f"{int((huong * p >= huong * t).sum())}/{len(p)}", "nham": f"{int((huong * n >= huong * t).sum())}/{len(n)}"})
        bang.sort(key=lambda x: -x["auc"])
        kq[lop] = {"n_loi": len(P), "n_khong_loi": len(N), "top": bang[:8]}
    (OUT / "dac_tinh_tach.json").write_text(json.dumps(kq, ensure_ascii=False, indent=1), encoding="utf-8")
    for lop, v in kq.items():
        print(f"== {lop} lỗi {v['n_loi']} · không lỗi {v['n_khong_loi']}")
        for b in v["top"]:
            print(f"  {b['dac_tinh']:14s} AUC {b['auc']}  {b['huong']} {b['nguong']}  bắt {b['bat']} · nhầm {b['nham']}")


if __name__ == "__main__":
    main()
