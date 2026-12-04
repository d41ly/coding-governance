# TOOL-aHonedLegs-3 acceptance ledger

**Serves:** log TOOL-aHonedLegs-3
**Made-by:** owner
**Caused-by:** TOOL-aHonedLegs-1

One builder pass, `d54ccc397`, over base `9fdae9e21`. No merge bar and no self-test suite ran in
it. Each line below is a probe of the changed code, or the main loop's run of the leg's own
command. Every timing was taken beside a running bar on node `a`, so each is a contended reading.

**Evidences:** TOOL-aHonedLegs-3
- AC1 — `check_strip_parity` printed `True` through the spec's probe at `d54ccc397`, run by the builder and again by the main loop.
- seen-red — `routed-commits selftest` — red `d54ccc397` — green `d54ccc397` — the probe sets `STRIP_WRAP` to the rule without `g = 0` and `check_strip_parity` returns False
- AC2 — `check_pickaxe_parity` printed `True` with the same `GIT_SPAWNS` count on both runs of the spec's probe, the builder's reading at `d54ccc397`; the main loop read `True` once more.
- seen-red — `routed-commits selftest` — red `d54ccc397` — green `d54ccc397` — the probe replaces `read_row_commits` with one returning the real answers reversed and `check_pickaxe_parity` returns False
- AC3 — `deviation_join.py --fixture --plant rotated --policy report` and the same with `--plant gen-text` printed the bytes and the exit code captured before the first edit, the builder's `cmp` at `d54ccc397`.
- AC4 — `routed_commits.py` run at `d10208f4a` in a detached worktree holding the new `deviation_join.py` and `routed_commits.py` of `d54ccc397`: `cmp` reads the whole-history output identical to the old run's, 1128941 bytes, and the output under `GATE_PUSH_BASE=4b36e4ead` identical, 1129714 bytes, exit 1 in all four runs. (DERIVED from the four `.out.txt` files of the profile wrapper)
- AC5 — `git log -S` was started 1102 times before and 1102 times after, and the wrapper counted 17321 processes before and 1138 after over whole history. (DERIVED from the wrapper's `routed-whole.json` and `new-whole.json`) The batch awk is started through `subprocess.Popen`, which the wrapper does not count, so the one awk process is the builder's probe reading, 3001 texts through 1 process, and not the wrapper's.
- AC6 — `grep -c "one awk process" tools/memory-tree/README.md` printed 1, the builder's reading.

## The walls

| Run | Old wall | New wall | Source |
|---|---|---|---|
| whole history | 1635.0 s (PINNED) | 330.5 s (PINNED) | the wrapper's `routed-whole.json` and `new-whole.json` |
| pushed range, base five commits back | 1447.7 s (PINNED) | 288.8 s (PINNED) | the wrapper's `routed-range.json` and `new-range.json` |

The new runs were taken with the node at 91 % CPU load (PINNED, `Win32_Processor.LoadPercentage`),
two other profiles and the measurement session's bar running. No quiet reading exists yet.

## Owed to the close

Every leg section 6 of the spec names, at the landing's bar. `routed-commits selftest` is a slow
suite and starts under an agent only on the owner's typed opt-in, so both arms were observed by
their probes and the suite's own run is owed.
