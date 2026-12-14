"""Static HTML site generator.  All interactivity (progress, quick checks, filters, exam timer, quick-fire, search,
paper builder) is in site/app.js; state lives in localStorage, so the site works from plain files with no server.
Maths is typeset in the browser by KaTeX (auto-render on \\( \\) and \\[ \\])."""
import html as H, json, re
from bank.topics import TOPICS, BY_SLUG, SECTIONS, PAPERS
from . import markup, figures
from .model import T, C, P, Q, M, Note
from .pdf import split_ms, ms_line

DL = {1: "Foundation", 2: "Core", 3: "Standard", 4: "Hard", 5: "Stretch"}
DG = {1: "grade E–D", 2: "grade C", 3: "grade B", 4: "grade A", 5: "grade A*"}
FAVICON = '<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 32 32%22%3E%3Crect width=%2232%22 height=%2232%22 rx=%227%22 fill=%22%233949ab%22/%3E%3Cg transform=%22translate(4 4)%22 fill=%22none%22 stroke=%22%23fff%22 stroke-width=%222.1%22 stroke-linecap=%22round%22 stroke-linejoin=%22round%22%3E%3Cpath d=%22M3.5 8.5C4.5 6.5 6 5.5 8 5.5h12.5%22/%3E%3Cpath d=%22M9 5.5c0 5-1 10-3 14%22/%3E%3Cpath d=%22M15.5 5.5v10.5c0 2 .8 3.2 2.6 3.2 1 0 1.8-.5 2.4-1.4%22/%3E%3C/g%3E%3C/svg%3E">'
LOGO = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3.5 8.5C4.5 6.5 6 5.5 8 5.5h12.5"/><path d="M9 5.5c0 5-1 10-3 14"/><path d="M15.5 5.5v10.5c0 2 .8 3.2 2.6 3.2 1 0 1.8-.5 2.4-1.4"/></svg>'  # subject icon, shared with the Stanley Studying Section hub
SERIES_ORDER = ["JUN25", "JUN24", "JUN23", "JUN22", "OCT21", "OCT20", "JUN19", "JUN18"]
PAPER_NAME = {"1": "Paper 1 (Pure 1)", "2": "Paper 2 (Pure 2)", "S": "Paper 3 Statistics", "M": "Paper 3 Mechanics"}
KATEX = ('<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.css">'
         '<script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.js"></script>'
         '<script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/contrib/auto-render.min.js"></script>')


def esc(s):
    return H.escape(s or "", quote=True)


def fmt(s):
    return markup.html(s)


def series_name(s):
    return {"JUN": "June ", "OCT": "October "}[s[:3]] + "20" + s[3:]


def diff(d, label=True):
    dots = "".join(f'<i class="{"on" if i <= d else ""}"></i>' for i in range(1, 6))
    return f'<span class="diff d{d}" title="Difficulty {d}/5 – {DL[d]} ({DG[d]})">{dots}' + (f" {DL[d]}" if label else "") + "</span>"


def ppills(papers):
    return "".join(f'<span class="ppill p{p}">P{p}</span>' for p in papers)


