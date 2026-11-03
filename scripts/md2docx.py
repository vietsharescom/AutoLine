"""Xuat bao cao md -> Word (python-docx; may khong co pandoc / LibreOffice): tieu de, doan, bang, hinh, list, code, link.
Nhieu tep md -> 1 docx, moi tep sang trang moi. Link tep tuong doi -> file:/// tuyet doi (chi mo duoc tren may nay).
Dung: python scripts/md2docx.py out.docx README.md PHU_LUC_A.md ...
"""
import re
import sys
from pathlib import Path
from urllib.parse import unquote

from docx import Document
from docx.enum.section import WD_ORIENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

INLINE = re.compile(r"(\*\*[^*]+\*\*|`[^`]+`|\[[^\]]+\]\([^)]+\)|~~[^~]+~~|\*[^*\s][^*]*\*)")


def add_link(par, text, url):
    rid = par.part.relate_to(url, "http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink", is_external=True)
    h = OxmlElement("w:hyperlink")
    h.set(qn("r:id"), rid)
    r = OxmlElement("w:r")
    rpr = OxmlElement("w:rPr")
    c = OxmlElement("w:color"); c.set(qn("w:val"), "0563C1"); rpr.append(c)
    u = OxmlElement("w:u"); u.set(qn("w:val"), "single"); rpr.append(u)
    r.append(rpr)
    t = OxmlElement("w:t"); t.text = text; t.set(qn("xml:space"), "preserve"); r.append(t)
    h.append(r)
    par._p.append(h)


def inline(par, text, base, bold=False):
    text = re.sub(r"<br\s*/?>", "\n", text)
    text = re.sub(r"</?(details|summary|sup|sub)[^>]*>", "", text)
    for tok in INLINE.split(text):
        if not tok:
            continue
        if tok.startswith("**") and tok.endswith("**"):
            inline(par, tok[2:-2], base, bold=True)
        elif tok.startswith("`") and tok.endswith("`"):
            r = par.add_run(tok[1:-1]); r.font.name = "Consolas"; r.bold = bold
        elif tok.startswith("~~"):
            r = par.add_run(tok[2:-2]); r.font.strike = True
        elif tok.startswith("[") and "](" in tok:
            m = re.match(r"\[([^\]]+)\]\(([^)]+)\)", tok)
            lab, url = m.group(1), m.group(2)
            if not url.startswith(("http", "#")):
                p = (base / unquote(url.split("#")[0])).resolve()
                url = p.as_uri()
            if url.startswith("#"):
                par.add_run(lab).bold = bold
            else:
                add_link(par, lab.replace("`", ""), url)
        elif tok.startswith("*") and tok.endswith("*") and len(tok) > 2:
            r = par.add_run(tok[1:-1]); r.italic = True; r.bold = bold
        else:
            par.add_run(tok).bold = bold


def shade(cell, hexc):
    tcpr = cell._tc.get_or_add_tcPr()
    s = OxmlElement("w:shd"); s.set(qn("w:val"), "clear"); s.set(qn("w:color"), "auto"); s.set(qn("w:fill"), hexc)
    tcpr.append(s)


def cells(line):
    s = line.strip().strip("|")
    return [c.strip() for c in re.split(r"(?<!\\)\|", s)]


