"""Index the real Edexcel questions (data/past.json from tools/past.py):

* topic(s) for every question, scored part by part with the keyword rules in bank/topics.py (only topics
  the paper can assess: Pure for Papers 1 and 2, Statistics for 9MA0/31 or Section A, Mechanics for 9MA0/32
  or Section B), with hand overrides in bank/past_overrides.py;
* a 1-5 difficulty rating from the question's place in the paper (Edexcel papers rise in difficulty),
  its marks per part, and what Pearson's examiners' report says about how candidates did.
"""
import json, os, re
import pymupdf
from bank.topics import TOPICS, BY_SLUG, PURE, STATS, MECH

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEXT = os.path.join(ROOT, "text")
OFFICIAL = os.path.join(ROOT, "official-papers")

try:
    from bank.past_overrides import OVERRIDES
except ImportError:
    OVERRIDES = {}

ALLOWED = {"1": set(PURE), "2": set(PURE), "S": set(STATS), "M": set(MECH)}


def norm(s):
    s = s.lower().replace("–", "-").replace("−", "-").replace("’", "'")
    return re.sub(r"\s+", " ", s)


def score_text(paper, text):
    allowed = ALLOWED[paper]
    t = norm(text)
    out = {}
    for tp in TOPICS:
        if tp["slug"] not in allowed:
            continue
        sc = 0.0
        for pat, w in tp["kw"]:
            n = len(re.findall(pat, t, re.I))
            sc += w * min(n, 3)
        if sc:
            out[tp["slug"]] = sc
    return out


def classify(paper, stem, subs):
    """Each part gets its own best topic (the stem adds context); the question is listed under every topic that
    at least 3 of its marks (or its single best part) test, biggest share first, at most 3."""
    st = score_text(paper, stem)
    marks, part_topics = {}, []
    for s in subs:
        sc = score_text(paper, s["text"])
        tot = {sl: v + 0.5 * st.get(sl, 0) for sl, v in sc.items()}
        for sl, v in st.items():
            tot.setdefault(sl, 0.5 * v)
        best = max(tot.items(), key=lambda kv: kv[1]) if tot else None
        if best and best[1] >= 2.5:
            part_topics.append(best[0])
            marks[best[0]] = marks.get(best[0], 0) + max(1, s["marks"])
        else:
            part_topics.append(None)
    if not marks:
        allsc = score_text(paper, stem + " " + " ".join(s["text"] for s in subs))
        if allsc:
            top = max(allsc.items(), key=lambda kv: kv[1])[0]
            return [top], [top] * len(subs)
        return [], part_topics
    ranked = sorted(marks.items(), key=lambda kv: -kv[1])
    picks = [ranked[0][0]] + [sl for sl, m in ranked[1:3] if m >= 3]
    return picks, part_topics


# ----------------------------------------------------------------------------- examiners' reports
def er_text(er_name):
    if not er_name:
        return ""
    os.makedirs(TEXT, exist_ok=True)
    path = os.path.join(TEXT, er_name[:-4] + ".txt")
    if not os.path.exists(path):
        doc = pymupdf.open(os.path.join(OFFICIAL, er_name))
        open(path, "w", encoding="utf-8").write("\n".join(p.get_text() for p in doc))
        doc.close()
    return open(path, encoding="utf-8").read()


def er_sections(er_name):
    """{q: text} from a Pearson report: per-question sections headed 'Question 3' (or 'Question 3(a)')."""
    t = er_text(er_name)
    out, q = {}, None
    for ln in t.split("\n"):
        s = ln.strip()
        m = re.match(r"^Question\s+(\d{1,2})\b", s)
        if m and (q is None or int(m.group(1)) in (q, q + 1)):
            q = int(m.group(1))
            out.setdefault(q, "")
            out[q] += " " + s[m.end():]
            continue
        if q is not None:
            out[q] += " " + s
    return out


W = r"(students|candidates)"
EASY = [(r"almost all|nearly all|vast majority", 1.4), (rf"most {W} (were able|answered|gained|scored|correctly|knew|could|obtained)", 1.0),
        (r"well answered|answered well|well done|handled well|done well|high[- ]scoring|pleasing|confident|accessible|straightforward|good start", 0.9),
        (rf"majority of {W} (were able|answered|gained|scored|correctly|knew|could|obtained)", 0.9), (r"full marks (were|was) (common|frequent)|many full marks", 1.0),
        (rf"many {W} (were able|scored|gained|correctly|answered|obtained)", 0.6)]
