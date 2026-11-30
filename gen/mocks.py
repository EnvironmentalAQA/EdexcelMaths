"""Assemble mock papers to the 9MA0 structure.

Papers 1 and 2 (Pure, 100 marks): 12-17 questions totalling exactly 100, at least six of the eight Pure areas, no topic
twice where the bank allows (else at most twice), ordered by difficulty (Edexcel papers start gently and end with the longest, hardest questions).
Paper 3 (100 marks): Section A Statistics, exactly 50 marks in 5-10 questions; Section B Mechanics, exactly 50 marks in
5-9 questions; each section ordered by difficulty.
Reuse across sets is spread evenly (least-used first) and every set is reproducible."""
import random
from collections import Counter
from bank.topics import BY_SLUG, PAPERS, PURE, STATS, MECH

GROUP = {"pure": set(PURE), "stats": set(STATS), "mech": set(MECH)}


def group_of(q):
    for g, s in GROUP.items():
        if q.topic in s:
            return g
    return None


def eligible(q, paper):
    g = group_of(q)
    return g == "pure" if paper in (1, 2) else g in ("stats", "mech")


def pick(pool, target, kmin, kmax, rng, used, min_secs=0, tries=600, maxrep=1):
    """Randomised exact subset-sum: candidates are shuffled and the least-used put first, then a 0/1 knapsack finds
    a set reaching `target` marks exactly (the first way found, so least-used questions are favoured).  Sets breaking
    the count, topic-repeat or coverage rules are discarded; the least-used valid set over all tries wins."""
    best = None
    for attempt in range(tries):
        cands = pool[:]
        rng.shuffle(cands)
        cands.sort(key=lambda q: used[q.id] + rng.random() * 1.5)
        par = [-1] * (target + 1)
        par[0] = -2
        for i, q in enumerate(cands):
            for s in range(target, q.marks - 1, -1):
                if par[s] == -1 and par[s - q.marks] != -1:
                    par[s] = i
        if par[target] == -1:
            return []
        sel, s = [], target
        while s > 0:
            q = cands[par[s]]
            sel.append(q)
            s -= q.marks
        reps = Counter(q.topic for q in sel)
        if not kmin <= len(sel) <= kmax or max(reps.values()) > maxrep:
            continue
        if len({BY_SLUG[q.topic]["module"] for q in sel}) < min_secs:
            continue
        score = sum(used[q.id] for q in sel)
        if best is None or score < best[0]:
            best = (score, sel)
        if best[0] == min(used[q.id] for q in pool) * len(sel):
            break
    if not best:
        return []
    return sorted(best[1], key=lambda q: (q.d, q.marks, q.id))


def assemble(paper, n, questions, essays, used, seed=0):
    rng = random.Random(1000 * paper + n + seed)
    sections = []
    def best(pool, target, kmin, kmax, min_secs=0):
        for rep in (1, 2, 3):          # distinct topics if the bank allows it, else at most two (three) questions per topic
            sel = pick(pool, target, kmin, kmax, rng, used, min_secs, maxrep=rep)
            if sel:
                return sel
        return []
    if paper in (1, 2):
        qs = best([q for q in questions if group_of(q) == "pure"], 100, 12, 17, min_secs=6)
        ok = bool(qs)
    else:
        a = best([q for q in questions if group_of(q) == "stats"], 50, 5, 10)
        b = best([q for q in questions if group_of(q) == "mech"], 50, 5, 9)
        qs = a + b
        sections = [("SECTION A: STATISTICS", 0), ("SECTION B: MECHANICS", len(a))]
        ok = bool(a) and bool(b)
    for x in qs:
        used[x.id] += 1
    marks = sum(q.marks for q in qs)
    tot = marks or 1
    d = round(sum(q.d * q.marks for q in qs) / tot)
    topics = sorted({t for q in qs for t in [q.topic] + q.also}, key=lambda t: BY_SLUG[t]["order"])
    return {"id": f"P{paper}-{n:02d}", "paper": paper, "n": n, "questions": qs, "essays": [], "marks": marks, "sections": sections,
            "d": max(1, min(5, d)), "topics": topics, "ok": ok}
