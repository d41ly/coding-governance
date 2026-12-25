# Revision — dMendedShelf: AC4 cannot hold beside the goal, because the shared view now shows writes the BASE view hid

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
DIVERGENCE: §6 AC4, with S5 in §2 and the security line of §5, cannot hold beside the §1 goal. The goal makes the one shared view read text in the shell's own order. checkCommand reads that same view through scanWriteTargets, so every write the BASE view hid from the role boundary is also hidden from the scratch verdict. When those hidden writes appear, the scratch verdict can refuse a command it admits today.

The replay found exactly that: 684,251 distinct recorded Bash and PowerShell commands, 0 new throws, 0 commands that move from refused to admitted, and 6 commands that move from admitted to refused. Two of the six are admitted again when judged under the temp root their own sessions had. The other four are refused for a write that bash itself reads as outside any quote:
- `> /tmp/x`, hidden at BASE by the apostrophe in the comment `# plant 2 - ... tC's original claim`
- `> /tmp/blk.txt`, hidden by the apostrophe in `# an ADOPTER playbook: the template's declaration`
- `cp ... /tmp/a.k` and `/tmp/b.k`, after a nested `"$(bash -c "$(awk ...)" ...)"` whose `\"` escapes the walk now reads
- `touch "$HOME/.ssh/config"` in a malformed `bash -c '...'`: an unescaped `node's` inside a python heredoc closes the outer single quote, as bash does

No build can meet both the goal and AC4: keeping these four admitted would mean keeping the old quote pairing for checkCommand alone, which is building the intersection.

What the spec would have to say, in AC4 and S5 (and in §5's security line, which says the change never widens what is admitted): no command the BASE copy admits is refused by the edited one, unless its newly read target is a write the shell itself makes outside every scratch root. Each such command is listed with its target and the spelling that hid it at BASE, judged under the temp root of the session that recorded it.

The spec is as I found it (INPROGRESS, uncommitted, from the dispatcher). The product paths are restored to HEAD, and the two deviation records I wrote are removed, nothing committed. The full built change is saved as a patch for the re-dispatch: D:/tmp/claude/s/897253455772/scratchpad/TOOL-dMendedShelf-1.patch (`git apply --check -R` passes).

### Items
1. Restate AC4 and S5 in §2, and §5's security line, as the builder words them above: the edited scan refuses no command the BASE copy admits, unless the newly read target is a write the shell itself makes outside every scratch root. Each such command is listed in the unit's deviation record with its target and the spelling that hid it at BASE, judged under the temp root of the session that recorded it. The main loop takes this wording: refusing a real write to `/tmp` or `$HOME/.ssh` that a comment apostrophe or an unread escape hid is the fix working, not a regression.
2. State in §3 that TOOL-dBoundRoles-94 closes with a recorded deviation from its accept line ("refuses no command of the node's recorded replay it admits today"): the four commands above are the deviation, each a write outside every scratch root.
3. Keep every other clause of the spec, including AC1, AC2, AC3, AC5 and AC6, which the builder's measured build already meets.

### Acceptance
The edited spec's AC4 reads as Item 1 words it and is observable by the same replay the builder ran: 0 new throws, 0 commands refused at BASE and admitted by the edit, and every command admitted at BASE and refused by the edit listed with a target outside every scratch root. The other acceptance criteria are unchanged.

### Gates
The merge bar `bash tools/run-gates/run-gates.sh` green at the push boundary, without `GATE_SELFTESTS=1`. The scratch-guard self-test is owed: no `slow suites:` has been typed in this session.

### Non-goals
- `tools/unattended/`, `tools/runtime/`, the loop kit, `tools/run-gates/` legs and the memory-tree ask grader, which sibling builds own.
- Any change to the walk's design in §4: only the acceptance wording moves.
- Keeping the old quote pairing for checkCommand alone, which is building the intersection.

### Limitations
- The unit edits a shipped kit: Tier-2, an adopter contract change, a kit version bump where shipped bytes move, and no shipped file names an adopter.
- The unit edits the hook this session runs under; the change is live at the next tool call (`memory/gotchas/settings-edit-takes-effect-mid-session.md`).
- The replay reads this node's recorded commands only; another node's history may hold other spellings.

### Reuse
- Seams: `tools/hooks/scratch-guard.js#buildCommandView` and `#scanCommandHeads`, as the spec already names them.
- Records: TOOL-dBoundRoles-7 (the role boundary reading the scan), TOOL-dBoundRoles-94's closing-review report.
