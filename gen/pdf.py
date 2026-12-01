"""Exam-style PDFs (reportlab) laid out like a Pearson Edexcel A level Mathematics paper: cover page, bold question
numbers "1.", part labels "(a)", bold marks "(4)" at the right, "(Total for Question 1 is 8 marks)", ruled answer
space, and mark schemes in Edexcel's table (Question | Scheme | Marks) with one row per mark and notes beneath."""
import os, re
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import cm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_RIGHT
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, Table, TableStyle, Image,
                                Flowable, KeepTogether, PageBreak, CondPageBreak)
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfbase.pdfmetrics import registerFontFamily

from . import markup, figures
from .model import T, C, P, Q, M, CODE, GUIDE, code_marks

FONT_DIR = r"C:\Windows\Fonts"
pdfmetrics.registerFont(TTFont("Times", os.path.join(FONT_DIR, "times.ttf")))
pdfmetrics.registerFont(TTFont("Times-B", os.path.join(FONT_DIR, "timesbd.ttf")))
pdfmetrics.registerFont(TTFont("Times-I", os.path.join(FONT_DIR, "timesi.ttf")))
pdfmetrics.registerFont(TTFont("Times-BI", os.path.join(FONT_DIR, "timesbi.ttf")))
pdfmetrics.registerFont(TTFont("Arial", os.path.join(FONT_DIR, "arial.ttf")))
pdfmetrics.registerFont(TTFont("Arial-Bold", os.path.join(FONT_DIR, "arialbd.ttf")))
pdfmetrics.registerFont(TTFont("Sym", os.path.join(FONT_DIR, "seguisym.ttf")))
registerFontFamily("Times", normal="Times", bold="Times-B", italic="Times-I", boldItalic="Times-BI")
registerFontFamily("Arial", normal="Arial", bold="Arial-Bold", italic="Arial", boldItalic="Arial-Bold")

PAGE_W, PAGE_H = A4
LM, RM, TM, BM = 1.5 * cm, 1.6 * cm, 1.8 * cm, 1.8 * cm
LAB_W = 0.9 * cm          # gutter for "1."
PART_W = 0.95 * cm        # "(a)"
LINE_H = 0.7 * cm

ST = {
    "body": ParagraphStyle("body", fontName="Times", fontSize=12, leading=17),
    "small": ParagraphStyle("small", fontName="Times", fontSize=9.5, leading=12),
    "cap": ParagraphStyle("cap", fontName="Times-B", fontSize=12, leading=15, alignment=TA_CENTER),
    "marks": ParagraphStyle("marks", fontName="Times-B", fontSize=12, leading=15, alignment=TA_RIGHT),
    "cell": ParagraphStyle("cell", fontName="Times", fontSize=11, leading=14, alignment=TA_CENTER),
    "cellb": ParagraphStyle("cellb", fontName="Times-B", fontSize=11, leading=14, alignment=TA_CENTER),
    "msc": ParagraphStyle("msc", fontName="Times", fontSize=11, leading=15),
    "msb": ParagraphStyle("msb", fontName="Times-B", fontSize=11, leading=15),
    "msn": ParagraphStyle("msn", fontName="Times", fontSize=10, leading=13, textColor=colors.HexColor("#333333")),
    "mscen": ParagraphStyle("mscen", fontName="Times-B", fontSize=11, leading=15, alignment=TA_CENTER),
    "h1": ParagraphStyle("h1", fontName="Arial-Bold", fontSize=22, leading=27),
    "h2": ParagraphStyle("h2", fontName="Arial-Bold", fontSize=14, leading=18),
    "center": ParagraphStyle("center", fontName="Times-B", fontSize=12, leading=16, alignment=TA_CENTER),
    "tot": ParagraphStyle("tot", fontName="Times-B", fontSize=12, leading=16, alignment=TA_RIGHT),
}


def para(s, style="body"):
    st = ST[style] if isinstance(style, str) else style
    return Paragraph(markup.pdf(s, size=st.fontSize - 0.5), st)


# ----------------------------------------------------------------------------- furniture
RECORD = None   # when a list, labels record their page position instead of drawing (print images for the paper builder)


