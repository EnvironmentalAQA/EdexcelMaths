"""Parse every Pearson Edexcel 9MA0 question paper and mark scheme in official-papers/.

Edexcel prints a bold question number "3." at the left margin, part labels "(a)", "(b)", "(i)" just
inside it, the marks for each part as a bold "(4)" at the right, and closes every question with
"(Total for Question 3 is 9 marks)".  A whole question (stem, parts, diagrams) is one item: it is
cropped from the question paper as one image (ruled answer lines and blank working space removed),
its mark-scheme rows are cropped as another, and the text of every part is kept for topic sorting
and search.  Part marks are checked against the printed question total, and question totals against
the paper total (100 for Papers 1, 2 and the 2018 Paper 3; 50 for 9MA0/31 and 9MA0/32).

Item ids: 1-JUN23-05 (Paper 1), 2-..., S-JUN23-02 (Paper 3 Section A, Statistics), M-JUN23-04
(Paper 3 Section B, Mechanics).  The 2018 combined Paper 3 is split at "SECTION B".

    python tools/past.py                     -> data/past.json  (+ a per-paper check)
    python tools/past.py --crops --pdfdata   -> also past/img/*.png and past/pdfdata/*.json (always pass both)
"""
import io, json, os, re, sys
import pymupdf
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gen import printimg
from PIL import Image, ImageDraw

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "official-papers")
OUT_JSON = os.path.join(ROOT, "data", "past.json")
IMG = os.path.join(ROOT, "past", "img")
PDFDATA = os.path.join(ROOT, "past", "pdfdata")
SERIES_ORDER = ["JUN18", "JUN19", "OCT20", "OCT21", "JUN22", "JUN23", "JUN24", "JUN25"]
X0, X1 = 39, 556          # inside the page frame (35..560); margins hold "DO NOT WRITE IN THIS AREA"
FOOT = 792                # barcode / page number / "Turn over" below this


def series_label(s):
    return {"JUN": "June", "OCT": "October"}[s[:3]] + " 20" + s[3:]


def lines_of(page):
    """Text lines (spans merged by baseline) as dicts sorted top to bottom; margin text dropped."""
    rows = []
    for b in page.get_text("dict")["blocks"]:
        for l in b.get("lines", []):
            for s in l["spans"]:
                t = s["text"].replace("\t", " ")
                if not t.strip():
                    continue
                x0, y0, x1, y1 = s["bbox"]
                if x0 < 30 or x0 > 565 or y0 > FOOT:
                    continue
                rows.append({"t": t, "x": x0, "y": y0, "x1": x1, "y1": y1, "size": s["size"],
                             "bold": bool(s["flags"] & 16) or "Bold" in s["font"] or "-Bo" in s["font"]})
    rows.sort(key=lambda r: (r["y"], r["x"]))
    groups = []
    for r in rows:
        if groups and abs(groups[-1][0]["y"] - r["y"]) < 3.0:
            groups[-1].append(r)
        else:
            groups.append([r])
    out = []
    for g in groups:
        g.sort(key=lambda r: r["x"])
        for r in g:
            if out and out[-1]["gid"] == id(g) and r["x"] >= out[-1]["x1"] - 2 and r["x"] - out[-1]["x1"] < 40:
                o = out[-1]
                o["t"] += ("" if o["t"].endswith(" ") else " ") + r["t"]
                o["x1"] = max(o["x1"], r["x1"])
                o["spans"].append(r)
            else:
                out.append({**r, "spans": [r], "gid": id(g)})
    for o in out:
        o["t"] = re.sub(r"\s+", " ", o["t"]).strip()
    return out


QNUM = re.compile(r"^(\d{1,2})\.?$")
PART = re.compile(r"^\(([a-h])\)")
ROMAN = re.compile(r"^\((i{1,3}|iv|v|vi{0,3})\)")
MARK = re.compile(r"^\((\d{1,2})\)$")
TOTAL = re.compile(r"\(Total for Question (\d{1,2}) is (\d{1,3}) marks?\)")
JUNK = re.compile(r"^_{5,}$|Question \d+ continued|^\(?Total for Question|DO NOT WRITE|^Turn over|TOTAL FOR (PAPER|SECTION|STATISTICS|MECHANICS)|"
                  r"^Leave blank|^\*P\d|BLANK PAGE|Diagram NOT|accurately drawn|^Figure \d+$")


