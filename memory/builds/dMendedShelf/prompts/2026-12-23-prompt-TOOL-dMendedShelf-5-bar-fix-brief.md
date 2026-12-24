# Fix — dMendedShelf: the close bar's step-rows-frozen red, fixed in unit 5

**Serves:** research TOOL-dMendedShelf-5
**Caused-by:** TOOL-dMendedShelf-5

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
FIX: the close bar at 508e6f3783 reds `step-rows-frozen` (`python tools/govkit/upgrade_steps.py frozen`). Unit TOOL-dMendedShelf-5's pass commit 42149d9231 edited `tools/govkit/steps/conf_pins_to_ledger.py`, a program that landed upgrade-step rows name in their argv, and a landed step's program is frozen (principle.p38): its correction ships as a new step.

### Items
1. Restore `tools/govkit/steps/conf_pins_to_ledger.py` to its bytes at BASE e0f261ed, so every landed row that names it reads the program it landed with.
2. Ship unit 5's behaviour, the home directory a counted pin's seed needs made before the copy, as a new upgrade step: a new program and a new step row in the registry the landed rows sit in, following the registry's own grammar for adding a step and the kit epoch it requires.

### Acceptance
- F1 `python tools/govkit/upgrade_steps.py frozen` exits 0 at the build tip, and exits 1 naming the landed rows when the program's unit-5 bytes are put back.
- F2 The behaviour unit 5's AC names still holds at the build tip, observed by the probe unit 5's acceptance ledger names, now reaching the new step.
- F3 `python tools/govkit/upgrade_steps.py list` names the new step, and `python tools/govkit/step_gate.py` prints no RED line for it.

### Gates
The merge bar `bash tools/run-gates/run-gates.sh` green at the push boundary, without `GATE_SELFTESTS=1`; this pass's own leg named above green in a direct run at the build tip. No `slow suites:` has been typed in this session.

### Non-goals
- `tools/unattended/`, `tools/runtime/`, the loop kit, `tools/run-gates/` legs and the memory-tree ask grader, which sibling builds own.
- Any behaviour this unit's spec did not already ship: the pass moves where the change lives, never what it does.
- Rewriting an arm's assertion to agree with a defect.
