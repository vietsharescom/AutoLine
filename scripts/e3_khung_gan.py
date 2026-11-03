#!/usr/bin/env python3
"""ALN-FID-013 v1.2 §3.3b-4 / -6 (ALN-163, QĐ 114 / 115): HOI TO + KHUNG GAN NHAT cho gold E3.
Voi moi thu muc tap RF-DETR da dung tren LineVue (runs/ALN-EXP-*/dataset*): chay guard `check_train_dir` (dat / R20 + o vi pham),
va voi tung anh gold: anh goc gan nhat cung luot quay trong phan train / valid, |Δ khung|, so anh trong ±100 / ±300 / ±1.000 khung.
Chi doc; ghi runs/ALN-163/khung_gan.json.
  python scripts/e3_khung_gan.py"""
import json
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from autoline import leak_guard as G  # noqa: E402
from autoline import manifest as M  # noqa: E402

OUT = ROOT / "runs" / "ALN-163" / "khung_gan.json"
NGUONG = (100, 300, 1000)


def tap(d):
    """-> {split: Counter(ma anh goc -> so o)}"""
    out = {}
    for sp in ("train", "valid", "test"):
        f = d / sp / "_annotations.coco.json"
        if f.is_file():
            out[sp] = Counter(i["file_name"].split("__")[0] for i in json.loads(f.read_text(encoding="utf-8"))["images"])
    return out


def main():
    reg = G.load_registry()
    lock = G.gold_lock(reg)
    lin = G.lineage_bo_nhan()
    gold = [(a["ma"], a["run"], a["frame"]) for a in lock["anh"]]
    ket = {"danh_sach_sha256": lock["danh_sach_sha256"], "gap_khung": lock["gap"], "cum_khoa": lock["cum_info"], "tap": []}
    for d in sorted(p for p in ROOT.glob("runs/ALN-EXP-*/dataset*") if p.is_dir()):
        t = tap(d)
        if not t:
            continue
        rec = {"thu_muc": d.relative_to(ROOT).as_posix(), "so_o": {k: sum(v.values()) for k, v in t.items()}}
        try:
            G.check_train_dir(d, reg)
            rec.update(guard="PASS", vi_pham=[])
        except G.LeakGuardError as e:
            rec.update(guard=f"{e.status} {e.code}", vi_pham=sorted({v.split("/")[-1].split("__")[0] for v in e.violations}),
                       so_o_vi_pham=len(e.violations), loi=str(e))
        anh = {}
        for sp, cnt in t.items():
            for ma in cnt:
                p = M.parse_name(Path(lin[ma]["path"]).stem)
                anh.setdefault(ma, (p["run"], p["frame"], set()))[2].add(sp)
        gan = []
        for g, run, fr in gold:
            ds = sorted((abs(f - fr), ma, sorted(sps)) for ma, (r, f, sps) in anh.items() if r == run and f is not None)
            gan.append({"gold": g, "gan_nhat": ds[0][1] if ds else None, "delta_khung": ds[0][0] if ds else None, "o_split": ds[0][2] if ds else None,
                        **{f"trong_{n}": sum(1 for x in ds if x[0] <= n) for n in NGUONG}})
        rec["gold"] = gan
        rec["min_delta_khung"] = min((x["delta_khung"] for x in gan if x["delta_khung"] is not None), default=None)
        ket["tap"].append(rec)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(ket, ensure_ascii=False, indent=1), encoding="utf-8")
    for r in ket["tap"]:
        print(f"{r['thu_muc']:<40} {r['guard']:<12} vi phạm {r['vi_pham']} · Δ min {r['min_delta_khung']}")
    print("ghi", OUT.relative_to(ROOT))
    return 0


if __name__ == "__main__":
    sys.exit(main())
