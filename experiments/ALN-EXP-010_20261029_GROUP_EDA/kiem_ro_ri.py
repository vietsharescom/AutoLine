"""ALN-EXP-010 v1.2 amendment (GPT review, ALN-CONS-005 P0): explicit leakage proof for every split scheme of the official run.
Reads results/split_candidates.csv (official assignment) + the Hydro labels; recomputes NO statistic of EXP-010.
  1. group-level : no (cable, anomaly_id) on both train and evaluation side
  2. frame-level : no frame (image) carrying boxes of both sides (shared_frame_id)
  3. all passes / sides of a group on one side (by construction of the group key — counted here)
  4. scope of F0 (2,639 frames with boxes vs 4,798 frames in Hydro)
  python experiments/ALN-EXP-010_20261029_GROUP_EDA/kiem_ro_ri.py
"""
import csv
import json
import sys
from collections import defaultdict
from pathlib import Path

EXP = Path(__file__).resolve().parent
ROOT = EXP.parents[1]
HY = ROOT / "data/raw/cableinspect_ad"
sys.path.insert(0, str(ROOT / "experiments" / "ALN-EXP-000_20261029_EDA_0"))
from eda0 import HY_NAME  # noqa: E402

assign = {r["nhom"]: r for r in csv.DictReader((EXP / "results/split_candidates.csv").open(encoding="utf-8"))}
img_groups, group_videos, n_img = defaultdict(set), defaultdict(set), 0
for n in (1, 2, 3):
    d = json.loads((HY / f"cable_{n}.json").read_text(encoding="utf-8"))
    names = {im["id"]: im["file_name"] for im in d["images"]}
    n_img += len(d["images"])
    for a in d["annotations"]:
        g = f"C{n}:{a['attributes'].get('anomaly_id')}"
        img_groups[(n, a["image_id"])].add(g)
        m = HY_NAME.search(names[a["image_id"]])
        group_videos[g].add(f"C{n}_{m.group(2)}{m.group(3)}")

schemes = {"holdout 20 %": lambda g: assign[g]["holdout"] == "cham"}
schemes.update({f"5-fold, fold {k}": (lambda k: lambda g: assign[g]["fold"] == str(k))(k) for k in range(1, 6)})
schemes.update({f"cable {c} held out": (lambda c: lambda g: assign[g]["cap"] == str(c))(c) for c in (1, 2, 3)})

rows = []
for name, is_eval in schemes.items():
    ev = {g for g in assign if is_eval(g)}
    tr = set(assign) - ev
    shared = [k for k, gs in img_groups.items() if gs & ev and gs & tr]
    rows.append([name, len(tr), len(ev), len(tr & ev), len(shared), "PASS" if not (tr & ev) and not shared else "FAIL"])

clusters = defaultdict(set)
for g, r in assign.items():
    clusters[r["cum"]].add(g)
split_cluster = sum(1 for gs in clusters.values()
                    if len({assign[g]["holdout"] for g in gs}) > 1 or len({assign[g]["fold"] for g in gs}) > 1)
multi_video = sum(1 for v in group_videos.values() if len(v) > 1)
scope = {"hydro_frames": n_img, "frames_with_boxes_F0": len(img_groups), "clean_frames_not_in_S8": n_img - len(img_groups)}

out = EXP / "results"
with (out / "leak_check.csv").open("w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["scheme", "train_groups", "eval_groups", "groups_on_both_sides", "frames_shared_by_both_sides", "result"])
    w.writerows(rows)
summary = {"schemes": rows, "clusters": len(clusters), "clusters_split_across_sides": split_cluster,
           "groups": len(assign), "groups_seen_in_several_videos": multi_video,
           "rule": "group = (cable, anomaly_id), so every frame / pass / side of a group carries the same key and is assigned once; "
                   "clusters = connected components of groups sharing >= 1 frame; the ±15-frame train drop is an extra guard, not the split unit",
           "F0_scope": scope}
(out / "leak_check.json").write_text(json.dumps(summary, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps(summary, ensure_ascii=False, indent=1))
sys.exit(0 if all(r[-1] == "PASS" for r in rows) and split_cluster == 0 else 1)