def page(title, body, depth=0, active="", hero="", extra_head=""):
    r = "../" * depth
    nav = [("index.html", "Topics", "topics"), ("notes.html", "Notes", "notes"), ("past.html", "Past papers", "past"), ("mocks.html", "Mock papers", "mocks"),
           ("builder.html", "Build a paper", "builder"), ("formulae.html", "Formulae", "formulae"), ("practice.html", "Quick-fire", "practice"),
           ("search.html", "Search", "search"), ("spec.html", "Specification", "spec")]
    links = "".join(f'<a href="{r}{u}" class="{"on" if k == active else ""}">{t}</a>' for u, t, k in nav)
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8">{FAVICON}<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)} · Edexcel A level Maths</title><link rel="stylesheet" href="{r}style.css">{KATEX}{extra_head}<script src="{r}app.js"></script><script src="{r}automark.js" data-subject="Edexcel A level Maths" defer></script><script src="/StanleyStudyingSection/account.js" defer></script></head>
<body><header class="top"><div class="wrap"><a class="brand" href="{r}index.html">{LOGO}<span>Edexcel Maths · 9MA0</span></a>
<nav class="main">{links}<button class="tbtn" id="themebtn" title="Light / dark">◐</button></nav></div></header>
{hero}<main><div class="wrap">{body}</div></main>
<footer><div class="wrap">Revision site for Pearson Edexcel A level Mathematics (9MA0). Practice questions, notes, mock papers and mark schemes on this
site are original, written to the Edexcel specification; they are not Pearson material. Real past papers, mark schemes and examiners' reports are
© Pearson Education Ltd and are linked for private revision; the originals are free at
<a href="https://qualifications.pearson.com/en/qualifications/edexcel-a-levels/mathematics-2017.coursematerials.html">qualifications.pearson.com</a>.
Difficulty ratings are estimates.</div></footer></body></html>"""


def hero(title, sub, crumbs=None, pills=""):
    cr = ('<div class="crumbs">' + " / ".join(f'<a href="{u}">{esc(t)}</a>' for u, t in crumbs) + "</div>") if crumbs else ""
    return f'<section class="hero small"><div class="wrap">{cr}<h1>{title}</h1><p>{sub}</p>{pills}</div></section>'


# ----------------------------------------------------------------------------- figures
def fig_html(f, r):
    if isinstance(f, T):
        head = "".join(f"<th>{fmt(h)}</th>" for h in f.header)
        rows = "".join("<tr>" + "".join(f'<td class="{"blank" if f.blank and not c else ""}">{fmt(c)}</td>' for c in row) + "</tr>" for row in f.rows)
        cap = f"<figcaption>{fmt(f.caption)}</figcaption>" if f.caption else ""
        return f'<figure><table class="dt"><tr>{head}</tr>{rows}</table>{cap}</figure>'
    rr = figures.render(f)
    cap = f"<figcaption>{fmt(f.caption)}</figcaption>" if f.caption else ""
    return f'<figure><span class="paperbg"><img src="{r}fig/{rr["svg"]}" width="{min(rr["w"], 560)}" alt="graph" loading="lazy"></span>{cap}</figure>'


def figs_html(figs, r):
    return "".join(fig_html(f, r) for f in figs)


# ----------------------------------------------------------------------------- bank questions
def part_label(lab, p):
    if not lab:
        return ""
    if p.sub and p.sub != "i":
        return f"({p.sub})"
    return f"({lab[0]})" + (f" ({p.sub})" if p.sub else "")


def part_html(p: P, r):
    mk = f'<span class="mk">({p.marks})</span>'
    out = f'<div>{mk}{fmt(p.text)}<span class="pd">{diff(p.d, False)}</span></div>' + figs_html(p.figs, r)
    if p.after:
        out += f"<div>{fmt(p.after)}</div>"
    return out


def parts_html(q: Q, r, n=1):
    out = ""
    for lab, p in zip(q.labels(), q.parts):
        cls = "part sub" if p.sub and p.sub != "i" else "part"
        out += f'<div class="{cls}"><div class="lab">{part_label(lab, p)}</div><div>{part_html(p, r)}</div></div>'
    return out


def ms_part(n, lab, p: P):
    pts, guide = split_ms(p.ms)
    rows = []
    qcell = f"{n}" + (f"({lab[0]})" + (f"({lab[2:-1]})" if "(" in lab else "") if lab else "")
    first = True
    if p.answer:
        rows.append(f'<tr><td class="ql">{qcell}</td><td><span class="ans">Answer: {fmt(p.answer)}</span></td><td class="mk"></td></tr>')
        first = False
    for s in pts:
        txt, code = ms_line(s)
        rows.append(f'<tr><td class="ql">{qcell if first else ""}</td><td><div class="pt"><span>{fmt(txt)}</span></div></td><td class="mk code">{esc(code)}</td></tr>')
        first = False
    rows.append(f'<tr class="ptot"><td></td><td></td><td class="mk">({p.marks})</td></tr>')
    if guide:
        rows.append('<tr class="gd"><td></td><td colspan="2" class="guide">' + "".join(f"<div>{fmt(g)}</div>" for g in guide) + "</td></tr>")
    return "".join(rows)


def ms_html(q: Q, n=1):
    rows = "".join(ms_part(n, lab, p) for lab, p in zip(q.labels(), q.parts))
    return (f'<details class="ms"><summary>Mark scheme</summary><table class="mst"><tr><th>Question</th><th>Scheme (click a line to tick it)</th>'
            f'<th>Marks</th></tr>{rows}<tr><td></td><td><b>Total</b></td><td class="mk">{q.marks}</td></tr></table></details>')


def qtypes(q: Q):
    ty = {"structured"}
    if any(re.search(r"\b(show that|prove)\b", p.text, re.I) for p in q.parts):
        ty.add("proof")
    if not q.calc:
        ty.add("nocalc")
    return " ".join(sorted(ty))


def question_html(q: Q, label, r, n=None, exam=False, link=True):
    topics = [q.topic] + q.also
    tags = "".join(f'<a class="tagt" href="{r}topic/{t}.html">{BY_SLUG[t]["code"]} {esc(BY_SLUG[t]["name"])}</a>' for t in topics) if link else ""
    st = ('<span class="stbtns"><button data-v="1" title="Needs more work">Needs work</button><button data-v="2" title="I can do this">Secure</button></span>'
          if not exam else "")
    title = f" – {esc(q.title)}" if q.title else ""
    calc = ('<div class="nocalc"><b>In this question you must show all stages of your working.</b><br>Solutions relying entirely on calculator technology '
            'are not acceptable.</div>') if not q.calc else ""
    intro = f"<div>{fmt(q.intro)}</div>" if q.intro else ""
    num = n or 1
    markin = f'<div class="markin">Marks awarded <input type="number" min="0" max="{q.marks}" data-q="{esc(q.id)}"> / {q.marks}</div>' if exam else ""
    return (f'<article class="q" id="{esc(q.id)}" data-id="{esc(q.id)}" data-d="{q.d}" data-ty="{qtypes(q)}">'
            f'<div class="qh"><div><span class="num">{label}{title}</span> <span class="meta">{q.marks} marks · {esc(q.id)}</span></div>'
            f'<div class="right">{diff(q.d)}{st}</div></div>{tags and f"<div>{tags}</div>"}{calc}{intro}{figs_html(q.figs, r)}'
            f'{parts_html(q, r, num)}<div class="qtot">(Total for Question {num} is {q.marks} mark{"s" if q.marks != 1 else ""})</div>{ms_html(q, num)}{markin}</article>')


def mcq_html(m: M, label, r):
    opts = "".join(f'<button class="opt" data-l="{L}"><b>{L}</b><span>{fmt(o)}</span></button>' for L, o in zip("ABCD", m.options))
    return (f'<article class="q mcq" id="{esc(m.id)}" data-id="{esc(m.id)}" data-d="{m.d}" data-ans="{m.answer}" data-ty="mcq">'
            f'<div class="qh"><div><span class="num">{label}</span> <span class="meta">quick check · {esc(m.id)}</span></div>'
            f'<div class="right">{diff(m.d)}<span class="stbtns"><button data-v="1">Needs work</button><button data-v="2">Secure</button></span></div></div>'
            f'<div>{fmt(m.stem)}</div>{figs_html(m.figs, r)}<div class="opts">{opts}</div><div class="fb"><b>Answer: {m.answer}.</b> {fmt(m.why)}</div></article>')


# ----------------------------------------------------------------------------- real Edexcel questions
def _doc(r, n):
    """Link to an official PDF: copied ones live in official/, old-specification ones link to their source."""
    return n if str(n).startswith("http") else f"{r}official/{n}"


def past_label(it):
    if it.get("legacy"):
        return it["legacy"]
    return f"{series_name(it['series'])} · {PAPER_NAME[it['paper']]} · Question {it['q']}"


def past_html(it, r, show_topics=True):
    tags = "".join(f'<a class="tagt" href="{r}topic/{t}.html">{BY_SLUG[t]["code"]} {esc(BY_SLUG[t]["name"])}</a>' for t in it["topics"]) if show_topics else ""
    parts = ""
    pt = [(s["part"], s.get("topic")) for s in it["subs"] if s.get("part")]
    if pt and show_topics:
        parts = '<div class="partlist">' + " · ".join(f"({p}) {BY_SLUG[t]['code'] if t else '–'}" for p, t in pt) + "</div>"
    ms_link = f'<a class="btn ghost sm" href="{_doc(r, it["ms"])}#page={it.get("ms_page") or 1}" target="_blank">MS PDF p.{it.get("ms_page") or 1}</a>' if it.get("ms") else ""
    er_link = f'<a class="btn ghost sm" href="{r}official/{it["er"]}" target="_blank">Examiners\' report</a>' if it.get("er") else ""
    msb = '<button class="btn sm showms-btn">Mark scheme</button>' if it.get("ms_img") else ""
    msimg = f'<div class="msimg crop"><img data-src="{r}past/{it["ms_img"]}" alt="mark scheme"></div>' if it.get("ms_img") else ""
    img = f'<div class="crop"><img src="{r}past/{it["img"]}" alt="{esc(past_label(it))}" loading="lazy"></div>' if it.get("img") else ""
    return (f'<article class="q past" id="{esc(it["id"])}" data-id="{esc(it["id"])}" data-d="{it["diff"]}" data-ty="past">'
            f'<div class="qh"><div><span class="num">{esc(past_label(it))}</span> <span class="meta">{it["marks"]} marks</span></div>'
            f'<div class="right">{diff(it["diff"])}<span class="stbtns"><button data-v="1">Needs work</button><button data-v="2">Secure</button></span></div></div>'
            f'{tags and f"<div>{tags}</div>"}{parts}{img}<div class="acts">{msb}'
            f'<a class="btn ghost sm" href="{_doc(r, it["qp"])}#page={it["page"]}" target="_blank">Question paper p.{it["page"]}</a>{ms_link}{er_link}</div>{msimg}</article>')


# ----------------------------------------------------------------------------- shared bits
def filters(scope, types=True):
    ds = "".join(f'<label><input type="checkbox" name="d" value="{d}" checked>{diff(d, False)} {DL[d]}</label>' for d in range(1, 6))
    ty = ('<select name="ty"><option value="">All types</option><option value="proof">Show that / prove</option>'
          '<option value="nocalc">No calculator technology</option></select>') if types else ""
    return (f'<div class="filters" data-scope="{scope}"><div class="grp"><b>Difficulty</b>{ds}</div><div class="grp">{ty}'
            '<select name="st"><option value="">Any status</option><option value="0">Not tried</option><option value="1">Needs work</option><option value="2">Secure</option></select>'
            '<input type="search" placeholder="Filter by keyword"> <span class="count muted small"></span></div></div>')


def notes_html(n: Note):
    if not n:
        return '<p class="muted">Notes for this topic are being written.</p>'
    out = '<div class="notes">'
    for head, bullets in n.sections:
        out += f"<h3>{fmt(head)}</h3><ul>" + "".join(f"<li>{fmt(b)}</li>" for b in bullets) + "</ul>"
    if n.keys:
        out += '<h3>Key results</h3><div class="keys">' + "".join(f"<div><b>{fmt(k)}</b>{fmt(v)}</div>" for k, v in n.keys) + "</div>"
    for qtext, steps in n.examples:
        out += (f'<div class="worked"><div class="wq"><b>Worked example.</b> {fmt(qtext)}</div><details><summary>Solution</summary><ol>'
                + "".join(f"<li>{fmt(s)}</li>" for s in steps) + "</ol></details></div>")
    if n.mistakes:
        out += '<div class="mist"><b>Where marks are lost</b><ul>' + "".join(f"<li>{fmt(x)}</li>" for x in n.mistakes) + "</ul></div>"
    return out + "</div>"


# ----------------------------------------------------------------------------- pages
def topic_page(t, qs, ms, past, note, pdfs, essays=None):
    r = "../"
    pills = f'<span class="pill">{t["group"]}</span>' + "".join(f'<span class="pill">Paper {p}</span>' for p in t["papers"])
    hero_ = hero(f'{t["code"]} {esc(t["name"])}', esc(t["section"]), [(r + "index.html", "Topics")], pills)
    ids = [q.id for q in qs] + [m.id for m in ms] + [it["id"] for it in past]
    spec = f'<div class="card mod mod-{t["module"]}"><b>What the specification requires</b><p style="margin:6px 0 0">{fmt(t["summary"])}</p></div>'
    dl = ('<p class="small" style="margin-top:12px">Printable: ' + " · ".join(f'<a href="{r}{u}">{esc(nm)}</a>' for nm, u in pdfs) + " · " if pdfs else '<p class="small" style="margin-top:12px">')
    dl += f'<a href="{r}practice.html?topic={t["slug"]}">Quick-fire this topic</a> · <a href="{r}builder.html#t={t["slug"]}&n=50&s=0.5&d=1-5&x=100&seed=1">Build a 50-mark paper on it</a></p>'
    prog = f'<div data-ids="{" ".join(ids)}" style="margin-top:8px"><span class="prog small muted"></span><div class="bar"><i></i></div></div>'
    tabs = (f'<div class="tabs"><button data-p="tn" class="on">Notes</button><button data-p="tq">Practice questions<span class="n">{len(qs)}</span></button>'
            f'<button data-p="tm">Quick checks<span class="n">{len(ms)}</span></button>'
            f'<button data-p="tp">Real Edexcel questions<span class="n">{len(past)}</span></button></div>')
    p1 = filters("tq") + "".join(question_html(q, f"Question {i}", r, n=i) for i, q in enumerate(qs, 1)) if qs else '<p class="muted">No practice questions yet.</p>'
    p2 = filters("tm", types=False) + "".join(mcq_html(m, f"Check {i}", r) for i, m in enumerate(ms, 1)) if ms else '<p class="muted">No quick checks yet.</p>'
    p3 = (filters("tp", types=False) + '<p class="small muted">Every Edexcel 9MA0 question with a part on this topic (June 2018 to June 2025), newest first. '
          'The line under the tags shows which topic each lettered part tests. Difficulty comes from the question\'s place in the paper, its marks and '
          'what the examiners\' report says about how candidates did.</p>' + "".join(past_html(it, r) for it in past)) if past else '<p class="muted">No Edexcel question in the papers indexed has its main focus here.</p>'
    body = (spec + dl + prog + tabs + f'<div class="panel on" id="tn">{notes_html(note)}</div><div class="panel" id="tq">{p1}</div>'
            f'<div class="panel" id="tm">{p2}</div><div class="panel" id="tp">{p3}</div>')
    return page(f'{t["code"]} {t["name"]}', body, 1, "topics", hero_)


def index_page(counts, per_topic):
    hero_ = ('<section class="hero"><div class="wrap"><h1>Edexcel A level Maths</h1>'
             '<p>Every topic of the 9MA0 specification – Pure, Statistics and Mechanics – with revision notes, worked examples, original practice '
             'questions with Edexcel-style mark schemes, every real Edexcel question sorted by topic with its mark scheme, and full mock papers built to the '
             'structure of Papers 1, 2 and 3. Every question carries a 1–5 difficulty rating.</p>'
             f'<span class="pill">{counts["q"]} practice questions</span><span class="pill">{counts["m"]} quick checks</span>'
             f'<span class="pill">{counts["past"]} real Edexcel questions</span>' + (f'<span class="pill">{counts["old"]} old-spec questions</span>' if counts.get("old") else '') + f'<span class="pill">{counts["mocks"]} mock papers</span></div></section>')
    cards = []
    for p, info in PAPERS.items():
        cards.append(f'<div class="card"><span class="ppill p{p}">Paper {p}</span><h3 style="margin-top:6px">{info["code"]} · {esc(info["long"])}</h3>'
                     f'<p>{info["marks"]} marks · {info["time"]}<br><span class="small">{esc(info["layout"])}</span></p><a class="btn sm" href="mocks.html#p{p}">Mock papers</a> '
                     f'<a class="btn ghost sm" href="past.html#p{p}">Past papers</a></div>')
    body = f'<div class="grid g3">{"".join(cards)}</div>'
    body += ('<div class="note" style="margin-top:16px"><b>Difficulty ratings</b>: ' + " · ".join(f"{diff(d)} ≈ {DG[d]}" for d in range(1, 6)) +
             '. Practice questions are rated part by part when written; real Edexcel questions are rated from their place in the paper and the examiners\' reports.</div>')
    group = None
    for sec in SECTIONS:
        if sec["group"] != group:
            group = sec["group"]
            body += f'<h2 class="sec">{group}{" – Papers 1 and 2" if group == "Pure" else " – Paper 3 Section " + ("A" if group == "Statistics" else "B")}</h2>'
        ts = [t for t in TOPICS if t["module"] == sec["n"]]
        rows = []
        for t in ts:
            c = per_topic[t["slug"]]
            rows.append(f'<a class="trow mod-{sec["n"]}" href="topic/{t["slug"]}.html" data-ids="{" ".join(c["ids"])}"><span class="code">{t["code"]}</span>'
                        f'<div style="flex:1"><div class="nm">{esc(t["name"])}</div><div class="meta">{c["q"]} questions · {c["m"]} checks · {c["past"]} Edexcel'
                        f'{" · notes" if c["notes"] else ""} <span class="prog"></span></div><div class="bar"><i></i></div></div></a>')
        body += (f'<div class="modhead mod-{sec["n"]}"><span class="tag">{esc(sec["short"])}</span><h2>{esc(sec["name"])}</h2>'
                 f'<span class="pp">{ppills(sec["papers"])}</span></div><div class="tlist">{"".join(rows)}</div>')
    return page("Topics", body, 0, "topics", hero_)


def past_page(counts_series, files):
    hero_ = hero("Real Edexcel past papers", "Every public 9MA0 A level paper from June 2018 to June 2025, with mark schemes and examiners' reports. "
                 "Open a paper question by question to see each question's topics, difficulty and mark scheme.")
    body = ""
    rows_for = {1: [("01", "1")], 2: [("02", "2")], 3: [("31", "S"), ("32", "M"), ("03", None)]}
    for p in (1, 2, 3):
        rows = []
        for s in SERIES_ORDER:
            for src, code in rows_for[p]:
                fs = files.get((src, s), {})
                if not fs:
                    continue
                links = " · ".join(f'<a href="official/{fs[k]}" target="_blank">{n}</a>' for k, n in (("QP", "Question paper"), ("MS", "Mark scheme"), ("ER", "Examiners' report")) if k in fs)
                if code:
                    n = counts_series.get((code, s), 0)
                    browse = f'<a href="paper/{code}-{s}.html">By question ({n} questions)</a>'
                    name = {"01": "", "02": "", "31": "Statistics (9MA0/31)", "32": "Mechanics (9MA0/32)"}[src]
                else:
                    browse = (f'<a href="paper/S-{s}.html">Section A by question ({counts_series.get(("S", s), 0)})</a><br>'
                              f'<a href="paper/M-{s}.html">Section B by question ({counts_series.get(("M", s), 0)})</a>')
                    name = "Statistics and Mechanics (9MA0/03)"
                rows.append(f'<tr><td><b>{series_name(s)}</b>{"<br><span class=small>" + name + "</span>" if name else ""}</td><td>{links}</td><td>{browse}</td></tr>')
        body += (f'<h2 class="sec" id="p{p}"><span class="ppill p{p}">Paper {p}</span> {PAPERS[p]["code"]} · {esc(PAPERS[p]["long"])}</h2>'
                 f'<table class="list"><tr><th>Series</th><th>Documents</th><th>Browse</th></tr>{"".join(rows)}</table>')
    body += ('<p class="note" style="margin-top:18px">The summer 2020 and 2021 exams were cancelled; their autumn replacements were sat in October 2020 and '
             'October 2021. In June 2018 Paper 3 was one 100-mark booklet; since 2019 it has been two 50-mark booklets, 9MA0/31 (Statistics) and 9MA0/32 '
             '(Mechanics). The June 2019 Statistics and Mechanics papers are scans, so their questions are shown as images without their working space removed. '
             'June 2026 papers are not yet public. The formulae booklet: <a href="official/EDX-9MA0-FORMULAE.pdf" target="_blank">Mathematical Formulae and Statistical Tables</a>.</p>')
    return page("Past papers", body, 0, "past", hero_)


def paper_page(items, code, s):
    r = "../"
    title = f"{series_name(s)} · {PAPER_NAME[code]}"
    hero_ = hero(title, "Question by question, with topics, difficulty and mark schemes.", [(r + "past.html", "Past papers")])
    tot = sum(it["marks"] for it in items)
    body = f'<p class="muted">{len(items)} questions · {tot} marks</p>' + filters("pp", False) + '<div id="pp">' + "".join(past_html(it, r) for it in items) + "</div>"
    return page(title, body, 1, "past", hero_)


def mocks_page(mocks):
    hero_ = hero("Mock papers", "Full practice papers built to the 9MA0 structure. Papers 1 and 2: 100 marks of Pure in 2 hours, questions rising in difficulty. "
                 "Paper 3: Section A Statistics (50 marks) and Section B Mechanics (50 marks), 2 hours.")
    body = ""
    for p in (1, 2, 3):
        rows = []
        for mk in [m for m in mocks if m["paper"] == p]:
            rows.append(f'<tr><td><b>Set {mk["n"]:02d}</b></td><td><a href="mock/{mk["id"]}.html">Sit online</a></td>'
                        f'<td><a href="pdf/mock/{mk["id"]}-QP.pdf">Question paper</a> · <a href="pdf/mock/{mk["id"]}-MS.pdf">Mark scheme</a></td>'
                        f'<td>{diff(mk["d"])}</td><td class="small muted">{len(mk["questions"])} questions · {mk["marks"]} marks</td>'
                        f'<td class="small" data-score="{mk["id"]}"></td></tr>')
        if not rows:
            rows = ['<tr><td colspan="6" class="muted">The question bank cannot fill this paper yet.</td></tr>']
        body += (f'<h2 class="sec" id="p{p}"><span class="ppill p{p}">Paper {p}</span> {PAPERS[p]["code"]} · {esc(PAPERS[p]["long"])}</h2>'
                 f'<table class="list"><tr><th>Set</th><th>Online</th><th>PDF</th><th>Difficulty</th><th>Contents</th><th>Your score</th></tr>{"".join(rows)}</table>')
    body += """<script>document.addEventListener('DOMContentLoaded',()=>document.querySelectorAll('[data-score]').forEach(td=>{const s=LS.get('score:'+td.dataset.score,null);if(s!==null)td.textContent=s+' marks'}))</script>"""
    return page("Mock papers", body, 0, "mocks", hero_)


def mock_page(mk):
    r = "../"
    p = mk["paper"]
    info = PAPERS[p]
    hero_ = hero(f'Paper {p} · Set {mk["n"]:02d}', f'{info["code"]} · {esc(info["long"])} · {info["marks"]} marks · {info["time"]}', [(r + "mocks.html", "Mock papers")])
    bar = (f'<div class="timer"><span class="clock" id="clock"></span><span><button class="btn sm" id="go">Start</button> '
           f'<button class="btn ghost sm" id="reset">Reset</button></span><span class="score" id="score"></span>'
           f'<span><a class="btn ghost sm" href="{r}pdf/mock/{mk["id"]}-QP.pdf">PDF</a> <a class="btn ghost sm" href="{r}pdf/mock/{mk["id"]}-MS.pdf">MS PDF</a></span></div>'
           '<p style="display:none"><button id="revealmcq"></button></p>')
    body = bar + ('<p class="muted" style="text-align:center;margin-top:14px">Answer all questions. You need the formulae booklet and a calculator. '
                  'Open each mark scheme when you finish and enter your marks.</p>')
    heads = dict((i, h) for h, i in mk.get("sections", []))
    for i, q in enumerate(mk["questions"]):
        if i in heads:
            body += f'<p class="sechead">{esc(heads[i])}</p>'
        body += question_html(q, f"Question {i + 1}", r, n=i + 1, exam=True)
    body += f'<p class="sechead">TOTAL FOR PAPER IS {info["marks"]} MARKS</p>'
    return page(f'Paper {p} Set {mk["n"]:02d}', f'<div class="exam" data-id="{mk["id"]}" data-secs="{info["minutes"] * 60}" data-total="{info["marks"]}">{body}</div>',
                1, "mocks", hero_)


def spec_page(per_topic):
    hero_ = hero("Specification", 'Pearson Edexcel A level Mathematics (9MA0), Issue 4. <a style="color:#fff" href="official/EDX-9MA0-SPEC.pdf" target="_blank">Open the full specification (PDF)</a>.')
    body = ('<div class="grid g3">' + "".join(
        f'<div class="card"><span class="ppill p{p}">Paper {p}</span><h3 style="margin-top:6px">{info["code"]} · {esc(info["long"])}</h3><p>{info["marks"]} marks · '
        f'{info["time"]} · 33⅓% of the A level<br><span class="small">{esc(info["layout"])}</span></p></div>' for p, info in PAPERS.items()) + "</div>")
    body += ('<p class="note" style="margin-top:14px">Assessment objectives across the A level: AO1 use and apply standard techniques 50%; AO2 reason, interpret '
             'and communicate mathematically 25%; AO3 solve problems within mathematics and in other contexts 25%. All papers allow a calculator; the formulae '
             'booklet is provided. Paper 3 questions may use the large data set and may need Pure content.</p>')
    for sec in SECTIONS:
        rows = "".join(f'<tr><td><a href="topic/{t["slug"]}.html">{t["code"]}</a></td><td><b>{esc(t["name"])}</b><div class="small muted">{fmt(t["summary"])}</div></td>'
                       f'<td class="small">{per_topic[t["slug"]]["q"]} Q · {per_topic[t["slug"]]["m"]} checks · {per_topic[t["slug"]]["past"]} Edexcel</td></tr>'
                       for t in TOPICS if t["module"] == sec["n"])
        body += (f'<div class="modhead mod-{sec["n"]}"><span class="tag">{esc(sec["short"])}</span><h2>{esc(sec["name"])}</h2><span class="pp">{ppills(sec["papers"])}</span></div>'
                 f'<table class="list">{rows}</table>')
    return page("Specification", body, 0, "spec", hero_)


def formulae_page(groups):
    hero_ = hero("Formulae", 'What the formulae booklet gives you, and what you must learn. In the exam you have <a style="color:#fff" href="official/EDX-9MA0-FORMULAE.pdf" '
                 'target="_blank">Mathematical Formulae and Statistical Tables</a> (open it here).')
    body = ""
    for title, intro, rows in groups:
        body += f'<h2 class="sec">{esc(title)}</h2><p class="muted">{fmt(intro)}</p><table class="list frm">'
        body += "".join(f'<tr><td><b>{fmt(a)}</b></td><td>{fmt(b)}</td><td class="small muted">{fmt(c)}</td></tr>' for a, b, c in rows) + "</table>"
    return page("Formulae", body, 0, "formulae", hero_)


def practice_page():
    hero_ = hero("Quick-fire practice", "One random question at a time from the whole bank – practice questions, quick checks and real Edexcel questions. "
                 "Questions you mark <i>Needs work</i> come up three times as often; secure ones rarely. Keys: N or space for the next question.")
    topts = "".join(f'<option value="{t["slug"]}">{t["code"]} {esc(t["name"])}</option>' for t in TOPICS)
    body = (f'<div class="filters"><select id="fpaper"><option value="">All papers</option><option value="1">Paper 1</option><option value="2">Paper 2</option><option value="3">Paper 3</option></select>'
            f'<select id="ftopic"><option value="">All topics</option>{topts}</select><select id="fsrc"><option value="">All sources</option><option value="q">Practice questions</option>'
            f'<option value="m">Quick checks</option><option value="past">Real Edexcel questions</option></select><select id="fdiff"><option value="">Any difficulty</option>'
            + "".join(f'<option value="{d}">{d} – {DL[d]}</option>' for d in range(1, 6)) +
            '</select><button class="btn sm" id="qfnext">Next question</button><span class="muted small" id="qfn"></span></div><div id="qf"></div>')
    return page("Quick-fire", body, 0, "practice", hero_, '<script src="data.js"></script>')


def search_page():
    hero_ = hero("Search", "Search every practice question, quick check and real Edexcel question by words in the question.")
    body = '<input type="search" id="srch" placeholder="e.g. Newton-Raphson, partial fractions, critical region, ladder, projectile" style="width:100%;font-size:1.1rem"><div id="res" style="display:grid;gap:8px;margin-top:12px"></div>'
    return page("Search", body, 0, "search", hero_, '<script src="data.js"></script>')


def builder_page(per_topic):
    hero_ = hero("Build your own paper", "Pick any topics – a whole area such as Integration, or single topics from anywhere – choose how many marks, "
                 "and get a paper that adds up exactly. Section A uses real Edexcel questions; Section B uses questions written for this site. "
                 "Every paper has a link, so you can come back to the same one or share it.")
    secs = ""
    for sec in SECTIONS:
        ts = [t for t in TOPICS if t["module"] == sec["n"]]
        rows = "".join(f'<label class="bt"><input type="checkbox" name="t" value="{t["slug"]}"><span class="code">{t["code"]}</span> {esc(t["name"])}'
                       f'<span class="muted small"> · {per_topic[t["slug"]]["past"]} Edexcel · {per_topic[t["slug"]]["q"]} ours</span></label>' for t in ts)
        secs += (f'<details class="bsec mod-{sec["n"]}"><summary><label onclick="event.stopPropagation()"><input type="checkbox" class="secall" data-sec="{sec["n"]}">'
                 f' <b>{esc(sec["name"])}</b></label> <span class="muted small">({len(ts)} topics · {ppills(sec["papers"])})</span></summary>'
                 f'<div class="btopics" data-sec="{sec["n"]}">{rows}</div></details>')
    form = f"""<div class="card builder" id="bform">