def _record(flow, w, h, kind, part):
    x, y = flow.canv.absolutePosition(0, 0)
    RECORD.append((flow.canv.getPageNumber(), x, y, w, h, kind, part))


class Label(Flowable):
    """Edexcel question number: bold '3.'."""
    def __init__(self, q):
        super().__init__()
        self.q = q

    def wrap(self, aw, ah):
        return LAB_W, 14

    def draw(self):
        w = pdfmetrics.stringWidth(f"{self.q}.", "Times-B", 12)
        if RECORD is not None:
            _record(self, w, 11, "num", None)
            return
        self.canv.setFont("Times-B", 12)
        self.canv.drawString(0, 2, f"{self.q}.")


class TotalLine(Flowable):
    """'(Total for Question 3 is 9 marks)' at the right (recordable: the builder renumbers it)."""
    def __init__(self, q, marks):
        super().__init__()
        self.q, self.marks = q, marks

    def wrap(self, aw, ah):
        self.width = aw
        return aw, 18

    def draw(self):
        s = f"(Total for Question {self.q} is {self.marks} mark{'s' if self.marks != 1 else ''})"
        w = pdfmetrics.stringWidth(s, "Times-B", 12)
        if RECORD is not None:
            x, y = self.canv.absolutePosition(self.width - w, 4)
            RECORD.append((self.canv.getPageNumber(), x, y, w, 11, "tot", self.marks))
            return
        self.canv.setFont("Times-B", 12)
        self.canv.drawRightString(self.width, 4, s)


class Lines(Flowable):
    """Ruled answer lines."""
    def __init__(self, n):
        super().__init__()
        self.n = n

    def wrap(self, aw, ah):
        self.width = aw
        return aw, self.n * LINE_H

    def split(self, aw, ah):
        k = int(ah // LINE_H)
        if k <= 0 or k >= self.n:
            return []
        return [Lines(k), Lines(self.n - k)]

    def draw(self):
        c = self.canv
        c.setStrokeColor(colors.HexColor("#9a9a9a"))
        c.setLineWidth(0.45)
        for i in range(self.n):
            y = i * LINE_H + 0.1 * cm
            c.line(0, y, self.width, y)


class Space(Flowable):
    def __init__(self, h):
        super().__init__()
        self.h = h

    def wrap(self, aw, ah):
        return aw, self.h

    def draw(self):
        pass


def hang(label_flow, body, width):
    t = Table([[label_flow, body]], colWidths=[width, None])
    t.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"), ("LEFTPADDING", (0, 0), (-1, -1), 0),
                           ("RIGHTPADDING", (0, 0), (-1, -1), 0), ("TOPPADDING", (0, 0), (-1, -1), 0), ("BOTTOMPADDING", (0, 0), (-1, -1), 0)]))
    return t


def marks_line(n):
    return para(f"({n})", "marks")


# ----------------------------------------------------------------------------- figures
def table_flow(t: T, avail):
    data = [[para(h, "cellb") for h in t.header]] + [[para(c or "", "cell") if (c or not t.blank) else Spacer(1, 0.8 * cm) for c in r] for r in t.rows]
    ncol = len(t.header)
    widths = [w * cm for w in t.widths] if t.widths else [min(avail / ncol, 4.2 * cm)] * ncol
    tb = Table(data, colWidths=widths, hAlign="CENTER")
    tb.setStyle(TableStyle([("GRID", (0, 0), (-1, -1), 0.6, colors.black), ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                            ("TOPPADDING", (0, 0), (-1, -1), 3), ("BOTTOMPADDING", (0, 0), (-1, -1), 4)]))
    out = [tb]
    if t.caption:
        out += [Spacer(1, 4), para(f"<b>{t.caption}</b>", "cap")]
    return out


def chart_flow(f: C, avail):
    r = figures.render(f)
    w = min(avail * 0.8, 13 * cm)
    h = w * r["h"] / r["w"]
    im = Image(r["png"], width=w, height=h)
    im.hAlign = "CENTER"
    out = [im]
    if f.caption:
        out += [Spacer(1, 4), para(f"<b>{f.caption}</b>", "cap")]
    return out


