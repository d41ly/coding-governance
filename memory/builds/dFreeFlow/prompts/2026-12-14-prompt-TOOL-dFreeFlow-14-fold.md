# the fold of TOOL-dFreeFlow-14's deviation records into its spec

**Serves:** research TOOL-dFreeFlow-14
**Caused-by:** TOOL-dFreeFlow-14

## The prompt

The pass of TOOL-dFreeFlow-14 committed five deviation records under `build.divergence: proceed-recorded`.
Fold them into the unit's spec beside the next dispatch, TOOL-dFreeFlow-15's: until the fold lands, the
routed-commits leg's unfolded check names them (deviation 12).

## The brief

### Goal

FOLD: the pass of TOOL-dFreeFlow-14 at `38121d2b9` committed five deviation records, `memory/builds/dFreeFlow/build/2026-12-14-build-TOOL-dFreeFlow-14-deviation-8.md` to `memory/builds/dFreeFlow/build/2026-12-14-build-TOOL-dFreeFlow-14-deviation-12.md`. Fold them
into the spec of TOOL-dFreeFlow-14: one rev bump, one section 9 line per record naming it by its file stem, and
each section its `Departs from` names rewritten to agree with its `After`. Change no status and no criterion's
label or number.

### Items

1. `2026-12-14-build-TOOL-dFreeFlow-14-deviation-8`, editorial: the cutoff-unfolded plant exits 0 in PLANT_EXITS and carries no derive_plant_needle entry, its needle asserted by the cutoff host arm [planned TOOL-dFreeFlow-14]
2. `2026-12-14-build-TOOL-dFreeFlow-14-deviation-9`, editorial: arm 51's item-stricter row declares item.build.tstrict with the fixture's layer register moved aside, since the loop kit refuses its inputs otherwise [planned TOOL-dFreeFlow-14]
3. `2026-12-14-build-TOOL-dFreeFlow-14-deviation-10`, editorial: the kickoff manifest's last-audit stamps the HEAD the pass commit sits on, since a commit cannot name its own sha [planned TOOL-dFreeFlow-14]
4. `2026-12-14-build-TOOL-dFreeFlow-14-deviation-11`, editorial: the pass_commit arm's subshell sources this kit's driver, which sources its library, since the fixture holds no trailer reader [planned TOOL-dFreeFlow-14]
5. `2026-12-14-build-TOOL-dFreeFlow-14-deviation-12`, editorial: AC6 over the tree at the pass names this pass's own deviation records until their fold lands [planned TOOL-dFreeFlow-14]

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
