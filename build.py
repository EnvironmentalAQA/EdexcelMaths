"""Build the whole site.

    python build.py                 # everything (12 mock papers per paper by default)
    python build.py --no-pdf        # HTML only (fast)
    python build.py --mocks 20      # more mock papers

Inputs: bank/*.py (QUESTIONS, MCQS, NOTES, FORMULAE), bank/topics.py, data/past.json + past/img + past/pdfdata
(tools/past.py --crops --pdfdata), official-papers/ (tools/fetch_edexcel.py).
Output: site/  (never edit by hand)."""
import copy
import argparse, importlib, json, os, pkgutil, re, shutil, sys
from collections import Counter, defaultdict

ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ROOT)
sys.stdout.reconfigure(encoding="utf-8")
import bank
from bank.topics import TOPICS, BY_SLUG, PAPERS
from gen import legacy, site, pdf, mocks, pastidx, markup
from gen.model import Q, M, P, Note, CODE, GUIDE, code_marks

SITE = os.path.join(ROOT, "site")
OFFICIAL = os.path.join(ROOT, "official-papers")


def load_bank():
    qs, ms, notes, formulae = [], [], {}, []
    for m in pkgutil.iter_modules(bank.__path__):
        if m.name in ("topics", "past_overrides"):
            continue
        mod = importlib.import_module(f"bank.{m.name}")
        qs += getattr(mod, "QUESTIONS", [])
        ms += getattr(mod, "MCQS", [])
        formulae += getattr(mod, "FORMULAE", [])
        for n in getattr(mod, "NOTES", []):
            if n.topic in notes:
                old = notes[n.topic]
                old.sections += n.sections
                old.keys += n.keys
                old.mistakes += n.mistakes
                old.examples += n.examples
            else:
                notes[n.topic] = copy.deepcopy(n)            # copy: load_bank runs more than once
    return qs, ms, notes, formulae


def all_text(q):
    yield q.intro
    for p in q.parts:
        yield p.text
        yield p.after
        yield p.answer
        yield from p.ms


def validate(qs, ms, notes):
    errs = []
    ids = Counter([q.id for q in qs] + [m.id for m in ms])
    errs += [f"duplicate id {i}" for i, n in ids.items() if n > 1]
    for q in qs:
        for t in [q.topic] + q.also:
            if t not in BY_SLUG:
                errs.append(f"{q.id}: unknown topic {t}")
        for k, p in enumerate(q.parts, 1):
            if p.marks <= 0:
                errs.append(f"{q.id}.{k}: no marks")
            if p.coded != p.marks:
                errs.append(f"{q.id}.{k}: mark codes add to {p.coded}, part is worth {p.marks}")
            if not 1 <= p.d <= 5:
                errs.append(f"{q.id}.{k}: difficulty {p.d}")
            for line in p.ms:
                if not CODE.match(line) and not GUIDE.match(line):
                    errs.append(f"{q.id}.{k}: mark-scheme line has no code or guidance word: {line[:50]}")
            if re.search(r"\bHmm\b|TODO|\?\?", p.text + " ".join(p.ms)):
                errs.append(f"{q.id}.{k}: unfinished text")
        for s in all_text(q):
            if s and s.count("$") % 2:
                errs.append(f"{q.id}: odd number of $ in: {s[:60]}")
            try:
                markup.check(s)
            except Exception as e:
                errs.append(f"{q.id}: maths does not render ({str(e)[:80]}): {s[:60]}")
    for m in ms:
        if m.topic not in BY_SLUG:
            errs.append(f"{m.id}: unknown topic {m.topic}")
        if len(m.options) != 4 or len(set(m.options)) != 4:
            errs.append(f"{m.id}: needs four different options")
        if m.answer not in "ABCD" or len(m.answer) != 1:
            errs.append(f"{m.id}: answer {m.answer}")
        if not m.why:
            errs.append(f"{m.id}: no explanation")
        for s in [m.stem, m.why] + m.options:
            if s.count("$") % 2:
                errs.append(f"{m.id}: odd number of $ in: {s[:60]}")
    for t in notes:
        if t not in BY_SLUG:
            errs.append(f"notes: unknown topic {t}")
    if errs:
        print("VALIDATION ERRORS:")
        for e in errs:
            print("  -", e)
        sys.exit(1)