def figs_flow(figs, avail):
    out = []
    for f in figs:
        out.append(Spacer(1, 6))
        out += table_flow(f, avail) if isinstance(f, T) else chart_flow(f, avail)
        out.append(Spacer(1, 8))
    return out


# ----------------------------------------------------------------------------- questions
def auto_lines(p: P):
    if p.lines is not None:
        return p.lines
    return max(3, 3 * p.marks)


def part_body(p: P, avail, last):
    out = [para(p.text)]
    out += figs_flow(p.figs, avail)
    if p.after:
        out += [Spacer(1, 3), para(p.after)]
    out += [Spacer(1, 1), marks_line(p.marks)]
    return out


def question_flow(n, q: Q, avail):
    story = [CondPageBreak(6 * cm)]
    body_w = avail - LAB_W
    head = []
    if not q.calc:
        head += [para("<b>In this question you must show all stages of your working.</b>", "center"),
                 para("<b>Solutions relying entirely on calculator technology are not acceptable.</b>", "center"), Spacer(1, 6)]
    if q.intro:
        head.append(para(q.intro))
    head += figs_flow(q.figs, body_w)
    labels = q.labels()
    first = True
    if head:
        story.append(hang(Label(n), head, LAB_W))
        story.append(Spacer(1, 6))
        first = False
    for j, (p, lab) in enumerate(zip(q.parts, labels)):
        story.append(CondPageBreak(3.5 * cm))
        inner = part_body(p, body_w - PART_W, j == len(q.parts) - 1)
        if lab:
            disp = f"({lab[0]})" if not p.sub or p.sub == "i" else ""
            sub = f"({p.sub})" if p.sub else ""
            lab_txt = (disp + (" " if disp and sub else "") + sub) if p.sub else disp
            block = hang(para(lab_txt), inner, PART_W + (0.6 * cm if p.sub else 0))
        else:
            block = inner
        story.append(hang(Label(n) if first else Spacer(1, 1), block if isinstance(block, list) else [block], LAB_W))
        first = False
        story.append(Lines(auto_lines(p)))
        story.append(Spacer(1, 6))
    story.append(TotalLine(n, q.marks))
    story.append(Spacer(1, 14))
    return story


# ----------------------------------------------------------------------------- documents
class MsLabel(Flowable):
    """Mark-scheme question cell ('3(a)'), recordable like Label: part = the text after the number."""
    def __init__(self, n, part=""):
        super().__init__()
        self.n, self.part = n, part
        self.text = f"{n}{part}"

    def wrap(self, aw, ah):
        self.w = pdfmetrics.stringWidth(self.text, "Times-B", 11)
        return self.w, 13

    def draw(self):
        if RECORD is not None:
            _record(self, self.w, 10.5, "txt", self.part)
            return
        self.canv.setFont("Times-B", 11)
        self.canv.drawString(0, 2.5, self.text)


class Doc(BaseDocTemplate):
    def __init__(self, path, footer, deco=True, **kw):
        super().__init__(path, pagesize=A4, leftMargin=LM, rightMargin=RM, topMargin=TM, bottomMargin=BM, **kw)
        self.footer = footer
        self.deco = deco
        fr = Frame(LM, BM, PAGE_W - LM - RM, PAGE_H - TM - BM, id="f", leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)
        self.addPageTemplates([PageTemplate(id="p", frames=[fr], onPage=self._deco)])

    def _deco(self, c, doc):
        if not self.deco:
            return
        c.saveState()
        if doc.page > 1:
            c.setFont("Arial", 10)
            c.drawCentredString(PAGE_W / 2, 1.0 * cm, str(doc.page))
            c.setStrokeColor(colors.HexColor("#c8c8c8"))
            c.setLineWidth(0.6)
            c.roundRect(LM - 0.4 * cm, BM - 0.5 * cm, PAGE_W - LM - RM + 0.8 * cm, PAGE_H - TM - BM + 0.9 * cm, 8)
        c.setFont("Arial", 7)
        c.setFillColor(colors.HexColor("#555555"))
        c.drawString(LM, 0.55 * cm, self.footer)
        c.drawRightString(PAGE_W - RM, 0.55 * cm, "Practice material written to the Edexcel 9MA0 specification – not a Pearson paper")
        c.restoreState()


