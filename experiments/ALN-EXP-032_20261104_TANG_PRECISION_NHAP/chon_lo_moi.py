"""EXP-032 bước 4 (QĐ 126, phương án C): chọn lô quyết định 30 ảnh từ kho LineVue CHƯA XEM — cùng phân bố ảnh camera, cụm khung khác hẳn
pilot / E2 / E3. Loại: video bảo vệ `_09` / `_14` + nguồn cách ly (gold_registry.yaml) · mọi cụm khung (gap 30, leak_guard.lv_clusters) có ảnh
pilot / E2 / E3 · ảnh gần trùng (dHash ≤ 20) với pilot / E2 / E3. Chia theo lượt quay (vòng tròn, tối đa 1 ảnh / cụm), ~ nửa anomaly · nửa good,
seed 20261104. Không đọc nhãn. Ghi runs/ALN-EXP-032/lo_quyet_dinh.json + .sha256 (khoá).
    python experiments/ALN-EXP-032_20261104_TANG_PRECISION_NHAP/chon_lo_moi.py
"""
import hashlib
import json
import random
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np
import yaml
from PIL import Image

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "src"))
from autoline import leak_guard as G  # noqa: E402

N, SEED = 30, 20261104
KHO = ROOT / "data/raw/linevue"
OUT = ROOT / "runs/ALN-EXP-032"
reg = yaml.safe_load((ROOT / "configs/gold_registry.yaml").read_text(encoding="utf-8"))
cam = {v["video"] for v in reg["gold_videos"]} | {v["video"] for v in reg["quarantined_videos"]}
cl = G.lv_clusters(KHO / "manifest_sha256.json")                 # stem -> {run, frame, linevue_cluster_id, sha256}
man = {Path(t["path"]).stem: t for t in json.loads((KHO / "manifest_sha256.json").read_text(encoding="utf-8"))["tep"]}

dung = {}
for f, keys in (("runs/ALN-044/pilot/danh_sach.json", ("anh",)), ("runs/ALN-135/e2_e3_danh_sach.json", ("e2", "e3"))):
    d = json.loads((ROOT / f).read_text(encoding="utf-8"))
    for k in keys:
        for a in d[k]:
            dung[Path(a["path"]).stem] = a["path"]
cum_dung = {cl[s]["linevue_cluster_id"] for s in dung if s in cl}


def video_of(stem):
    for v in cam:
        if v in stem:
            return v
    return None


def dhash(p, n=16):
    a = np.asarray(Image.open(p).convert("L").resize((n + 1, n), Image.BILINEAR), dtype=np.int16)
    return (a[:, 1:] > a[:, :-1]).flatten()


H_dung = np.stack([dhash(KHO / p) for p in dung.values()])
ung = []
for stem, r in cl.items():
    if stem in dung or video_of(stem) or r["linevue_cluster_id"] in cum_dung:
        continue
    ung.append({"stem": stem, "path": man[stem]["path"], "sha256": man[stem]["sha256"], "run": r["run"], "frame": r["frame"],
                "cum": r["linevue_cluster_id"], "thu_muc": man[stem]["path"].split("/")[0]})
rd = random.Random(SEED)
rd.shuffle(ung)
theo = defaultdict(list)
for x in ung:
    theo[(x["run"], x["thu_muc"])].append(x)
chon, cum_chon = [], set()
khoa = sorted(theo)
rd.shuffle(khoa)
while len(chon) < N and any(theo.values()):
    for k in khoa:
        while theo[k]:
            x = theo[k].pop()
            if x["cum"] in cum_chon:
                continue
            h = int((H_dung != dhash(KHO / x["path"])).sum(1).min())
            if h <= 20:
                continue
            x["hamming_min_toi_pilot_e2_e3"] = h
            chon.append(x)
            cum_chon.add(x["cum"])
            break
        if len(chon) >= N:
            break
chon.sort(key=lambda x: (x["run"], x["frame"]))
for i, x in enumerate(chon):
    x["ma"] = f"Q{i + 1:02d}"
    if hashlib.sha256((KHO / x["path"]).read_bytes()).hexdigest() != x["sha256"]:
        raise SystemExit(f"DỪNG: sha lệch {x['path']}")
out = {"loai": "ALN-EXP-032 bước 4 lô quyết định (QĐ 126, phương án C) — kho chưa xem, cụm khung khác pilot / E2 / E3, không _09 / _14 / cách ly",
       "seed": SEED, "so_ung_vien": len(ung), "so_cum_bi_loai": len(cum_dung), "loai_video": sorted(cam),
       "gioi_han": "cùng lượt quay với pilot / E3 (khác cụm khung) — không độc lập theo video → deployment-shift unverified",
       "theo_luot": {r: sum(x["run"] == r for x in chon) for r in sorted({x["run"] for x in chon})},
       "theo_thu_muc": {t: sum(x["thu_muc"] == t for x in chon) for t in ("anomaly", "good")}, "anh": chon}
OUT.mkdir(parents=True, exist_ok=True)
p = OUT / "lo_quyet_dinh.json"
p.write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
sha = hashlib.sha256(p.read_bytes()).hexdigest()
(OUT / "lo_quyet_dinh.sha256").write_text(f"{sha}  lo_quyet_dinh.json\n", encoding="utf-8")
print(json.dumps({k: v for k, v in out.items() if k != "anh"}, ensure_ascii=False, indent=1))
print("sha", sha)
