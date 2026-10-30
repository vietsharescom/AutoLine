"""ALN-FID-013 §4 tieu chi 2–4: dung 4 manifest tu data/raw va chay bo chan tren du lieu that (CPU, chi doc data/raw).
Ghi vao runs/ALN-047/ (ngoai git — co ten tep khach). Chay: python scripts/leak_guard_inventory.py
"""
import collections
import json
import re
import sys
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
import autoline.leak_guard as G  # noqa: E402

OUT = ROOT / "runs" / "ALN-047"
LV_RE = re.compile(r"^(?:val|train|test)?_?(?:anomaly|normal|good)_(.+?)_(?:unspecified|f\d)")
HY_RE = re.compile(r"(C\d+_[AB]\d+)_frame_\d+")


def rec(p, video):
    img = Image.open(p)
    _, csha = G.canonical_pixels(img)
    return {"image_id": G.opaque_image_id(csha), "source_video": video, "label_source": "none", "parent_image_id": None,
            "source_file_sha256": G.sha256_file(p), "canonical_pixel_sha256": csha}


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    reg = G.load_registry()
    rows = []
    for p in sorted((ROOT / "data/raw/linevue").rglob("*.jpg")):
        rows.append(rec(p, LV_RE.match(p.name).group(1).replace("_cable_deform", "")))
    n_lv = len(rows)
    for p in sorted((ROOT / "data/raw/cableinspect_ad").glob("Cable_*/images/*/*.png")):
        rows.append(rec(p, HY_RE.search(p.name).group(1)))
    print("anh:", len(rows), "LineVue", n_lv, "Hydro", len(rows) - n_lv)
    gold = [r for r in rows if r["source_video"] in reg["gold"]]
    quar = [r for r in rows if r["source_video"] in reg["quarantined"]]
    elig = [r for r in rows if r["source_video"] not in reg["gold"] | reg["quarantined"]]
    raw = G.write_manifest(OUT / "raw_inventory.json", "raw_inventory", rows)
    G.write_manifest(OUT / "gold_protected.json", "gold_protected", gold)
    G.write_manifest(OUT / "quarantined.json", "quarantined", quar)
    el = G.write_manifest(OUT / "training_eligible.json", "training_eligible", elig)
    G.check_collisions(rows)
    dup_ids = sum(1 for v in collections.Counter(r["image_id"] for r in rows).values() if v > 1)
    res = {"so_anh": len(rows), "gold": len(gold), "gold_theo_video": dict(collections.Counter(r["source_video"] for r in gold)),
           "cach_ly": len(quar), "training_eligible": len(elig), "ma_mo_dung_chung_nhom": dup_ids, "va_cham": 0}
    res["preflight_train"] = G.preflight("train", manifest=el, out_dir=OUT / "train")["status"]
    try:
        G.preflight("train", manifest=raw, out_dir=OUT / "raw")
        res["canary_raw_inventory"] = "KHONG DUNG — LOI"
    except G.LeakGuardError as e:
        res["canary_raw_inventory"] = f"{e.code} {e.status} ({len(e.violations)} anh)"
    try:
        res["import_cat_ngang_video"] = G.preflight("import_data", manifest=raw, out_dir=OUT / "import")["status"]
    except G.LeakGuardError as e:
        res["import_cat_ngang_video"] = f"{e.code}: {len(e.violations)} anh"
    (OUT / "ket_qua.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(res, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
