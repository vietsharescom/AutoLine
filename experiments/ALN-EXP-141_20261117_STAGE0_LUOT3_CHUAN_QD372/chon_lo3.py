"""EXP-141 B0c (QĐ 378): chọn PILOT_X141 = 20 ảnh từ cohort X140F (917 ảnh), 2 ảnh / video × 10 video, seed 20261141, khoá sha.

Kế hoạch (README §2): video có cả good / anomaly → 1 good + 1 anomaly · video chỉ anomaly (_20 · _22) → 2 anomaly ·
video chỉ good (old_old_video_1 · _2) → 2 good  ⇒ 10 good · 10 anomaly.
Loại: ảnh pilot / E2 / E3 / Q4 / lô quyết định (stage1_lo.DA_DUNG) · mọi lô Stage 1 khác (X113V1 / V2 · X140M · X140T · X140A · L01 · G14V1)
· 185 ảnh học bộ gọi lớp (EXP-118) · CÙNG CỤM KHUNG với các ảnh trên · video Gold / cách ly + cụm khoá Gold (leak_guard) ·
ảnh gần trùng ảnh đã dùng (dHash ≤ 20) → đổi ảnh khác cùng video / thư mục.
Ra: runs/STAGE1/lo_X141/danh_sach.json + danh_sach.sha256. Không ghi đè lô đã có. 0 USD, CPU.
    python experiments/ALN-EXP-141_20261117_STAGE0_LUOT3_CHUAN_QD372/chon_lo3.py
"""
import importlib.util
import json
import random
import sys
from pathlib import Path

import numpy as np
import yaml

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "scripts"))
_sp = importlib.util.spec_from_file_location("stage1_lo", ROOT / "scripts/stage1_lo.py")
SL = importlib.util.module_from_spec(_sp)
_sp.loader.exec_module(SL)
G = SL.G
KHO, OUT = SL.KHO, SL.OUT
LO, NGUON, SEED = "X141", "X140F", 20261141
# Andy Tin #2310 "ok" (sửa §2 README v0.3): sau luật loại chỉ 4 video còn ảnh anomaly hợp lệ (_04 · _19 · _20 · _40);
# _05 / _15 / _29 / _22 / _46 / _47 / _49 anomaly = 0 (cùng cụm khung / đã dùng) → 8 anomaly · 12 good, _22 thay bằng old_old_video_3 (cáp B)
VIDEO = {"inspection_04": ("anomaly", "anomaly"), "inspection_19": ("anomaly", "anomaly"),
         "inspection_20": ("anomaly", "anomaly"), "inspection_40": ("good", "anomaly"),   # _40: 5 anomaly hợp lệ cùng 1 cụm khung → 1 anomaly + 1 good
         "inspection_05": ("good", "good"), "inspection_15": ("good", "good"), "inspection_29": ("good", "good"),
         "old_old_video_1": ("good", "good"), "old_old_video_2": ("good", "good"), "old_old_video_3": ("good", "good")}
EXP118 = ROOT / "runs/ALN-EXP-118/cvat/exp118_danh_sach_20261115.json"