def is_mark(l):
    """A bold "(4)" standing alone at the right margin."""
    for s in l["spans"]:
        if s["bold"] and MARK.match(s["t"].strip()) and s["x"] > 400:
            return int(MARK.match(s["t"].strip()).group(1))
    return None


def parse_qp(path):
    """-> list of questions {q, sec, page, y, total, parts:[{part, marks, text, page, y}], stem}, end marker."""
    doc = pymupdf.open(path)
    qs = []
    cur = None
    sec = "A"
    letter = None
    end = None
    for pn, page in enumerate(doc):
        if pn == 0:
            continue
        for l in lines_of(page):
            t = l["t"]
            if re.match(r"^SECTION B", t):
                sec = "B"
                continue
            if re.match(r"^TOTAL FOR (PAPER|SECTION B|MECHANICS)", t) or (re.match(r"^TOTAL FOR", t) and "31" not in path and "32" not in path and "-03-" not in path):
                end = (pn, l["y"])
            m = TOTAL.search(t)
            if m and cur and int(m.group(1)) == cur["q"]:
                cur["total"] = int(m.group(2))
                cur["end"] = (pn, l["y1"])
                continue
            sp0 = l["spans"][0]
            mq = QNUM.match(sp0["t"].strip())
            if mq and sp0["bold"] and sp0["x"] < 56:
                qn = int(mq.group(1))
                if not qs or qn == qs[-1]["q"] + 1 or (qn == 1 and not qs):
                    cur = {"q": qn, "sec": sec, "page": pn, "y": l["y"], "total": None, "parts": [], "stem": "", "end": None}
                    qs.append(cur)
                    letter = None
                    t = t[len(sp0["t"].strip()):].strip()
                    l = {**l, "spans": l["spans"][1:]}
            if not cur:
                continue
            mk = is_mark(l)
            if mk is not None:
                tgt = cur["parts"][-1] if cur["parts"] and not cur["parts"][-1].get("closed") else None
                if tgt is None:      # a mark with no open part: the question has no part labels
                    tgt = {"part": None, "marks": 0, "text": cur["stem"], "page": cur["page"], "y": cur["y"]}
                    cur["stem"] = ""
                    cur["parts"].append(tgt)
                tgt["marks"] += mk
                tgt["closed"] = True
                t = re.sub(r"\(\d{1,2}\)\s*$", "", t).strip()
                if not t:
                    continue
            if not t or JUNK.search(t):
                continue
            x = l["spans"][0]["x"] if l["spans"] else l["x"]
            mp = PART.match(t) if x < 75 else None
            mr = ROMAN.match(t) if x < 100 else None
            if mp:
                letter = mp.group(1)
                rest = t[mp.end():].strip()
                mr2 = ROMAN.match(rest)
                label = letter + (f"({mr2.group(1)})" if mr2 else "")
                cur["parts"].append({"part": label, "marks": 0, "text": rest[mr2.end():].strip() if mr2 else rest, "page": pn, "y": l["y"]})
                continue
            if mr and letter:
                cur["parts"].append({"part": f"{letter}({mr.group(1)})", "marks": 0, "text": t[mr.end():].strip(), "page": pn, "y": l["y"]})
                continue
            if mr and not letter:
                cur["parts"].append({"part": f"({mr.group(1)})", "marks": 0, "text": t[mr.end():].strip(), "page": pn, "y": l["y"]})
                continue
            if cur["parts"] and not cur["parts"][-1].get("closed"):
                cur["parts"][-1]["text"] += " " + t
            elif cur["parts"]:
                # text after a closed part and before the next label: an intro to the next part; keep it with the stem text
                cur["stem"] += " " + t
            else:
                cur["stem"] += " " + t
    n_pages = len(doc)
    doc.close()
    for q in qs:
        # parts that never received marks (e.g. "(b)" heading over "(i)", "(ii)") are dropped, their text kept
        keep = []
        carry = ""
        for p in q["parts"]:
            if p["marks"] == 0:
                carry += " " + p["text"]
                continue
            p["text"] = re.sub(r"\s+", " ", (carry + " " + p["text"])).strip()
            carry = ""
            keep.append(p)
        q["parts"] = keep
        q["stem"] = re.sub(r"\s+", " ", q["stem"]).strip()
    return qs, end, n_pages


