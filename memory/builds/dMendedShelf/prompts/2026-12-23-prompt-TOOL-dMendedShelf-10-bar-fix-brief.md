# Fix — dMendedShelf: the close bar's step-gate red, fixed in unit 10

**Serves:** research TOOL-dMendedShelf-10
**Caused-by:** TOOL-dMendedShelf-10

## The prompt

> Background (from the session that started this one):
> A status review on 2026-12-23 (node d, worktree nostalgic-wing-da7063, BASE e0f261ed = origin/main) triaged the 134 open BLOCKER and HIGH asks of `coding-governance`: 45 were stale, closed by the reviewing session, and 89 were applicable, split into six builds by kit area, each in its own session as the owner asked. Each session runs `/session-kickoff` and follows `AGENTS.md`. The held asks come from remote-ci.yml's daily scheduled job, whose latest run at dcfa9270 has 75 of 155 suites red. Slow suites run only on the owner's typed `slow suites:` opt-in.
>
> Task:
> Open and carry one gov build for these HIGH asks on the shipped kits `tools/codebase-map/`, `tools/govkit/`, `tools/playbook/`, `tools/hooks/`, `tools/roles/`, `tools/workflows/` and the review-replay and annotations kits.
>
> A. Held suites, red on daily held run 51049694464 at `dcfa9270`:
> - codebase-map kit selftest: TOOL-aLevelledCopy-10
> - govkit selftest: TOOL-aLevelledCopy-14
> - foreign-prefix parity (every self-test at three prefixes): TOOL-aLevelledCopy-11
> - upgrade-walk: TOOL-dCalibratedLens-52
> - playbook render selftest: TOOL-aCarriedStop-6
> - scratch-guard self-test: TOOL-aCarriedStop-7
> - check-wiring self-test: TOOL-aCarriedStop-5
> - annotations selftest: DEPL-dBlankedReceipt-11
> - review-replay selftest: DEPL-dBlankedReceipt-7
> - roles adopter self-test: TOOL-dQuietDisk-49
> - tier2-review self-test: TOOL-aTetheredBrood-32, TOOL-dBoundRoles-105
>
> B. TOOL-dBoundRoles-94: in `tools/hooks/scratch-guard.js`, `scanCommandHeads` still calls `buildCommandView` before it blanks comments (checked 2026-12-23). So a quote inside a comment, a PowerShell backtick or here-string, or an arithmetic shift mis-pairs the shell-write scan. Meet the ask's accept line.
>
> Steps:
> 1. Run `/session-kickoff` first: mint your node-d slug and open the build, its roster claiming these ids.
> 2. Specs go through `gov-spec-writer`, units through `gov-builder`. Shipped-kit edits are Tier-2 and an adopter contract change, and shipped files may not name an adopter.
> 3. Triage A from `gh run view 51049694464 --log-failed`: class each suite own-code vs runner-environment before fixing.
>
> The held suites are slow. Run them only on the owner's typed `slow suites:` opt-in in this session; without it, warn that the run is owed. Editing scratch-guard changes the hook this session runs under; read `memory/gotchas/settings-edit-takes-effect-mid-session.md` first.
>
> Done means: the suites green or classed environment, B met, and every listed ask closed.

## The brief

### Goal
FIX: the close bar at 508e6f3783 reds `step-gate` (`python tools/govkit/step_gate.py`). Unit TOOL-dMendedShelf-10's pass commit a5c8bdc3ab deleted four instruction units, `unit.harness.tier2-review.checklist-item.p1`, `unit.harness.tier2-review.fold-subject-diff.p1`, `unit.harness.tier2-review.fold-subject-none.p1` and `unit.harness.tier2-review.fold-subject-same.p1`, and no `[[upgrade]]` or `[[retired]]` row names any of them in the surfaces step_gate.py reads.

### Items
1. Witness each of the four vanished units with the row step_gate.py's `read_witnessed_members` accepts: a `[[retired]]` row where the unit left the adopter surface with nothing replacing it, an `[[upgrade]]` row where an adopter's copy must be moved, each naming unit TOOL-dMendedShelf-10 as its cause, in the file and grammar that reader reads.

### Acceptance
- F1 `python tools/govkit/step_gate.py` exits 0 at the build tip and prints 0 RED lines; with one of the four rows removed it exits 1 naming that unit.
- F2 `python tools/govkit/upgrade_steps.py frozen` stays green at the build tip.

### Gates
The merge bar `bash tools/run-gates/run-gates.sh` green at the push boundary, without `GATE_SELFTESTS=1`; this pass's own leg named above green in a direct run at the build tip. No `slow suites:` has been typed in this session.

### Non-goals
- `tools/unattended/`, `tools/runtime/`, the loop kit, `tools/run-gates/` legs and the memory-tree ask grader, which sibling builds own.
- Any behaviour this unit's spec did not already ship: the pass moves where the change lives, never what it does.
- Rewriting an arm's assertion to agree with a defect.
