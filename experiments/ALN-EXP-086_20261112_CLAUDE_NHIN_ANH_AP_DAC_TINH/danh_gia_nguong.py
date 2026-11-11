"""EXP-086 §4b — chẩn đoán: ngưỡng luật 1 (T1-09 ngang ≥ 0,25 sợi) + luật 3 / 9 (crushed gọn ≤ 1,5 sợi, box ôm sát) có làm Claude sót vết không.
Đo trên NHÃN pilot 23 ảnh (box người vẽ, đơn vị sợi theo bảng EXP-044) + kiểm vạch Claude đã BỎ theo luật 1 có nằm trong vết người vẽ không.
Chỉ đọc, CPU, 0 USD. → danh_gia_nguong.json
"""
import importlib.util
import json
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "src"))
BO_LUAT1 = {"P12": [(1060, 285, 25, 85)], "P16": [(1080, 700, 12, 60)]}   # vạch Claude ghi "bỏ theo T1-09" (box_claude.json bo_theo_luat)


def main():
    sp = importlib.util.spec_from_file_location("x081", next((ROOT / "experiments").glob("ALN-EXP-081_*/ap_tieu_chuan.py")))
    X81 = importlib.util.module_from_spec(sp)
    sys.path.insert(0, str(Path(sp.origin).parent))
    sp.loader.exec_module(X81)
    G6 = X81.K1._mod("ALN-EXP-046_*/g.py", "g046")
    from autoline import tim_vung as tv
    cf, _ = G6._cau_hinh()
    bang = G6._bang_soi(cf)
    T, _ = G6._tp()
    anh, refs0, bd, _, _, mdir, _, no = G6.nap_tap("pilot")
    ds, ref, _, _, _ = T.nap_pilot()
    path = {a["ma"]: a["path"] for a in anh}
    theo = defaultdict(lambda: {"ngang": [], "dai": []})
    for a in ds:
        m = a["ma"]
        if m not in path:
            continue
        khe = G6._khe({"ma": m, "path": path[m]}, cf, bang, mdir)[0]
        so = (khe / cf["gop_vet_dai"]["khe_soi"]) if khe else 69.3
        _, r, _, _ = T.E1._anh_lv(dict(a, path=path[m]), ref, None)
        for x in r:
            w, h = x["box"][2], x["box"][3]
            lop = X81.lop_chuan(x.get("lop"))
            theo[lop]["ngang"].append(min(w, h) / so)
            theo[lop]["dai"].append(max(w, h) / so)
    out = {}
    for lop, v in theo.items():
        n, d = np.array(v["ngang"]), np.array(v["dai"])
        out[lop] = {"n": len(n), "ngang_trung_vi": round(float(np.median(n)), 2), "ngang_p10": round(float(np.percentile(n, 10)), 2),
                    "box_ngang_duoi_025": round(float((n < 0.25).mean()), 2), "dai_trung_vi": round(float(np.median(d)), 2),
                    "dai_tren_15": round(float((d > 1.5).mean()), 2), "dai_rong_trung_vi": round(float(np.median(d / n)), 2)}
    bo = {}
    for m, bs in BO_LUAT1.items():
        bo[m] = [{"box": b, "tam_trong_vet_nguoi": any(tv.tam_trong(b, r["box"], *no) for r in refs0[m])} for b in bs]
    out["vach_claude_bo_theo_luat1"] = bo
    (HERE / "danh_gia_nguong.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(out, ensure_ascii=False))


if __name__ == "__main__":
    main()