# ----------------------------------------------------------------------------- mark schemes
MSQ = re.compile(r"^(\d{1,2})\s*(\(([a-h])\))?\s*(\((i{1,3}|iv|v|vi{0,3})\))?$")


def parse_ms(path, nq):
    """Find where each question's rows begin: the first bold cell in the Question column reading "3", "3(a)",
    "3 (a)(i) ..." or "Qu 3" (statistics schemes), in sequence.  Returns {q: (page, y_top)}; y_top is the top of
    that table row (the ruled line above it, or the "Question" header row above that)."""
    doc = pymupdf.open(path)
    starts = {}
    last = 0
    started = False
    for pn, page in enumerate(doc):
        if pn < 2:
            continue
        hl = None
        ls = lines_of(page)
        if not started:     # the general marking guidance comes first; the scheme starts at the first "Question"/"Qu 1" table head
            if any(l["bold"] and l["x"] < 140 and re.match(r"^(Question\b|Qu\.? ?1\b)", l["t"]) for l in ls):
                started = True
            else:
                continue
        for l in ls:
            if l["x"] > 140 or not l["bold"] or l["size"] < 9.5:
                continue
            m = MSQ_START.match(l["t"])
            if not m:
                continue
            q = int(m.group(1))
            if q != last + 1 or q > nq:
                continue
            last = q
            if hl is None:
                hl = hlines(page)
            above = [y for y in hl if y < l["y"] - 1]
            top = above[-1] if above else l["y"] - 8
            heads = [x["y"] for x in ls if re.match(r"^Q(uestion|u)?\b", x["t"]) and x["y"] < l["y"] and l["y"] - x["y"] < 40 and x is not l]
            if heads:
                top = min(top, heads[-1] - 3)
            if l["y"] - top > 60:
                top = l["y"] - 8
            starts[q] = (pn, top)
    n = len(doc)
    doc.close()
    return starts, n


MSQ_START = re.compile(r"^(?:Qu(?:estion)?\.?\s*)?(\d{1,2})\.?(?=\s*\(|[a-h]\b|\s+(?!st\b|nd\b|rd\b|th\b)|$)")


def hlines(page):
    ys = []
    for d in page.get_drawings():
        for it in d["items"]:
            if it[0] == "l":
                a, b = it[1], it[2]
                if abs(a.y - b.y) < 1.5 and abs(a.x - b.x) > 150:
                    ys.append(a.y)
            elif it[0] == "re":
                r = it[1]
                if r.height < 2.5 and r.width > 150:
                    ys.append(r.y0)
                elif r.width > 150:
                    ys += [r.y0, r.y1]
    return sorted(set(round(y, 1) for y in ys))


# ----------------------------------------------------------------------------- crops
def blank_rects(page, ys, ye):
    """Ruled answer lines, 'Question n continued', 'DO NOT WRITE' text: page-pt rectangles to paint white."""
    out = []
    for l in lines_of(page):
        if ys - 2 < l["y"] < ye and (re.match(r"^_{5,}$", l["t"]) or re.match(r"^Question \d+ continued", l["t"]) or
                                     re.search(r"\(Total for Question \d+ is", l["t"])):
            out.append((l["x"] - 2, l["y"] - 1, l["x1"] + 2, l["y1"] + 1))
    for d in page.get_drawings():       # dotted / solid answer rules drawn as paths
        for it in d["items"]:
            if it[0] == "l":
                a, b = it[1], it[2]
                if abs(a.y - b.y) < 0.8 and abs(a.x - b.x) > 380 and ys < a.y < ye:
                    out.append((min(a.x, b.x) - 1, a.y - 1.5, max(a.x, b.x) + 1, a.y + 1.5))
    return out


