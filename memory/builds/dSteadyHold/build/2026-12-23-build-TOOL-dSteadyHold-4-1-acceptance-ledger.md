# TOOL-dSteadyHold-4 — acceptance ledger

**Serves:** log TOOL-dSteadyHold-4
**Made-by:** lease-dSteadyHold
**Caused-by:** TOOL-dSteadyHold-4
**Origin:** written

No merge bar, self-test suite or gate leg ran in the pass. Every observation below is the builder's
pass-time probe on 2026-12-23, node d, in the worktree of branch `branch/records-kits-highs-9fb91f` from
base `7641afe0f7`, in Git Bash. One scratch script rebuilt the `scope` and `pgrade` fixtures by the suite's
own lines under `TMPDIR=/d/tmp/sh4`, an MSYS-form path, and ran the checker as the failing arms run it. The
suite itself is owed to the owner's `slow suites:` run. Three deviations are recorded: deviation 13, the
cause is two fixture defects and no path's spelling; deviation 14, the `TMPDIR` spelling; deviation 15, this
ledger outside Files touched.

**Evidences:** TOOL-dSteadyHold-4
- AC1 — `check-spec-tokens.py` — over the suite as it stood at `7641afe0f7`, the `scope` fixture under
  `SPEC_TOKENS_PACKETS_OF=tOne` exited 1 with one row, "2026-09-02-spec-TOOL-tOne-7.md [leg] `imaginary leg`
  — not a name in tools/gate-legs.json", then "1 unwaived hit(s), 0 stale row(s)": the SD5 and SD8 arms
  leave that spec in the same repository. The `pgrade` fixture's seed and rerun exited 1/1 with [leg] `ghost
  leg`, [path] `tools/nope2.sh` and [bar] `run-gates.sh`, then three STALE WAIVER rows, "not the key's
  fields, a count and every trailing field, TAB-separated", then "3 unwaived hit(s), 3 stale row(s)": the
  fixture's waivers were in the grammar the ledger factory refuses. The same rows and exits came back under
  the native `TMPDIR=D:/tmp/sh4`, so no row is a path's spelling and none is the runner's environment.
- AC2 — `grep -n 'mktemp -d' tools/check-spec-tokens.test.sh` — the line setting `base` is followed by its
  `cygpath -m` conversion; the probe printed `TMPDIR=/d/tmp/sh4` beside a `base` under `D:/tmp/sh4/`. No
  line of the suite puts a path under `base` on `PATH`.
- AC3 — `check-spec-tokens.py` — with the fix, the `scope` fixture under `SPEC_TOKENS_PACKETS_OF=tOne`
  exited 0, and 0 again with the `tB` waiver row added and no STALE row; `pgrade` seed read rc 0/0, same 1,
  graded 3, and rerun rc 0/0, same 1, graded 0. The closed, retired and cutoff steps each still moved the
  plain output, each making its own waiver row stale.
- AC4 — `run_packet_checker` — over a tree with no `.git/pk/runs` it printed no `No such file or directory`
  line and left `sc_runs` empty; the line as it stood at `7641afe0f7` printed one on each such run.
