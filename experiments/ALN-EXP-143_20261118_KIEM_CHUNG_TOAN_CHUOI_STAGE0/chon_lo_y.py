"""EXP-143 S2 (TASK v0.2 §9): chọn lô Y143 từ cohort X140F — 1 ảnh / cụm khung, cùng luật loại như X141 (chon_lo3) + loại X141.
Anomaly: LẤY HẾT cụm còn hợp lệ (kho chỉ còn 8 cụm — _04 · _19 · _20). Good: 16 ảnh, ưu tiên ảnh máy (cohort 3 vùng) nhiều box
"chắc lỗi" + "cờ" (bụi / mốc / phản xạ — nơi máy dễ sai), cáp B / C ≥ 6, tối đa 2 ảnh / video. Chia đôi theo thư mục:
½ VẼ MÙ (Andy vẽ trước, không thấy box máy → recall độc lập + giây vẽ tay) · ½ XÁC NHẬN (box máy, ẩn cờ / lớp → nhãn độc lập + giây xác nhận).
Ra: runs/STAGE1/lo_Y143/danh_sach.json + sha. Không ghi đè. 0 USD, CPU.
    python experiments/ALN-EXP-143_…/chon_lo_y.py
"""
import importlib.util
import json
import random
import sys
from collections import Counter, defaultdict
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "src"), str(ROOT / "scripts")]
sp = importlib.util.spec_from_file_location("stage1_lo", ROOT / "scripts/stage1_lo.py")
SL = importlib.util.module_from_spec(sp)
sp.loader.exec_module(SL)
G, KHO, OUT = SL.G, SL.KHO, SL.OUT
LO, NGUON, SEED, N_GOOD = "Y143", "X140F", 20261143, 16
COHORT = ROOT / "runs/ALN-EXP-141/cohort/ket_qua_cohort.json"
EXP118 = ROOT / "runs/ALN-EXP-118/cvat/exp118_danh_sach_20261115.json"


def main() -> int:
    d = OUT / f"lo_{LO}"
    if (d / "danh_sach.json").exists():
        print(f"lô {LO} đã có — không ghi đè")
        return 1
    pool = SL._danh_sach(NGUON)["anh"]
    reg = yaml.safe_load((ROOT / "configs/gold_registry.yaml").read_text(encoding="utf-8"))
    cam = G.load_registry()["gold"] | {v["video"] for v in reg["quarantined_videos"]}
    lock = G.gold_lock(G.load_registry())
    cl = G.lv_clusters(KHO / "manifest_sha256.json")
    dung = set()
    for f, keys in SL.DA_DUNG:
        for k in keys:
            for a in SL._r(ROOT / f)[k]:
                dung.add(Path(a["path"]).stem)
    dung |= {Path(a["path"]).stem for a in json.loads(EXP118.read_text(encoding="utf-8"))["anh"]}
    for p in OUT.glob("lo_*/danh_sach.json"):
        if p.parent.name not in (f"lo_{NGUON}", f"lo_{LO}"):
            dung |= {a["stem"] if "stem" in a else Path(a["path"]).stem for a in SL._r(p)["anh"]}
    cum_dung = {cl[s]["linevue_cluster_id"] for s in dung if s in cl}
    coh = {r["ma"]: r for r in json.loads(COHORT.read_text(encoding="utf-8"))["anh"]}
    hop = []
    for x in pool:
        c = cl.get(x["stem"], {}).get("linevue_cluster_id")
        if any(v in x["stem"] for v in cam) or x["stem"] in dung or c in cum_dung or G.gold_hit(lock, x["stem"], sha=x["sha256"]):
            continue
        r = coh.get(x["ma"], {})
        hop.append({**x, "cum": c if c is not None else x["stem"], "cap": r.get("cap"),
                    "diem_kho": 2 * r.get("chac_loi", 0) + r.get("co_nguoi_quyet", 0) + r.get("vung_abrasion", 0)})
    rng = random.Random(SEED)
    rng.shuffle(hop)
    chon, cum_chon = [], set()
    for x in [h for h in hop if h["thu_muc"] == "anomaly"]:              # anomaly: 1 / cụm, lấy hết
        if x["cum"] not in cum_chon:
            chon.append(x)
            cum_chon.add(x["cum"])
    good = sorted([h for h in hop if h["thu_muc"] == "good"], key=lambda h: -h["diem_kho"])
    theo_vd = Counter()

    def lay(dk, can):
        for x in good:
            if can <= 0:
                return
            if x["cum"] in cum_chon or theo_vd[x["run"]] >= 2 or not dk(x):
                continue
            chon.append(x)
            cum_chon.add(x["cum"])
            theo_vd[x["run"]] += 1
            can -= 1
    lay(lambda x: x["cap"] in ("B", "C"), 6)
    lay(lambda x: True, N_GOOD - sum(x["thu_muc"] == "good" for x in chon))
    for x in chon:
        if SL._sha(KHO / x["path"]) != x["sha256"]:
            raise SystemExit(f"sha lệch {x['path']}")
    anh = sorted(chon, key=lambda x: (x["thu_muc"], x["run"], x["frame"]))
    dem = defaultdict(int)
    for i, x in enumerate(anh):
        x["ma_goc"], x["ma"] = x["ma"], f"{LO}-{i + 1:02d}"
        x["che_do"] = "ve_mu" if dem[x["thu_muc"]] % 2 == 0 else "xac_nhan"    # xen kẽ trong từng thư mục → ½ / ½
        dem[x["thu_muc"]] += 1
    out = {"loai": "ALN-EXP-143 S2 — lô Y143: kiểm chứng toàn chuỗi Stage 0 (TASK v0.2 §9), CALIBRATION, chặn train",
           "lo": LO, "nguon": NGUON, "seed": SEED, "n": len(anh),
           "theo_thu_muc": dict(Counter(x["thu_muc"] for x in anh)),
           "theo_che_do": {f"{t}|{c}": n for (t, c), n in Counter((x["thu_muc"], x["che_do"]) for x in anh).items()},
           "theo_cap": dict(Counter(x["cap"] for x in anh)), "theo_video": dict(Counter(x["run"] for x in anh)),
           "ghi_chu": "anomaly = hết cụm còn hợp lệ trong kho (8); good ưu tiên ảnh máy nhiều 'chắc lỗi' / cờ (cohort 3 vùng); model_video_exposed (RF đã thấy các video)",
           "anh": anh}
    d.mkdir(parents=True, exist_ok=True)
    (d / "danh_sach.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    (d / "danh_sach.sha256").write_text(f"{SL._sha(d / 'danh_sach.json')}  danh_sach.json\n", encoding="utf-8")
    print(f"lô {LO}: {len(anh)} ảnh · {out['theo_thu_muc']} · {out['theo_che_do']} · cáp {out['theo_cap']} · sha {SL._sha(d / 'danh_sach.json')[:12]}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
