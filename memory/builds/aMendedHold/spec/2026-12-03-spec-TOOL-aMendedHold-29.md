# TOOL-aMendedHold-29 — the merge replay's line-half sabotage stub takes the arguments the driver's census is called with

**Status:** CLOSED · rev-1 · 2026-12-03 · node a · Tier-1 · base 41554698 · streams tooling · order 28

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-02-prompt-TOOL-aMendedHold-1-brief.md](../prompts/2026-12-02-prompt-TOOL-aMendedHold-1-brief.md) | research | TOOL-aMendedHold-1 TOOL-aMendedHold-3 TOOL-aMendedHold-4 TOOL-aMendedHold-5 TOOL-aMendedHold-6 TOOL-aMendedHold-7 TOOL-aMendedHold-8 TOOL-aMendedHold-9 TOOL-aMendedHold-10 TOOL-aMendedHold-11 TOOL-aMendedHold-12 TOOL-aMendedHold-13 TOOL-aMendedHold-14 TOOL-aMendedHold-15 TOOL-aMendedHold-16 TOOL-aMendedHold-17 TOOL-aMendedHold-18 TOOL-aMendedHold-19 TOOL-aMendedHold-20 TOOL-aMendedHold-21 TOOL-aMendedHold-22 TOOL-aMendedHold-23 TOOL-aMendedHold-24 TOOL-aMendedHold-25 TOOL-aMendedHold-26 TOOL-aMendedHold-27 TOOL-aMendedHold-28 TOOL-aMendedHold-30 |
| [2026-12-03-review-TOOL-aMendedHold-1-diff-review-round1.md](../reviews/2026-12-03-review-TOOL-aMendedHold-1-diff-review-round1.md) | diff-review | TOOL-aMendedHold-1 TOOL-aMendedHold-3 TOOL-aMendedHold-4 TOOL-aMendedHold-5 TOOL-aMendedHold-6 TOOL-aMendedHold-7 TOOL-aMendedHold-8 TOOL-aMendedHold-9 TOOL-aMendedHold-10 TOOL-aMendedHold-11 TOOL-aMendedHold-12 TOOL-aMendedHold-13 TOOL-aMendedHold-14 TOOL-aMendedHold-15 TOOL-aMendedHold-16 TOOL-aMendedHold-17 TOOL-aMendedHold-18 TOOL-aMendedHold-19 TOOL-aMendedHold-20 TOOL-aMendedHold-21 TOOL-aMendedHold-22 TOOL-aMendedHold-23 TOOL-aMendedHold-24 TOOL-aMendedHold-25 TOOL-aMendedHold-26 TOOL-aMendedHold-27 TOOL-aMendedHold-28 TOOL-aMendedHold-30 |

<!-- /gen:spec-records -->

## 1. Goal

The leg `row-keyed merge driver replay` fails two postcondition arms because the suite's stand-in
for the driver's `census` accepts one argument and the driver now calls it with two. The stand-in
accepts whatever it is called with, so the two arms read the next net's refusal again and not a
`TypeError` raised by the suite's own wrapper.

## 2. Scope (IN)

- **S1** — In `tools/memory-tree/merge-rows.test.sh`, the sabotage wrapper's `dup_line` mutation
  replaces `census` with a stand-in that accepts any positional and keyword arguments and returns
  an empty census. Observed by AC1.
- **S2** — Nothing else of the suite moves: no arm's expected answer, no other mutation, no floor.
  Observed by AC2.
- **S3** — The leg exits 0 alone and prints its `PASS` line. Observed by AC3.

## 3. Non-goals (OUT)

- No edit to `tools/memory-tree/merge-rows.py`. The driver's `census` gained its `plane` parameter
  through a landed unit, and its refusals are the ones the arms expect.
- No change to the `dup_id` mutation's stand-in for `row_ids`. That function still takes one
  argument and its arm is green.
- No change to what either arm expects: `1 RowLoss` with the line half disabled, and `0` with
  both duplicate nets disabled.
- No speed-up of the leg.

## 4. Design

### The reading, diagnosed

The leg was read alone on 2026-12-03 under the owner's slow-suite opt-in: exit 1 in 304.5 s, and
a log of two lines, both `FAIL postcondition arm`. The first owes `1 RowLoss` and reads `1
TypeError`. The second owes `0` and reads `1 TypeError`.

Both arms run the sabotage wrapper with the mutation `dup_line`, which assigns the driver module's
`census` a one-parameter lambda (`tools/memory-tree/merge-rows.test.sh@e9b2edcfe804:1674`). The
driver defines `merge-rows.py#census` with a second parameter, `plane`, and
`merge-rows.py#no_new_duplicates` passes it positionally on every call
(`tools/memory-tree/merge-rows.py@71062f475359:604`). The lambda is called with two arguments and
raises `TypeError`. The driver's `main` reports any exception as `FAILED (<class>: ...)` and exits
1, and the suite's `sab` reads the class name out of that line, so the wrapper's own fault is
printed as if it were the driver's verdict.

