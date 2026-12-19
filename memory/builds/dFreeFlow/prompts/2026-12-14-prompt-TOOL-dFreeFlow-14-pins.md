# the unpinned facts of TOOL-dFreeFlow-14's spec, pinned before its dispatch

**Serves:** research TOOL-dFreeFlow-14
**Caused-by:** TOOL-dFreeFlow-14

## The prompt

TOOL-dFreeFlow-13's pass legs ran the `pinned-facts` check over the tree and found seven unpinned facts in the
spec of TOOL-dFreeFlow-14, which is not yet dispatched. Pin each on its line and return.

## The brief

### Goal

Revise the spec of TOOL-dFreeFlow-14 at one rev bump with one section 9 line: pin each fact below on its own
line with its source (an id, a blob-pinned `path@oid:line`, `PINNED:` or `DERIVED:`), as the writing practice's
`pinned-facts` rule asks. Change no design, status, criterion label or number.

### Items

1. `0 bytes` (the gov-builder headroom, section 5) [planned TOOL-dFreeFlow-14]
2. `242 records` (the population outside the cutoff, section 4) [planned TOOL-dFreeFlow-14]
3. `300 bytes`, `8660 bytes`, `8965 bytes` and `9306 bytes` (the spec-writer budget measures and the deviation fields to mint) [planned TOOL-dFreeFlow-14]
4. `8892 bytes` (the earlier measure cited from `2026-11-23-build-TOOL-dBoundRoles-26-deviation-262`) [planned TOOL-dFreeFlow-14]

### Acceptance

Definition of done:
- D1 Under `build.divergence: proceed-recorded`, the default, a builder handed a spec that misstates a path, a symbol, a count or a line commits its unit with one deviation record per mismatch, in dTrueNorth's record grammar, and returns `committed`; no spec revision and no re-dispatch happens before the commit.
- D2 Under `build.divergence: hand-back`, the same fixture returns `returned` as the base does, so today's behaviour stays one key away.
- D3 The deviation join covers every build's units, not only dClosedLoop's chain: a pass that departs from its spec with no deviation record reds at the close.
- D4 The close lists every deviation record whose Risk is loosening or breaking and files one ask per record naming the unit, the record and a revert recipe; it never refuses the landing for them. The spec writer folds the recorded deviations into the spec after the pass, as a records commit that blocks no builder.
- D5 A builder handoff carries its spec as a fact line naming `path@blob` and no spec content; the card's body is not copied in and its sha is not pinned; the spawn guard still refuses a spec blob that moved and a card that does not route the unit.
- D6 The drag census is a committed instrument under `build/` with its numbers and the sha it ran at; each further drag it ranks is a unit of this build or an ask, none unaccounted.
- D7 Docs under `help/`, the roles, hooks, unattended and memory-tree kit READMEs and the `gov-builder` role text state the new behaviour and its limits; the full bar is green and the work is on `origin/main` through `tools/push-main.sh`.

Testing criteria, each observed red on the base first where the base can show it, then green:
- T1 A fixture unit whose spec names a renamed path and a wrong criterion count: the base's builder contract allows only a hand-back; the new one commits with two deviation records, and `--check-commit` grades the commit.
- T2 The same fixture under `build.divergence: hand-back` returns `returned`, identical to the base.
- T3 A planted pass that departs from a non-chain build's spec with no deviation record: the base's join reports nothing; the new join reds it at the close, and the same pass with its record is green.
- T4 A planted loosening deviation: the close's wrap-up names it and files its ask, and the landing proceeds.
- T5 The largest recorded builder handoff's unit, `TOOL-aTetheredBrood-46`, re-rendered: its `## Task` section is at most 150 lines, against 793 today. (DERIVED: the census)
- T6 A rendered builder handoff, then a card append: the base's spawn guard refuses the spawn as moved; the new one admits it. Moving the spec's blob still refuses it.
- T7 The drag census re-run at its recorded sha prints identical numbers.

### Gates

The merge bar `bash tools/run-gates/run-gates.sh` green at the push boundary, and the suites of every kit touched, each run directly as its kit documents and outside any pass; the held self-tests are not run (no `GATE_SELFTESTS=1`).

### Non-goals

- The `deviation.approval` and `deviation.gate` policy keys, dDeclaredLoop, and every other deferred chain build's roster or design.
- Any dClosedLoop design record, its spec, or its clause ids.
- The deviation record's grammar, fields and closed sets, which dTrueNorth owns.
- Removing the hand-back route: it stays reachable under `build.divergence: hand-back`.
- The spec audit, the closing review protocol and the prompt-writer cycle, except where unit 1 measures a clear drag and the build adds a unit for it.
- Gate ceilings, held self-tests, Claude Code itself, and other repositories.
