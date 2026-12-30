# aForeignRunner — why the three legs are red on the runner and green here

**Serves:** research TOOL-aForeignRunner-1 TOOL-aForeignRunner-2 TOOL-aForeignRunner-3
**Caused-by:** TOOL-aForeignRunner-1

Measured on node `a` at `0ac52fdf`, on 2026-12-30, beside the `remote-ci` push runs of that commit (52630018084) and of the ones before it.

## How long each has been red

`gh run view <id> --log-failed` over twelve push runs from 2026-12-06 to 2026-12-29:

- `spawn budget` is red in all twelve, each time `check-wiring · measured 48 · ceiling 46`.
- `brief-recorded` timed out twice in eleven of the twelve. In run 50872306367, of 2026-12-21, it passed.
- `record causes` first fails in a run after 2026-12-28, the `root-until` date of the `build-readme` and `claim` rows in `tools/memory-tree/record-kinds.toml`.

## TOOL-aForeignRunner-1 — a clone is asked about sessions it never held

- `record_causes.py`'s `check_cause_target` answers `this node holds no <class> <id>` for any native target its resolver does not print. The `session` resolver, `read_session_ids`, prints the stems of `<git-common-dir>/gov/session-bindings/*.md`, a folder no clone and no push carries.
- A fresh clone of main on this same node prints the runner's finding: three `causes` lines and `3 causeless · 175 orphan(s)`. So the machine's identity does not decide it, the clone does.
- Another developer's node fails the same way: its folder holds its own sessions and none of this node's. `intake-key` reads the clone's `requests/*.intake` and `refs/gov/requests/*`, and `act` reads `refs/gov/bindings/*`. A plain clone fetches none of them.
- Every binding opens with a `node:` line. The 38 here all read `node: a`, and a build slug's first letter is its node (`gen_build_index.derive_front_matter`). So a clone can say that a cause of build `aX` is absent exactly where it holds a binding written on node `a`.

## TOOL-aForeignRunner-2 — a branch no developer machine takes

- `check_skill_install` in `tools/check-wiring.sh` returns early where `~/.claude/skills/session-kickoff` is absent, and first asks whether the write gate is wired: `matchers_of scratch-guard.js '' PreToolUse | grep -qwE ...`, a two-process pipeline. Where the skill is installed that line is never reached.
- `check_routed` asks the same question in the same words on every run, before it.
- With `HOME` set to an empty directory the count here is 48, and `--sites` differs from the plain run by two forks at line 2453 of that script alone, `tools/check-wiring.sh@5cebe99c:2453`. With only the global git config nulled it is 46.
- The three sites the leg printed are the largest and not the cause: each has the same count in both runs.
- The other seven rows measure their ceilings exactly under an empty `HOME`, so none of them reads it.

## TOOL-aForeignRunner-3 — a cold run starts a dozen processes for each of two thousand units

- The verdict store lives in the git dir, keyed by the bytes of the leg, its library and the driver. A runner's clone has none, so it regrades every unit. A push bar here grades only the commits past the advertised tip, so it never meets the cold run.
- The population is 2128 closed units in 100 builds past the cutoff, over 17400 commits. `build_commit` walks the whole range for each unit: 18966894 loop steps, at 22 microseconds each, 426 seconds.
- Each candidate commit costs one `git show --name-only` and two `grep`s, 78 ms together here. Each unit then starts a `git show` of the run-state file, an `awk`, a `printf | grep`, an `ls-tree | awk | head` and command substitutions besides, at about 75 ms a process.
- So the processes are the larger part and the walk the smaller. A runner's fork costs more than one here.
- `check-pass-order.sh` asks the same `build_commit` and passes on the runner only because its ceiling is 5400 s (PINNED 2026-12-30).
- Measured whole: a cold run in a fresh clone at `0ac52fdf` took 1979 s on this node, more than twice the ceiling, exit 0. An instrumented copy split it: the walk 723 s, grading a unit once its build commit is known 659 s, reading the run-state file and its claim at that commit 427 s, the first pass over the builds 136 s, loading the subject cache 12 s, the store 13 s. All PINNED 2026-12-30.
- It graded 2128 units: 241 unbuilt in range, 7 built after their run finished, 8 that entered the later-commit walk. The later-commit walk took 6 s. All PINNED 2026-12-30.
