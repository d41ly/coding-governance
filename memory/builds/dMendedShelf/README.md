---
slug: dMendedShelf
opened: 2026-12-23
ids: TOOL-dMendedShelf-1 TOOL-dMendedShelf-2 TOOL-dMendedShelf-3 TOOL-dMendedShelf-4 TOOL-dMendedShelf-5 TOOL-dMendedShelf-6 TOOL-dMendedShelf-7 TOOL-dMendedShelf-8 TOOL-dMendedShelf-9 TOOL-dMendedShelf-10 TOOL-dMendedShelf-11 TOOL-dMendedShelf-13 TOOL-dMendedShelf-14
---

# dMendedShelf — the shipped kits' held self-tests green again, and the shell-write scan blanks comments before it pairs quotes

## The problem this build exists to solve

Eleven held self-tests of shipped kits are red on the daily held job at `dcfa9270` (run 51049694464):
codebase-map, govkit, foreign-prefix parity, upgrade-walk, playbook render, scratch-guard,
check-wiring, annotations, review-replay, roles adopter and tier2-review. Their thirteen HIGH asks were
triaged applicable on 2026-12-23. Separately, scratch-guard's shell-write scan pairs quotes before it
blanks comments, so one apostrophe in a comment hides a role agent's later write. The prompt and the
triage are recorded under `prompts/`.

## Expected improvements

- Each suite reads green on the held job, or each red left is classed runner-environment with evidence.
- A write behind a comment's apostrophe, a PowerShell backtick or here-string, or an arithmetic shift
  yields its target to the role boundary.
- Adopters copy-installing these kits get suites that grade the kit, not a stale fixture.

## Detriments if this is not built

- The held job stays red on eleven suites, and a real regression in these kits reads as noise.
- A role agent's shell write after one apostrophe in a comment stays admitted unread.

## Build-level rules

- Every unit edits a shipped kit, so every unit is Tier-2 and an adopter contract change; no shipped
  file may name an adopter.
- Specs through `gov-spec-writer`, units through `gov-builder`; no spec audit is declared.
- Each red is classed own-code or runner-environment from the held log before it is fixed.
- No slow suite runs without the owner's typed `slow suites:`; a unit proves its arms with a hermetic
  probe of the arms it touches, and the full suite run is named owed.
- Units 1 and 2 share scratch-guard's files and run in that order; the rest are disjoint.
- The asks are not an `asks:` mandate: every one grades `no` on R4, because the grader never expands
  `{prefix}` in a `seen` locator. Each spec `closes` or `advances` its ask instead.
- Out: `tools/unattended/`, `tools/runtime/`, `tools/run-gates/` legs, the loop kit and the memory-tree
  grader, which sibling builds own.

## Parked decisions

- none

<!-- roster:units -->

| # | Unit | Mechanism |
|---|---|---|
| 1 | `TOOL-dMendedShelf-1` | scratch-guard's shell-write scan blanks comments, backslashes, PowerShell backticks and here-strings, and arithmetic shifts before it pairs quotes |
| 2 | `TOOL-dMendedShelf-2` | the scratch-guard self-test's red arms re-grounded on the hook as it stands, and its unbound `sgg_rc` fixed |
| 3 | `TOOL-dMendedShelf-3` | the check-wiring self-test's red arms re-grounded on the shipped fragments and the receipt resolver |
| 4 | `TOOL-dMendedShelf-4` | the govkit self-test's fragment-wiring fixture creates the directories it copies into |
| 5 | `TOOL-dMendedShelf-5` | the upgrade walk passes the row-duplicate pin step on a tree with no `memory/project` |
| 6 | `TOOL-dMendedShelf-6` | the codebase-map self-test: the remedy arm reads the re-spelled README, and the JS probe finds the harness's functions |
| 7 | `TOOL-dMendedShelf-7` | the playbook render self-test's instruction-units arms find the gov unit row, and its bound goes to the run-gates owner as an ask |
| 8 | `TOOL-dMendedShelf-8` | the annotations and review-replay fixtures name their default branch, so the policy reader resolves one |
| 9 | `TOOL-dMendedShelf-9` | the roles adopter self-test's arms 31 and 36 pass, and its bound goes to the run-gates owner as an ask |
| 10 | `TOOL-dMendedShelf-10` | the tier2-review self-test's checklist, intensity, evidence and preset arms pass and reach their floor |
| 11 | `TOOL-dMendedShelf-11` | the foreign-prefix parity suite's own arms pass, and each red it inherits is named by the suite it re-runs |
<!-- /roster:units -->

<!-- gen:build-index -->
**Build status:** CLOSED · 11 unit(s) · node d · opened 2026-12-23 · streams tooling
ids TOOL-dMendedShelf-1 TOOL-dMendedShelf-2 TOOL-dMendedShelf-3 TOOL-dMendedShelf-4 TOOL-dMendedShelf-5 TOOL-dMendedShelf-6 TOOL-dMendedShelf-7 TOOL-dMendedShelf-8 TOOL-dMendedShelf-9 TOOL-dMendedShelf-10 TOOL-dMendedShelf-11 TOOL-dMendedShelf-13 TOOL-dMendedShelf-14

