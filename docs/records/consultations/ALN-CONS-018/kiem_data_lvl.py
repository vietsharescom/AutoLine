"""Kiem chi doc: bo chuyen load_cableinspect LVL tren du lieu Hydro that (CONS-018 v0.2)."""
import collections, json, sys
from pathlib import Path

sys.path.insert(0, r"D:\LineVue_Label\src")
from lvl.data import load_cableinspect, rotated_aabb  # noqa: E402
from lvl.score import iou, match, Pred  # noqa: E402

RAW = Path(r"D:\AutoLine\data\raw\cableinspect_ad")
root = next(p.parent for p in RAW.rglob("cable_1.json"))
print("root", root)

fn_all, stems = collections.Counter(), collections.Counter()
n_img = n_ann = 0
miss_aid = rot_nonzero = 0
for n in (1, 2, 3):
    d = json.loads((root / f"cable_{n}.json").read_text(encoding="utf-8"))
    n_img += len(d["images"]); n_ann += len(d["annotations"])
    for im in d["images"]:
        fn_all[im["file_name"]] += 1
        stems[Path(im["file_name"]).stem] += 1
    for a in d["annotations"]:
        at = a.get("attributes") or {}
        if at.get("anomaly_id") in (None, ""):
            miss_aid += 1
        if float(at.get("rotation") or 0) != 0:
            rot_nonzero += 1
print("anh json", n_img, "| ann", n_ann)
print("file_name trung giua json:", sum(1 for v in fn_all.values() if v > 1))
print("stem trung (khoa LVL):", sum(1 for v in stems.values() if v > 1))
print("ann thieu anomaly_id:", miss_aid, "| ann co rotation != 0:", rot_nonzero)

ds = load_cableinspect(root)
print("LVL Dataset: khung", len(ds.frames), "| gt", len(ds.gts), "| don vi", len({g.unit for g in ds.gts}),
      "| cap (don vi, lop)", len({(g.unit, g.label) for g in ds.gts}))
zero = [g for g in ds.gts if g.box[2] <= 0 or g.box[3] <= 0]
print("gt box rong sau cat:", len(zero))
old = load_cableinspect(root, gt="old")
ious = [iou(a.box, b.box) for a, b in zip(ds.gts, old.gts)]
print("IoU(rotation_correct, bbox tho): <0.5:", sum(i < 0.5 for i in ious), "| <0.9:", sum(i < 0.9 for i in ious),
      "| min", round(min(ious), 3))
short = [g for g in ds.gts if min(g.box[2], g.box[3]) < 16]
print("gt canh ngan < 16 px (sau xoay):", len(short))
# 2 mat cung anomaly_id? (mat lay tu ten khung C01_A01_frame_…; ban dau doc ten thu muc cha la sai -> 0, da sua)
import re  # noqa: E402
NAME = re.compile(r"(C\d+_[AB]\d+)_frame_(\d+)")
face = collections.defaultdict(set)
for g in ds.gts:
    face[g.unit].add(NAME.search(g.frame_id).group(1)[4])
print("don vi co ca mat A va B:", sum(1 for s in face.values() if {"A", "B"} <= s), "/", len(face))
# khoa nhom: data LVL vs tep chia khoa
import csv  # noqa: E402
rows = list(csv.DictReader(open(r"D:\AutoLine\projects\autoline\split\hydro_split_v1.csv", encoding="utf-8")))
k_split = {k for r in rows for k in r["nhom"].split("|") if k}
k_data = {g.unit for g in ds.gts}
print("khoa nhom data LVL vd", sorted(k_data)[0], "| tep chia vd", sorted(k_split)[0], "| giao nhau:", len(k_data & k_split))
print("clean_status:", collections.Counter(r["clean_status"] for r in rows))
# diem (box w=h=0) duoc tinh TP o IoU 0,5?
g0 = ds.gts[0]
cx, cy = g0.box[0] + g0.box[2] / 2, g0.box[1] + g0.box[3] / 2
print("du doan DIEM o tam gold, match(thr=0.5) ->", match([Pred(g0.frame_id, (cx, cy, 0, 0), g0.label)], [g0], 0.5))
# IoU sat 0,5: so thuc
a, b = (0.1, 0.0, 1.0, 1.0), (0.0, 0.0, 1.0, 1.0)
print("vd IoU so thuc:", repr(iou((0, 0, 3, 1), (1, 0, 3, 1))), repr(iou((0.0, 0.0, 0.3, 0.1), (0.1, 0.0, 0.3, 0.1))))
