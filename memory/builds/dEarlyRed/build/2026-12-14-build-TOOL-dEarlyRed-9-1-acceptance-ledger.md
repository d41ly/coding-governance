# TOOL-dEarlyRed-9 — acceptance ledger

**Serves:** log TOOL-dEarlyRed-9
**Made-by:** lease-dEarlyRed
**Caused-by:** TOOL-dEarlyRed-9

No merge bar, self-test suite or gate leg ran in this pass except the naming lexicon. Every
observation below is the builder's own probe on 2026-12-14, in its pass tree cut from base
`6d4b7e408`. AC1 to AC6 ran `python tools/run-gates/attr_cache.py` from the repository root, over the
spec's fixture under `D:/tmp/claude/s/066523575844/scratchpad/dEarlyRed/wf/er9`. The probe ran twice:
once with this pass's module, and once with the module at `4fb28718`, copied out by `git show`. AC7
runs the merge bar's runner in a fixture, which a role agent may not run. So it is owed to the main
loop at the close. The same goes for the RED-first observation of the third case of arm 7c in
`run-gates.test.sh`, which is §7's `New arm:`.

**Evidences:** TOOL-dEarlyRed-9
- AC1 — `digest` — `W` exited 0. Then `R` exited 0 and printed `status` `fail`, `rc` `1`, `index` `0`, a `digest` equal to the sha256 of `bad`, and an `out` line. The base module's `R` printed no `index` or `digest`.
- AC2 — `gate-run/r1` — with the record moved aside, `R` exited 1 and printed nothing. With the record put back, it exited 0. At `4fb28718` the same step exited 0 and printed the entry: observed first, the H2 defect.
- AC3 — `head` — each of these, done alone and then undone, made `R` exit 1 with no output: the leg row's rc set to `2`, a byte appended to the record's `0.out`, a byte appended to the cached `.out`, and the header's `head` set to forty `b`s. Two more cases did the same: `tree_clean` set to `no`, and `worktree` naming another root. After each was undone, `R` exited 0 again. At `4fb28718` every case exited 0.
- AC4 — `index` — with the entry's `index` and `digest` lines removed, `R` exited 1. At `4fb28718` it exited 0.
- AC5 — `worktrees/w` — with the record at `common/worktrees/w/gate-run/r1`, `R` exited 0.
- AC6 — `../gate-run/r1` — with the entry's `run` set to that value, `R` exited 1. At `4fb28718` it exited 0. S1's refusal was probed too: an `ok` leg row with no `0.out` wrote no entry, and the same row with `0.out` present wrote one.
- AC7 — `OWN · green at R` — owed to the main loop at the close: three bars over a one-leg fixture. This is the third case of arm 7c in `run-gates.test.sh`. The first case of that arm, whose run records are kept, is the control. It must still read `INHERITED` with ` · 1 from the cache`.
- AC8 — `check_entry_bound` — `git grep -n 'check_entry_bound'` printed lines in `tools/run-gates/attr_cache.py` (the docstring, the def and its call) and one in `memory/map/generated/symbols.json`. `git grep -c 'run record'` counted 30 lines (DERIVED by that grep) in the README and 7 in the help page. `git grep -n 'trusts its caller' -- tools/run-gates/attr_cache.py` printed nothing and exited 1.
- AC9 — `TOOL-dEarlyRed-11` — `git grep -n -e 'scratch-guard.js' -e 'gate-attr-cache' -- memory/builds/dEarlyRed/BACKLOG.md` printed one row, the ask `TOOL-dEarlyRed-11`. It names both, and carries an `accept` clause and a `seen` clause.
- AC10 — `3457` — `python tools/gate-lint/sh_hygiene.py --shell-role --measure . tools/run-gates/run-gates.test.sh` printed 3457 code lines, up from the row's 3440. That is the second field of the file's row in `memory/project/shell-role.txt`, whose last field names `2026-12-14-build-TOOL-dEarlyRed-9-widen-9`. The spawn-idiom counts for the suite were read through `sh_hygiene.scan_spawn_tree`: cat-file 27, date-fmt 1, path-subst 12, printf-subst 2, pure-fn-subst 11 and var-pipe 166. Each equals its row, so no spawn-idiom row moved.

## At the close

- AC7 — `OWN · green at R` — stays owed: the owner ruled "Land with them owed" (relayed by dFreeFlow, 2026-12-15), so arm 7c's third case is not run before landing; the wrap-up names it.
