# TOOL-dLinkedLibrary-68 — `log-diff` reads the decision log's rows and archives through the kit's row grammar

**Status:** WONTDO · rev-3 · 2026-12-13 · node d · Tier-2 · base 5fede642 · streams tooling · order 29 · retired by F2, TOOL-dLinkedLibrary-59 retired WONTDO at 3459c2c0e

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md) | log | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-10-27-build-TOOL-dLinkedLibrary-68-deviation-681.md](../build/2026-10-27-build-TOOL-dLinkedLibrary-68-deviation-681.md) | deviation | — |
| [2026-12-13-prompt-TOOL-dLinkedLibrary-68-1-prompt-writer.md](../prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-68-1-prompt-writer.md) | log | — |
| [2026-12-13-prompt-TOOL-dLinkedLibrary-68-2-spec-writer.md](../prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-68-2-spec-writer.md) | log | — |
| [2026-12-13-prompt-TOOL-dLinkedLibrary-68-rev3-brief.md](../prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-68-rev3-brief.md) | journal | — |
| [2026-10-27-review-TOOL-dLinkedLibrary-65-spec-audit.md](../reviews/2026-10-27-review-TOOL-dLinkedLibrary-65-spec-audit.md) | spec-audit | TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-74 |
| [2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round1.md](../reviews/2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round1.md) | diff-review | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-26 TOOL-dLinkedLibrary-27 TOOL-dLinkedLibrary-35 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 TOOL-dLinkedLibrary-103 TOOL-dLinkedLibrary-104 TOOL-dLinkedLibrary-105 TOOL-dLinkedLibrary-106 TOOL-dLinkedLibrary-107 TOOL-dLinkedLibrary-108 TOOL-dLinkedLibrary-109 |
| [2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round2.md](../reviews/2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round2.md) | diff-review | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-26 TOOL-dLinkedLibrary-27 TOOL-dLinkedLibrary-28 TOOL-dLinkedLibrary-29 TOOL-dLinkedLibrary-30 TOOL-dLinkedLibrary-31 TOOL-dLinkedLibrary-32 TOOL-dLinkedLibrary-33 TOOL-dLinkedLibrary-34 TOOL-dLinkedLibrary-35 TOOL-dLinkedLibrary-36 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 TOOL-dLinkedLibrary-103 TOOL-dLinkedLibrary-104 TOOL-dLinkedLibrary-105 TOOL-dLinkedLibrary-106 TOOL-dLinkedLibrary-107 TOOL-dLinkedLibrary-108 TOOL-dLinkedLibrary-109 TOOL-dLinkedLibrary-110 TOOL-dLinkedLibrary-111 |

<!-- /gen:spec-records -->

## 1. Goal

The spec audit of units 54 to 64
(`memory/builds/dLinkedLibrary/reviews/2026-10-27-review-TOOL-dLinkedLibrary-54-spec-audit.md`) confirmed
finding **id 18 at HIGH**, report item **H3**. No other id shares the item. Item M3 (ids 4 and 38) is the
same defect at medium, batched in `TOOL-dLinkedLibrary-74`.

At rev-2, `TOOL-dLinkedLibrary-59` S1 and its §4 table classed a removed line `rotated` only when it was
"a row `<id> · …`" whose bytes sat in the literal archive `memory/archive/DECISIONS.<date>.md`. At base 213
lines of `memory/DECISIONS.md` open `- `, and 72 of them are bold-led, `- **<id>** —` or `- **<id>** -`;
the literal also drops the same-day suffix (`DECISIONS.2026-08-17b.md`) that check 10 admits. Every bold
row `TOOL-dLinkedLibrary-1` S8 rotates would then read `departure`. This unit was to re-point
`derive_log_departures` onto `tools/memory-tree/row_grammar.py`'s row regex and rotated-archive name, and
plant the bold, suffixed case.

**Retired (F2).** `TOOL-dLinkedLibrary-59` is WONTDO at rev-3 (`3459c2c0e`), retired by its own F2:
`TOOL-dLinkedLibrary-52` AC4 already reads unit 1's rotation and the main loop observed it at `b2bd268da`.
So `derive_log_departures`, the `log-diff` verb and its plant are never built; at `4f7382255`
`grep -rln 'derive_log_departures\|log-diff' tools/` prints nothing. Each row below re-points or widens one
of those names, so none holds without them, and the defect id 18 names has no code to live in. F2 retires
the unit.