def trim_bottom(img, pad=10):
    g = img.convert("L")
    w, h = g.size
    px = g.load()
    last = h - 1
    while last > 0 and not any(px[x, last] < 200 for x in range(0, w, 3)):
        last -= 1
    return img.crop((0, 0, w, min(h, last + pad)))


def squeeze(img, keep=30):
    """Collapse runs of blank rows longer than `keep` px (blank answer/working space)."""
    g = img.convert("L")
    w, h = g.size
    px = g.load()
    blank = [not any(px[x, y] < 215 for x in range(0, w, 2)) for y in range(h)]
    rows, run = [], 0
    for y in range(h):
        run = run + 1 if blank[y] else 0
        if run <= keep:
            rows.append(y)
    if len(rows) == h:
        return img
    out = Image.new(img.mode, (w, len(rows)), 255)
    for i, y in enumerate(rows):
        out.paste(img.crop((0, y, w, y + 1)), (0, i))
    return out


def page_bottom(page):
    return FOOT - 4


def regions(doc, start, stop, top_default=50, skip_blank=True):
    """start/stop = (page, y); stop None = 6 pages on.  Pages whose content area holds nothing but answer
    lines are dropped."""
    out = []
    pn0, y0 = start
    pn1, y1 = stop if stop else (min(pn0 + 15, len(doc) - 1), None)
    for pn in range(pn0, pn1 + 1):
        page = doc[pn]
        ys = y0 - 4 if pn == pn0 else top_default
        ye = (y1 + 2) if (stop and pn == pn1) else page_bottom(page)
        if ye - ys < 10:
            continue
        if skip_blank:
            real = [l for l in lines_of(page) if ys - 1 < l["y"] < ye and not JUNK.search(l["t"]) and not re.match(r"^_{5,}$", l["t"])]
            if not real:
                # no text: keep the area only if it holds a diagram (drawings or a picture)
                drw = [d for d in page.get_drawings() if ys < d["rect"].y0 < ye and d["rect"].height > 20 and d["rect"].width > 20]
                pics = [r for x in page.get_images() for r in page.get_image_rects(x[0]) if ys < r.y0 < ye and r.height > 30 and r.width < 500]
                if not drw and not pics:
                    continue
        out.append((pn, ys, ye))
    return out


def ms_tail(doc, regs):
    """The last question has no next question to stop it: end at the transcript, grid or back page that follows the mark scheme."""
    for i, (pn, _, _) in enumerate(regs):
        t = re.sub(r"\s+", " ", doc[pn].get_text()).strip()
        if i and (len(t) < 40 or re.search(r"Assessment objectives? (?:grid|mapping|coverage)|Copyright information", t, re.I)
                  or re.search(r"Trans?cri?pt|^Pearson Education Limited|^Edexcel and BTEC|^Oxford Cambridge and RSA|^OCR \(|contact us", t[:400], re.I)):
            return regs[:i]
    return regs


