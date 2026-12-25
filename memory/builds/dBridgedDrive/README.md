---
slug: dBridgedDrive
slug-grammar: words=1-3 style=humorous date=none
opened: 2026-12-25
ids: TOOL-dBridgedDrive-1
authorized-by: prompt
caused-by: 5aef20dd-7641-42b6-b325-558b6e0cc2b4
---

# dBridgedDrive — a path spelled relative to a repository answers when the two sit on different drives

## The problem this build exists to solve
On Windows `os.path.relpath` raises `ValueError` when its two paths sit on different drives. `tools/playbook/tag_index.py#derive_context` calls it twice with no guard, so every record read over a repository on another drive than the kit ends in that error. On node d the repository is on `C:` and the temp folder on `D:`, and four cases of `python tools/runtime/spend.py --fixture` fail with it. The callers that do handle it each spell their own answer.

## Expected improvements
- The tag index answers over a repository on any drive, so a fixture in the temp folder grades the rule it names.
- Each kit derives such a path through one block, with one answer across drives.
- The next bare call that can meet two drives reds a leg of its own, which every bar runs.

## Detriments if this is not built
- A fixture on a node whose temp folder is on another drive fails for a reason of its own, and hides a real break.
- Each new caller repeats the crash until somebody runs it from the other drive.

## Build-level rules
- One unit, Tier 2: it changes several kits. No spec audit was declared.
- The cap case of `spend.py --fixture` fails on main for a reason `dWaggedTail` carries, so only the cases that print the mount error are judged here.
- No suite under `tools/unattended/` runs, and no other slow held suite runs without the owner's typed `slow suites:`.
- Merge and push each wait for the owner's explicit ask.

## Parked decisions

none

<!-- roster:units -->

| # | Unit | Mechanism |
|---|---|---|
| 1 | `TOOL-dBridgedDrive-1` | one carried block derives a path relative to a root, absolute where no relative path exists, and a ban reds a bare call that can meet two drives |

<!-- /roster:units -->

<!-- gen:build-index -->
**Build status:** CLOSED · 1 unit(s) · node d · opened 2026-12-25 · streams tooling
ids TOOL-dBridgedDrive-1

<!-- gen:build-units -->
| Unit | Order | Tier | Status | Rev | Last change |
|---|---|---|---|---|---|
| [TOOL-dBridgedDrive-1 — a path spelled relative to a root answers when the two sit on different drives](spec/2026-12-25-spec-TOOL-dBridgedDrive-1.md) | — | 2 | CLOSED | rev-2 | 2026-12-25 |
<!-- /gen:build-units -->

Records: 21 bound to this build, across 4 record folder(s).

Ids no record names: none — every unit id is named by a record.

Ids no `spec-audit` record has ever named: TOOL-dBridgedDrive-1.

Ids whose spec moved past its audited revision: none — 0 of 1 unit id(s) carry a pin.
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
| the units | the units table above |
| briefs | `2026-12-25-prompt-TOOL-dBridgedDrive-1-fix-round2.md`, `2026-12-25-prompt-TOOL-dBridgedDrive-1-fix-round1.md` and 7 more under prompts/ |
| reviews | `2026-12-25-review-TOOL-dBridgedDrive-1-diff-review-round2.md` (CLEAN WITH FIXES), `2026-12-25-review-TOOL-dBridgedDrive-1-diff-review-round1.md` (CLEAN WITH FIXES) |
| deviation | `2026-12-25-build-TOOL-dBridgedDrive-1-deviation-4.md`, `2026-12-25-build-TOOL-dBridgedDrive-1-deviation-3.md` and 2 more under build/ |
| red-fix | `2026-12-25-build-TOOL-dBridgedDrive-1-red-fix-1.md` |
| widen | `2026-12-25-build-TOOL-dBridgedDrive-1-widen-2.md`, `2026-12-25-build-TOOL-dBridgedDrive-1-widen-1.md` |
| logs | `2026-12-25-build-TOOL-dBridgedDrive-1-role-metrics.tsv`, `2026-12-25-build-TOOL-dBridgedDrive-1-agent-ledger.md` and 1 more under build/ |
| card ref | `refs/gov/builds/dBridgedDrive/card` |
<!-- /gen:build-routes -->
