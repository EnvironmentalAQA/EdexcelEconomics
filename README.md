# Pearson Edexcel A level Economics A (9EC0) revision site

Built the same way as the other Stanley Studying Section sites: everything in `site/` is generated — never edit it by hand.
localStorage prefix `edxecon:`; preview port 8811 (`edxecon-site` in `.claude/launch.json`).

## Rebuild

```
python tools/fetch_edexcel.py              # papers 01/02/03, mark schemes, examiners' reports (June 2017 – June 2025, Oct 2020/2021)
python tools/past.py --crops --pdfdata     # split every paper into questions; crops + print data (always pass both flags)
python build.py                            # whole site (add --no-pdf for a fast HTML-only build)
```

## What is where

- `bank/topics.py` – Themes 1–4, 28 topics with keyword rules that sort the real Pearson questions (EXTRA_KW holds wording the papers use).
- `bank/marking.py` – Pearson mark grids: 4/5-mark parts point-marked; 8+ marks two grids (knowledge/application/analysis + evaluation:
  8 = 6+2, 10 = 6+4, 12 = 8+4, 15 = 9+6, 25 = 16+9). Helpers SA (Section A explain + MCQ), DR (data-response part), ESS (25-mark essay), X.
- `bank/diagrams.py` – economics diagrams (gen/figures.py draws type D figures: SVG on the site, PNG in PDFs).
- `bank/q_sectiona.py`, `bank/q_cases.py` (data-response cases with extracts, printed once), `bank/q_essays.py`, `bank/notes_econ.py` (notes + key diagrams + quick checks).
- `gen/mocks.py` – Papers 1/2: Section A five 5-mark questions, Section B one case, Section C two essays (EITHER/OR); Paper 3: two cases.

Real Pearson papers, mark schemes and reports are © Pearson and linked for private revision; everything else is original.

## Old-specification papers

Questions from the legacy Edexcel GCE Economics units 6EC01–6EC04 (June 2014–2016) that still test 9EC0 sit beside the current ones
(topic pages, "Older specification papers" on past.html, the paper builder). Pearson no longer hosts these question papers; they come
from StudyMind's past-paper page (Google Drive links), listed in `bank/legacy_spec.py`. The June 2015 PDFs have no usable text layer and are skipped.

```
python tools/fetch_legacy.py
python tools/legacy.py --crops --pdfdata
python build.py
```

## A* deep dives

`deep/*.py` holds the A* deep dives: step-by-step breakdowns, SVG diagrams, step-through animations, full-marks model answers
and self-tests (the block types are listed at the top of `tools/deepdive.py`; `deep/_svg.py` has the drawing helpers).
`python tools/deepdive.py` injects them into the built notes and topic pages and adds `site/deep.css` and `site/deep.js`;
`build.py` runs it at the end, and running it again replaces what it added.