def render(doc, regs, path, x0=X0, x1=X1, zoom=1.5, blank=True):
    ims = []
    for pn, ys, ye in regs:
        page = doc[pn]
        pix = page.get_pixmap(clip=pymupdf.Rect(x0, ys, x1, min(ye, page.rect.height)), matrix=pymupdf.Matrix(zoom, zoom), colorspace=pymupdf.csGRAY)
        im = Image.open(io.BytesIO(pix.tobytes("png"))).convert("L")
        if blank:
            dr = ImageDraw.Draw(im)
            for (bx0, by0, bx1, by1) in blank_rects(page, ys, ye):
                dr.rectangle([(bx0 - x0) * zoom, (by0 - ys) * zoom, (bx1 - x0) * zoom, (by1 - ys) * zoom], fill=255)
        im = squeeze(trim_bottom(im))
        if im.height > 14:
            ims.append(im)
    if not ims:
        return None
    W = max(i.width for i in ims)
    gap = 12
    Ht = sum(i.height for i in ims) + gap * (len(ims) - 1)
    canvas = Image.new("L", (W, Ht), 255)
    y = 0
    for i, im in enumerate(ims):
        canvas.paste(im, (0, y))
        y += im.height
        if i < len(ims) - 1:
            for x in range(0, W, 8):
                for dx in range(4):
                    if x + dx < W:
                        canvas.putpixel((x + dx, y + gap // 2), 185)
            y += gap
    canvas.quantize(colors=16).save(path, optimize=True)
    return list(canvas.size)


# ----------------------------------------------------------------------------- print images (PDF export)
def num_label(page, qn, ys, ye):
    """Bold "3." label of question qn -> (x, y, w, h, 'num', None); '(Total for Question 3 is 9 marks)' -> 'tot'."""
    out = []
    for l in lines_of(page):
        if not (ys - 2 <= l["y"] < ye):
            continue
        s = l["spans"][0]
        if s["bold"] and s["t"].strip() == f"{qn}." and s["x"] < 56:
            out.append((s["x"] - 0.5, s["y"], s["x1"] - s["x"] + 1, s["y1"] - s["y"], "num", None))
        m = TOTAL.search(l["t"])
        if m and int(m.group(1)) == qn:
            out.append((l["x"] - 1, l["y"], l["x1"] - l["x"] + 2, l["y1"] - l["y"], "tot", int(m.group(2))))
    return out


def print_regions_qp(doc, regs, qn):
    out = []
    for pn, ys, ye in regs:
        page = doc[pn]
        labels = num_label(page, qn, ys, ye)
        blanks = [b for b in blank_rects(page, ys, ye) if not any(abs(b[1] - (lb[1] - 1)) < 2 and lb[4] == "tot" for lb in labels)]
        out.append(printimg.region(page, X0, X1, ys, ye, labels, blanks, squeeze=True))
    return [r for r in out if r["h"] > 16]


def print_regions_ms(doc, regs, qn):
    out = []
    for pn, ys, ye in regs:
        page = doc[pn]
        labels = []
        for l in lines_of(page):
            if l["x"] < 95 and ys <= l["y"] < ye:
                t = l["t"].replace(" ", "")
                m = re.match(rf"^({qn})(\(.*)?$", t)
                if m and MSQ.match(re.sub(r"^(\d{1,2})\s*\(", r"\1(", t)):
                    labels.append((l["x"] - 0.5, l["y"], l["x1"] - l["x"] + 1, l["y1"] - l["y"], "txt", m.group(2) or ""))
        out.append(printimg.region(page, 30, page.rect.width - 25, ys, ye, labels))
    return [r for r in out if r["h"] > 16]


# ----------------------------------------------------------------------------- main
def files():
    out = {}
    for n in os.listdir(SRC):
        m = re.match(r"EDX-9MA0-(01|02|03|31|32)-(QP|MS|ER)-([A-Z0-9]+)\.pdf$", n)
        if m:
            out.setdefault((m.group(1), m.group(3)), {})[m.group(2)] = n
    return out


def code_of(pp, sec):
    if pp in ("01", "02"):
        return pp[1]
    if pp == "31":
        return "S"
    if pp == "32":
        return "M"
    return "S" if sec == "A" else "M"


def main():
    crops = "--crops" in sys.argv
    pdfdata = "--pdfdata" in sys.argv
    only = [a for a in sys.argv[1:] if not a.startswith("--")]
    os.makedirs(PDFDATA, exist_ok=True)
    os.makedirs(os.path.dirname(OUT_JSON), exist_ok=True)
    os.makedirs(IMG, exist_ok=True)
    from manual_past import MANUAL       # hand-entered data for the scanned June 2019 9MA0/31 and /32
    allp, ok = [], True
    for (pp, series), fs in sorted(files().items(), key=lambda kv: (kv[0][0], SERIES_ORDER.index(kv[0][1]))):
        if "QP" not in fs or (only and f"{pp}-{series}" not in only):
            continue
        qp_path = os.path.join(SRC, fs["QP"])
        manual = MANUAL.get((pp, series))
        if manual:
            qs, end = manual["questions"], None
        else:
            qs, end, npg = parse_qp(qp_path)
        target = 50 if pp in ("31", "32") else 100
        total = sum(q["total"] or 0 for q in qs)
        bad = [q["q"] for q in qs if q["total"] is None or sum(p["marks"] for p in q["parts"]) != q["total"]]
        flag = "OK" if total == target and not bad else "!!"
        ok &= flag == "OK"
        msq, _ = parse_ms(os.path.join(SRC, fs["MS"]), len(qs)) if fs.get("MS") else ({}, 0)
        print(f"{flag} 9MA0/{pp} {series:5s} questions={len(qs):2d} marks={total:3d}/{target} ms_questions={len(msq):2d}"
              + (f"  PART SUMS WRONG {bad}" if bad else "") + ("" if len(msq) == len(qs) else "  MS MISSING " + str(sorted(set(q['q'] for q in qs) - set(msq)))))
        doc = pymupdf.open(qp_path)
        msdoc = pymupdf.open(os.path.join(SRC, fs["MS"])) if fs.get("MS") else None
        items = []
        for i, q in enumerate(qs):
            code = code_of(pp, q["sec"])
            nxt = qs[i + 1] if i + 1 < len(qs) else None
            stop = q.get("end") or ((nxt["page"], nxt["y"] - 6) if nxt else end)
            regs = q.get("regs") or regions(doc, (q["page"], q["y"]), stop)
            subs = [{"part": p["part"], "marks": p["marks"], "text": p["text"]} for p in q["parts"]]
            qn_print = q["q"]
            item = {"id": f"{code}-{series}-{qn_print:02d}", "paper": code, "q": qn_print, "marks": q["total"] or sum(s["marks"] for s in subs),
                    "stem": q["stem"], "subs": subs, "page": (regs[0][0] + 1) if regs else q["page"] + 1,
                    "pages": sorted({r[0] + 1 for r in regs}), "qp": fs["QP"], "ms": fs.get("MS"), "er": fs.get("ER"), "series": series,
                    "src": pp}
            if crops and regs:
                item["img"] = f"{item['id']}.png"
                item["size"] = render(doc, regs, os.path.join(IMG, item["img"]), x1=560 if manual else X1, blank=not manual)
            pq, pms = [], []
            if pdfdata and regs and not manual:
                pq = print_regions_qp(doc, regs, qn_print)
            if msdoc is not None and q["q"] in msq:
                st = msq[q["q"]]
                later = [msq[k] for k in sorted(msq) if k > q["q"]]
                item["ms_page"] = st[0] + 1
                if crops or pdfdata:
                    sp = (later[0][0], later[0][1]) if later else None
                    mregs = regions(msdoc, (st[0], st[1] + 4), sp, top_default=40, skip_blank=False)
                    if not later:
                        mregs = ms_tail(msdoc, mregs)
                    if crops:
                        item["ms_img"] = f"{item['id']}-ms.png"
                        item["ms_size"] = render(msdoc, mregs, os.path.join(IMG, item["ms_img"]), x0=28, x1=msdoc[0].rect.width - 22, zoom=1.3, blank=False)
                    if pdfdata:
                        pms = print_regions_ms(msdoc, mregs, q["q"])
            if pq:
                with open(os.path.join(PDFDATA, item["id"] + ".json"), "w") as f:
                    json.dump({"q": pq, "ms": pms}, f, separators=(",", ":"))
            items.append(item)
        doc.close()
        if msdoc:
            msdoc.close()
        allp.append({"src": pp, "series": series, "label": series_label(series), "qp": fs["QP"], "ms": fs.get("MS"), "er": fs.get("ER"),
                     "total": total, "items": items})
    if only and os.path.exists(OUT_JSON):
        old = [r for r in json.load(open(OUT_JSON, encoding="utf-8")) if f"{r['src']}-{r['series']}" not in only]
        allp = sorted(old + allp, key=lambda r: (r["src"], SERIES_ORDER.index(r["series"])))
    with open(OUT_JSON, "w", encoding="utf-8") as f:
        json.dump(allp, f, indent=1, ensure_ascii=False)
    print("all totals OK" if ok else "SOME TOTALS WRONG")


if __name__ == "__main__":
    main()