def main() -> int:
    d = OUT / f"lo_{LO}"
    if (d / "danh_sach.json").exists():
        print(f"lô {LO} đã có danh sách — không ghi đè")
        return 1
    goc = SL._danh_sach(NGUON)                                   # kiểm sha khoá lô nguồn
    pool = goc["anh"]
    reg = yaml.safe_load((ROOT / "configs/gold_registry.yaml").read_text(encoding="utf-8"))
    cam = G.load_registry()["gold"] | {v["video"] for v in reg["quarantined_videos"]}
    lock = G.gold_lock(G.load_registry())
    cl = G.lv_clusters(KHO / "manifest_sha256.json")
    dung = {}
    for f, keys in SL.DA_DUNG:
        for k in keys:
            for a in SL._r(ROOT / f)[k]:
                dung[Path(a["path"]).stem] = a["path"]
    for a in json.loads(EXP118.read_text(encoding="utf-8"))["anh"]:
        dung[Path(a["path"]).stem] = a["path"]
    lo_khac = []
    for p in OUT.glob("lo_*/danh_sach.json"):
        if p.parent.name in (f"lo_{NGUON}", f"lo_{LO}"):
            continue
        lo_khac.append(p.parent.name)
        for a in SL._r(p)["anh"]:
            dung[a["stem"] if "stem" in a else Path(a["path"]).stem] = a["path"]
    cum_dung = {cl[s]["linevue_cluster_id"] for s in dung if s in cl}
    man = {Path(t["path"]).stem: t["path"] for t in SL._r(KHO / "manifest_sha256.json")["tep"]}   # vài lô ghi path thiếu thư mục
    H = np.stack([SL._dhash(KHO / man.get(s, p)) for s, p in dung.items() if (KHO / man.get(s, p)).exists()])

    def ly_do_loai(x):
        if any(v in x["stem"] for v in cam):
            return "video gold / cách ly"
        if x["stem"] in dung:
            return "ảnh đã dùng"
        if cl.get(x["stem"], {}).get("linevue_cluster_id") in cum_dung:
            return "cùng cụm khung ảnh đã dùng"
        return G.gold_hit(lock, x["stem"], sha=x["sha256"])

    rng = random.Random(SEED)
    chon, bi_loai = [], {}
    for vd, can in VIDEO.items():
        for tm in sorted(set(can)):
            n = can.count(tm)
            ung = [x for x in pool if x["run"] == vd and x["thu_muc"] == tm]
            rng.shuffle(ung)
            lay = 0
            for x in ung:
                if lay == n:
                    break
                ld = ly_do_loai(x)
                cx = cl.get(x["stem"], {}).get("linevue_cluster_id")
                if not ld and cx is not None and cx in {c["cum"] for c in chon}:
                    ld = "cùng cụm khung ảnh vừa chọn"
                if ld:
                    bi_loai[x["stem"]] = ld
                    continue
                h = int((H != SL._dhash(KHO / x["path"])).sum(1).min())
                if h <= SL.DHASH_MIN:
                    bi_loai[x["stem"]] = f"gần trùng ảnh đã dùng (dHash {h})"
                    continue
                if SL._sha(KHO / x["path"]) != x["sha256"]:
                    raise SystemExit(f"sha ảnh lệch {x['path']}")
                chon.append({**x, "hamming_min_toi_anh_da_dung": h, "cum": cl.get(x["stem"], {}).get("linevue_cluster_id")})
                lay += 1
            if lay < n:
                raise SystemExit(f"{vd} / {tm}: chỉ còn {lay} / {n} ảnh hợp lệ — dừng, báo Andy")
    cum = [x["cum"] for x in chon if x["cum"] is not None]
    if len(set(cum)) != len(cum):
        raise SystemExit("2 ảnh chọn cùng cụm khung — dừng")
    anh = sorted(chon, key=lambda x: (x["run"], x["frame"]))
    for i, x in enumerate(anh):
        x["ma"] = f"{LO}-{i + 1:02d}"
    out = {"loai": "ALN-EXP-141 B0c — PILOT_X141 (QĐ 378): 2 ảnh / video × 10 video từ cohort X140F, CALIBRATION, chặn train",
           "lo": LO, "nguon": NGUON, "seed": SEED, "n": len(anh), "lo_loai_tru": sorted(lo_khac) + ["pilot / E2 / E3 / Q4 / lô quyết định", "EXP-118 (185)"],
           "so_bi_loai": len(bi_loai), "ly_do_loai": {k: sum(v == k for v in bi_loai.values()) for k in sorted(set(bi_loai.values()))},
           "theo_thu_muc": {t: sum(x["thu_muc"] == t for x in anh) for t in ("anomaly", "good")},
           "theo_video": {v: sum(x["run"] == v for x in anh) for v in VIDEO}, "anh": anh}
    d.mkdir(parents=True, exist_ok=True)
    (d / "danh_sach.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    (d / "danh_sach.sha256").write_text(f"{SL._sha(d / 'danh_sach.json')}  danh_sach.json\n", encoding="utf-8")
    print(f"lô {LO}: {len(anh)} ảnh · {out['theo_thu_muc']} · bị loại {len(bi_loai)} ({out['ly_do_loai']}) · "
          f"dHash min {min(x['hamming_min_toi_anh_da_dung'] for x in anh)} · sha {SL._sha(d / 'danh_sach.json')[:12]}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
