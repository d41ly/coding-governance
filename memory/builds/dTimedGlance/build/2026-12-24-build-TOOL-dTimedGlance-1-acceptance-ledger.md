# TOOL-dTimedGlance-1 — acceptance ledger

**Serves:** log TOOL-dTimedGlance-1
**Caused-by:** TOOL-dTimedGlance-1

This pass ran no merge bar, no suite and no slice of one. The one gate it ran is the naming lexicon, which exits 0 over
the tree. It started from base `5d9d49a8a6`. Every run below is on node d. "The table probe" is §4's driver over the
block as it stands in the evidence suite, cut out to a scratch file, so it carries deviations 1 and 2. A staged break
is a scratch copy of the runner, never an edit of the tree.

**Evidences:** TOOL-dTimedGlance-1
- AC1 — `sleep` — all eight cases printed `ok` in each of eight runs in a row, 13 s to 15 s each (PINNED, 2026-12-24).
  Over the base's runner all eight printed `FAIL` with `nothing inside the wait`, in 130 s (PINNED, 2026-12-24). With
  the kill line out all eight printed `FAIL`, each naming a live pid.
- AC2 — `steady` — all eight printed `ok` in the same runs, `steady:start` with `delegating`. With `read_ps_table`
  returning 3 before it asks, all eight printed `FAIL`. Over a `ps` whose `-ef` always dies of a signal they still
  printed `ok`; the spec's own stub printed `FAIL` for four of them there.
- AC3 — `failrows` — all three printed `ok`. With a failure returned as 0 and its rows kept, all three printed `FAIL`.
- AC4 — `asked=1` — read for `sleep:wall`, `sleep:teardown` and `sleep:live`. With the line that sets `PS_BREACHED` out,
  those three and no other printed `FAIL`. With one pass's declaration out, that pass's own case alone did, for each of
  the three. With the second `ps` form tried after a breach, `sleep:group` and `sleep:residue` did.
- AC5 — `ps gone` — the stop probe printed it with a caller rc of 143, 137 and 143 for `TERM`, `KILL` and `group`. With
  the kill line out it printed `ps alive` for all three. `measure_foreign`, sliced with the helper, left `census.ps`
  present and empty under the real `ps` and under one that hangs, which it gave up on after 10 s (PINNED, 2026-12-24).
- AC6 — `test_foreign_parity` — both lines printed `ok`. With `measure_foreign` sliced alone both printed `FAIL`, the
  count reading `unknown`.
- AC7 — `grep -c 'read_ps_table' tools/run-gates/run-gates.test.sh` — printed 4 at `2b062de3`.
- AC8 — `read_ps_table` — the grep printed one line, inside that function. Over the base's runner it printed six.
- AC9 — `left processes running` — the runner counts 0. The README counts `did not answer` 2 times, and the floor reads
  447, all at `2b062de3`.
- AC10 — `same` — the lookup probe over the runner of `0747fceb97` and the changed one printed `in 1`, `out 0` and
  `absent 0`, each with main's own text, and then `same` (PINNED, 2026-12-25). With the function's `PROCMON_OK=1` out,
  and with the block's call out, it printed `differ` and no `same`. AC8's grep still prints one line there.
  `losses=0` — the merge-loss check over `0561beeb0b..2b062de3` exited 0 and printed it, with `restored=1`. Over
  the range ending at `0747fceb97` it named `resolve_procmon_scope` and printed `losses=1`.

What stays uncertain: in 21 runs of the block beside a loop that ran `ps` without a pause, most of them three at once,
2 cases of 399 read red (PINNED, 2026-12-24), a `steady:residue` and a `steady:teardown`. In both the caller answered
silent with a child still alive, which fits an MSYS `ps` that answered with rows missing. The cause was not
established, and no run without that loop showed it once the children were waited for.

Owed to the close: the whole runs of `run-gates evidence`, `run-gates canary` and `measure-legs selftest`, which wait
for the owner's typed opt-in.

Seen red at the main loop, the block of §4 cut out and run alone, the suite itself not run:

- seen-red — `run-gates evidence` — red `460bcef539` — green `460bcef539` — the runner at `5d9d49a8a6`: all eight `sleep` cases and all three `failrows` cases; no `steady` case
- seen-red — `run-gates evidence` — red `460bcef539` — green `460bcef539` — `read_ps_table` answering 3 before it asks: all eight `steady` cases and all eight `sleep` cases
- seen-red — `run-gates evidence` — red `460bcef539` — green `460bcef539` — the `PS_BREACHED` declaration taken out of `run_outstanding_reap`, `arm_wall` and `check_residue_gone` in turn: `sleep:teardown`, `sleep:wall` and `sleep:live`, each alone
