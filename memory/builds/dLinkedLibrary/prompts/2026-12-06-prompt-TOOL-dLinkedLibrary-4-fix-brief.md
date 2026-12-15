**Serves:** journal TOOL-dLinkedLibrary-4
**Caused-by:** TOOL-dLinkedLibrary-4

# Fix brief — TOOL-dLinkedLibrary-4, after pass-legs

You fix ONE unit's pass-leg reds; the spec is the contract and this brief names only the reds the main loop measured.

## The prompt

> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

## The brief

### Goal

Turn the three product reds that `pass-legs.sh --base 88e32930e` recorded over TOOL-dLinkedLibrary-4's pass
(merged at `f0246739a`) green, in the run's own tree, with no change to any section 6 criterion's verdict.

### Items

- **F1 — `lexicon naming predicates` and `lexicon wiring`: verb offenders 1458 over pin 1452 (DERIVED: the leg log).** The six new
  offenders are `_identifier_tokens`, `_probe_defs`, `_python_defs`, `_string`, `ext_of` and `hits` in
  `tools/memory-tree/extract_code.py`, the fourth `extract_code` copy F7 (a) added; each of the three sibling
  copies and the canonical `tools/lib/extract_code.py` already carries the same six offenders, so a copy under
  the `extract_code` `PARITY_ROWS` row cannot rename them alone (DERIVED: `lexicon.py --offenders` at
  `88e32930e` and at `f0246739a`, diffed). Re-measure the pin in `.lexicon.conf` to the count
  `python tools/lexicon/lexicon.py` reads, with a comment beside it naming the copy and this unit, as the
  file's earlier re-measures are written.
- **F2 — `docs`: three anchors TWICE.** `help/annotations.md` anchors `policy:annotations.grammar` and
  `policy:annotations.resolve-scope`, which `help/reference/policy.md` already anchors, and
  `script:tools/memory-tree/annotations.py#check`, which `help/tags.md` already anchors. One page documents
  each: keep the page-local prose and point at the owning page in place of a second anchor.
- **F3 — `positional (the citation check alone)`: 18 unlisted bare cites (DERIVED: `positional.py check`) in `tools/memory-tree/annotations.py`.**
  Each is a fixture or expected-output string spelling `<path>:<line>` (`src/a.py` at line 1 and its siblings), the class
  the build brief named: no record or test cites a bare `path:line`, a fixture path included. Re-spell each so
  the check finds no citation, keeping every plant's verdict, and do not widen `positional-producers` for it.
- The records reds of the same run (the frozen handoff logs' cites and figures) are the main loop's, widened in
  `2026-12-06-build-TOOL-dLinkedLibrary-4-widen-7` and `-widen-10`; leave them.

### Acceptance

- `python tools/lexicon/lexicon.py` exits 0; `python tools/govkit/docs_leg.py`
  prints no `TWICE`; `python tools/playbook/positional.py check` names no `tools/memory-tree/annotations.py`
  row; `python tools/memory-tree/annotations.py --selftest` exits 0 as before.
- One commit, its subject naming `TOOL-dLinkedLibrary-4`, its FINAL trailer block `Pass: TOOL-dLinkedLibrary-4`
  beside `Co-Authored-By: Claude Opus 5 <noreply@anthropic.com>`. Stage explicit paths only.

### Gates

Run no full bar. Run only the four commands under Acceptance, each a probe of this change. Give `git commit` a
600000 ms tool timeout. The main loop declared the write set in `--dispatch` before your spawn.

### Non-goals

- Any other leg, any record under `memory/builds/`, and any file outside the dispatch's write set.
