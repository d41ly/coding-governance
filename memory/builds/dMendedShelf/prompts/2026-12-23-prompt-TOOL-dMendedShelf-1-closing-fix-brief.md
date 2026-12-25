# Fix — dMendedShelf: the closing review's blocker B1 and high H1, fixed in unit 1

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
FIX: items B1 and H1 of the closing diff review `memory/builds/dMendedShelf/reviews/2026-12-23-review-TOOL-dMendedShelf-1-closing-diff-round1.md`, both caused by unit TOOL-dMendedShelf-1's pass commit 6a242d2483. Read both items whole in that record: each names its place, its consequence and the fix its skeptic judged sound. H1 rides this pass because the suite it re-grounds reds the merge bar.

### Items
1. B1: a heredoc inside a double-quoted `$( )` or backtick run must not hide a later write from the shell-write arm of `tools/hooks/scratch-guard.js`. readCommandWalk reads a substitution inside a quoted run with the same walk, so a heredoc opener and body there are found and blanked as bash parses them; where the walk cannot read it, a role agent's call fails closed. Add the record's command, a heredoc whose body holds a `"` inside `x="$( )"` followed by a redirect to a protected path, as a `scratch-guard.test.sh` arm, and a row family nesting each construct the walk reads (heredoc, comment, here-string, escape) inside `"$( )"` and inside backticks, each followed by such a redirect. Every row yields the redirect target.
2. H1: re-ground the scratch-guard self-test on the shipped `tools/hooks/leak-rows.js`. Retarget the red-twin step row 'the quoted-text view' to the text leak-rows.js now holds, and retarget 'the comment cut' to a staged cut of readCommandWalk's `#` rule in scratch-guard.js that makes leak-rows miss the comment-led idles. Re-ground the AC8 parity cross so the comment-led idles no longer compare against a view the walk changed by design, naming what the cross no longer checks. Change the verdict-line count only by the rows added or removed.

### Acceptance
- F1 (item 1) The record's command yields `protected/f.txt` as a redirect target at the build tip and `[]` at 6a242d2483, observed by a node probe of scanWriteTargets; every nested row yields its target.
- F2 (item 2) The scratch-guard self-test prints no FAIL line from the red-twin rows or the AC8 cross at the build tip; each retargeted twin, applied, turns its row red.
- F3 No command of the node's recorded replay that the scratch verdict admits at 6a242d2483 is refused at the build tip.
- F4 The full scratch-guard self-test run is owed to the owner's `slow suites:`; the pass observes its touched arms in a hermetic probe.

### Gates
The merge bar `bash tools/run-gates/run-gates.sh` green at the push boundary, without `GATE_SELFTESTS=1`. No `slow suites:` has been typed in this session.

### Non-goals
- Every other item of the review record: M1, M2, L1 and L2 carry to the exit.
- `tools/unattended/`, `tools/runtime/`, the loop kit, `tools/run-gates/` legs and the memory-tree ask grader, which sibling builds own.
- Rewriting an arm's assertion to agree with a defect.
