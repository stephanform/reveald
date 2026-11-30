"""Render an extended abstract (Markdown) as a submission PDF: A4, Times New Roman, page numbers, no author metadata.

Supported Markdown: '# ' title, metadata paragraphs before the first '## ', an italic note paragraph, '## ' headings,
body paragraphs with **bold** / *italic*, pipe tables, and a references section ('## References' or '## Literatur')
set with hanging indent and clickable URLs.

Usage: python -I make_abstract_pdf.py <input.md> <output.pdf>
"""
import re
import sys
from xml.sax.saxutils import escape

from reportlab.lib.enums import TA_JUSTIFY, TA_LEFT
from reportlab.lib.fonts import addMapping
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import cm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import KeepTogether, Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

src, out = sys.argv[1], sys.argv[2]

# Times New Roman from Windows (contains Greek letters, en dash, minus), embedded as TrueType subsets
FONTS = {"TNR": "times.ttf", "TNR-Bold": "timesbd.ttf", "TNR-Italic": "timesi.ttf", "TNR-BoldItalic": "timesbi.ttf"}
for name, f in FONTS.items():
    pdfmetrics.registerFont(TTFont(name, r"C:\Windows\Fonts" + "\\" + f))
addMapping("TNR", 0, 0, "TNR"); addMapping("TNR", 1, 0, "TNR-Bold")
addMapping("TNR", 0, 1, "TNR-Italic"); addMapping("TNR", 1, 1, "TNR-BoldItalic")


def inline(md: str) -> str:
    """Markdown bold/italic and bare URLs to ReportLab markup; escape XML first (text contains '<')."""
    s = escape(md.strip())
    s = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)
    s = re.sub(r"(?<!\*)\*(?!\*)(.+?)(?<!\*)\*(?!\*)", r"<i>\1</i>", s)
    s = re.sub(r"(https?://[^\s<]+)", r'<link href="\1">\1</link>', s)
    return s


base = dict(fontName="TNR", fontSize=11, leading=14.5, textColor="#000000")
st_title = ParagraphStyle("title", **{**base, "fontName": "TNR-Bold", "fontSize": 15, "leading": 19}, alignment=TA_LEFT, spaceAfter=12)
st_meta = ParagraphStyle("meta", **base, alignment=TA_LEFT, spaceAfter=3)
st_note = ParagraphStyle("note", **{**base, "fontSize": 10, "leading": 13}, alignment=TA_LEFT, spaceBefore=6, spaceAfter=8)
st_h2 = ParagraphStyle("h2", **{**base, "fontName": "TNR-Bold", "fontSize": 12.5, "leading": 16}, spaceBefore=10, spaceAfter=5, keepWithNext=1)
st_body = ParagraphStyle("body", **base, alignment=TA_JUSTIFY, spaceAfter=7)
st_cap = ParagraphStyle("cap", **{**base, "fontSize": 10.5, "leading": 13.5}, alignment=TA_LEFT, spaceBefore=4, spaceAfter=4, keepWithNext=1)
st_cell = ParagraphStyle("cell", **{**base, "fontSize": 9.5, "leading": 11.5}, alignment=TA_LEFT)
st_cell_r = ParagraphStyle("cellr", parent=st_cell, alignment=2)
st_ref = ParagraphStyle("ref", **{**base, "fontSize": 9.5, "leading": 12}, alignment=TA_LEFT, leftIndent=14, firstLineIndent=-14, spaceAfter=3)

text = open(src, encoding="utf-8").read()
blocks = [b.strip() for b in re.split(r"\n\s*\n", text) if b.strip()]
title = blocks[0].lstrip("# ").strip()
keywords = ""
story, in_body, in_refs = [], False, False
frame_w = A4[0] - 5 * cm


def table(block: str):
    rows = [r.strip().strip("|").split("|") for r in block.splitlines() if r.strip().startswith("|")]
    rows = [[c.strip() for c in r] for r in rows if not all(re.fullmatch(r":?-{3,}:?", c.strip()) for c in r)]
    data = [[Paragraph(inline(c), st_cell if j == 0 else st_cell_r) for j, c in enumerate(r)] for r in rows]
    ncol = len(rows[0])
    first = frame_w * 0.46
    widths = [first] + [(frame_w - first) / (ncol - 1)] * (ncol - 1)
    t = Table(data, colWidths=widths, repeatRows=1, hAlign="LEFT")
    t.setStyle(TableStyle([
        ("LINEABOVE", (0, 0), (-1, 0), 1.0, "#000000"),
        ("LINEBELOW", (0, 0), (-1, 0), 0.5, "#000000"),
        ("LINEBELOW", (0, -1), (-1, -1), 1.0, "#000000"),
        ("TOPPADDING", (0, 0), (-1, -1), 2), ("BOTTOMPADDING", (0, 0), (-1, -1), 2),
        ("LEFTPADDING", (0, 0), (0, -1), 0), ("RIGHTPADDING", (-1, 0), (-1, -1), 0),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
    ]))
    return t


pending_caption = None
for b in blocks:
    if b.startswith("# "):
        story.append(Paragraph(inline(b[2:]), st_title))
    elif b.startswith("## "):
        in_body = True
        in_refs = b[3:].strip().lower() in ("references", "literatur")
        story.append(Paragraph(inline(b[3:]), st_h2))
    elif b.startswith("|"):
        t = table(b)
        story.append(KeepTogether([pending_caption, t, Spacer(1, 6)] if pending_caption else [t, Spacer(1, 6)]))
        pending_caption = None
    elif not in_body:
        if b.startswith("*") and not b.startswith("**"):
            story.append(Paragraph(inline(b), st_note))
        else:
            if re.match(r"\*\*(Keywords|Schlagwörter):\*\*", b):
                keywords = re.sub(r"^\*\*[^*]+:\*\*\s*", "", b)
            story.append(Paragraph(inline(b), st_meta))
    elif in_refs:
        story.append(Paragraph(inline(b), st_ref))
    elif re.match(r"\*\*(Table|Tabelle) \d", b):
        pending_caption = Paragraph(inline(b), st_cap)
    else:
        story.append(Paragraph(inline(b), st_body))


def page_number(canvas, doc):
    canvas.saveState()
    canvas.setFont("TNR", 9)
    canvas.drawCentredString(A4[0] / 2, 1.4 * cm, str(doc.page))
    canvas.restoreState()


doc = SimpleDocTemplate(
    out, pagesize=A4, leftMargin=2.5 * cm, rightMargin=2.5 * cm, topMargin=2.3 * cm, bottomMargin=2.3 * cm,
    title=title, author="", subject="WEAVE 2027 Extended Abstract", creator="", keywords=keywords,
)
doc.build(story, onFirstPage=page_number, onLaterPages=page_number)
print("written:", out)
