# Fold — dMendedShelf: unit 1's four deviation records from its fix pass, folded into its spec

**Serves:** research TOOL-dMendedShelf-1
**Caused-by:** TOOL-dMendedShelf-1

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
FOLD: `memory/builds/dMendedShelf/build/2026-12-23-build-TOOL-dMendedShelf-1-deviation-24.md`, `memory/builds/dMendedShelf/build/2026-12-23-build-TOOL-dMendedShelf-1-deviation-25.md`, `memory/builds/dMendedShelf/build/2026-12-23-build-TOOL-dMendedShelf-1-deviation-26.md`, `memory/builds/dMendedShelf/build/2026-12-23-build-TOOL-dMendedShelf-1-deviation-27.md`. These are the deviation records of unit TOOL-dMendedShelf-1's pass commit cbac46b375 (its closing fix pass, with the replay records of 9bb32ac104). `build_records.py fold` handed each to the spec writer, because each fold rewrites a section.

### Items
1. Fold `memory/builds/dMendedShelf/build/2026-12-23-build-TOOL-dMendedShelf-1-deviation-24.md` into the spec of TOOL-dMendedShelf-1: rewrite the section its `Departs from` names to its `After`.
2. Fold `memory/builds/dMendedShelf/build/2026-12-23-build-TOOL-dMendedShelf-1-deviation-25.md` into the spec of TOOL-dMendedShelf-1: rewrite the section its `Departs from` names to its `After`.
3. Fold `memory/builds/dMendedShelf/build/2026-12-23-build-TOOL-dMendedShelf-1-deviation-26.md` into the spec of TOOL-dMendedShelf-1: rewrite the section its `Departs from` names to its `After`.
4. Fold `memory/builds/dMendedShelf/build/2026-12-23-build-TOOL-dMendedShelf-1-deviation-27.md` into the spec of TOOL-dMendedShelf-1: rewrite the section its `Departs from` names to its `After`.
5. Make one rev bump, rev-4, and one section 9 line naming each record by its file stem. Change no status and no criterion's label or number.

### Acceptance
- A1 (item 1) For each of the report's refuted findings 1 to 5, 8 and 9, a write behind that spelling yields its target for a role outside the target's class; the scratch verdict refuses no command of the node's recorded replay it admits today; the suite holds each spelling red against the BASE file.
- A2 (items 2 to 10) The suite's own failing arms, named in item order, pass in a hermetic probe of those arms at the build tip, each observed red at BASE first; the full suite run is owed to the owner's `slow suites:` and then to the daily held job.
- A3 (item 11) The suite's own probe-marker arms pass; every red it still prints names a suite another build owns.
- A4 Each red left standing carries a runner-environment class with the log line and the local observation that support it.

### Gates
The merge bar `bash tools/run-gates/run-gates.sh` green at the push boundary, without `GATE_SELFTESTS=1`. The eleven held suites are owed: no `slow suites:` has been typed in this session.

### Non-goals
- `tools/unattended/`, `tools/runtime/`, the loop kit, `tools/run-gates/` legs and the memory-tree ask grader, which sibling builds own, and the inherited reds item 11 names.
- New behaviour in any kit beyond what a red arm or item 1 needs.
- Rewriting an arm's assertion to agree with a defect; an arm changes only where the behaviour it pins was changed on purpose by a recorded unit.

### Limitations
- Every unit edits a shipped kit: Tier-2, an adopter contract change, a kit version bump where shipped bytes move, and no shipped file names an adopter.
- Item 1 edits the hook this session runs under; the change is live at the next tool call (`memory/gotchas/settings-edit-takes-effect-mid-session.md`).
- No slow suite runs without the owner's typed `slow suites:`.
- The asks grade `no` on R4 because `build_path_probe` in `tools/memory-tree/gen_build_index.py` never expands `{prefix}`, so they are not an `asks:` mandate; the specs `close` or `advance` them.

### Reuse
- Seams: `tools/hooks/scratch-guard.js#buildCommandView` and `#scanCommandHeads` (item 1); each suite's own fixture helpers; `tools/lib/compare_base.py` for a default branch a fixture can name (item 8).
- Records: TOOL-dBoundRoles-7 (the role boundary reading the scan), TOOL-dBoundRoles-94's closing-review report, TOOL-aLevelledCopy-10 to -24 (the held-red asks' filing).
- Recall terms used: `held self-test daily job runner fixture default branch init GOV_DEFAULT_BRANCH environment red`.
