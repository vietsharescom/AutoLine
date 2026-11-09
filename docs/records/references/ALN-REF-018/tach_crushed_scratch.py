"""ALN-REF-018 — cỡ / dáng box có tách crushed ↔ long scratch không? (nhãn thật, theo sợi). CHỈ ĐO, 0 USD, CPU.
Đặc trưng: chiều dài (sợi) · bề ngang (sợi) · dài / rộng. Đo: AUC từng đặc trưng + luật tạm 'dài ≤ 1,5 sợi và dài / rộng < 3,5 → crushed'.
LineVue (pilot · E2 · E3 · Q4 · L01) và Hydro (3 cáp) BÁO RIÊNG — 2 bộ khác quy ước vẽ box.

    python docs/records/references/ALN-REF-018/tach_crushed_scratch.py → tach_crushed_scratch.json
"""
import json
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import khao_sat_toan_bo as KS  # noqa: E402

ROOT = KS.ROOT


def auc(pos, neg):
    """P(giá trị crushed > giá trị scratch) — 0,5 = không tách; gần 0 hoặc 1 = tách tốt."""
    p, n = np.asarray(pos, float), np.asarray(neg, float)
    if not len(p) or not len(n):
        return None
    gt = (p[:, None] > n[None, :]).mean()
    eq = (p[:, None] == n[None, :]).mean()
    return round(float(gt + 0.5 * eq), 3)


def gom_lv():
    import yaml
    from autoline import be_rong_soi as BR
    cf = yaml.safe_load((ROOT / "configs/stage1_nhap.yaml").read_text(encoding="utf-8"))["gop_vet_dai"]
    soi = {k: v["soi_px"] for k, v in KS._r(cf["bang_soi"])["video"].items()}
    out = {"crushed": [], "long scratch": []}
    for ten, f_nhan, f_ds, k in KS.LV:
        path = {a["ma"]: a["path"] for a in KS._r(f_ds)[k]}
        for ma, v in KS._r(f_nhan)["anh"].items():
            s = soi.get(BR.khoa_video(path[ma]))
            for b in v["box"]:
                if s and b["lop"] in out:
                    x, y, w, h = b["bbox"]
                    out[b["lop"]].append((max(w, h) / s, min(w, h) / s, max(w, h) / max(1e-6, min(w, h))))
    return out


def gom_hy():
    out = {"crushed": [], "long scratch": []}
    for cap in (1, 2, 3):
        d = json.loads((ROOT / f"data/raw/cableinspect_ad/cable_{cap}.json").read_text(encoding="utf-8"))
        cat = {c["id"]: c["name"] for c in d["categories"]}
        for a in d["annotations"]:
            l = cat[a["category_id"]]
            if l in out:
                x, y, w, h = a["bbox"]
                out[l].append((max(w, h) / KS.HY_SOI, min(w, h) / KS.HY_SOI, max(w, h) / max(1e-6, min(w, h))))
    return out


def danh_gia(g):
    c, s = np.asarray(g["crushed"]), np.asarray(g["long scratch"])
    ket = {"so_box": {"crushed": len(c), "long_scratch": len(s)}}
    for i, ten in enumerate(("dai_soi", "ngang_soi", "dai_tren_rong")):
        ket[f"auc_{ten}"] = auc(c[:, i], s[:, i])
        ket[f"trung_vi_{ten}"] = {"crushed": round(float(np.median(c[:, i])), 2), "long_scratch": round(float(np.median(s[:, i])), 2)}
    luat = lambda a: (a[:, 0] <= 1.5) & (a[:, 2] < 3.5)  # noqa: E731
    tp, fn = int(luat(c).sum()), int((~luat(c)).sum())
    fp, tn = int(luat(s).sum()), int((~luat(s)).sum())
    ket["luat_tam"] = {"mo_ta": "dài ≤ 1,5 sợi và dài / rộng < 3,5 → crushed", "crushed_bat_dung": f"{tp} / {tp + fn}",
                       "scratch_bi_goi_nham_crushed": f"{fp} / {fp + tn}"}
    return ket


def main():
    ket = {"linevue": danh_gia(gom_lv()), "hydro": danh_gia(gom_hy())}
    (HERE / "tach_crushed_scratch.json").write_text(json.dumps(ket, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(ket, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