<!-- gen:build-units -->
| Unit | Order | Tier | Status | Rev | Last change |
|---|---|---|---|---|---|
| [TOOL-dMendedShelf-1 — the shell-write scan reads comments, escapes and here-strings before it pairs quotes](spec/2026-12-23-spec-TOOL-dMendedShelf-1.md) | 1 | 2 | CLOSED | rev-4 | 2026-12-24 |
| [TOOL-dMendedShelf-10 — the tier2-review prompts keep the tokens their readers join on, and the suite reaches its floor](spec/2026-12-23-spec-TOOL-dMendedShelf-10.md) | 1 | 2 | CLOSED | rev-4 | 2026-12-24 |
| [TOOL-dMendedShelf-11 — the foreign-prefix parity suite declares every row that runs whole](spec/2026-12-23-spec-TOOL-dMendedShelf-11.md) | 1 | 2 | CLOSED | rev-2 | 2026-12-23 |
| [TOOL-dMendedShelf-3 — the check-wiring self-test's red arms re-grounded on the shipped fragments and the receipt resolver](spec/2026-12-23-spec-TOOL-dMendedShelf-3.md) | 1 | 2 | CLOSED | rev-3 | 2026-12-23 |
| [TOOL-dMendedShelf-4 — the govkit self-test's fragment-wiring fixture creates the directory it copies into](spec/2026-12-23-spec-TOOL-dMendedShelf-4.md) | 1 | 2 | CLOSED | rev-2 | 2026-12-23 |
| [TOOL-dMendedShelf-5 — a counted pin's upgrade step makes the home directory its seed needs](spec/2026-12-23-spec-TOOL-dMendedShelf-5.md) | 1 | 2 | CLOSED | rev-3 | 2026-12-24 |
| [TOOL-dMendedShelf-6 — the map's JS comment strip reads strings, and the remedy arm reads the README rule as built](spec/2026-12-23-spec-TOOL-dMendedShelf-6.md) | 1 | 2 | CLOSED | rev-2 | 2026-12-23 |
| [TOOL-dMendedShelf-7 — the playbook pins fixture spells its kit paths through the derived prefix](spec/2026-12-23-spec-TOOL-dMendedShelf-7.md) | 1 | 2 | CLOSED | rev-3 | 2026-12-23 |
| [TOOL-dMendedShelf-8 — the annotations and review-replay fixture repositories open on `main`](spec/2026-12-23-spec-TOOL-dMendedShelf-8.md) | 1 | 2 | CLOSED | rev-2 | 2026-12-23 |
| [TOOL-dMendedShelf-9 — the roles adopter self-test's arm 31 fixture carries the memory-tree modules its reader loads, and arm 36 is re-grounded](spec/2026-12-23-spec-TOOL-dMendedShelf-9.md) | 1 | 2 | CLOSED | rev-3 | 2026-12-23 |
| [TOOL-dMendedShelf-2 — the scratch-guard self-test's red arms re-grounded on the hook as it stands, and its unbound `sgg_rc` fixed](spec/2026-12-23-spec-TOOL-dMendedShelf-2.md) | 2 | 2 | CLOSED | rev-2 | 2026-12-23 |
<!-- /gen:build-units -->

Records: 116 bound to this build, across 4 record folder(s).

Ids no record names: none — every unit id is named by a record.

Ids no `spec-audit` record has ever named: TOOL-dMendedShelf-1 TOOL-dMendedShelf-10 TOOL-dMendedShelf-11 TOOL-dMendedShelf-2 TOOL-dMendedShelf-3 TOOL-dMendedShelf-4 TOOL-dMendedShelf-5 TOOL-dMendedShelf-6 TOOL-dMendedShelf-7 TOOL-dMendedShelf-8 TOOL-dMendedShelf-9.

Ids whose spec moved past its audited revision: none — 0 of 11 unit id(s) carry a pin.
<!-- /gen:build-index -->

<!-- gen:build-order -->

| Step | Units | Parallel |
|---|---|---|
| 1 | `TOOL-dMendedShelf-1`, `TOOL-dMendedShelf-10`, `TOOL-dMendedShelf-11`, `TOOL-dMendedShelf-3`, `TOOL-dMendedShelf-4`, `TOOL-dMendedShelf-5`, `TOOL-dMendedShelf-6`, `TOOL-dMendedShelf-7`, `TOOL-dMendedShelf-8`, `TOOL-dMendedShelf-9` | no |
| 2 | `TOOL-dMendedShelf-2` | no |

A step's `Parallel` yes means its units share an order; `doc.build-method#m6-passes-commits-parallelism` still sequences two of them whose write sets intersect at dispatch.
<!-- /gen:build-order -->

<!-- gen:build-edges -->

*This build declares no parent and no build declares it as one.*
<!-- /gen:build-edges -->

<!-- gen:build-routes -->

| Purpose | Read |
|---|---|
| the units | the units table above |
| briefs | `2026-12-24-prompt-TOOL-dMendedShelf-5-fold-2.md`, `2026-12-24-prompt-TOOL-dMendedShelf-5-2-spec-writer.md` and 59 more under prompts/ |
| reviews | `2026-12-24-review-TOOL-dMendedShelf-1-closing-diff-round2.md` (BLOCKED), `2026-12-23-review-TOOL-dMendedShelf-1-closing-diff-round1.md` (BLOCKED) |
| deviation | `2026-12-24-build-TOOL-dMendedShelf-10-deviation-31.md`, `2026-12-23-build-TOOL-dMendedShelf-9-deviation-20.md` and 29 more under build/ |
| change | `2026-12-24-build-TOOL-dMendedShelf-10-change-4.md`, `2026-12-24-build-TOOL-dMendedShelf-10-change-3.md` and 2 more under build/ |
| widen | `2026-12-23-build-TOOL-dMendedShelf-3-widen-6.md`, `2026-12-23-build-TOOL-dMendedShelf-3-widen-5.md` and 5 more under build/ |
| logs | `2026-12-23-build-TOOL-dMendedShelf-9-1-acceptance-ledger.md`, `2026-12-23-build-TOOL-dMendedShelf-8-1-acceptance-ledger.md` and 9 more under build/ |
| open asks | `BACKLOG.md`, 2 open |
| card ref | `refs/gov/builds/dMendedShelf/card` |
<!-- /gen:build-routes -->
