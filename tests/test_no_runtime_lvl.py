"""Cổng G7 (GPT tin #50, ALN-RPT-004): AutoLine KHÔNG có đường dẫn chạy sang dự án chỉ đọc (LVL, Auto_Label) — kiến trúc luật 4.
Quét src/ + configs/; chỉ cho phép trường ghi nguồn gốc `nguon:` (provenance, không phải đường dẫn chạy)."""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NAMES = re.compile(r"LineVue_Label|Auto_Label|projects/linevue", re.IGNORECASE)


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


def test_no_runtime_path_to_readonly_projects():
    assert runtime_refs() == []


def test_canary_detects_runtime_path(tmp_path):
    (tmp_path / "src").mkdir()
    (tmp_path / "configs").mkdir()
    (tmp_path / "src" / "a.py").write_text("DATA = r'D:\\LineVue_Label\\data'\n", encoding="utf-8")
    (tmp_path / "configs" / "b.yaml").write_text("- {path: data/raw/x, nguon: 'D:\\Auto_Label\\x'}\n", encoding="utf-8")
    assert runtime_refs(tmp_path) == ["src/a.py:1"]
