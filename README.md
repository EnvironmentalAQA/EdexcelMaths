# Edexcel A level Mathematics (9MA0) revision site

Built the same way as the AQA Biology and OCR Chemistry sites: everything in `site/` is generated — never edit it by hand.

## Rebuild

```
python tools/fetch_edexcel.py              # official papers, mark schemes, examiners' reports, spec, formulae booklet
python tools/past.py --crops --pdfdata     # split every paper into questions; crops + print data (always pass both flags)
python build.py                            # whole site (add --no-pdf for a fast HTML-only build)
```

Preview: the `edxmaths-site` launch configuration (port 8796). Open `site/index.html` directly too; maths is typeset by KaTeX from a CDN, so it needs an internet connection.

## What is where

- `bank/topics.py` – 40 topics from the 9MA0 spec (26 Pure, 8 Statistics, 6 Mechanics) with keyword rules for sorting real questions.
- `bank/q_*.py` – practice questions. Maths in `$...$` (LaTeX that both KaTeX and matplotlib mathtext accept). Mark schemes are Edexcel style:
  each line starts with its code (`M1:`, `A1:`, `B1:`, `dM1:`, `A1ft:`, `A1*:`, `B2:` …) and the codes must add up to the part's marks;
  `Note:`/`Alt:` lines are guidance. `build.py` checks all of this and that every maths snippet renders.
- `bank/notes_*.py` – notes, key results, worked examples, common mistakes, quick checks (`MCQS`) and the Formulae page (`FORMULAE`).
- `tools/past.py` – Edexcel paper splitter: bold "3." labels, "(a)" parts, bold "(4)" marks, checked against "(Total for Question n is m marks)".
  June 2019 9MA0/31 and /32 are scans with no text layer; their questions are typed in `tools/manual_past.py`.
- `gen/pastidx.py` – topic per part and a 1–5 difficulty for every real question (position in paper, marks per part, examiners' report wording).
  Hand fixes go in `bank/past_overrides.py` (`OVERRIDES = {"1-JUN23-05": ["functions"]}`).
- `gen/mocks.py` – mock papers: Papers 1 and 2 exactly 100 marks of Pure; Paper 3 exactly 50 Statistics + 50 Mechanics.
- `gen/builder_js.py` – the Build-a-paper page and its in-browser PDF export (real questions from `past/pdfdata`, bank questions rendered by `gen/qimages.py`).
