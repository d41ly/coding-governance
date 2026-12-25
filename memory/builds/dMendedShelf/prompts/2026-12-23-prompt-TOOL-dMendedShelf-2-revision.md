# Revision — dMendedShelf: TOOL-dMendedShelf-2 is revised before its dispatch, because the spec was drafted at BASE, before unit 1 rewrote the hook and the suite it re-grounds

**Serves:** research TOOL-dMendedShelf-2
**Caused-by:** TOOL-dMendedShelf-2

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
REGROUND: TOOL-dMendedShelf-2 was drafted at `e0f261ed` and left OPEN at order 2 behind TOOL-dMendedShelf-1. Unit 1 is now CLOSED at rev-3 (pass commit 6a242d2483): it rewrote `tools/hooks/scratch-guard.js` (`readCommandWalk` now feeds `buildCommandView`, `readHeredocBodies` and `scanCommandHeads`), added `tools/hooks/leak-rows.js`, and grew `tools/hooks/scratch-guard.test.sh` by the `scan_walk_spellings` block of 31 SW94 rows. Unit 2 edits that same suite and `scratch-guard.js#readCard`, so every citation, line and blob it carries was read against a file that has since moved.

### Items
1. Re-read `tools/hooks/scratch-guard.js` and `tools/hooks/scratch-guard.test.sh` at the build tip, and re-cite every location §2, §4 and §6 name against them, pinned to the tip's blobs.
2. Confirm each of the twelve held arms §4 classes still fails at the tip for the cause §4 gives, and that the `sgg_rc` abort still stands; a class that moved is rewritten, and an arm unit 1 already turned is recorded as such in §4.
3. Add to §3 that unit 1's SW94 rows and `scan_walk_spellings` are not this unit's to change, and to §4 where S7's `-b main` and S8's bare calls sit beside them.
4. Set the status to SPECCED, bump the revision once, and add one §9 line naming this record by its file stem and the tip it was read at.

### Acceptance
Every location the spec cites resolves in the tip's file at the line or blob it names; the status is SPECCED; §4's classes match a reading of the tip; `check-spec-tokens.py --spec` and memory hygiene `--only 12 --spec` exit 0.

### Gates
The merge bar `bash tools/run-gates/run-gates.sh` green at the push boundary, without `GATE_SELFTESTS=1`. The unit's held suite is owed: no `slow suites:` has been typed in this session.

### Non-goals
- `tools/unattended/`, `tools/runtime/`, the loop kit, `tools/run-gates/` legs and the memory-tree ask grader, which sibling builds own.
- Any change to the spec's design beyond what the Items name.

### Limitations
- The unit edits a shipped kit: Tier-2, an adopter contract change, and no shipped file names an adopter.
- No slow suite runs in this session without the owner's typed `slow suites:`.

### Reuse
- Seams: the spec's own §10, re-read at the tip.
- Records: TOOL-dMendedShelf-1's spec at rev-3, its acceptance ledger and its deviation records 1 to 4.