def convert(doc, md, first):
    base = md.parent
    lines = md.read_text(encoding="utf-8").splitlines()
    if not first:
        doc.add_page_break()
    i = 0
    while i < len(lines):
        ln = lines[i]
        st = ln.strip()
        if st.startswith("```"):
            buf = []
            i += 1
            while i < len(lines) and not lines[i].strip().startswith("```"):
                buf.append(lines[i]); i += 1
            p = doc.add_paragraph()
            r = p.add_run("\n".join(buf)); r.font.name = "Consolas"; r.font.size = Pt(8)
            p.paragraph_format.left_indent = Cm(0.5)
            i += 1
            continue
        if st.startswith("<summary>"):
            p = doc.add_paragraph(); inline(p, re.sub(r"</?[a-z]+>", "", st), base, bold=True)
            i += 1; continue
        if re.match(r"^<details><summary>", st):
            p = doc.add_paragraph(); inline(p, re.sub(r"<[^>]+>", "", st), base, bold=True)
            i += 1; continue
        if st in ("</details>", "<details>", "") or st.startswith("<!--"):
            i += 1; continue
        m = re.match(r"^(#{1,6})\s+(.*)", st)
        if m:
            h = doc.add_heading(level=min(len(m.group(1)), 4))
            inline(h, m.group(2), base)
            i += 1; continue
        if st in ("---", "***"):
            i += 1; continue
        m = re.match(r"^!\[([^\]]*)\]\(([^)]+)\)(.*)", st)
        if m:
            p = base / unquote(m.group(2))
            if p.exists() and p.suffix.lower() in (".png", ".jpg", ".jpeg"):
                doc.add_picture(str(p), width=Cm(16))
            cap = doc.add_paragraph(); r = cap.add_run(m.group(1)); r.italic = True; r.font.size = Pt(9)
            if m.group(3).strip():
                inline(cap, m.group(3), base)
            i += 1; continue
        if st.startswith("|") and i + 1 < len(lines) and re.match(r"^\s*\|?[\s:|-]+\|?\s*$", lines[i + 1]) and "-" in lines[i + 1]:
            head = cells(st)
            rows = []
            i += 2
            while i < len(lines) and lines[i].strip().startswith("|"):
                rows.append(cells(lines[i])); i += 1
            n = len(head)
            t = doc.add_table(rows=1 + len(rows), cols=n)
            t.style = "Table Grid"
            for j, c in enumerate(head):
                cl = t.rows[0].cells[j]; shade(cl, "D9E2F3")
                inline(cl.paragraphs[0], c, base, bold=True)
            for k, row in enumerate(rows):
                for j in range(n):
                    inline(t.rows[k + 1].cells[j].paragraphs[0], row[j] if j < len(row) else "", base)
            for row in t.rows:
                for cl in row.cells:
                    for pp in cl.paragraphs:
                        for r in pp.runs:
                            r.font.size = Pt(8)
            doc.add_paragraph()
            continue
        m = re.match(r"^(\s*)([-*+]|\d+[.)])\s+(.*)", ln)
        if m:
            lvl = len(m.group(1)) // 2
            style = "List Number" if m.group(2)[0].isdigit() else "List Bullet"
            if lvl:
                style += " 2"
            p = doc.add_paragraph(style=style)
            inline(p, m.group(3), base)
            i += 1; continue
        if st.startswith(">"):
            p = doc.add_paragraph(style="Quote"); inline(p, st.lstrip("> "), base)
            i += 1; continue
        # doan: gop cac dong lien tiep
        buf = [st]
        i += 1
        while i < len(lines) and lines[i].strip() and not re.match(r"^(#|\||!\[|```|>|\s*([-*+]|\d+[.)])\s|<)", lines[i].strip() if not re.match(r"^\s*([-*+]|\d+[.)])\s", lines[i]) else lines[i]):
            buf.append(lines[i].strip()); i += 1
        p = doc.add_paragraph(); inline(p, " ".join(buf), base)


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    out = Path(argv[0])
    doc = Document()
    sec = doc.sections[0]
    sec.page_width, sec.page_height = Cm(21), Cm(29.7)
    for m in ("left_margin", "right_margin"):
        setattr(sec, m, Cm(2))
    st = doc.styles["Normal"]; st.font.name = "Calibri"; st.font.size = Pt(10)
    for k, f in enumerate(argv[1:]):
        convert(doc, Path(f), k == 0)
    doc.save(out)
    print("ok", out)


if __name__ == "__main__":
    main()
