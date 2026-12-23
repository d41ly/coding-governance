---
slug: dMendedShelf
opened: 2026-12-23
ids: TOOL-dMendedShelf-1 TOOL-dMendedShelf-2 TOOL-dMendedShelf-3 TOOL-dMendedShelf-4 TOOL-dMendedShelf-5 TOOL-dMendedShelf-6 TOOL-dMendedShelf-7 TOOL-dMendedShelf-8 TOOL-dMendedShelf-9 TOOL-dMendedShelf-10 TOOL-dMendedShelf-11
status: OPEN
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
| 7 | `TOOL-dMendedShelf-7` | the playbook render self-test fits its bound, and its instruction-units arms find the gov unit row |
| 8 | `TOOL-dMendedShelf-8` | the annotations and review-replay fixtures name their default branch, so the policy reader resolves one |
| 9 | `TOOL-dMendedShelf-9` | the roles adopter self-test's arms 31 and 36 pass and the suite fits its bound |
| 10 | `TOOL-dMendedShelf-10` | the tier2-review self-test's checklist, intensity, evidence and preset arms pass and reach their floor |
| 11 | `TOOL-dMendedShelf-11` | the foreign-prefix parity suite's own arms pass, and each red it inherits is named by the suite it re-runs |
<!-- /roster:units -->

<!-- gen:build-index -->
**Build status:** OPEN · 0 unit(s) · node d · opened 2026-12-23 · streams tooling
ids TOOL-dMendedShelf-1 TOOL-dMendedShelf-2 TOOL-dMendedShelf-3 TOOL-dMendedShelf-4 TOOL-dMendedShelf-5 TOOL-dMendedShelf-6 TOOL-dMendedShelf-7 TOOL-dMendedShelf-8 TOOL-dMendedShelf-9 TOOL-dMendedShelf-10 TOOL-dMendedShelf-11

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
| briefs | `2026-12-23-prompt-TOOL-dMendedShelf-1-brief.md` |
| card ref | `refs/gov/builds/dMendedShelf/card` |
<!-- /gen:build-routes -->
