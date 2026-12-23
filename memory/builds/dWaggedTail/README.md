---
slug: dWaggedTail
slug-grammar: words=1-3 style=humorous date=none
opened: 2026-12-24
ids: TOOL-dWaggedTail-1
authorized-by: slug
status: OPEN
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
- M2 at 1142b3cb26: unit 1 MISSING. It edits two shipped kits, so it is Tier-2.
- Build dRedeemedHarness also edits `tools/unattended/unattended.sh` and its suite: reconcile with it at landing.

## Parked decisions

none

<!-- roster:units -->

| # | Unit | Mechanism |
|---|---|---|
| 1 | `TOOL-dWaggedTail-1` | the spend fixture, the driver suite, the verbs guide and two help pages each expect or state the exhaustion row with its tail |
<!-- /roster:units -->

<!-- gen:build-index -->
**Build status:** OPEN · 0 unit(s) · node d · opened 2026-12-24 · streams tooling
ids TOOL-dWaggedTail-1

<!-- gen:build-units -->
*No spec under this build carries a status header; the status above is declared in the front matter.*
<!-- /gen:build-units -->

Records: 1 bound to this build, across 1 record folder(s).

Ids no record names: none — every unit id is named by a record.

Ids no `spec-audit` record has ever named: none — every unit id has one.

Ids whose spec moved past its audited revision: none — 0 of 0 unit id(s) carry a pin.
<!-- /gen:build-index -->

<!-- gen:build-order -->

*No spec under this build declares an `order` verb; the build order is whatever its authored plan states.*
<!-- /gen:build-order -->

<!-- gen:build-edges -->

*This build declares no parent and no build declares it as one.*
<!-- /gen:build-edges -->

<!-- gen:build-routes -->

| Purpose | Read |
|---|---|
| briefs | `2026-12-24-prompt-TOOL-dWaggedTail-1-brief.md` |
| card ref | `refs/gov/builds/dWaggedTail/card` |
<!-- /gen:build-routes -->
