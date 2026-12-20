# TOOL-dEarlyRed-12 — acceptance ledger

**Serves:** log TOOL-dEarlyRed-12
**Made-by:** lease-dEarlyRed
**Caused-by:** TOOL-dEarlyRed-12

No merge bar, self-test suite or gate leg ran in this pass except the naming lexicon. Every
observation below is the builder's own probe on 2026-12-15, in its pass tree cut from base
`84b784bd1`. AC1 to AC5 fed the hook a PreToolUse payload over the spec's fixture `F`, built under
`D:/tmp/er12` by a probe script in the run's scratch directory. Each suite file there is a stand-in
that carries the text `check_suite_grant`, which is all the hook reads. The probe ran twice: once
with this pass's hook, and once with the hook at `79b244c0`, copied out by `git show`. AC6 lifted the
writer into a scratch repository under `D:/tmp/er12w`. The suite arms of §7's `New arm:` lines,
GR5 to GR8 in `tools/unattended/gate-guard.test.sh` and the close arm's `same` in
`tools/unattended/unattended.test.sh`, did not run here. Their runs and RED-first observations are
owed to the main loop at the close, and `unattended.test.sh` is a slow suite that runs only on the
owner's typed opt-in.

**Evidences:** TOOL-dEarlyRed-12
- AC1 — `gate-guard: granted ka.test.sh to session s1` — `H ka KA` exited 0, printed that line on stderr, and `G` held one line naming `ka.test.sh`. The hook at `79b244c0` did the same.
- AC2 — `kb.test.sh` — with an untracked decoy `tools/ka/kb.test.sh` under kit ka, `H ka KB` exited 0 and `G` did not exist. At `79b244c0` the same step wrote a line naming `kb.test.sh`: observed first, round 1's M2.
- AC3 — `decoy` — with the decoy committed, `H ka KB` exited 0 and `G` did not exist. At `79b244c0` it wrote the `kb.test.sh` line.
- AC4 — `suite-grants/runs/x` — with that file removed, `H ka KA` exited 0 and `G` did not exist. At `79b244c0` the same step wrote a line: observed first, round 1's M3.
- AC5 — `refs/heads/c` — with the authority's `phase` set to `BUILDING`, then its `base` set to the decoy commit's sha, then its `run-branch` set to `refs/heads/c`, `H ka KA` exited 0 and `G` did not exist each time. At `79b244c0` each step wrote a line. With the authority restored, the hook granted `ka.test.sh` again, which is the control.
- AC6 — `xRun` — the slug `x` is refused by the slug grammar, so the probe used `xRun` (deviation 18). Two calls, VERIFYING then LANDING, each returned 0, and the file held exactly `run-branch: refs/heads/b`, `phase: LANDING` and `base:` with forty `a`s. A phase of `A B`, an empty phase and the slug `../xRun` each returned 1, printed one `unattended: grant authority` line, and left the file byte-identical. Nothing was written outside `runs/`, and no staging file was left there.
- AC7 — `write_grant_authority` — `git grep -n` printed the definition and three calls: in `verb_phase` after its `witness` write and before its `stage_or_fail`, in `verb_close` after `phase LANDING` and before its `stage_or_fail`, and in `run_takeover`'s held branch after its `phase` write and before that branch's `stage_or_fail`.
- AC8 — `GR5` — the grep printed two `run_grant "GR5` lines, the GR5 check that wants `len(lines) == 2`, the `check_grant_absent` helper reading `*.tsv`, and the fixture's write of `suite-grants/runs/x`.
- AC9 — `suite-grants/runs` — the grep printed one line each in `help/slow-suites.md`, `tools/unattended/README.md` and `tools/unattended/gate-guard.js`. The map half is owed: `memory/map/generated/symbols.json` sits outside this pass's write set and is re-rendered after both passes land (deviation 19).
- AC10 — `12429` — `python tools/gate-lint/sh_hygiene.py --shell-role --measure .` printed 12429 for `unattended.sh` (row 12401), 732 for `gate-guard.test.sh` (row 707) and 17901 for `unattended.test.sh` (row 17899). The spawn-idiom counts, read through `sh_hygiene.scan_spawn_tree`, equal their rows, so no spawn-idiom row moved. The widen is owed to the main loop (deviation 19).
- AC11 — `RAISED` — `FLOOR_ASSERTIONS` in `gate-guard.test.sh` went from 239 to 252, for thirteen added assertions. In `unattended.test.sh`, `FLOOR_ASSERTIONS` went from 4394 to 4395 and `FLOOR_SHARD_1` from 738 to 739. Each has a `RAISED` comment naming the unit. The shadowed `FLOOR_ASSERTIONS=675` is left as it was (deviation 21).
