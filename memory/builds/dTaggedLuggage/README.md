---
slug: dTaggedLuggage
slug-grammar: words=1-3 style=humorous date=none
opened: 2026-12-25
ids: TOOL-dTaggedLuggage-1
status: OPEN
authorized-by: slug
asks: TOOL-dFurnishedOrders-125
caused-by: e6fc8dcb-ebf6-41b1-a5d7-c9b340ca701c
---

# dTaggedLuggage — a role metrics file travels with the label that says whose it is

## The problem this build exists to solve
`handoff.py agents --write` creates `<date>-build-<id>-role-metrics.tsv` in a build's `build/` folder. The
writer, `write_role_metrics` in `tools/roles/handoff.py`, puts no Serves line in it. Memory hygiene check 21
grades every dated file there, so the build that commits the command's own output reds its next bar. The
undated-artifact exemption covers undated names only. No such file is on main yet; build dRedeemedHarness
met the red on its branch and typed the two lines in by hand. The task is recorded under `prompts/`.

## Expected improvements
- The documented command writes a file the memory hygiene gate accepts with no hand edit.
- The writer states a record's binding the way every other non-markdown record states it, so the check keeps its reach.

## Detriments if this is not built
- Each build that commits its role metrics reds the hygiene leg once and repairs the file by hand.
- A build that leaves the file out loses the counts it was asked to record.

## Build-level rules
- This README carries no grant key, so it grants nothing that a spec does not; merge and push wait for the owner's explicit ask.
- The roles adopter self-test and the memory hygiene self-test are held suites: each runs only on the owner's typed `slow suites:`, else named owed.
- Check 21 and its filter are not edited: no exemption is added and no record leaves its population.
- No spec audit is declared.
- M2 at 0561beeb: unit 1 MISSING, specced from the brief under `prompts/`.

## Parked decisions

none

<!-- roster:units -->

| # | Unit | Mechanism |
|---|---|---|
| 1 | `TOOL-dTaggedLuggage-1` | `write_role_metrics` opens the file with the comment-prefixed Serves and Caused-by lines, re-derived on every write as the agent ledger's are |
<!-- /roster:units -->

<!-- gen:build-index -->
**Build status:** OPEN · 0 unit(s) · node d · opened 2026-12-25 · streams tooling
ids TOOL-dTaggedLuggage-1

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
| briefs | `2026-12-25-prompt-TOOL-dTaggedLuggage-1-brief.md` |
| card ref | `refs/gov/builds/dTaggedLuggage/card` |
<!-- /gen:build-routes -->
