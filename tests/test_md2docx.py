"""scripts/md2docx.py: md -> docx giu du tieu de, bang, hinh, link, code."""
import sys
from pathlib import Path

import docx
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import md2docx  # noqa: E402

W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"


def test_chuyen_du_thanh_phan(tmp_path):
    Image.new("RGB", (40, 20), "red").save(tmp_path / "h.png")
    (tmp_path / "b.txt").write_text("x", encoding="utf-8")
    a = tmp_path / "a.md"
    a.write_text(
        "# Tiêu đề\n\nĐoạn **đậm** và [tệp](b.txt) · `mã`.\n\n"
        "| A | B |\n|---|---|\n| 1 | 2 |\n\n![hình](h.png)\n\n- ý 1\n\n```text\nprompt\n```\n",
        encoding="utf-8",
    )
    b = tmp_path / "c.md"
    b.write_text("## Phụ lục\n\nchữ\n", encoding="utf-8")
    out = tmp_path / "o.docx"
    md2docx.main([str(out), str(a), str(b)])
    d = docx.Document(out)
    heads = [p.text for p in d.paragraphs if p.style.name.startswith("Heading")]
    assert heads == ["Tiêu đề", "Phụ lục"]
    assert len(d.tables) == 1 and d.tables[0].cell(1, 1).text == "2"
    assert len(d.inline_shapes) == 1
    assert len(d.element.body.findall(f".//{W}hyperlink")) == 1
    assert any("prompt" in p.text for p in d.paragraphs)
