"""ALN-236 (Andy phiên 34 "ok"): KIỂM bước phát hiện bóng T1-15 (QĐ 221, tham số bong.py, KHÔNG chỉnh) trên toàn bộ Andy1011.

Dương = ảnh Andy xếp thư mục Shadow (389, 5 video). Âm = ảnh chỉ trong Deposit / Discloration / space strand (Andy không xếp
Shadow — có thể vẫn có bóng Andy không đánh dấu → mọi ảnh âm bị gắn bóng đều đưa vào tấm kiểm để Andy xem).
Đo: tỉ lệ BẮT (dương có cờ bóng) và GẮN NHẦM (âm có cờ bóng), theo video; % dải cáp là bóng; Δb* bóng.
Hình: figs/kiem_bong/sot.png (dương bị sót) · nham.png (âm bị gắn) · dung.png (mẫu đúng). Ra runs/ALN-EXP-065/kiem_bong.json.
CPU, 0 USD, không train, không chọn ngưỡng mới (chỉ kiểm ngưỡng đã ghi).
"""
import json
import sys
from collections import defaultdict
from pathlib import Path

import cv2
import numpy as np

EXP = Path(__file__).resolve().parent
ROOT = EXP.parents[1]
sys.path.insert(0, str(EXP))
sys.path.insert(0, str(ROOT / "src"))
import deposit_andy1011 as DA  # noqa: E402  (bong_anh = T1-15 đúng tham số)
import quet_nau_do as Q  # noqa: E402
from autoline import be_rong_soi as BR  # noqa: E402

A = ROOT / "Andy1011"
LV = ROOT / "data/raw/linevue"
OUT = ROOT / "runs/ALN-EXP-065/kiem_bong.json"
FIG = EXP / "figs/kiem_bong"


def main():
    import yaml
    cf = yaml.safe_load((ROOT / "configs/stage1_nhap.yaml").read_text(encoding="utf-8"))["gop_vet_dai"]
    bang = json.loads((ROOT / cf["bang_soi"]).read_text(encoding="utf-8"))["video"]
    raw = {p.name: str(p.relative_to(LV)).replace("\\", "/") for p in LV.rglob("*.jpg")}
    nhom = defaultdict(set)
    for p in A.rglob("*.jpg"):
        nhom[raw[p.name]].add(str(p.parent.relative_to(A)).replace("\\", "/"))
    cu = {}
    if OUT.exists():
        cu = {r["anh"]: r for r in json.loads(OUT.read_text(encoding="utf-8"))["anh"]}
    rows = []
    for i, (rel, ns) in enumerate(sorted(nhom.items())):
        if rel in cu:
            rows.append(cu[rel]); continue
        vid = BR.khoa_video(rel)
        soi = (bang.get(vid) or {}).get("soi_px", 69.3)
        mk = Q.mask_sam(rel)
        r = {"anh": rel, "video": vid, "nhom": sorted(ns), "duong": any(n.startswith("Shadow") for n in ns)}
        if mk is None:
            r["loi"] = "khong_mask"
        else:
            im = cv2.imread(str(LV / rel))
            co, tl, db, _, _ = DA.bong_anh(im, mk, soi)
            r |= {"co_bong": co, "ti_le_bong": round(tl, 3), "db_bong": round(db, 2)}
        rows.append(r)
        if i % 50 == 0:
            print(i, "/", len(nhom), flush=True)
            OUT.write_text(json.dumps({"anh": rows}, ensure_ascii=False), encoding="utf-8")
    ok = [r for r in rows if "co_bong" in r]
    ket = {"n": len(rows), "khong_mask": len(rows) - len(ok)}

    def tile(L):
        return {"n": len(L), "co_bong": sum(r["co_bong"] for r in L),
                "ti_le": round(float(np.mean([r["co_bong"] for r in L])), 3) if L else None}
    ket["duong_shadow"] = tile([r for r in ok if r["duong"]])
    ket["am"] = tile([r for r in ok if not r["duong"]])
    ket["theo_video"] = {}
    for v in sorted({r["video"] for r in ok}):
        L = [r for r in ok if r["video"] == v]
        ket["theo_video"][v] = {"shadow": tile([r for r in L if r["duong"]]), "am": tile([r for r in L if not r["duong"]])}
    ket["theo_thu_muc_shadow"] = {n: tile([r for r in ok if n in r["nhom"]])
                                 for n in ("Shadow/Bid strand", "Shadow/Small cable", "Shadow/Small strand")}
    b = [r for r in ok if r["co_bong"]]
    ket["khi_co_bong"] = {"ti_le_bong_trung_vi": float(np.median([r["ti_le_bong"] for r in b])) if b else None,
                          "db_trung_vi": float(np.median([r["db_bong"] for r in b])) if b else None}
    OUT.write_text(json.dumps(ket | {"anh": rows}, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(ket, ensure_ascii=False, indent=1))
    ve(ok, bang)


def tam(L, ten, tieu_de, bang):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    if not L:
        return
    L = [L[i] for i in np.linspace(0, len(L) - 1, min(24, len(L))).astype(int)]
    fig, ax = plt.subplots(3, 8, figsize=(20, 11))
    for a, r in zip(ax.ravel(), L):
        im = cv2.cvtColor(cv2.imread(str(LV / r["anh"])), cv2.COLOR_BGR2RGB)
        mk = Q.mask_sam(r["anh"])
        soi = (bang.get(r["video"]) or {}).get("soi_px", 69.3)
        co, _, _, _, rg = DA.bong_anh(cv2.cvtColor(im, cv2.COLOR_RGB2BGR), mk, soi)
        ov = im.copy()
        if co:
            ov[rg] = (255, 200, 0)
        xs = np.nonzero(mk.any(0))[0]
        x0, x1 = max(0, xs.min() - 30), min(im.shape[1], xs.max() + 30)
        a.imshow(ov[:, x0:x1])
        a.set_title(f"{r['video']} {Path(r['anh']).stem[-14:]}\nbóng {r['ti_le_bong']:.0%} · Δb {r['db_bong']:.0f} · {'/'.join(n.split('/')[-1] for n in r['nhom'])}", fontsize=6.5)
        a.set_xticks([]); a.set_yticks([])
    for a in ax.ravel()[len(L):]:
        a.axis("off")
    fig.suptitle(tieu_de, fontsize=11)
    fig.tight_layout()
    FIG.mkdir(parents=True, exist_ok=True)
    fig.savefig(FIG / f"{ten}.png", dpi=70)
    plt.close(fig)


def ve(ok, bang):
    tam([r for r in ok if r["duong"] and not r["co_bong"]], "sot", "SÓT — Andy xếp Shadow, máy KHÔNG gắn bóng (T1-15)", bang)
    tam([r for r in ok if not r["duong"] and r["co_bong"]], "nham", "GẮN BÓNG ở ảnh Andy KHÔNG xếp Shadow (vàng = ranh giới bóng) — Andy xem: có bóng thật không?", bang)
    tam([r for r in ok if r["duong"] and r["co_bong"]], "dung", "ĐÚNG — Andy xếp Shadow, máy gắn bóng (vàng = ranh giới bóng ±0,3 sợi)", bang)


if __name__ == "__main__":
    main()
