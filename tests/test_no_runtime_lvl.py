"""Cổng G7 (GPT tin #50, ALN-RPT-004) + ALN-FID-005 T4 a–d: AutoLine KHÔNG có đường dẫn chạy sang dự án chỉ đọc (LVL, Auto_Label) — kiến trúc luật 4.
(a) quét nguồn src/ + configs/ · (b) quét import bằng AST, kể cả importlib / __import__ / subprocess · (c) chạy test khi thư mục LVL không đọc được
· (d) cấu hình, CLI, biến môi trường không trỏ LVL. Chỉ cho phép trường ghi nguồn gốc `nguon:` + NGOAI_LE dưới."""
import ast
import os
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NAMES = re.compile(r"LineVue_Label|Auto_Label|projects/linevue|(?<![\w/])lvl\.[a-z_]", re.IGNORECASE)
# Ngoại lệ ghi nguồn: tệp cần NÊU tên dự án chỉ đọc để CHẶN hoặc đọc sổ, không phải để chạy sang đó.
NGOAI_LE = {"scripts/hook_guard.py": "hook chặn ghi vào LVL / Auto_Label (AIMS §8.1)",
            "scripts/chan_hanh_dong.py": "hook đang chạy gọi luật chỉ-đọc của hook_guard, nêu tên trong thông báo chặn (AIMS v2.28 §8.4)"}


def runtime_refs(root: Path = ROOT) -> list:
    out = []
    for d in ("src", "configs"):
        for p in (root / d).rglob("*"):
            if not p.is_file() or p.suffix not in (".py", ".yaml", ".yml", ".json", ".toml"):
                continue
            for i, line in enumerate(p.read_text(encoding="utf-8").splitlines(), 1):
                cleaned = re.sub(r"nguon:\s*'[^']*'|nguon:\s*\"[^\"]*\"", "", line)   # bỏ trường ghi nguồn gốc
                if NAMES.search(cleaned) and not cleaned.lstrip().startswith("#"):
                    out.append(f"{p.relative_to(root).as_posix()}:{i}")
    return out


def _cau(tree):
    """Chuỗi hằng trong code, bỏ docstring (ghi nguồn gốc tệp chép, không phải đường dẫn chạy)."""
    doc = set()
    for n in ast.walk(tree):
        if isinstance(n, (ast.Module, ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef)) and n.body and isinstance(n.body[0], ast.Expr) and isinstance(getattr(n.body[0], "value", None), ast.Constant):
            doc.add(id(n.body[0].value))
    return [n for n in ast.walk(tree) if isinstance(n, ast.Constant) and isinstance(n.value, str) and id(n) not in doc]


def _ten_goi(n):
    f = n.func
    if isinstance(f, ast.Attribute):
        return f"{getattr(f.value, 'id', '')}.{f.attr}"
    return getattr(f, "id", "")


def import_refs(root: Path = ROOT) -> list:
    """T4b + T4d: import tĩnh · importlib · __import__ · subprocess · os.system · env LVL_* · mọi chuỗi hằng trỏ dự án chỉ đọc (gồm default CLI)."""
    out = []
    for d in ("src", "scripts"):
        for p in sorted((root / d).rglob("*.py")):
            rel = p.relative_to(root).as_posix()
            if rel in NGOAI_LE:
                continue
            tree = ast.parse(p.read_text(encoding="utf-8"))
            for n in ast.walk(tree):
                if isinstance(n, ast.Import) and any(a.name.split(".")[0] in ("lvl", "auto_label") for a in n.names):
                    out.append(f"{rel}:{n.lineno} import")
                elif isinstance(n, ast.ImportFrom) and (n.module or "").split(".")[0] in ("lvl", "auto_label"):
                    out.append(f"{rel}:{n.lineno} from")
                elif isinstance(n, ast.Call) and _ten_goi(n) in ("importlib.import_module", "__import__", "import_module") and n.args:
                    a = n.args[0]
                    if isinstance(a, ast.Constant) and str(a.value).split(".")[0] in ("lvl", "auto_label"):
                        out.append(f"{rel}:{n.lineno} dynamic")
            for c in _cau(tree):
                if NAMES.search(c.value) or re.match(r"LVL_[A-Z]", c.value):
                    out.append(f"{rel}:{c.lineno} chuoi")
    return out