def cover(title, sub, minutes, total, paper=None):
    if not minutes:                                   # topic papers: suggest Edexcel's rate of 1.2 minutes per mark
        minutes = max(5, round(total * 1.2 / 5) * 5)
    h, mi = divmod(minutes, 60)
    hrs = " ".join(x for x in (f"{h} hour{'s' if h > 1 else ''}" if h else "", f"{mi} minutes" if mi else "") if x)
    out = [Spacer(1, 0.3 * cm), para("A Level", "h2"), para("Mathematics", "h1"), Spacer(1, 6), para(title, "h2"), Spacer(1, 4), para(sub),
           Spacer(1, 0.7 * cm)]
    boxes = Table([[para("<b>You must have:</b><br/>Mathematical Formulae and Statistical Tables (Green), calculator"),
                    para(f"<b>Time</b><br/>{hrs}"), para(f"<b>Total marks</b><br/>{total}")]], colWidths=[9.5 * cm, 3.5 * cm, 4 * cm])
    boxes.setStyle(TableStyle([("BOX", (0, 0), (-1, -1), 0.8, colors.black), ("INNERGRID", (0, 0), (-1, -1), 0.8, colors.black),
                               ("VALIGN", (0, 0), (-1, -1), "TOP"), ("TOPPADDING", (0, 0), (-1, -1), 6), ("BOTTOMPADDING", (0, 0), (-1, -1), 8)]))
    out += [boxes, Spacer(1, 0.6 * cm)]
    sec = ""
    if paper == 3:
        sec = "• There are two sections in this question paper. Answer <b>all</b> questions in Section A and <b>all</b> questions in Section B.<br/>"
    instr = ("<b>Instructions</b><br/>• Use <b>black</b> ink or ball-point pen.<br/>• <b>Answer all questions</b> and ensure that your answers to parts of "
             "questions are clearly labelled.<br/>" + sec +
             "• Answer the questions in the spaces provided – there may be more space than you need.<br/>"
             "• You should show sufficient working to make your methods clear. Answers without working may not gain full credit.<br/>"
             "• Values from statistical tables should be quoted in full. If a calculator is used instead of tables the value should be given to an equivalent "
             "degree of accuracy.<br/>• Inexact answers should be given to three significant figures unless otherwise stated.<br/>"
             + ("• Unless otherwise indicated, whenever a value of <i>g</i> is required, take <i>g</i> = 9.8 m s<super>–2</super> and give your answer to either "
                "2 significant figures or 3 significant figures.<br/>" if paper == 3 else "") +
             "<br/><b>Information</b><br/>• A booklet ‘Mathematical Formulae and Statistical Tables’ is provided.<br/>"
             f"• There are {total} marks on this paper. The total mark for each question is shown; the marks for each part are shown in brackets.<br/>"
             "<br/><b>Advice</b><br/>• Read each question carefully before you start to answer it.<br/>• Try to answer every question.<br/>"
             "• Check your answers if you have time at the end.")
    out += [para(instr), Spacer(1, 1.0 * cm),
            para("<font size=8 color='#555555'>Written for revision to the Pearson Edexcel A level Mathematics (9MA0) specification. This is not a Pearson "
                 "paper; real past papers are available free from qualifications.pearson.com.</font>"), PageBreak()]
    return out


def section_head(text):
    return [CondPageBreak(8 * cm), para(f"<b>{text}</b>", "center"), Spacer(1, 10)]