HARD = [(r"very few|only a few|only a small number|small minority|rarely|seldom", 1.4), (r"challenging|demanding|difficult|struggled|tricky", 1.1),
        (rf"few {W}", 0.8), (rf"minority of {W}", 0.9), (r"discriminat|differentiat(ed|ing) well", 0.7), (r"poorly answered|not well answered|less well|disappointing", 1.1),
        (r"unable to|not able to|failed to|did not (gain|score|realise|recognise|appreciate)", 0.5), (r"common (error|misconception|mistake)", 0.35),
        (r"less than half|under half|fewer than half", 0.9), (rf"many {W} (did not|were unable|failed|lost|confused)", 0.8), (r"no response|left blank|not attempted", 0.6)]


def er_score(text):
    t = norm(text)
    if len(t) < 40:
        return None
    e = sum(w * len(re.findall(p, t)) for p, w in EASY)
    h = sum(w * len(re.findall(p, t)) for p, w in HARD)
    return max(-3.0, min(3.0, h - e))


def demand(item, qpos):
    txt = norm(" ".join(s["text"] for s in item["subs"]))
    per = item["marks"] / max(1, len(item["subs"]))
    d = -0.4 if per <= 2 else 0.0 if per <= 4 else 0.35 if per <= 6 else 0.6
    for pat, w in ((r"\bprove\b|proof", 0.35), (r"show that", 0.15), (r"\bhence\b", 0.1), (r"\bexplain\b|\bcomment\b|\bevaluate\b|\bcriticise\b", 0.15),
                   (r"\b(state|write down)\b", -0.25), (r"exact", 0.1), (r"in this question you must show", 0.2)):
        if re.search(pat, txt):
            d += w
    d += 2.0 * qpos
    return d


LABELS = {1: "Foundation", 2: "Core", 3: "Standard", 4: "Hard", 5: "Stretch"}
GRADES = {1: "E-D", 2: "C", 3: "B", 4: "A", 5: "A*"}
JUNK = re.compile(r"Question \d+ continued|\(Total for Question \d+ is \d+ marks?\)|DO NOT WRITE IN THIS AREA|Turn over|_{3,}", re.I)


def tidy(t):
    t = JUNK.sub(" ", t or "")
    return re.sub(r"\s+", " ", t).strip()


def build():
    data = json.load(open(os.path.join(ROOT, "data", "past.json"), encoding="utf-8"))
    items = []
    for rec in data:
        er = er_sections(rec.get("er"))
        qnums = sorted({it["q"] for it in rec["items"]})
        for it in rec["items"]:
            it["stem"] = tidy(it["stem"])
            for sb in it["subs"]:
                sb["text"] = tidy(sb["text"])
            paper = it["paper"]
            text = (it["stem"] + " " + " ".join(s["text"] for s in it["subs"])).strip()
            picks, ptop = classify(paper, it["stem"], it["subs"])
            for sub, t in zip(it["subs"], ptop):
                sub["topic"] = t
            if it["id"] in OVERRIDES:
                picks = OVERRIDES[it["id"]]
                for sub in it["subs"]:        # keep the builder's marks-per-topic consistent with the hand fix
                    if sub.get("topic") not in picks:
                        sub["topic"] = picks[0]
            if not picks:      # every real question needs a home: the paper's broadest topic by keyword-free default
                picks = [{"1": "functions", "2": "functions", "S": "data", "M": "forces"}[paper]]
            # position within its own paper/section (the 2018 combined paper restarts difficulty at Section B)
            sec_q = [x["q"] for x in rec["items"] if x["paper"] == paper]
            qpos = sec_q.index(it["q"]) / max(1, len(sec_q) - 1)
            es = er_score(er.get(it["q"], ""))
            raw = demand(it, qpos) + (0.35 * es if es is not None else 0)
            items.append({**it, "label": rec["label"], "topics": picks, "raw": raw, "er_used": es is not None,
                          "text": re.sub(r"\s+", " ", text).strip()[:900], "essay": False})
    order = sorted(range(len(items)), key=lambda i: items[i]["raw"])
    cuts = [0.15, 0.38, 0.64, 0.87]
    for r, i in enumerate(order):
        f = r / max(1, len(order) - 1)
        items[i]["diff"] = 1 + sum(f > c for c in cuts)
    return items


if __name__ == "__main__":
    import sys
    from collections import Counter
    sys.stdout.reconfigure(encoding="utf-8")
    its = build()
    c = Counter(t for it in its for t in it["topics"][:1])
    c2 = Counter(t for it in its for t in it["topics"])
    print(len(its), "items;", sum(1 for it in its if it["er_used"]), "with ER comments")
    for tp in TOPICS:
        print(f"  {tp['code']:6s} {tp['slug']:24s} primary {c[tp['slug']]:3d}  any {c2[tp['slug']]:3d}")
    if "-v" in sys.argv:
        for it in its:
            print(it["id"], it["topics"], it["diff"], "|", it["text"][:140])
