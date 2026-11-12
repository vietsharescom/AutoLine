"""Tin #1047 — kéo nhãn Andy từ CVAT task 60 (420andy.jpg) → a420_cvat_andy.json; so với đáp án chốt trong chat (a420_dap_an.json)
và chấm lại 4 nguồn theo nhãn CVAT."""
import importlib.util, json, sys
from pathlib import Path
ROOT = Path(r"D:\AutoLine"); HERE = Path(__file__).parent
sys.path.insert(0, str(ROOT / "src")); sys.path.insert(0, str(ROOT / "scripts"))
sp = importlib.util.spec_from_file_location("stage1_lo", ROOT / "scripts" / "stage1_lo.py")
L = importlib.util.module_from_spec(sp); sp.loader.exec_module(L)
st = json.loads((HERE / "a420_cvat.json").read_text(encoding="utf-8"))
with L._client() as cl:
    p, t = cl.projects.retrieve(st["project_id"]), cl.tasks.retrieve(st["task_id"])
    lab = {x.to_dict()["id"]: x.to_dict() for x in p.get_labels()}
    ann = t.get_annotations().to_dict()
out = []
for s in ann.get("shapes", []):
    l = lab.get(s["label_id"], {})
    an = {a["id"]: a["name"] for a in l.get("attributes", [])}
    x1, y1, x2, y2 = s["points"][:4]
    out.append({"lop": l.get("name"), "type": s["type"], "box": [round(x1, 1), round(y1, 1), round(x2 - x1, 1), round(y2 - y1, 1)],
                "rotation": s.get("rotation", 0), "thuoc_tinh": {an.get(a["spec_id"], a["spec_id"]): a["value"] for a in s.get("attributes", [])}})
print("so shape:", len(out), "| tags:", len(ann.get("tags", [])), "| tracks:", len(ann.get("tracks", [])))
for o in out: print(o)
(HERE / "a420_cvat_andy.json").write_text(json.dumps({"task": st["task_id"], "shapes": out, "tags": ann.get("tags", [])}, ensure_ascii=False, indent=1), encoding="utf-8")
