---
slug: dGradedGrowth
opened: 2026-12-20
ids: TOOL-dGradedGrowth-1 TOOL-dGradedGrowth-2 TOOL-dGradedGrowth-3 TOOL-dGradedGrowth-4 TOOL-dGradedGrowth-5 TOOL-dGradedGrowth-6 TOOL-dGradedGrowth-7 TOOL-dGradedGrowth-8 TOOL-dGradedGrowth-9 TOOL-dGradedGrowth-10 TOOL-dGradedGrowth-11 TOOL-dGradedGrowth-12 TOOL-dGradedGrowth-13 TOOL-dGradedGrowth-14 TOOL-dGradedGrowth-15 TOOL-dGradedGrowth-16 TOOL-dGradedGrowth-17 TOOL-dGradedGrowth-18 TOOL-dGradedGrowth-19 TOOL-dGradedGrowth-20
authorized-by: prompt
---

# dGradedGrowth — the twelve findings of dFreeFlow's owed follow-up review, fixed at their class

## The problem this build exists to solve

Build dFreeFlow landed without the follow-up review its policy required after a high finding. The
owner had that review run on 2026-12-20, and it confirmed 12 items in code already on main. The high
one breaks adopters: installing or updating the roles kit can turn an over-budget role from a warning
into a red on their branch, with a remedy that edits a vendored file. The mediums are a citation
check and a render that disagree, a crash on one Unicode character, test arms that cannot fail, and
red-first observations nobody recorded. The owner answered "Yes, fix all". The prompt and the brief
are recorded under `prompts/`.

## Expected improvements

- An adopter's install or update of the roles kit prints `BUDGET WARN` and passes, while a role gov
  itself grows past its budget still fails.
- The checker and the render agree on what a policy-key citation is, and an overlay's citation is
  reported against the overlay.
- Every positional and fork-scan verdict rests on text the scan read correctly.
- Every arm units 13 to 15 of dFreeFlow added has been seen red, or one ask names it.

## Detriments if this is not built

- An adopter already over a budget cannot install or update the roles kit on a green bar.
- Arms that cannot fail keep reading as coverage.

## Build-level rules

- This build edits only `tools/roles/`, `tools/playbook/positional.py`, `gov_tag.py` and `tag_index.py`,
  `tools/gate-lint/sh_hygiene.py`, their tests, READMEs and `help/` pages, `memory/project/` registry
  rows, `memory/gotchas/` classes with their map claims, and the kit versions and generated renders
  its changes owe.
- Never edited here, because dEarlyVerdict lands them: `.githooks/`, `tools/drift-audit/`,
  `tools/govkit/`, `tools/lexicon/`, `tools/memory-tree/`, `tools/workflows/`, `tools/gate-legs.json`,
  `tools/gate-lint/kit.toml` and `tools/playbook/edges.toml`. A need there is filed as an ask.
- Each arm is seen red on main's code first, then green.
- Classification at BASE (M2): units 1 to 5 MISSING. Units 1 and 2 share the roles checker and its
  suite, so they sequence; 3 and 4 are disjoint from both and from each other; 5 runs last.

## Parked decisions

none

<!-- roster:units -->

| # | Unit | Mechanism |
|---|---|---|
| 1 | `TOOL-dGradedGrowth-1` | the role growth rule grades only a source the repository owns and the base holds, measures the body whole, and every branch of it has an arm that can fail (H1, L1, M4, M5) |
| 2 | `TOOL-dGradedGrowth-2` | one citation test in `roles_lib` that the checker and the render both call, an overlay's citation noted against the overlay, and arms for every R17 outcome (M1, M2, M6) |
| 3 | `TOOL-dGradedGrowth-3` | the positional readers split git's records on newline alone, a listed row that became a handed copy says so, and the missing-roles-kit refusal has an arm (M3, L2, M7) |
| 4 | `TOOL-dGradedGrowth-4` | the fork scanner tracks quotes, so a `$(` inside single quotes is no site, and the spawn-idiom registry is re-measured (L3) |
| 5 | `TOOL-dGradedGrowth-5` | the red-first observations dFreeFlow's units 13 to 15 owed are made and recorded, and one ask names each one still owed (M8) |
| 6 | `TOOL-dGradedGrowth-10` | closing review H1, M2, L1: a source the quote reader does not model counts whole, every rule it keeps has a row that can fail, and a trap handler is code |
| 7 | `TOOL-dGradedGrowth-11` | closing review M1: a role file an adopter owns or never took from gov has its growth graded, and the base read drops git's leaked environment |
| 8 | `TOOL-dGradedGrowth-12` | closing review M3, M4, M5: the grandfathering reader's line count and the failed-grep refusal have plants, and unit 3's arms have their seen-red lines |
| 9 | `TOOL-dGradedGrowth-17` | closing review round 2: the quote reader carries what `case` and `trap` mean as it walks, in place of patterns over the text before them, and a table of cuts shows that each of its rules has a row that can fail |
<!-- /roster:units -->