def test_no_runtime_path_to_readonly_projects():
    assert runtime_refs() == []


def test_canary_detects_runtime_path(tmp_path):
    (tmp_path / "src").mkdir()
    (tmp_path / "configs").mkdir()
    (tmp_path / "src" / "a.py").write_text("DATA = r'D:\\LineVue_Label\\data'\n", encoding="utf-8")
    (tmp_path / "configs" / "b.yaml").write_text("- {path: data/raw/x, nguon: 'D:\\Auto_Label\\x'}\n", encoding="utf-8")
    assert runtime_refs(tmp_path) == ["src/a.py:1"]


def test_t005_T4a_lvl_cham_bi_bat(tmp_path):
    (tmp_path / "src").mkdir()
    (tmp_path / "configs").mkdir()
    (tmp_path / "src" / "a.py").write_text("x = 'lvl.score'\n", encoding="utf-8")
    assert runtime_refs(tmp_path) == ["src/a.py:1"]


def test_t005_T4b_T4d_repo_sach():
    assert import_refs() == []


def _quet(tmp_path, code):
    (tmp_path / "src").mkdir(exist_ok=True)
    (tmp_path / "scripts").mkdir(exist_ok=True)
    (tmp_path / "src" / "a.py").write_text(code, encoding="utf-8")
    return import_refs(tmp_path)


def test_t005_T4b_import_tinh(tmp_path):
    assert _quet(tmp_path, "import lvl.score\n") and _quet(tmp_path, "from lvl import data\n")


def test_t005_T4b_import_dong(tmp_path):
    assert _quet(tmp_path, "import importlib\nimportlib.import_module('lvl.score')\n")
    assert _quet(tmp_path, "__import__('lvl')\n")


def test_t005_T4b_subprocess_tro_lvl(tmp_path):
    assert _quet(tmp_path, "import subprocess\nsubprocess.run(['python', r'D:\\LineVue_Label\\scripts\\x.py'])\n")


def test_t005_T4d_cli_mac_dinh_tro_lvl(tmp_path):
    assert _quet(tmp_path, "import argparse\na = argparse.ArgumentParser()\na.add_argument('--raw', default='D:/Auto_Label/data')\n")


def test_t005_T4d_bien_moi_truong_lvl(tmp_path):
    assert _quet(tmp_path, "import os\nos.environ.get('LVL_CVAT_URL')\n")


def test_t005_T4_docstring_ghi_nguon_khong_bi_bat(tmp_path):
    assert _quet(tmp_path, '"""Chep tu D:/LineVue_Label/src/lvl.py"""\nx = 1\n') == []


def test_t005_T4d_ngoai_le_con_ly_do():
    assert all((ROOT / k).is_file() and v for k, v in NGOAI_LE.items())


CHAN = """
import os, sys
CAM = ("linevue_label", "auto_label")
def bat(ev, args):
    if ev in ("open", "os.listdir", "os.scandir", "os.stat") and args and isinstance(args[0], (str, bytes, os.PathLike)):
        s = os.fsdecode(args[0]).lower().replace("\\\\", "/")
        if any(c in s for c in CAM) and "/tests/" not in s and "pytest-" not in s:
            raise PermissionError("T4c: thu muc chi doc bi chan: " + s)
sys.addaudithook(bat)
import pytest
sys.exit(pytest.main(["tests", "-q", "-p", "no:cacheprovider", "-x", "--deselect", "tests/test_no_runtime_lvl.py::test_t005_T4c_chay_test_khi_lvl_khong_doc_duoc"]))
"""


def test_t005_T4c_chay_test_khi_lvl_khong_doc_duoc():
    """Không đổi quyền thư mục LVL (chỉ đọc, không được đụng): audit hook từ chối mọi lần mở / liệt kê đường dẫn LVL, Auto_Label trong tiến trình."""
    if os.environ.get("ALN_T4C_INNER"):
        return
    env = {**os.environ, "ALN_T4C_INNER": "1", "PYTHONIOENCODING": "utf-8"}
    r = subprocess.run([sys.executable, "-c", CHAN], cwd=ROOT, env=env, capture_output=True, text=True, encoding="utf-8", timeout=600)
    assert r.returncode == 0, r.stdout[-2000:]
