# Fix record — aLighterUnit: the closing review's findings below a blocker, in one pass

**Serves:** journal TOOL-aLighterUnit-4
**Caused-by:** TOOL-aLighterUnit-4

## The brief

### Goal

One fix pass repairs what the closing review confirmed, `memory/builds/aLighterUnit/reviews/2026-12-23-review-TOOL-aLighterUnit-1-diff-review-round1.md`.
It found no blocker, so by the method's M4 the findings take a fix pass and no spec. The report's own section for each item is its
full statement, with its place in the code. The items below settle each choice the report left open. The pass is committed under
TOOL-aLighterUnit-4, the unit most of them land in, and it also repairs text of units 2 and 3.

### Items

1. **H1, a deferred unit holds back later units.** Add an optional `deferred` id list to `tools/workflows/unattended-build.template.js`,
   checked by the loop that checks `inFlight`. `deriveLaterUnits` leaves those ids out of the parents it takes from `order`. An
   explicit `parents` list that names a deferred unit still holds its unit back, as the driver does. Name `deferred` in the header
   comment, in `laterAction` beside `inFlight` and in `tools/workflows/README.md`. Say the rule, and that the caller reads the ids off
   the status column of `--plan`, in one clause each in the verbs guide, the roles Skill, the method and `help/parallel-passes.md`.
2. **M1, a false enforcement label.** Split the clause in `tools/roles/agents/gov-builder.agent.md` as the report's sound fix says,
   and drop from the later `never` what the split now states.
3. **M2, the audited repeat call.** With `specAudit` set, `laterAction` says to pass as `round` the next round no call of this build has
   used, and as `auditIds` the due units that get their specs in that call. With it off, the text stays as it is. The verbs guide and
   the help page each say so in one clause.
4. **M3, an untyped builder that finds its unit should be dropped.** `close-untyped` asks for a `why` that opens `WONTDO:`. The verbs
   guide and the roles Skill say, before the text on any other `committed: false`, that the main loop writes that status and its reason
   in the next records commit, goes on to the next unit, and does not dispatch this one again. No new return field.
5. **M4, two orders that conflict.** Narrow `close-untyped` to the status word, and leave the rev bump for a divergence to the builder.
6. **M5, texts that still close a spec in its pass commit.** Correct every site the report names outside `tools/hooks/` and
   `tools/unattended/unattended.sh`, the arm in `tools/memory-tree/check-memory-hygiene.test.sh` that pins the printed line included, and the header comment
   of `tools/workflows/unattended-unit.js`. The ask TOOL-aLighterUnit-5 carries the rest, because other sessions own those files.
7. **M6, nothing closes the last unit.** In the roles Skill, step 5 orders CLOSED for the returned unit in the next records commit, or
   in the build's closing one where no dispatch follows. The fix-pass text says the same of the unit it reopened.
8. **L1, who commits the specs.** End the clause of the spec writers' prompt as the report's fix says.
9. **The main loop's own finding.** A direct spawn's framed prompt is cut after the records commit that dispatches the unit, because
   that commit re-renders the spec's record table and the spawn guard then refuses the older frame. Say so where the roles Skill and
   the verbs guide list what the records commit carries.
10. **M7, L2, L3 and L4, missing checks.** Add the rows and the arm the report names, and beside them: two rows for H1, two for M2, one
    that pins `WONTDO:` in the untyped prompt, and one for L1. Raise the suite's assertion floor and its line row to match.
    Each new row is seen red on its staged break, in a scratch copy, by running that row's own block and never the whole suite.

**M8, the ask unit 4 closes too early, is not the builder's.** The spec writer changes the header to `advances TOOL-aCountedHours-20` when
it folds this pass. The findings whose disposition in the report is `class:` already have their entry in the bug-class checklist, so they get no new gate.

### Constraints

The builder edits no spec. Where a repair departs from the specs of units 1 to 4, it writes a deviation record, and the spec writer
folds it after the pass. Text files near a size limit take a clause, not a paragraph. Every generated copy is rendered from its source.
Not to touch: `tools/workflows/tier2-review.js`, `tools/roles/handoff.py`, `tools/hooks/`, `tools/unattended/unattended.sh` and any other build's folder.

### Acceptance

Each item above reads as stated in its source and its render, each new row is green on the tree and was red on its break, and the
quick checks pass. No whole suite is started: the owner has not typed the opt-in.

### Assumptions

None is open. Each choice the report offered is settled in its item.