<!-- gen:build-index -->
**Build status:** CLOSED · 9 unit(s) · node d · opened 2026-12-20 · streams tooling
ids TOOL-dGradedGrowth-1 TOOL-dGradedGrowth-2 TOOL-dGradedGrowth-3 TOOL-dGradedGrowth-4 TOOL-dGradedGrowth-5 TOOL-dGradedGrowth-6 TOOL-dGradedGrowth-7 TOOL-dGradedGrowth-8 TOOL-dGradedGrowth-9 TOOL-dGradedGrowth-10 TOOL-dGradedGrowth-11 TOOL-dGradedGrowth-12 TOOL-dGradedGrowth-13
ids TOOL-dGradedGrowth-14 TOOL-dGradedGrowth-15 TOOL-dGradedGrowth-16 TOOL-dGradedGrowth-17 TOOL-dGradedGrowth-18 TOOL-dGradedGrowth-19 TOOL-dGradedGrowth-20

<!-- gen:build-units -->
| Unit | Order | Tier | Status | Rev | Last change |
|---|---|---|---|---|---|
| [TOOL-dGradedGrowth-1 — the role growth rule grades only a source the repository owns against a base that holds the roles kit, measures the body whole, and has an arm for every branch](spec/2026-12-20-spec-TOOL-dGradedGrowth-1.md) | 1 | 2 | CLOSED | rev-2 | 2026-12-20 |
| [TOOL-dGradedGrowth-3 — the positional readers split git's records on newline alone, a listed row that became a handed copy says so, and the refusal for a missing roles kit has an arm](spec/2026-12-20-spec-TOOL-dGradedGrowth-3.md) | 1 | 2 | CLOSED | rev-2 | 2026-12-20 |
| [TOOL-dGradedGrowth-4 — the fork scanner reads quoting across the whole source, so text bash never runs is no site, and the spawn-idiom registry shrinks to what it then counts](spec/2026-12-20-spec-TOOL-dGradedGrowth-4.md) | 1 | 2 | CLOSED | rev-2 | 2026-12-20 |
| [TOOL-dGradedGrowth-2 — one test finds a role's cited policy keys for the checker and the render, and an overlay's citation is noted against the overlay](spec/2026-12-20-spec-TOOL-dGradedGrowth-2.md) | 2 | 2 | CLOSED | rev-2 | 2026-12-20 |
| [TOOL-dGradedGrowth-5 — the red-first observations dFreeFlow's units 13 to 15 owed are made and recorded, and one ask names each still owed](spec/2026-12-20-spec-TOOL-dGradedGrowth-5.md) | 3 | 1 | CLOSED | rev-2 | 2026-12-20 |
| [TOOL-dGradedGrowth-10 — where the quote reader meets a shape it cannot read with certainty it counts the whole source, every rule it keeps has a row that can fail, and a trap handler is code](spec/2026-12-20-spec-TOOL-dGradedGrowth-10.md) | 4 | 2 | CLOSED | rev-2 | 2026-12-20 |
| [TOOL-dGradedGrowth-11 — a role file the receipt records as the adopter's has its growth graded, and the base is read from this repository whatever git environment is inherited](spec/2026-12-20-spec-TOOL-dGradedGrowth-11.md) | 5 | 1 | CLOSED | rev-1 | 2026-12-20 |
| [TOOL-dGradedGrowth-12 — the grandfathering reader's line count and the failed-grep refusal have plants, and unit 3's arms have their seen-red lines](spec/2026-12-20-spec-TOOL-dGradedGrowth-12.md) | 6 | 1 | CLOSED | rev-1 | 2026-12-20 |
| [TOOL-dGradedGrowth-17 — the quote reader carries what `case` and `trap` mean as it walks, and an arm cuts every rule of the walk and reds where no row turns](spec/2026-12-20-spec-TOOL-dGradedGrowth-17.md) | 7 | 2 | CLOSED | rev-2 | 2026-12-20 |
<!-- /gen:build-units -->

Records: 69 bound to this build, across 4 record folder(s).

Ids no record names: none — every unit id is named by a record.

Ids no `spec-audit` record has ever named: TOOL-dGradedGrowth-1 TOOL-dGradedGrowth-10 TOOL-dGradedGrowth-11 TOOL-dGradedGrowth-12 TOOL-dGradedGrowth-17 TOOL-dGradedGrowth-2 TOOL-dGradedGrowth-3 TOOL-dGradedGrowth-4 TOOL-dGradedGrowth-5.

Ids whose spec moved past its audited revision: none — 0 of 9 unit id(s) carry a pin.
<!-- /gen:build-index -->

<!-- gen:build-order -->

| Step | Units | Parallel |
|---|---|---|
| 1 | `TOOL-dGradedGrowth-1`, `TOOL-dGradedGrowth-3`, `TOOL-dGradedGrowth-4` | no |
| 2 | `TOOL-dGradedGrowth-2` | no |
| 3 | `TOOL-dGradedGrowth-5` | no |
| 4 | `TOOL-dGradedGrowth-10` | no |
| 5 | `TOOL-dGradedGrowth-11` | no |
| 6 | `TOOL-dGradedGrowth-12` | no |
| 7 | `TOOL-dGradedGrowth-17` | no |

A step's `Parallel` yes means its units share an order; `doc.build-method#m6-passes-commits-parallelism` still sequences two of them whose write sets intersect at dispatch.
<!-- /gen:build-order -->

<!-- gen:build-edges -->

*This build declares no parent and no build declares it as one.*
<!-- /gen:build-edges -->

<!-- gen:build-routes -->

| Purpose | Read |
|---|---|
| run state | `RUN.md` |
| the units | the units table above |
| briefs | `2026-12-20-prompt-TOOL-dGradedGrowth-17-spec-brief.md`, `2026-12-20-prompt-TOOL-dGradedGrowth-17-fold.md` and 15 more under prompts/ |
| reviews | `2026-12-20-review-TOOL-dGradedGrowth-10-closing-diff-review-round2.md` (CLEAN WITH FIXES), `2026-12-20-review-TOOL-dGradedGrowth-1-closing-diff-review-round1.md` (CLEAN WITH FIXES) |
| deviation | `2026-12-20-build-TOOL-dGradedGrowth-5-deviation-7.md`, `2026-12-20-build-TOOL-dGradedGrowth-5-deviation-6.md` and 18 more under build/ |
| red-fix | `2026-12-20-build-TOOL-dGradedGrowth-3-red-fix-2.md`, `2026-12-20-build-TOOL-dGradedGrowth-3-red-fix-1.md` and 1 more under build/ |
| disposition | `2026-12-21-build-TOOL-dGradedGrowth-1-disposition-2.md`, `2026-12-20-build-TOOL-dGradedGrowth-1-disposition-1.md` |
| widen | `2026-12-20-build-TOOL-dGradedGrowth-2-widen-2.md`, `2026-12-20-build-TOOL-dGradedGrowth-11-widen-3.md` and 1 more under build/ |
| leg-tail | `2026-12-21-build-TOOL-dGradedGrowth-1-leg-tail-4.md`, `2026-12-21-build-TOOL-dGradedGrowth-1-leg-tail-3.md` and 2 more under build/ |
| flake | `2026-12-21-build-TOOL-dGradedGrowth-1-flake-3.md`, `2026-12-21-build-TOOL-dGradedGrowth-1-flake-2.md` and 1 more under build/ |
| research | `2026-12-20-build-TOOL-dGradedGrowth-1-reuse-scout.md` |
| logs | `2026-12-20-build-TOOL-dGradedGrowth-5-seen-red.md`, `2026-12-20-build-TOOL-dGradedGrowth-5-1-acceptance-ledger.md` and 12 more under build/ |
| open asks | `BACKLOG.md`, 11 open |
| card ref | `refs/gov/builds/dGradedGrowth/card` |
<!-- /gen:build-routes -->
