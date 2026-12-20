---
slug: dEarlyVerdict
opened: 2026-12-14
ids: TOOL-dEarlyVerdict-1 TOOL-dEarlyVerdict-2 TOOL-dEarlyVerdict-3 TOOL-dEarlyVerdict-4 TOOL-dEarlyVerdict-5 TOOL-dEarlyVerdict-6 TOOL-dEarlyVerdict-7 TOOL-dEarlyVerdict-8 TOOL-dEarlyVerdict-9 TOOL-dEarlyVerdict-10 TOOL-dEarlyVerdict-11 TOOL-dEarlyVerdict-12 TOOL-dEarlyVerdict-13
authorized-by: prompt
---

# dEarlyVerdict — cheap push-boundary predicates graded at the commit that would break them

## The problem this build exists to solve

dFreeFlow's run met five predicates that read only one commit's own diff or message, yet ran only at
the push boundary or the full bar. A `Red-fix:` trailer with a parenthesised detail passed pre-commit and
cost an owner-approved replay of 32 commits (DERIVED, dFreeFlow red-fix-2). A CLOSED spec re-pinned with no rev bump cost a deviation
record and a fold. A date-cutoffs value of `1` cost an owner grant. A new `*_CUTOFF` key and a
line-count population each needed a hand widen. The lander's mint commit c9e179d5 reds main's own
history today. The owner's prompt and the brief are recorded under `prompts/`.

## Expected improvements

- A commit that would need a history rewrite, a deviation fold or an owner grant is refused when it is made.
- Each check reads only the commit's own diff or message and adds under about one second to a commit.
- A measured population widens to its measured value, and a new cutoff key arms its pin in the same commit.

## Detriments if this is not built

- Each of these reds keeps surfacing at a 22-minute bar or a push, after the commits it grades are stacked.
- main's own history keeps redding the routed-commits leg on every lander mint.

## Build-level rules

- The cost rule binds every unit: a commit-time check reads only the commit's staged diff or its message,
  runs only when a staged path or a message line selects it, and adds under one second; each unit
  records its measured wall time. A heavier check stays at the push boundary.
- Nothing here changes what a gate accepts, only when it runs, except units 3, 7 and 8.
- Files this build may edit: `.githooks/commit-msg`, `.githooks/pre-commit`, and under
  `tools/memory-tree/` `commit_trailers.py`, `deviation_join.py`, `ratchet.py`, `routed_commits.py`,
  plus `tools/drift-audit/` and `tools/lexicon/`, with the records and registries their units name.
  Three sibling sessions own `tools/roles/`, `tools/hooks/scratch-guard.js`,
  `tools/memory-tree/build_records.py`, `tools/workflows/`, `skills/session-kickoff/`,
  `tools/run-gates/`, `tools/unattended/` and `tools/push-main.sh`: a need there is an ask, never an edit.
- Classification at BASE (M2): units 1 to 8 MISSING, specced from the brief under `prompts/`.

## Parked decisions

none

<!-- roster:units -->

| # | Unit | Mechanism |
|---|---|---|
| 1 | `TOOL-dEarlyVerdict-1` | commit-msg grades a `Red-fix:` trailer against the leg manifest by the RANGE half's own predicate |
| 2 | `TOOL-dEarlyVerdict-2` | pre-commit refuses a staged CLOSED or WONTDO spec edit that bumps no revision and cites no deviation record |
| 3 | `TOOL-dEarlyVerdict-3` | the deviation join reads a citation-only edit, the same value re-pinned, as immaterial |
| 4 | `TOOL-dEarlyVerdict-4` | pre-commit grades a staged date-cutoffs row's value as YYYYMMDD |
| 5 | `TOOL-dEarlyVerdict-5` | the `cutoff_keys_armed` drift pin is derived from the conf's `*_CUTOFF` keys |
| 6 | `TOOL-dEarlyVerdict-6` | lexicon grades staged `.py` and `.sh` files under `memory/builds/*/build/` at commit |
| 7 | `TOOL-dEarlyVerdict-7` | `ratchet.py widen` on a measured population sets the row to its measured value |
| 8 | `TOOL-dEarlyVerdict-8` | routed_commits exempts a lander mint commit by a trailer the lander writes |
| 10 | `TOOL-dEarlyVerdict-10` | the closing review's eight MEDIUM and one LOW findings, closed together: the staged deviation join's population and amend view, the citation form's reach, the cutoff pin's population, and the arms each refusal lacks |
<!-- /roster:units -->

<!-- gen:build-index -->
**Build status:** CLOSED · 9 unit(s) · node d · opened 2026-12-14 · streams tooling
ids TOOL-dEarlyVerdict-1 TOOL-dEarlyVerdict-2 TOOL-dEarlyVerdict-3 TOOL-dEarlyVerdict-4 TOOL-dEarlyVerdict-5 TOOL-dEarlyVerdict-6 TOOL-dEarlyVerdict-7 TOOL-dEarlyVerdict-8 TOOL-dEarlyVerdict-9 TOOL-dEarlyVerdict-10 TOOL-dEarlyVerdict-11 TOOL-dEarlyVerdict-12 TOOL-dEarlyVerdict-13