def official_files():
    out = {}
    for n in os.listdir(OFFICIAL):
        m = re.match(r"EDX-9MA0-(01|02|03|31|32)-(QP|MS|ER)-([A-Z0-9]+)\.pdf$", n)
        if m:
            out.setdefault((m.group(1), m.group(3)), {})[m.group(2)] = n
    return out


def q_text(q):
    t = [q.intro] + [p.text for p in q.parts]
    return markup.plain(" ".join(x for x in t if x))


def past_topic_marks(it):
    out = {}
    main = it["topics"][0] if it["topics"] else None
    for sb in it["subs"]:
        t = sb.get("topic") or main
        if t:
            out[t] = out.get(t, 0) + sb["marks"]
    for t in it["topics"]:
        out.setdefault(t, 0)
    return out


PAPER_NUM = {"1": [1], "2": [2], "S": [3], "M": [3]}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--no-pdf", action="store_true")
    ap.add_argument("--mocks", type=int, default=12)
    args = ap.parse_args()

    qs, ms, notes, formulae = load_bank()
    validate(qs, ms, notes)
    print(f"Bank: {len(qs)} questions ({sum(q.marks for q in qs)} marks), {len(ms)} quick checks, notes for {len(notes)} topics")
    for d in ("topic", "paper", "mock", "pdf/topic", "pdf/mock", "official", "past", "fig"):
        os.makedirs(os.path.join(SITE, d), exist_ok=True)
    from gen.assets import CSS, JS
    open(os.path.join(SITE, "style.css"), "w", encoding="utf-8").write(CSS)
    open(os.path.join(SITE, "app.js"), "w", encoding="utf-8").write(JS)
    # opt-in auto-mark mode: its script and the Anthropic SDK it loads on demand
    import shutil as _sh; _gd = os.path.join(os.path.dirname(os.path.abspath(__file__)), "gen")
    os.makedirs(os.path.join(SITE, "vendor"), exist_ok=True)
    _sh.copy2(os.path.join(_gd, "automark.js"), os.path.join(SITE, "automark.js"))
    _sh.copy2(os.path.join(_gd, "vendor", "anthropic-sdk.min.js"), os.path.join(SITE, "vendor", "anthropic-sdk.min.js"))

    # ---- official papers + crops
    files = official_files()
    for n in os.listdir(OFFICIAL):
        if n.endswith(".pdf"):
            src, dst = os.path.join(OFFICIAL, n), os.path.join(SITE, "official", n)
            if not os.path.exists(dst) or os.path.getsize(dst) != os.path.getsize(src):
                shutil.copy2(src, dst)
    src_img = os.path.join(ROOT, "past", "img")
    for n in os.listdir(src_img):
        dst = os.path.join(SITE, "past", n)
        if not os.path.exists(dst) or os.path.getmtime(dst) < os.path.getmtime(os.path.join(src_img, n)):
            shutil.copy2(os.path.join(src_img, n), dst)

    # ---- real Edexcel questions
    past = pastidx.build()
    order = site.SERIES_ORDER
    past.sort(key=lambda it: (order.index(it["series"]), it["paper"], it["q"]))
    past_by_topic = defaultdict(list)
    for it in past:
        for t in it["topics"]:
            past_by_topic[t].append(it)
    old, old_papers = legacy.build()
    for it in old:
        for t in it["topics"]:
            past_by_topic[t].append(it)
    print(f"Old-specification questions kept: {len(old)} of {sum(len(p['items']) for p in old_papers)}")
    keep_img = {n for it in old for n in (it.get("img"), it.get("ms_img")) if n}
    for n in os.listdir(os.path.join(SITE, "past")):
        if n.startswith("L-") and n not in keep_img:
            os.remove(os.path.join(SITE, "past", n))
    print(f"Real Edexcel questions: {len(past)}")

    # ---- topic pages + topic PDFs
    by_q, by_m = defaultdict(list), defaultdict(list)
    for q in qs:
        by_q[q.topic].append(q)
    for m in ms:
        by_m[m.topic].append(m)
    per_topic = {}
    for t in TOPICS:
        s = t["slug"]
        tq = sorted(by_q[s], key=lambda q: (q.d, q.id))
        tm = sorted(by_m[s], key=lambda m: (m.d, m.id))
        tp = past_by_topic[s]
        pdfs = []
        if tq:
            base = os.path.join(SITE, "pdf", "topic", s)
            if not args.no_pdf:
                title = f'{t["code"]} {t["name"]}'
                tot = sum(q.marks for q in tq)
                pdf.build_paper(base + "-QP.pdf", f"Topic questions: {title}", f"{len(tq)} questions · {tot} marks", 0, tot, tq, footer=f"9MA0 topic {t['code']}",
                                paper=3 if t["group"] != "Pure" else None)
                pdf.build_ms(base + "-MS.pdf", title, "Topic questions", tq, footer=f"9MA0 topic {t['code']} mark scheme")
            pdfs = [("Topic questions (PDF)", f"pdf/topic/{s}-QP.pdf"), ("Mark scheme (PDF)", f"pdf/topic/{s}-MS.pdf")]
        open(os.path.join(SITE, "topic", f"{s}.html"), "w", encoding="utf-8").write(site.topic_page(t, tq, tm, tp, notes.get(s), pdfs))
        if notes.get(s):                                   # top-level Notes section
            os.makedirs(os.path.join(SITE, "notes"), exist_ok=True)
            open(os.path.join(SITE, "notes", f"{s}.html"), "w", encoding="utf-8").write(site.notes_topic_page(t, notes[s]))
        if t is TOPICS[-1]:
            open(os.path.join(SITE, "notes.html"), "w", encoding="utf-8").write(site.notes_index_page(notes))

        per_topic[s] = {"q": len(tq), "m": len(tm), "past": len(tp), "notes": s in notes, "ids": [q.id for q in tq] + [m.id for m in tm] + [it["id"] for it in tp]}
        print(f"  {t['code']:6s} {s:24s} {len(tq):3d} Q {sum(q.marks for q in tq):4d} marks {len(tm):3d} checks {len(tp):3d} Edexcel {'notes' if s in notes else '-----'}")

    # ---- mock papers
    used = Counter()
    mk_all = []
    for p in (1, 2, 3):
        for n in range(1, args.mocks + 1):
            mk = mocks.assemble(p, n, qs, [], used)
            if not mk["ok"] or mk["marks"] != PAPERS[p]["marks"]:
                print(f"  ! Paper {p} set {n}: {mk['marks']} marks - the bank cannot fill this paper yet")
                break
            mk_all.append(mk)
            info = PAPERS[p]
            if not args.no_pdf:
                base = os.path.join(SITE, "pdf", "mock", mk["id"])
                pdf.build_paper(base + "-QP.pdf", f"Paper {p}: {info['long']}", f"Practice set {n:02d}", info["minutes"], info["marks"],
                                mk["questions"], footer=f"{info['code']} practice set {n:02d}", paper=p, sections=mk["sections"])
                pdf.build_ms(base + "-MS.pdf", f"Paper {p} practice set {n:02d}", f"{info['code']} {info['long']} · {info['marks']} marks", mk["questions"],
                             footer=f"{info['code']} practice set {n:02d} mark scheme", sections=mk["sections"])
            open(os.path.join(SITE, "mock", mk["id"] + ".html"), "w", encoding="utf-8").write(site.mock_page(mk))
        print(f"  Paper {p}: {len([m for m in mk_all if m['paper'] == p])} mock papers")

    # ---- real papers by question
    counts_series = Counter()
    groups = defaultdict(list)
    for it in past:
        groups[(it["paper"], it["series"])].append(it)
    for (code, s), its in groups.items():
        its.sort(key=lambda it: it["q"])
        counts_series[(code, s)] = len(its)
        open(os.path.join(SITE, "paper", f"{code}-{s}.html"), "w", encoding="utf-8").write(site.paper_page(its, code, s))

    # ---- print images for the paper builder's PDF export (site/pdfdata/<id>.js)
    from gen import qimages
    pdir = os.path.join(SITE, "pdfdata")
    os.makedirs(pdir, exist_ok=True)
    nwrote = 0

    def put(qid, data_json):
        nonlocal nwrote
        js = f'(window.PDFQ=window.PDFQ||{{}})["{qid}"]={data_json};' + chr(10)
        path = os.path.join(pdir, qid + ".js")
        if not os.path.exists(path) or open(path, encoding="utf-8").read() != js:
            open(path, "w", encoding="utf-8").write(js)
            nwrote += 1
    srcdir = os.path.join(ROOT, "past", "pdfdata")
    for it in old:
        f = os.path.join(srcdir, it["id"] + ".json")
        if os.path.exists(f):
            put(it["id"], open(f, encoding="utf-8").read().strip())
    for it in past:
        f = os.path.join(srcdir, it["id"] + ".json")
        if os.path.exists(f):
            put(it["id"], open(f, encoding="utf-8").read().strip())
    for q in qs:
        put(q.id, json.dumps(qimages.render(q), separators=(",", ":")))
    print(f"Print data: {len(os.listdir(pdir))} questions ({nwrote} updated)")

    # ---- quick-fire / search / builder data
    items = []
    for q in qs:
        papers = [p for p in (1, 2, 3) if mocks.eligible(q, p)]
        items.append({"id": q.id, "k": "q", "p": papers, "t": [q.topic] + q.also, "d": q.d,
                      "n": f"{BY_SLUG[q.topic]['code']} {q.title or BY_SLUG[q.topic]['name']} ({q.marks} marks)",
                      "u": f"topic/{q.topic}.html#{q.id}", "s": q_text(q).lower(), "h": site.question_html(q, "Question", ""),
                      "m": q.marks, "tm": {q.topic: q.marks}})
    for m in ms:
        items.append({"id": m.id, "k": "m", "p": list(BY_SLUG[m.topic]["papers"]), "t": [m.topic], "d": m.d, "n": f"{BY_SLUG[m.topic]['code']} quick check",
                      "u": f"topic/{m.topic}.html#{m.id}", "s": markup.plain(m.stem + " " + " ".join(m.options)).lower(), "h": site.mcq_html(m, "Quick check", "")})
    has_pdf = set(os.listdir(pdir))
    for it in past:
        items.append({"id": it["id"], "k": "past", "np": 0 if (it["id"] + ".js") in has_pdf else 1, "p": PAPER_NUM[it["paper"]], "t": it["topics"], "d": it["diff"],
                      "n": site.past_label(it), "u": f"paper/{it['paper']}-{it['series']}.html#{it['id']}", "s": it["text"].lower()[:700],
                      "h": site.past_html(it, ""), "m": it["marks"], "tm": past_topic_marks(it)})
    have_pd = set(os.listdir(pdir))
    for it in old:
        items.append({"id": it["id"], "k": "past", "np": 0 if it["id"] + ".js" in have_pd else 1, "p": it["papers"] or [1], "t": it["topics"], "d": it["diff"],
                      "n": site.past_label(it), "u": f"{legacy.page_name(it)}#{it['id']}", "s": it["text"].lower()[:700], "h": site.past_html(it, ""),
                      "m": it["marks"], "tm": legacy.topic_marks(it), "o": 1})
    open(os.path.join(SITE, "data.js"), "w", encoding="utf-8").write(site.data_js(items))

    # ---- top-level pages
    counts = {"q": len(qs), "m": len(ms), "past": len(past), "old": len(old), "mocks": len(mk_all)}
    pages = {"index.html": site.index_page(counts, per_topic), "past.html": site.past_page(counts_series, files),
             "mocks.html": site.mocks_page(mk_all), "spec.html": site.spec_page(per_topic), "formulae.html": site.formulae_page(formulae),
             "practice.html": site.practice_page(), "search.html": site.search_page(), "builder.html": site.builder_page(per_topic)}
    pages["past.html"] = legacy.inject(pages["past.html"], legacy.past_section(old_papers))
    os.makedirs(os.path.join(SITE, "old"), exist_ok=True)
    for p in old_papers:
        open(os.path.join(SITE, legacy.page_name(p)), "w", encoding="utf-8").write(legacy.paper_page(site, p))
    for name, html in pages.items():
        open(os.path.join(SITE, name), "w", encoding="utf-8").write(html)
    print(f"Done -> {os.path.join(SITE, 'index.html')}")


if __name__ == "__main__":
    main()
    # A* deep dives (deep/*.py) are injected into the built notes and topic pages last
    import runpy
    runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "tools", "deepdive.py"), run_name="__main__")
