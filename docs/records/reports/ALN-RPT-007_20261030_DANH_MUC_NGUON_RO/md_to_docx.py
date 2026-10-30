"""ALN-RPT-007 README.md -> .docx (python-docx). Dua tren REF-010 scripts/md_to_docx.py, them: <br> trong o bang,
muc danh sach long nhau, phu luc nhung cac hinh .png duoc link trong bai. Chay: python rpt007_docx.py <in.md> <out.docx>"""
import os
import re
import sys
import urllib.parse

from docx import Document
from docx.enum.section import WD_ORIENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor
from PIL import Image

src, out = sys.argv[1], sys.argv[2]
base = os.path.dirname(os.path.abspath(src))
lines = open(src, encoding="utf-8").read().splitlines()

doc = Document()
sec = doc.sections[0]
sec.orientation = WD_ORIENT.LANDSCAPE
sec.page_width, sec.page_height = Cm(29.7), Cm(21.0)
for m in ("left_margin", "right_margin", "top_margin", "bottom_margin"):
    setattr(sec, m, Cm(1.5))
st = doc.styles["Normal"]
st.font.name = "Calibri"
st.font.size = Pt(10)
st.element.rPr.rFonts.set(qn("w:eastAsia"), "Calibri")
USABLE = sec.page_width - sec.left_margin - sec.right_margin

INLINE = re.compile(r"(\*\*[^*]+\*\*|`[^`]+`|\[[^\]]+\]\([^)]+\)|~~[^~]+~~|\*[^*]+\*)")
figs = []  # (nhan, duong dan) theo thu tu xuat hien
embedded = set()  # hinh da nhung tai cho bang ![...](...)


def add_inline(p, text, size=None):
    for part in INLINE.split(text):
        if not part:
            continue
        if part.startswith("**"):
            r = p.add_run(part[2:-2]); r.bold = True
        elif part.startswith("`"):
            r = p.add_run(part[1:-1]); r.font.name = "Consolas"
        elif part.startswith("~~"):
            r = p.add_run(part[2:-2]); r.font.strike = True
        elif part.startswith("["):
            m = re.match(r"\[([^\]]+)\]\(([^)]+)\)", part)
            label, link = m.group(1), m.group(2)
            r = p.add_run(label); r.font.color.rgb = RGBColor(0x1F, 0x5F, 0xBF); r.underline = True
            if link.lower().endswith(".png"):
                path = os.path.normpath(os.path.join(base, urllib.parse.unquote(link)))
                if os.path.exists(path) and path not in [f[1] for f in figs]:
                    figs.append((label, path))
        elif part.startswith("*") and len(part) > 2:
            r = p.add_run(part[1:-1]); r.italic = True
        else:
            r = p.add_run(part)
        if size:
            r.font.size = size


def shade(cell, hexcolor):
    tcPr = cell._tc.get_or_add_tcPr()
    s = OxmlElement("w:shd")
    s.set(qn("w:val"), "clear"); s.set(qn("w:color"), "auto"); s.set(qn("w:fill"), hexcolor)
    tcPr.append(s)


def flush_table(rows):
    rows = [r for r in rows if not re.match(r"^\|\s*:?-{2,}", r)]
    cells = [[c.strip() for c in r.strip().strip("|").split("|")] for r in rows]
    n = max(len(c) for c in cells)
    t = doc.add_table(rows=len(cells), cols=n)
    t.style = "Table Grid"
    t.autofit = False
    fs = Pt(7.5) if n >= 7 else Pt(8.5)
    # do rong cot ~ can bac hai do dai trung binh (cot ngan nhu Cap / Hai khong chiem cho)
    lens = [sum(len(r[j]) if j < len(r) else 0 for r in cells[1:] or cells) / max(1, len(cells) - 1) for j in range(n)]
    wts = [max(len(cells[0][j]) if j < len(cells[0]) else 1, l) ** 0.5 + 1 for j, l in enumerate(lens)]
    widths = [int(USABLE * w / sum(wts)) for w in wts]
    for i, row in enumerate(cells):
        for j in range(n):
            c = t.cell(i, j)
            c.width = widths[j]
            c.text = ""
            parts = (row[j] if j < len(row) else "").split("<br>")
            for k, txt in enumerate(parts):
                p = c.paragraphs[0] if k == 0 else c.add_paragraph()
                add_inline(p, txt.strip(), fs)
                if i == 0:
                    for r in p.runs:
                        r.bold = True
            if i == 0:
                shade(c, "D9E2F3")
    # dong tieu de lap lai khi bang sang trang
    trPr = t.rows[0]._tr.get_or_add_trPr()
    h = OxmlElement("w:tblHeader"); h.set(qn("w:val"), "true"); trPr.append(h)
    doc.add_paragraph()


table = []
for ln in lines:
    if ln.startswith("|"):
        table.append(ln)
        continue
    if table:
        flush_table(table)
        table = []
    s = ln.strip()
    if not s or s == "---":
        continue
    indent = (len(ln) - len(ln.lstrip(" "))) // 2
    m = re.match(r"^!\[[^\]]*\]\(([^)]+)\)", s)
    if m:  # hinh nhung tai cho; phu luc bo qua hinh da nhung
        path = os.path.normpath(os.path.join(base, urllib.parse.unquote(m.group(1))))
        if os.path.exists(path):
            if doc.paragraphs:
                doc.paragraphs[-1].paragraph_format.keep_with_next = True
            w, hgt = Image.open(path).size
            doc.add_picture(path, width=min(USABLE, int(Cm(7) * w / hgt)))
            embedded.add(path)
        continue
    m = re.match(r"^(#{1,4})\s+(.*)", s)
    if m:
        h = doc.add_heading(level=min(len(m.group(1)), 3))
        add_inline(h, m.group(2))
        continue
    if s.startswith(">"):
        p = doc.add_paragraph()
        p.paragraph_format.left_indent = Cm(0.6)
        q = s.lstrip("> ").strip()
        add_inline(p, "• " + q[2:] if q.startswith("- ") else q)
        for r in p.runs:
            r.italic = True
        continue
    m = re.match(r"^(\d+)\.\s+(.*)", s)
    if m:
        p = doc.add_paragraph()
        p.paragraph_format.left_indent = Cm(0.9 + 0.6 * indent)
        p.paragraph_format.first_line_indent = Cm(-0.5)
        p.add_run(m.group(1) + ". ")
        add_inline(p, m.group(2))
        continue
    if s.startswith("- "):
        p = doc.add_paragraph(style="List Bullet" if indent == 0 else "List Bullet 2")
        add_inline(p, s[2:])
        continue
    p = doc.add_paragraph()
    if indent:
        p.paragraph_format.left_indent = Cm(0.9 + 0.6 * indent)
    add_inline(p, s)
if table:
    flush_table(table)

figs = [f for f in figs if f[1] not in embedded]
if figs:
    doc.add_page_break()
    doc.add_heading("Phụ lục — các hình được dẫn trong báo cáo", level=2)
    for label, path in figs:
        rel = os.path.relpath(path, os.path.abspath(os.path.join(base, "..", "..", "..", "..")))
        cap = doc.add_paragraph()
        r = cap.add_run(f"Hình {label} — {rel.replace(os.sep, '/')}"); r.bold = True
        cap.paragraph_format.keep_with_next = True
        w, hgt = Image.open(path).size
        doc.add_picture(path, width=min(USABLE, int(Cm(13.5) * w / hgt)))
doc.save(out)
print("ok", out, "hinh:", len(figs))