<!-- gen:build-units -->
| Unit | Order | Tier | Status | Rev | Last change |
|---|---|---|---|---|---|
| [TOOL-dEarlyVerdict-1 — the commit-msg hook refuses a `Red-fix:` trailer whose value names no leg of the staged leg manifest, by the routed-commits RANGE half's own predicate](spec/2026-12-14-spec-TOOL-dEarlyVerdict-1.md) | 1 | 2 | CLOSED | rev-2 | 2026-12-14 |
| [TOOL-dEarlyVerdict-2 — pre-commit refuses a staged material edit to a CLOSED or WONTDO spec of a cutoff build that moves no header revision and has no deviation record departing from it](spec/2026-12-14-spec-TOOL-dEarlyVerdict-2.md) | 2 | 2 | CLOSED | rev-2 | 2026-12-14 |
| [TOOL-dEarlyVerdict-3 — the deviation join reads a spec edit that only re-pins a citation, every figure kept, as no revision](spec/2026-12-14-spec-TOOL-dEarlyVerdict-3.md) | 3 | 2 | CLOSED | rev-2 | 2026-12-14 |
| [TOOL-dEarlyVerdict-4 — pre-commit grades each staged date-cutoffs row's value as a YYYYMMDD calendar date](spec/2026-12-14-spec-TOOL-dEarlyVerdict-4.md) | 4 | 2 | CLOSED | rev-2 | 2026-12-14 |
| [TOOL-dEarlyVerdict-5 — the `cutoff_keys_armed` pin is derived from the date-cutoffs ledger, so a new cutoff key needs no second widen](spec/2026-12-14-spec-TOOL-dEarlyVerdict-5.md) | 5 | 2 | CLOSED | rev-1 | 2026-12-14 |
| [TOOL-dEarlyVerdict-6 — the lexicon grades staged build instruments at commit, so a new verb offender under a build's `build/` is refused when it is committed](spec/2026-12-14-spec-TOOL-dEarlyVerdict-6.md) | 6 | 2 | CLOSED | rev-2 | 2026-12-14 |
| [TOOL-dEarlyVerdict-7 — `ratchet.py widen` on a measured population sets the row to its measured value](spec/2026-12-14-spec-TOOL-dEarlyVerdict-7.md) | 7 | 2 | CLOSED | rev-2 | 2026-12-14 |
| [TOOL-dEarlyVerdict-8 — routed-commits admits the lander's id-less mint commit by a `Gov-Mint:` trailer the lander writes, and waives the one landed mint that lacks it](spec/2026-12-14-spec-TOOL-dEarlyVerdict-8.md) | 8 | 2 | CLOSED | rev-2 | 2026-12-14 |
| [TOOL-dEarlyVerdict-10 — the closing review's nine findings: the staged deviation join reads the push's record population and the amended commit, the citation form keeps a cited path, the cutoff seed reads what drift counts, and each new refusal gets an arm that can fail](spec/2026-12-14-spec-TOOL-dEarlyVerdict-10.md) | 10 | 2 | CLOSED | rev-2 | 2026-12-19 |
<!-- /gen:build-units -->

Records: 70 bound to this build, across 4 record folder(s).

Ids no record names: none — every unit id is named by a record.

Ids no `spec-audit` record has ever named: TOOL-dEarlyVerdict-1 TOOL-dEarlyVerdict-10 TOOL-dEarlyVerdict-2 TOOL-dEarlyVerdict-3 TOOL-dEarlyVerdict-4 TOOL-dEarlyVerdict-5 TOOL-dEarlyVerdict-6 TOOL-dEarlyVerdict-7 TOOL-dEarlyVerdict-8.

Ids whose spec moved past its audited revision: none — 0 of 9 unit id(s) carry a pin.
<!-- /gen:build-index -->

<!-- gen:build-order -->

| Step | Units | Parallel |
|---|---|---|
| 1 | `TOOL-dEarlyVerdict-1` | no |
| 2 | `TOOL-dEarlyVerdict-2` | no |
| 3 | `TOOL-dEarlyVerdict-3` | no |
| 4 | `TOOL-dEarlyVerdict-4` | no |
| 5 | `TOOL-dEarlyVerdict-5` | no |
| 6 | `TOOL-dEarlyVerdict-6` | no |
| 7 | `TOOL-dEarlyVerdict-7` | no |
| 8 | `TOOL-dEarlyVerdict-8` | no |
| 10 | `TOOL-dEarlyVerdict-10` | no |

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
| briefs | `2026-12-19-prompt-TOOL-dEarlyVerdict-2-2-reuse-scout.md`, `2026-12-19-prompt-TOOL-dEarlyVerdict-2-1-prompt-writer.md` and 21 more under prompts/ |
| reviews | `2026-12-14-review-TOOL-dEarlyVerdict-1-diff-review-round1.md` (CLEAN WITH FIXES) |
| deviation | `2026-12-19-build-TOOL-dEarlyVerdict-10-deviation-16.md`, `2026-12-19-build-TOOL-dEarlyVerdict-10-deviation-15.md` and 14 more under build/ |
| red-fix | `2026-12-20-build-TOOL-dEarlyVerdict-7-red-fix-4.md`, `2026-12-20-build-TOOL-dEarlyVerdict-10-red-fix-5.md` and 3 more under build/ |
| disposition | `2026-12-20-build-TOOL-dEarlyVerdict-10-disposition-5.md`, `2026-12-20-build-TOOL-dEarlyVerdict-10-disposition-4.md` and 3 more under build/ |
| widen | `2026-12-19-build-TOOL-dEarlyVerdict-10-widen-4.md`, `2026-12-19-build-TOOL-dEarlyVerdict-1-widen-9.md` and 7 more under build/ |
| research | `2026-12-19-build-TOOL-dEarlyVerdict-2-reuse-scout.md` |
| logs | `2026-12-19-build-TOOL-dEarlyVerdict-10-1-acceptance-ledger.md`, `2026-12-14-build-TOOL-dEarlyVerdict-8-1-acceptance-ledger.md` and 8 more under build/ |
| open asks | `BACKLOG.md`, 4 open |
| card ref | `refs/gov/builds/dEarlyVerdict/card` |
<!-- /gen:build-routes -->