## 2. Scope (IN)

S1 to S3 are unbuilt while F2 holds. They record the reading a later rotation check would start from.

- **S1** — The row, unbuilt while F2 holds. `derive_log_departures` (59 S1, never built) would read the id
  of each line the diff shows at base and not now with `row_grammar.derive_row_re(conf)`, `conf` from
  `row_grammar.load_conf(root)`, so a line is a row in either spelling the log holds, and class it
  `rotated` on the conditions 59 S1 states. No row or id pattern would be written beside it. Observed by
  AC1 and AC2.
- **S2** — The archives, unbuilt while F2 holds. The rotated population would be every file of the memory
  root's archive directory whose name `row_grammar.build_rotated_re(conf)` matches and whose stem is
  `DECISIONS`, same-day suffix included. Observed by AC2.
- **S3** — The plant, unbuilt while F2 holds. The `log-diff` case of `decision_rubric.py --fixture --plant`
  (59 AC2, never built) would gain a tip that rotates a `- **<id>** — …` row into a `DECISIONS.<date>b.md`
  archive and reads `rotated` with 0 departures. Observed by AC2.

## 3. Non-goals (OUT)

- S2's order check, the docstring's classes and the real-tree count: `TOOL-dLinkedLibrary-74`'s items for
  ids 4 and 38.
- The `note` class and the verb's output and exits: `TOOL-dLinkedLibrary-59` S1 and S3, retired with it.
- `row_grammar.py`: read, never edited.
- The rescope of the units that consume this one, `TOOL-dLinkedLibrary-74` and `TOOL-dLinkedLibrary-80`:
  the main loop's `--rescope` (F2).

### Edges

- **consumes-from** `TOOL-dLinkedLibrary-59` — S1's `derive_log_departures`, its §4 table and AC2's `log-diff` plant, which S1 and S2 re-point onto the row grammar and S3 widens (id 18)
- **hands-off** `TOOL-dLinkedLibrary-74` — the classification's `derive_row_re` read, which unit 74 extends to 59's order check (id 4 of the spec audit of units 54 to 64)
- **hands-off** `TOOL-dLinkedLibrary-80` — the row-grammar read of `derive_log_departures` and the `log-diff` plant, which unit 80 completes (ids 24, 39 of the spec audit of units 65 to 74)

## 4. Design

### Evidence

- `tools/memory-tree/row_grammar.py#derive_row_re`: "the ONE row regex: a dash, optional emphasis, then an
  id of this tree's families", its selftest counting copies of the literal.
- `tools/memory-tree/row_grammar.py#build_rotated_re`: one fullmatch over `<STEM>.<iso date><suffix>.md`,
  the suffix a same-day disambiguator.
- `tools/memory-tree/row_grammar.py#load_conf`, which refuses an absent conf rather than defaulting.
- `tools/memory-tree/decision_rubric.py#read_log_rows` already reads the log through `derive_row_re`; no
  `derive_log_departures` and no `log-diff` name exists in the module at `4f7382255`.
- `memory/DECISIONS.md` at base: 213 lines opening `- `, 141 in the `<id> · ` form and 72 bold-led
  (figure PINNED, counted at `5fede642` with `grep -c '^- \*\*'` and `grep -c '^- [A-Z]'`).
- `TOOL-dLinkedLibrary-59` rev-3: WONTDO by its F2, its S1 to S3 and its plant unbuilt, committed at
  `3459c2c0e`.

### Rollout

None while F2 holds. A later rotation check starts from 59's S1 to S3 and this unit's S1 to S3 together,
reading the row grammar from its first line.

### Files touched (estimate)

- none while F2 holds

### Alternatives rejected

- **Widening 59's own predicate to admit emphasis.** It is a second row regex, the copy
  `derive_row_re`'s selftest counts against.
- **Matching archives by `startswith("DECISIONS.")`.** The shape `build_rotated_re`'s comment records
  as admitting a date anywhere after the stem, refused by check 10.

## 5. Production-readiness checklist

- security — none while F2 holds: nothing is built.
- perf / scale — none while F2 holds.
- error / empty / loading states — none while F2 holds.
- observability — none while F2 holds.
- risks — none while F2 holds: nothing is built.
- testing — none while F2 holds.
- migration — none.
- user docs — none under `help/`.

