"""Tin #1078 — kéo điểm deposit Andy từ CVAT task 61 → dep_diem_andy.json (mã frame ↔ ảnh theo dep_cvat_anh.json). Chỉ kéo + đếm."""
import importlib.util, json, sys
from collections import Counter
from pathlib import Path
ROOT = Path(r"D:\AutoLine"); HERE = Path(__file__).parent
sys.path.insert(0, str(ROOT / "src")); sys.path.insert(0, str(ROOT / "scripts"))
sp = importlib.util.spec_from_file_location("stage1_lo", ROOT / "scripts" / "stage1_lo.py")
L = importlib.util.module_from_spec(sp); sp.loader.exec_module(L)
st = json.loads((HERE / "dep_cvat.json").read_text(encoding="utf-8"))
ds = json.loads((HERE / "dep_cvat_anh.json").read_text(encoding="utf-8"))
by_name = {Path(d["path"]).name: d for d in ds}
with L._client() as cl:
    p, t = cl.projects.retrieve(st["project_id"]), cl.tasks.retrieve(st["task_id"])
    lab = {x.to_dict()["id"]: x.to_dict()["name"] for x in p.get_labels()}
    frames = [Path(f.name).name for f in t.get_frames_info()]
    a = t.get_annotations().to_dict()
out = {}
for f in frames:
    out[f] = {**by_name.get(f, {"path": f}), "diem": [], "tag": [], "khac": []}
for s in a.get("shapes", []):
    f = frames[s["frame"]]; ten = lab.get(s["label_id"])
    if s["type"] == "points":
        pts = s["points"]
        out[f]["diem"] += [[round(pts[i], 1), round(pts[i + 1], 1)] for i in range(0, len(pts), 2)]
    else:
        out[f]["khac"].append({"type": s["type"], "label": ten, "points": [round(v, 1) for v in s["points"]]})
for g in a.get("tags", []):
    out[frames[g["frame"]]]["tag"].append(lab.get(g["label_id"]))
R = list(out.values())
n_diem = sum(len(r["diem"]) for r in R)
co = sum(1 for r in R if r["diem"]); tag = sum(1 for r in R if "khong_thay_deposit" in r["tag"]); chua = sum(1 for r in R if not r["diem"] and not r["tag"] and not r["khac"])
print(f"ảnh {len(R)} · có điểm {co} · tổng điểm {n_diem} · tag không thấy {tag} · chưa làm {chua} · hình khác {sum(len(r['khac']) for r in R)}")
print("điểm / ảnh:", Counter(len(r["diem"]) for r in R))
print("theo video (ảnh có điểm / tổng):", {v: f"{sum(1 for r in R if r.get('video') == v and r['diem'])}/{sum(1 for r in R if r.get('video') == v)}" for v in sorted({r.get('video') for r in R if r.get('video')})})
(HERE / "dep_diem_andy.json").write_text(json.dumps(R, ensure_ascii=False, indent=1), encoding="utf-8")
