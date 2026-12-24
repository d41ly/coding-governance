---
slug: dWaggedTail
slug-grammar: words=1-3 style=humorous date=none
opened: 2026-12-24
ids: TOOL-dWaggedTail-1
authorized-by: slug
caused-by: 519c3a79-095b-4cc9-a5f8-b74b02215d61
---

# dWaggedTail — every reader of the exhaustion row expects the tail the driver writes

## The problem this build exists to solve
TOOL-dSettledFork-1 gave each exhaustion row a tail after its cause: ` · pick <ending>`, or
` · withheld policy` for `park-for-owner`. The spend fixture and the driver suite still match a row that
ends at ` · cause spend-cap`, so both miss the row the driver writes, and the verbs guide and two help pages
still call the cause the row's end. Build dMendedMail corrected the loop kit's own plant and left these
readers out of its scope. The task and the brief are recorded under `prompts/`.

## Expected improvements
- The spend fixture's AC3 case and the driver suite's `--by spend-cap` assertion hold on the row the driver writes.
- The verbs guide and both help pages state that row whole.

## Detriments if this is not built
- Two held suites stay red on a correct driver.
- An owner reading the pages looks for a row the driver never writes.

## Build-level rules
- This README carries no grant key, so it grants nothing that a spec does not; merge and push wait for the owner's explicit ask.
- No suite under `tools/unattended/` runs in this build; its assertion is observed alone and the suite is named owed.
- No spec audit is declared.
- M2: unit 1 READY at rev-1, MISSING at 1142b3cb26. It edits two shipped kits, so it is Tier-2.
- Build dRedeemedHarness also edits `tools/unattended/unattended.sh` and its suite: reconcile with it at landing.

## Parked decisions

none

<!-- roster:units -->

| # | Unit | Mechanism |
|---|---|---|
| 1 | `TOOL-dWaggedTail-1` | the spend fixture, the driver suite, the verbs guide and two help pages each expect or state the exhaustion row with its tail |
<!-- /roster:units -->

<!-- gen:build-index -->
**Build status:** CLOSED · 1 unit(s) · node d · opened 2026-12-24 · streams tooling
ids TOOL-dWaggedTail-1

<!-- gen:build-units -->
| Unit | Order | Tier | Status | Rev | Last change |
|---|---|---|---|---|---|
| [TOOL-dWaggedTail-1 — the readers of the exhaustion row expect the tail the driver writes](spec/2026-12-24-spec-TOOL-dWaggedTail-1.md) | 1 | 2 | CLOSED | rev-1 | 2026-12-24 |
<!-- /gen:build-units -->

Records: 5 bound to this build, across 4 record folder(s).

Ids no record names: none — every unit id is named by a record.

Ids no `spec-audit` record has ever named: TOOL-dWaggedTail-1.

Ids whose spec moved past its audited revision: none — 0 of 1 unit id(s) carry a pin.
<!-- /gen:build-index -->

<!-- gen:build-order -->

| Step | Units | Parallel |
|---|---|---|
| 1 | `TOOL-dWaggedTail-1` | no |

A step's `Parallel` yes means its units share an order; `doc.build-method#m6-passes-commits-parallelism` still sequences two of them whose write sets intersect at dispatch.
<!-- /gen:build-order -->

<!-- gen:build-edges -->

*This build declares no parent and no build declares it as one.*
<!-- /gen:build-edges -->

<!-- gen:build-routes -->

| Purpose | Read |
|---|---|
| the units | the units table above |
| briefs | `2026-12-24-prompt-TOOL-dWaggedTail-1-brief.md` |
| reviews | `2026-12-24-review-TOOL-dWaggedTail-1-diff-review-round1.md` |
| logs | `2026-12-24-build-TOOL-dWaggedTail-1-seen-red.md`, `2026-12-24-build-TOOL-dWaggedTail-1-agent-ledger.md` and 1 more under build/ |
| card ref | `refs/gov/builds/dWaggedTail/card` |
<!-- /gen:build-routes -->
