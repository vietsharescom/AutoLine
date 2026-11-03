"""ALN-FID-013 T14 (phan tinh, dot A1): moi ham nhay cam trong src/autoline phai khai o configs/guard_points.yaml va goi preflight.
Tu dot B them integration test tung diem vao (guard chay TRUOC hanh dong; guard loi thi hanh dong khong chay)."""
import ast
import re
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
SENSITIVE = re.compile(r"^(?:guarded_)?(train|fit_model|vlm|ask_vlm|pseudo_label|score_gold|score_holdout|score_eval|official_compare|import_data|create_gold_task)(_|$)")
SKIP = {"leak_guard.py"}


def scan(src: Path, points_cfg: dict) -> list:
    declared = {p for e in points_cfg["entries"].values() for p in e["points"]}
    out, seen = [], set()
    for f in sorted(src.rglob("*.py")):
        if f.name in SKIP:
            continue
        tree = ast.parse(f.read_text(encoding="utf-8"))
        for fn in (n for n in ast.walk(tree) if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef))):
            key = f"{f.relative_to(src).as_posix()}:{fn.name}"
            calls = {getattr(c.func, "attr", getattr(c.func, "id", "")) for c in ast.walk(fn) if isinstance(c, ast.Call)}
            if key in declared:
                seen.add(key)
                if "preflight" not in calls:
                    out.append(f"{key}: da khai nhung khong goi preflight")
            elif SENSITIVE.match(fn.name):
                out.append(f"{key}: ham nhay cam chua khai guard_points")
    out += [f"{k}: khai nhung khong tim thay ham" for k in sorted(declared - seen)]
    return out


def cfg(points=()):
    return {"entries": {"train": {"guards": ["LG-2"], "points": list(points)}}}


def test_repo_guard_points_sach():
    c = yaml.safe_load((ROOT / "configs" / "guard_points.yaml").read_text(encoding="utf-8"))
    assert scan(ROOT / "src" / "autoline", c) == []


def test_guard_points_du_8_diem_vao_khop_leak_guard():
    from autoline.leak_guard import ENTRIES
    c = yaml.safe_load((ROOT / "configs" / "guard_points.yaml").read_text(encoding="utf-8"))
    assert set(c["entries"]) == set(ENTRIES)


def test_canary_ham_moi_chua_khai(tmp_path):
    (tmp_path / "a.py").write_text("def train_x():\n    pass\n", encoding="utf-8")
    assert scan(tmp_path, cfg()) == ["a.py:train_x: ham nhay cam chua khai guard_points"]


def test_canary_da_khai_bo_preflight(tmp_path):
    (tmp_path / "a.py").write_text("def train_x():\n    pass\n", encoding="utf-8")
    assert scan(tmp_path, cfg(["a.py:train_x"])) == ["a.py:train_x: da khai nhung khong goi preflight"]


def test_canary_khai_ham_khong_co(tmp_path):
    assert scan(tmp_path, cfg(["a.py:train_x"])) == ["a.py:train_x: khai nhung khong tim thay ham"]


def scan_train(files, cho_phep=()):
    """T5i (FID-013 v1.2 §3.3b-3): ham co `.train(…)` co doi so (RF-DETR) hoac `coco_dataset(` phai goi `preflight` TRUOC lenh do,
    trong cung ham. `cho_phep` = "tep:ham" ngoai LineVue, khai trong guard_points.yaml (`train.ngoai_linevue`) kem ly do."""
    out = []
    for f, rel in files:
        tree = ast.parse(f.read_text(encoding="utf-8"))
        for fn in (n for n in ast.walk(tree) if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef))):
            key = f"{rel}:{fn.name}"
            calls = [c for c in ast.walk(fn) if isinstance(c, ast.Call)]
            nhay = [c for c in calls if (isinstance(c.func, ast.Attribute) and c.func.attr == "train" and (c.args or c.keywords))
                    or getattr(c.func, "attr", getattr(c.func, "id", "")) == "coco_dataset"]
            if not nhay or key in cho_phep:
                continue
            pf = [c.lineno for c in calls if getattr(c.func, "attr", getattr(c.func, "id", "")) == "preflight"]
            if not pf or min(pf) > min(c.lineno for c in nhay):
                out.append(f"{key}: train / dựng tập COCO không qua preflight trước")
    return out


def _repo_py():
    for pat in ("experiments/**/*.py", "scripts/*.py"):
        for f in sorted(ROOT.glob(pat)):
            yield f, f.relative_to(ROOT).as_posix()


def test_T5i_moi_duong_train_qua_guard():
    c = yaml.safe_load((ROOT / "configs" / "guard_points.yaml").read_text(encoding="utf-8"))
    cho = {x["diem"] for x in c["entries"]["train"].get("ngoai_linevue", [])}
    assert all(x.get("ly_do") for x in c["entries"]["train"].get("ngoai_linevue", []))
    assert scan_train(_repo_py(), cho) == []


def test_T5i_canary_script_moi_khong_guard(tmp_path):
    (tmp_path / "x.py").write_text("def chay(m):\n    m.train(dataset_dir='d', epochs=1)\n", encoding="utf-8")
    (tmp_path / "y.py").write_text("def dung(A):\n    A.coco_dataset('d', [], {}, {}, [])\n", encoding="utf-8")
    (tmp_path / "z.py").write_text("def ok(m):\n    G.preflight('train', dataset_dir='d')\n    m.train(dataset_dir='d')\n"
                                   "def sau(m):\n    m.train(dataset_dir='d')\n    G.preflight('train', dataset_dir='d')\n"
                                   "def torch_mode(m):\n    m.train()\n", encoding="utf-8")
    out = scan_train([(tmp_path / n, n) for n in ("x.py", "y.py", "z.py")])
    assert out == ["x.py:chay: train / dựng tập COCO không qua preflight trước", "y.py:dung: train / dựng tập COCO không qua preflight trước",
                   "z.py:sau: train / dựng tập COCO không qua preflight trước"]


def test_khai_dung_thi_sach(tmp_path):
    (tmp_path / "a.py").write_text("def train_x(m):\n    preflight('train', manifest=m)\n", encoding="utf-8")
    assert scan(tmp_path, cfg(["a.py:train_x"])) == []
