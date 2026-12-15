**Serves:** journal TOOL-dLinkedLibrary-1
**Caused-by:** TOOL-dLinkedLibrary-1

# TOOL-dLinkedLibrary-1 — routing brief: two raters label the live decision log

The routing step of the unit's spec, §4 "Migration" and §8 F6 (a). The build pass landed the tooling
at 97e6a26f2; the main loop now routes the live log before the unit closes.

## What each rater does

- Run `python tools/memory-tree/decision_rubric.py rows` at `f6d52f455` (PINNED): one row per line, `<id>\t<text>`, 258 rows (DERIVED: `rows | wc -l` at that sha).
- Read `RUBRIC` and `CLASSES` in `tools/memory-tree/decision_rubric.py`, and §4 "The rubric" of
  `memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-1.md`.
- Answer the rubric's questions in order for every row, and class it by the first that holds.
- Name a home only where that home already holds the row's fact, checked by reading it; else `-`.
- Return one fenced block, one line per row, `<id>\t<class>\t<home>`, every row `rows` prints, in its order.

## Limits

- Two raters, the `twin` shape: each works alone and never sees the other's return.
- A rater writes nothing and runs no gate; the main loop writes each return as
  `memory/builds/dLinkedLibrary/build/2026-12-06-build-TOOL-dLinkedLibrary-1-decision-labels-a.md` or `-b.md`.
- When unsure between `major` and another class, `major`: a `major` row stays in the log, so it moves nothing.
