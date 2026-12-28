# Fix brief: unit 3's fixture names a kit folder, its tick forks for a date, and its new row outgrew a role's budget

**Serves:** research DEPL-dShippedRelease-3
**Caused-by:** DEPL-dShippedRelease-3

## The prompt

> /unattended dShippedRelease

The owner's mandate, 2026-12-26. The pass legs and the role check over `11a7a913ed` name items 1 to 3.

## The brief

### Goal

FIX PASS over `DEPL-dShippedRelease-3`, which is built at `c9bbbb37df` and merged into the run's branch: repair the three findings below in one commit, and nothing else of the spec.

### Items

1. **`install-prefix (shipped surface)` is red, four spellings in `tools/govkit/kit_release.py`.** Its fixture writes `self.top / "hooks"`, `w.top / "hooks" / "pre-push"` and `w.hub / "hooks" / "pre-receive"`, and `hooks` is the name of a kit's folder, which no shipped file may spell beside a path join, a fixture included. The clone's own hook folder is any name you give `core.hooksPath`. A bare repository's is git's to answer: ask it with `git rev-parse --git-path hooks` in that repository. Change nothing the cases observe, and read the whole file for a fifth.
2. **`shell hygiene` is red, one fork spent on a date.** `run_session_tick` in `tools/runtime/session-tick.sh` prints `$(date -u +%Y-%m-%dT%H:%M:%SZ)`. Print the same UTC text with bash's own `printf '%(...)T'`, `TZ` set for that one call. The file keeps its line count or loses lines: its size row is the main loop's to add.
3. **`gov-deployer`'s static block is over its ceiling.** The row `item.kits.notes-review` of this unit joined the block the role's order prints, which reads 7152 bytes (PINNED) against `budget: 6922` in `tools/roles/agents/gov-deployer.agent.md`, as `check_roles.py` prints at `11a7a913ed`. Raise the budget to the size the check prints, as DEPL-dShippedRelease-23 set it at `2ded29917a`, and render what the role's source renders. Trim no text of the role.

### Acceptance

- `git grep -n '"hooks"' tools/govkit/kit_release.py` prints nothing beside a path join, and the cases `tag-taken` and `tag-refused` hold, run alone.
- `bash -n tools/runtime/session-tick.sh` passes, `test_session_tick` called alone holds, and the log's first line carries a UTC time of the same form.
- The rendered role file equals what its renderer writes.

### Gates

The pass legs and the role check, which the main loop runs over your commit. Run no bar, no gate leg and no `*.test.sh` suite, no `--selftest`, and no kit's `adopt-*.sh --check`. Where a hook refuses you a checker, say its verdict is owed and do not work around it.

### Non-goals

No other unit, no spec edit, no push, no merge. `.governance/install.json` and `.claude/settings.json` stay as they are, and no tag, hook or lease leaves a scratch repository.

### Limitations

- The commit message ends, in this order and with nothing after it: `Pass: DEPL-dShippedRelease-3`, `Gov-Session: 4350e87b-48b5-4861-b9cb-297ad5440f0a`, then `Co-Authored-By: Claude Opus 5 <noreply@anthropic.com>`.
- A repair that departs from the spec owes a deviation record in the same commit.
- A record states no bare figure: pin it with a commit sha or the word PINNED on its line.
- Never `git stash`. Never kill a process you did not start. Do not bump a kit version line.
