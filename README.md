# AQA A-level Computer Science (7517) revision site

Built the same way as the other Stanley Studying Section sites: everything in `site/` is generated — never edit it by hand.

Course code: schools sometimes list this course as "7617D (Python)". The real AQA code is **7517** (7516 is the AS);
the "D" is AQA's suffix for the Python version of the on-screen Paper 1 (e.g. 75171D).

## Rebuild

```
python tools/fetch_aqa.py                # papers, mark schemes, reports, preliminary material and skeleton programs (specimens, Nov 2020 – June 2025)
python tools/past.py --crops --pdfdata     # split every paper into questions; crops + print data (always pass both flags)
python build.py                            # whole site (add --no-pdf for a fast HTML-only build)
python tools/context.py                   # after build.py: re-cut the questions in data/context.json so each shows its own scenario / insert page
```

Preview: the `aqacs-site` launch configuration (port 8820).

## What is where

- `bank/topics.py` – 13 sections (4.13 problem solving and 4.1–4.4 for Paper 1; 4.5–4.12 for Paper 2), 53 topics.
- `bank/q_p1a.py`, `q_p1b.py` – Paper 1 Section A questions, with Python code in fenced blocks.
- `bank/q_p1prog.py` – Section B "write a program" tasks (13 marks each, with model answers in Python).
- `skeletons_src/*.py` + `bank/skeletons.py` – two original practice skeleton programs (Treasure Hunt, Parcel Depot) with preliminary material;
  `bank/q_skeleton.py` holds their Section C (questions about the code) and Section D (changes to the code) questions.
- `bank/q_p2a.py`, `q_p2b.py` – Paper 2 questions; 12-mark consequences questions use `lv(12)` levels.
- `bank/notes.py` – notes and quick checks for every topic.
- `gen/markup.py` – ```python / ```text / ```haskell fences become highlighted `<pre class="code">` on the site and Courier blocks in the PDFs.
- `gen/mocks.py` – Paper 1: Section A 37 + B 13 + C 13 + D 37 on one practice skeleton (printed as an appendix); Paper 2: 100 marks.
- `skeleton.html` – the real AQA preliminary material and skeleton programs (linked) and the practice skeletons; `nea.html` – the NEA project.

Real AQA papers, mark schemes and reports are © AQA and linked for private revision; everything else is original.

## Old-specification papers

Questions from the AQA Computing 2510 papers (COMP1–COMP3, to 2016) that still test 7517 content, from the Internet Archive's copies of AQA's filestore.
Old skeleton-program questions and content 7517 dropped are left out by OFFSPEC in `bank/legacy_spec.py`.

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