def build_paper(path, title, sub, minutes, total, questions, essays=None, footer="", paper=None, sections=None):
    """sections: [(heading, start_index)] to print 'SECTION A: STATISTICS' etc. before question start_index."""
    doc = Doc(path, footer or title)
    avail = PAGE_W - LM - RM
    story = cover(title, sub, minutes, total, paper)
    story += [para("<b>Answer ALL questions. Write your answers in the spaces provided.</b>", "center"), Spacer(1, 12)]
    heads = dict((i, h) for h, i in (sections or []))
    for i, q in enumerate(questions):
        if i in heads:
            if i:
                story.append(PageBreak())
            story += section_head(heads[i])
        story += question_flow(i + 1, q, avail)
    story += [Spacer(1, 10), para(f"<b>TOTAL FOR PAPER IS {total} MARKS</b>", "center")]
    doc.build(story)


# ----------------------------------------------------------------------------- mark schemes
def split_ms(ms):
    """-> (marking lines with codes, guidance lines)."""
    pts, guide = [], []
    for s in ms:
        (pts if CODE.match(s) else guide).append(s)
    return pts, guide


def graded(p):
    return False


def mark_label(p):
    return str(p.marks)


def ms_line(s):
    m = CODE.match(s)
    return s[m.end():].strip(), s[:m.end() - 1].strip()


def part_ms_rows(n, lab, p: P):
    pts, guide = split_ms(p.ms)
    rows = []
    part = f"({lab[0]})" + (f"({lab[2:-1]})" if "(" in lab else "") if lab else ""
    first = True
    if p.answer:
        rows.append([MsLabel(n, part), para(f"<b>Answer:</b> {p.answer}", "msc"), para("", "mscen")])
        first = False
    for s in pts:
        txt, code = ms_line(s)
        rows.append([MsLabel(n, part) if first else para("", "msc"), para(txt, "msc"), para(code, "mscen")])
        first = False
    rows.append([para("", "msc"), para("", "msc"), para(f"({p.marks})", "mscen")])
    for g in guide:
        rows.append([para("", "msc"), para(g, "msn"), para("", "msc")])
    return rows


def ms_table(rows, total=None):
    widths = [2.1 * cm, None, 2.6 * cm]
    W = PAGE_W - LM - RM
    widths[1] = W - widths[0] - widths[2]
    head = [[para("<b>Question</b>", "msb"), para("<b>Scheme</b>", "msb"), para("<b>Marks</b>", "mscen")]]
    body = head + rows
    if total is not None:
        body.append([para("", "msc"), para("", "msc"), para(f"<b>({total} marks)</b>", "mscen")])
    tb = Table(body, colWidths=widths, repeatRows=1)
    tb.setStyle(TableStyle([("BOX", (0, 0), (-1, -1), 0.6, colors.black), ("LINEAFTER", (0, 0), (1, -1), 0.6, colors.black),
                            ("LINEBELOW", (0, 0), (-1, 0), 0.6, colors.black), ("VALIGN", (0, 0), (-1, -1), "TOP"),
                            ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#e6e6e6")),
                            ("TOPPADDING", (0, 0), (-1, -1), 2), ("BOTTOMPADDING", (0, 0), (-1, -1), 3)]))
    return tb


def question_ms_rows(n, q: Q):
    rows = []
    for lab, p in zip(q.labels(), q.parts):
        rows += part_ms_rows(n, lab, p)
    return rows


def build_ms(path, title, sub, questions, essays=None, footer="", sections=None):
    doc = Doc(path, footer or title)
    story = [para("MARK SCHEME", "h2"), para(title, "h1"), Spacer(1, 4), para(sub), Spacer(1, 10),
             para("<b>M</b> method mark · <b>A</b> accuracy mark (depends on the preceding M) · <b>B</b> mark independent of method · "
                  "<b>dM</b> method mark dependent on the previous M · <b>ft</b> follow through · <b>*</b> answer given in the question · "
                  "<b>awrt</b> answers which round to · <b>cso</b> correct solution only · <b>o.e.</b> or equivalent.", "small"), Spacer(1, 10)]
    heads = dict((i, h) for h, i in (sections or []))
    for i, q in enumerate(questions):
        if i in heads:
            story += [Spacer(1, 6), para(f"<b>{heads[i]}</b>", "h2"), Spacer(1, 6)]
        story += [ms_table(question_ms_rows(i + 1, q), q.marks), Spacer(1, 12)]
    doc.build(story)
