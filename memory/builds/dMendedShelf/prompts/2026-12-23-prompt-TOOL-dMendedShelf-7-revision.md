# Revision — dMendedShelf: TOOL-dMendedShelf-7 is revised before its dispatch, because its fork F1 is decided as option (b), because (a) and (c) need a slow suite no one has opted into

**Serves:** research TOOL-dMendedShelf-7
**Caused-by:** TOOL-dMendedShelf-7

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
FORK: TOOL-dMendedShelf-7's §8 F1 asks how the playbook render self-test comes to fit its held bound. The main loop picks (b): hand the bound's row to the build that owns `tools/run-gates/`, as an ask naming the held log of run 51049694464, and leave TOOL-aCarriedStop-6 open here, advanced by the instruction-units fix. (a) widens a non-goal into a sibling build's file and needs the owner's `slow suites:`, which has not been typed; (c) needs the same reading. P18 decides it: no work outside the build's owned area and no slow suite run without the opt-in.

### Items
1. Mark §8 F1 resolved as (b), in the fork-mark form the spec format gives.
2. Rewrite §1, §2 and §6 so the unit fixes the instruction-units arms and files the bound ask, and no criterion claims the suite fits its bound.
3. State in §3 that `tools/run-gates/selftest-budgets.txt` stays untouched and TOOL-aCarriedStop-6 stays open after this unit, advanced not closed; the status line's `closes` names no ask this unit cannot close.
4. Name the filed ask's shape in §4: an ask for the `tools/run-gates/` owner citing the held log line and run id, filed with the memory-tree kit's records door.
5. Bump the revision once and add one §9 line naming this record by its file stem.

### Acceptance
§8 holds no unresolved fork; no criterion claims the bound; §3 leaves the budgets file untouched; `check-spec-tokens.py --spec` and memory hygiene `--only 12 --spec` exit 0.

### Gates
The merge bar `bash tools/run-gates/run-gates.sh` green at the push boundary, without `GATE_SELFTESTS=1`. The unit's held suite is owed: no `slow suites:` has been typed in this session.

### Non-goals
- `tools/unattended/`, `tools/runtime/`, the loop kit, `tools/run-gates/` legs and the memory-tree ask grader, which sibling builds own.
- Any change to the spec's design beyond what the Items name.

### Limitations
- The unit edits a shipped kit: Tier-2, an adopter contract change, and no shipped file names an adopter.
- No slow suite runs in this session without the owner's typed `slow suites:`.

### Reuse
- Seams: the spec's own §10.
- Records: the held log of run 51049694464; `tools/run-gates/selftest-budgets.txt`'s header, read not edited.