<h3>1. Topics</h3><p class="small muted">Tick an area to take all of it, or open it to choose single topics. You can mix Pure, Statistics and Mechanics.</p>
<div class="bsecs">{secs}</div>
<div class="small" id="bsel" style="margin-top:6px"></div>
<h3 style="margin-top:16px">2. Size and mix</h3>
<div class="brow"><label>Total marks <input type="number" id="btotal" min="5" max="250" value="60"></label>
<label>Split <select id="bsplit"><option value="0.5">Half real Edexcel, half generated</option><option value="0.67">Two thirds real Edexcel</option>
<option value="0.33">One third real Edexcel</option><option value="1">Real Edexcel questions only</option><option value="0">Generated questions only</option></select></label>
<span class="small muted" id="bsplitout"></span></div>
<div class="brow"><label>Difficulty from <select id="bdmin">{"".join(f'<option value="{d}">{d} – {DL[d]}</option>' for d in range(1, 6))}</select></label>
<label>to <select id="bdmax">{"".join(f'<option value="{d}"{" selected" if d == 5 else ""}>{d} – {DL[d]}</option>' for d in range(1, 6))}</select></label></div>
<div class="brow"><label><input type="checkbox" id="bstrict" checked> Real questions must be mostly on my topics (at least half their marks)</label></div>
<div class="brow"><label>Old-specification questions <select id="bold"><option value="1">Current papers first, old ones fill the gaps</option><option value="2">Mix old and current papers freely</option><option value="0">Leave old-specification questions out</option><option value="3">Old-specification questions only</option></select></label></div>
<div class="brow"><label><input type="checkbox" id="bsecure"> Leave out questions I have marked <i>Secure</i></label>
<label><input type="checkbox" id="bfresh"> Prefer questions I have not tried yet</label></div>
<div class="brow"><button class="btn" id="bgo">Build my paper</button><span class="small muted" id="bpool"></span></div>
</div>
<div id="bpaper"></div>"""
    return page("Build a paper", form, 0, "builder", hero_, '<script src="data.js"></script>')


def data_js(items):
    return "window.QDATA=" + json.dumps({"items": items}, ensure_ascii=False, separators=(",", ":")) + ";"


# ----------------------------------------------------------------------------- notes section
def notes_index_page(notes):
    """Top-level Notes section: every topic that has notes, grouped under the specification's own headings."""
    hero_ = hero("Revision notes", "Exam-focused notes for every topic in the specification: the content you need, how to word it for the marks, "
                 "key terms, worked examples and where marks are lost.", None, f'<span class="pill">{len(notes)} topics</span>')
    body, cur = "", None
    for t in TOPICS:
        n = notes.get(t["slug"])
        if not n:
            continue
        if t["section"] != cur:
            if cur is not None:
                body += "</div>"
            cur = t["section"]
            body += f'<h2 class="nsec">{esc(cur)}</h2><div class="notes-grid">'
        heads = [h for h, _ in n.sections]
        extra = len(n.examples) if hasattr(n, "examples") else 0
        meta = f'{len(heads)} sections' + (f' · {extra} worked example{"s" if extra != 1 else ""}' if extra else "") + (f' · {len(n.keys)} key terms' if n.keys else "")
        body += f'<a class="ncard" href="notes/{t["slug"]}.html"><b>{esc(t["code"])} {esc(t["name"])}</b><span>{meta}</span></a>'
    if cur is not None:
        body += "</div>"
    return page("Revision notes", body, 0, "notes", hero_)


def notes_topic_page(t, note):
    r = "../"
    hero_ = hero(f'{esc(t["code"])} {esc(t["name"])}', "Revision notes · " + esc(t["section"]), [(r + "index.html", "Topics"), (r + "notes.html", "Notes")])
    toc = '<div class="ntoc"><b>Contents:</b> ' + " ".join(f'<a href="#n{i}">{fmt(h)}</a>' for i, (h, _) in enumerate(note.sections, 1)) + "</div>"
    html_ = notes_html(note)
    i = [0]
    def anchor(m):
        i[0] += 1
        return f'<h3 id="n{i[0]}">' if i[0] <= len(note.sections) else m.group(0)
    html_ = re.sub(r"<h3>", anchor, html_)
    links = (f'<p class="small nlinks"><a href="{r}topic/{t["slug"]}.html">Practice questions on this topic</a> · '
             f'<a href="{r}practice.html?topic={t["slug"]}">Quick-fire this topic</a></p>')
    return page(f'Notes: {t["name"]}', links + toc + html_, 1, "notes", hero_)