## 6. Acceptance criteria

- **AC1** — S1 and S2, unbuilt while F2 holds. When `grep -n 'derive_row_re\|build_rotated_re'` runs over
  `decision_rubric.py` at a pass's tip, it prints a call of each inside `derive_log_departures`, and no
  `re.compile` line of the module spells a family id or a `DECISIONS` archive name.
  Red when: the module keeps its own row or archive predicate beside the row grammar's.
- **AC2** — S1 to S3, unbuilt while F2 holds. When `python decision_rubric.py --fixture --plant log-diff`
  runs, the tip rotating a bold row into a `b`-suffixed archive reads `rotated`, and the output's line for
  that tip reads `0 departure(s)`.
  Red when: a bold row or a same-day archive reads `departure`.

## 7. Gates

`memory hygiene` · `spec tokens (a spec's own names resolve)`

No new arm: F2 retires the unit, so the `log-diff` plant AC2 widens is never built.

## 8. Open questions

- **F1 — Which binding line does a unit the spec audit promoted carry?** Options: (a) `**Derived:**`
  naming `PLAY-dClosedLoop-2`; (b) a `part k/n` carry of the repaired unit's clause. (b) splits a clause
  unit 1 carries whole; veto 1 discards it. RESOLVED (agent, 2026-10-27, delegated): (a), rung 3, the
  precedent `TOOL-dTotalRecall-40` set for this chain. widens: none · relaxes: none
- **F2 — Does any row earn a build now that `TOOL-dLinkedLibrary-59` is WONTDO?** Options: (a) retire the
  unit as WONTDO; (b) keep it DEFERRED and build S1 to S3 with 59's verb under this id; (c) keep it
  DEFERRED for S1 and S2 alone, as a row-grammar reader with no verb. S1 and S2 re-point
  `derive_log_departures` and S3 widens the `log-diff` plant, none of which exists or will be built, so no
  row stands without them. (b) builds the verb 59's F2 retired, which no gate and no unbuilt criterion reads
  beyond 74 and 80, which exist to complete it; the charter's yagni rule vetoes it. (c) is a function with
  no caller, vetoed the same way. A later rotation check is a new unit. RESOLVED (agent, 2026-12-13,
  delegated): (a), the one surviving option; the main loop runs `--rescope` for units 74 and 80.
  options: (a) · pick: (a) · admitted-by: principle.p18 · widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-27 · initial draft, promoted from the spec audit of units 54 to 64, id 18 (HIGH, item
  H3).
- rev-2 · 2026-10-27 · §3 · the Edges block gains the bullets mirroring TOOL-dLinkedLibrary-80, promoted from the spec
  audit of units 65 to 74; nothing else moved.
- rev-3 · 2026-12-13 · §1, §2, §3, §4, §5, §6, §7, §8, §10 · retired at `4f7382255` per
  `2026-12-13-prompt-TOOL-dLinkedLibrary-68-rev3-brief`. R1: `TOOL-dLinkedLibrary-59` is WONTDO at
  `3459c2c0e`, so S1 to S3 have nothing to re-point and F2 retires the unit as WONTDO. R2: the Edges stay,
  so the hands-off mirror in `TOOL-dLinkedLibrary-59` does not move. The row grammar's names are re-cited by
  `#name`. No Edges mirror moved.

## 10. Reuse audit

The seams this unit would extend are `row_grammar.derive_row_re` and `row_grammar.build_rotated_re`
(`tools/memory-tree/row_grammar.py#derive_row_re`, `tools/memory-tree/row_grammar.py#build_rotated_re`),
the one row regex and the one rotated-archive name the hygiene checks already share, and which
`decision_rubric.py#read_log_rows` already reads. `python tools/codebase-map/reuse_lookup.py "match a
decision log row id with optional emphasis"` ranked `rows`, `row`, `extract_row`, `match_expr` and
`read_id_list`; it missed both seams, found by reading `row_grammar.py`, and the miss is recorded here as
M5 asks. At rev-3 the closer seam is `TOOL-dLinkedLibrary-52` AC4's own reading, which absorbed 59's
repair and with it this one's.

Recall terms used: `python tools/memory-recall/query.py "how does a promoted high finding of a spec audit repair a unit at the next order step" --terms "spec-audit promoted high finding repairs order staged break conf reader row grammar census indirection"`
