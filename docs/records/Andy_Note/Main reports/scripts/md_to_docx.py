"""Xuat 'Daily Reports.md' -> 'Daily Reports.docx' (python-docx, kem hinh). Chay: python md_to_docx.py <in.md> <out.docx>"""
import re, sys, os
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.section import WD_ORIENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

src, out = sys.argv[1], sys.argv[2]
base = os.path.dirname(os.path.abspath(src))
lines = open(src, encoding="utf-8").read().splitlines()

doc = Document()
sec = doc.sections[0]
sec.orientation = WD_ORIENT.LANDSCAPE
sec.page_width, sec.page_height = Cm(29.7), Cm(21.0)
for m in ("left_margin", "right_margin", "top_margin", "bottom_margin"):
    setattr(sec, m, Cm(1.6))
st = doc.styles["Normal"]; st.font.name = "Calibri"; st.font.size = Pt(10.5)
st.element.rPr.rFonts.set(qn("w:eastAsia"), "Calibri")
USABLE = sec.page_width - sec.left_margin - sec.right_margin

INLINE = re.compile(r"(\*\*[^*]+\*\*|`[^`]+`|\[[^\]]+\]\([^)]+\)|~~[^~]+~~)")

def add_inline(p, text):
    for part in INLINE.split(text):
        if not part:
            continue
        if part.startswith("**"):
            r = p.add_run(part[2:-2]); r.bold = True
        elif part.startswith("`"):
            r = p.add_run(part[1:-1]); r.font.name = "Consolas"; r.font.size = Pt(9)
        elif part.startswith("~~"):
            r = p.add_run(part[2:-2]); r.font.strike = True
        elif part.startswith("["):
            m = re.match(r"\[([^\]]+)\]\(([^)]+)\)", part)
            if not m:                                    # link có ký tự lạ → in nguyên văn, không dừng
                p.add_run(part)
                continue
            r = p.add_run(m.group(1)); r.font.color.rgb = RGBColor(0x1F, 0x5F, 0xBF); r.underline = True
        else:
            p.add_run(part)

def shade(cell, hexcolor):
    tcPr = cell._tc.get_or_add_tcPr(); s = OxmlElement("w:shd")
    s.set(qn("w:val"), "clear"); s.set(qn("w:color"), "auto"); s.set(qn("w:fill"), hexcolor); tcPr.append(s)

def flush_table(rows):
    rows = [r for r in rows if not re.match(r"^\|\s*:?-{2,}", r)]
    cells = [[c.strip() for c in r.strip().strip("|").split("|")] for r in rows]
    n = max(len(c) for c in cells)
    t = doc.add_table(rows=len(cells), cols=n); t.style = "Table Grid"
    for i, row in enumerate(cells):
        for j in range(n):
            c = t.cell(i, j); c.text = ""
            p = c.paragraphs[0]; add_inline(p, row[j] if j < len(row) else "")
            for r in p.runs: r.font.size = Pt(9); r.bold = r.bold or i == 0
            if i == 0: shade(c, "D9E2F3")
    doc.add_paragraph()

table = []
for ln in lines:
    if ln.startswith("|"):
        table.append(ln); continue
    if table:
        flush_table(table); table = []
    s = ln.strip()
    if not s or s == "---" or s.startswith("<a ") or (s.startswith("<!--") and s.endswith("-->")):  # neo HTML + chu thich may (AUTO:BEGIN / END)
        continue
    m = re.match(r"^(#{1,4})\s+(.*)", s)
    if m:
        h = doc.add_heading(level=min(len(m.group(1)), 3)); add_inline(h, m.group(2)); continue
    m = re.match(r"^!\[[^\]]*\]\(([^)]+)\)", s)
    if m:
        path = os.path.join(base, m.group(1))
        if os.path.exists(path):
            from PIL import Image
            w, h = Image.open(path).size
            width = min(USABLE, int(Cm(11.5) * w / h))  # cao toi da ~11,5 cm de chu thich + hinh cung trang
            if doc.paragraphs:
                doc.paragraphs[-1].paragraph_format.keep_with_next = True  # chu thich di cung hinh
            doc.add_picture(path, width=width)
        continue
    if s.startswith(">"):
        prev = doc.paragraphs[-1] if doc.paragraphs else None  # chu thich hinh: y van ban ngay truoc + chu thich + hinh cung trang
        if s.startswith("> **Hình") and prev is not None and not prev._p.xpath(".//w:drawing"):  # truoc la hinh -> khong noi chuoi
            prev.paragraph_format.keep_with_next = True
        p = doc.add_paragraph(); add_inline(p, s.lstrip("> ").strip())
        for r in p.runs: r.italic = True
        continue
    m = re.match(r"^(\d+)\.\s+(.*)", s)
    if m:  # danh so tay: moi danh sach bat dau lai tu so trong md (List Number cua Word danh so noi tiep)
        p = doc.add_paragraph(); p.paragraph_format.left_indent = Cm(0.9); p.paragraph_format.first_line_indent = Cm(-0.5)
        p.add_run(m.group(1) + ". "); add_inline(p, m.group(2)); continue
    if s.startswith("- "):
        p = doc.add_paragraph(style="List Bullet 2" if ln.startswith("  ") else "List Bullet"); add_inline(p, s[2:]); continue  # dong con thut le
    p = doc.add_paragraph(); add_inline(p, s)
if table:
    flush_table(table)
doc.save(out)
print("ok", out)