The `plane` parameter arrived with commit 9cdebebc4, TOOL-dWitnessedBar-13, the baseline ledger
factory, which gave a ledger its own row plane. The suite's stand-in was written when `census`
took one argument.

The third use of the mutation, the construction-conservation arm, is green at the base: its
fixture is refused by the construction before any postcondition calls `census`.

### Product or suite

The defect is in the suite. The driver changed a function's signature on purpose and every caller
inside the driver followed. The stand-in is a caller-side double the suite owns, and three of the
wrapper's sibling stand-ins already take `*a, **k`.

### The fix

One line changes:

```python
mr.census = lambda *a, **k: {}
```

The fix was probed on 2026-12-03. The wrapper was cut from the suite's heredoc into a scratch
file, once as written and once with that line replaced, and each was run over arm (c)'s three
fixture files against the tree's driver. PINNED, measured on node `a`.

| Mutations | Wrapper as written | Wrapper with the fix | Owed |
|---|---|---|---|
| `none` | `0` | `0` | `0` |
| `row_dup` | `1 DuplicatedContent` | `1 DuplicatedContent` | `1 DuplicatedContent` |
| `row_dup,dup_line` | `1 TypeError` | `1 RowLoss` | `1 RowLoss` |
| `row_dup,dup_line,row_loss` | `1 TypeError` | `0` | `0` |

The arms check as much as they did. Their expected answers are unchanged, and the stand-in still
disables the line half and nothing else: an empty census is what the one-argument lambda returned.

No help page moves. No page under `help/` names this suite's wrapper.

### Alternatives rejected

- A stand-in spelled `lambda lines, plane=None: {}`. It mirrors today's signature and breaks the
  same way at the next parameter.
- Expecting `1 TypeError` in the two arms. That loosens them: the arms exist to show which
  postcondition is the next net.
- Having the driver call `census` with `plane` by keyword. The one-argument stand-in still fails,
  and the product would change to suit a double.

### Files touched (estimate)

- `tools/memory-tree/merge-rows.test.sh`

## 5. Acceptance criteria

- **AC1** — When the sabotage wrapper is cut from the heredoc of the suite file section 4 names
  into a scratch file and run by `python` with the mutations
  `row_dup,dup_line` over arm (c)'s three fixture files, with `KIT_REL` and `KIT` naming the tree's
  memory-tree kit, it exits 1 and its error names `RowLoss`. With `row_dup,dup_line,row_loss` it
  exits 0.
  Red when: the stand-in takes one parameter, where both runs exit 1 naming `TypeError`, the base
  reading.
  - `fixture:` the three files are the `o`, `a` and `b` the suite writes above its arm (a); the
    wrapper rewrites `a`, so each run starts from a fresh copy.
- **AC2** — When `git diff --numstat 41554698f -- tools/memory-tree/merge-rows.test.sh` runs, it
  prints `1`, `1` and the path.
  Red when: the diff touches an expected answer, another mutation or a floor.
  - `figure:` PINNED. The one line is `tools/memory-tree/merge-rows.test.sh@e9b2edcfe804:1674`,
    read 2026-12-03.
- **AC3** — When the leg `row-keyed merge driver replay` runs alone at the fix commit, it exits 0
  and its last line opens `PASS — merge-rows: 59 groups / 48 run cases held`.
  Red when: any line opens `FAIL`.
  - `permission:` the main loop runs the leg, under the owner's typed slow-suite opt-in; a role
    agent runs no suite.
  - `cost:` about 305 s (PINNED) alone, measured 2026-12-03.
  - `figure:` DERIVED. The suite counts its own group banners and `run` cases, and `grep -c` over
    the file printed 59 and 48 on 2026-12-03. The base run printed no count, since the suite
    prints its `PASS` line only when green.

## 6. Gates

The main loop observes the leg below alone at the close, by its argv in `tools/gate-legs.json`
with `{prefix}` as `tools`: exit 1 with the two arms before the fix, exit 0 at the fix commit, and
both readings land under `build/`. The leg carries the slow-suite block, so it runs only on the
owner's typed opt-in. The unit adds and moves no arm: the two arms red at the base are the
regression arms.

`row-keyed merge driver replay`

## 7. Open questions

none

## 8. Revision log

- rev-1 · 2026-12-03 · initial draft.

## 9. Reuse audit

The seam is the suite's own sabotage wrapper, whose `row_loss`, `structure` and `misfiled`
mutations already assign stand-ins that take `*a, **k`; the unit gives the `dup_line` stand-in the
same shape and builds nothing. `tools/codebase-map/reuse_lookup.py "a fixture build slug the slug
grammar admits"`, run for this set's three units, returned no candidate, and no existing seam fits
beyond the wrapper itself: the mutation is a one-line double inside a quoted heredoc. Recall
returned nothing on the wrapper; its hits were the TOOL-dTotalRecall-5 records, which serve this
set's other two units.

Recall terms used: SLUG_CLASS slug grammar fixture layout protocol-parity render print-slug-class
sabotage census plane orient preflight DISPOSAL_SCHEMA
