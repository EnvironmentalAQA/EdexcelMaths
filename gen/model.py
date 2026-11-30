"""Data model for the Edexcel A level Mathematics (9MA0) question bank.

Text markup (gen/markup.py): maths goes in $...$ (inline) or $$...$$ (display), in the LaTeX subset that both KaTeX
and matplotlib mathtext accept (write \\leq and \\geq, not \\le/\\ge; no matrices, so column vectors are
\\binom{a}{b}; no \\displaystyle; \\mathrm instead of \\text).  Outside maths: <b>, <i>, <br>.

Difficulty d: 1 Foundation (E-D) · 2 Core (C) · 3 Standard (B) · 4 Hard (A) · 5 Stretch (A*).

Mark schemes (P.ms) follow Edexcel's layout: one line per mark, each starting with its code
    "M1: ..."  method mark        "A1: ..."  accuracy (needs the M before it)   "B1: ..."  independent mark
    "dM1: ..." dependent method   "A1ft: ..." follow-through   "B2: ..." two marks   "A1*: ..." given answer reached
The codes of a part must add up to its marks (checked by build.py).  Lines starting "Note:", "Alt:", "Accept",
"Condone", "Isw" or "SC" are guidance and earn nothing themselves.
"""
from dataclasses import dataclass, field
from typing import List, Optional, Tuple, Union
import re


@dataclass
class T:
    """Table.  blank=True: a table the candidate completes ('' cells are left blank)."""
    header: List[str]
    rows: List[List[str]]
    caption: str = ""
    blank: bool = False
    widths: Optional[List[float]] = None


@dataclass
class C:
    """Graph.  series: {label: [(x, y), ...]}.  style 'line' joins points, 'curve' a smooth curve, 'points' crosses,
    'bars' a bar chart, 'blank' empty axes, 'sketch' plain axes through the origin (no grid) for curve sketches."""
    x_label: str
    y_label: str
    series: dict
    style: str = "line"
    caption: str = ""
    xlim: Optional[Tuple[float, float]] = None
    ylim: Optional[Tuple[float, float]] = None
    size: Tuple[float, float] = (6.0, 3.8)
    logy: bool = False
    labels: List[Tuple[float, float, str]] = field(default_factory=list)   # (x, y, text) annotations


Figure = Union[T, C]
CODE = re.compile(r"^(d?[MAB])(\d)(ft|\*)?\s*:")
GUIDE = re.compile(r"^(Note|Notes|Alt|Accept|Condone|Isw|SC|Allow|Ignore|Do not|Award|Special case)\b", re.I)


def code_marks(line):
    m = CODE.match(line)
    return int(m.group(2)) if m else 0


@dataclass
class P:
    """One part, printed "(a)".  ms: marking lines with Edexcel codes (see module doc).  answer: the final answer
    (shown first in the mark scheme).  lines: answer-space lines in the PDF (default from the marks)."""
    text: str
    marks: int
    ms: List[str] = field(default_factory=list)
    d: int = 3
    answer: str = ""
    lines: Optional[int] = None
    figs: List[Figure] = field(default_factory=list)
    after: str = ""
    draw: int = 0                 # space (in lines) to sketch a graph or diagram
    sub: str = ""                 # "i"/"ii" for a roman sub-part under the previous letter

    @property
    def coded(self):
        return sum(code_marks(x) for x in self.ms)


@dataclass
class Q:
    id: str
    topic: str                    # main topic slug (bank/topics.py)
    parts: List[P]
    intro: str = ""
    figs: List[Figure] = field(default_factory=list)
    also: List[str] = field(default_factory=list)     # other topics it draws on
    title: str = ""
    calc: bool = True             # False: "solutions relying on calculator technology are not acceptable"

    @property
    def marks(self):
        return sum(p.marks for p in self.parts)

    @property
    def ext_marks(self):
        return 0

    @property
    def kind(self):
        return ""

    @property
    def passage(self):
        return []

    @property
    def d(self):
        tot = self.marks or 1
        return max(1, min(5, round(sum(p.d * p.marks for p in self.parts) / tot + 0.01)))

    def labels(self):
        """Part labels in Edexcel style: a, b, b(i), b(ii) ... (a single-part question has no label)."""
        if len(self.parts) == 1:
            return [""]
        out, letter = [], 96
        for p in self.parts:
            if p.sub and p.sub != "i":
                out.append(f"{chr(letter)}({p.sub})")
            else:
                letter += 1
                out.append(f"{chr(letter)}" + (f"({p.sub})" if p.sub else ""))
        return out


@dataclass
class M:
    """A one-mark multiple-choice quick check (topic pages and quick-fire)."""
    id: str
    topic: str
    stem: str
    options: List[str]
    answer: str = "A"
    d: int = 2
    why: str = ""
    figs: List[Figure] = field(default_factory=list)
    marks = 1


@dataclass
class Essay:          # kept so the shared site code imports cleanly; maths has no essays
    id: str
    title: str
    topics: List[str]
    points: List[str] = field(default_factory=list)
    source: str = "practice"


@dataclass
class Note:
    """Revision notes for one topic: sections of (heading, [bullet, ...]); `keys` = key results/formulae;
    `mistakes` = where marks are lost; `examples` = worked examples (question, [steps])."""
    topic: str
    sections: List[Tuple[str, List[str]]]
    keys: List[Tuple[str, str]] = field(default_factory=list)
    mistakes: List[str] = field(default_factory=list)
    examples: List[Tuple[str, List[str]]] = field(default_factory=list)
