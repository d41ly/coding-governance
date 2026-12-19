# TOOL-dWellOiledMachine-999 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-999
**Caused-by:** TOOL-dWellOiledMachine-999

No merge bar and no self-test suite ran in this pass, and no command carrying a `--selftest` flag. The rest was
observed on 2026-12-19 over base `74a211cd8` with this pass's change applied. Each staged break was made in the
working tree and restored, and the diff after the restores was byte-equal to the diff before the breaks.

**Evidences:** TOOL-dWellOiledMachine-999
- AC1 — the command printed `True True True True 15`. Before the edit it printed `False False False False 11`
  (PINNED 2026-12-19).
- AC2 — `leg_factory.py --check` exited 0 and printed
  `leg-factory: fresh · 250 legs, the manifest is what --write renders` (PINNED 2026-12-19).
  `py_reads.py --guards "runtime bindings fixtures"` exited 0 with no `RED guard` line.
- AC3 — `act_binding.py --fixture --plant shell` exited 0 and printed the `ok` line for
  `PowerShell git log {Remove-Item x}`, in 20.7 s (PINNED 2026-12-19). With `{}` out of `POWERSHELL_COMPOUND_RE` it
  exited 1, and that line was the one failure. The `git grep -c` printed both files with a count of 1.
- AC4 — `door_fixture.py --case raised-case` exited 0, its last line `door-fixture: raised-case · held · exit 0`, in
  19.3 s (PINNED 2026-12-19). With the tuple back in `run_cases` it exited 1 and printed
  `door-fixture: raised-case · miss · the run ended at ValueError: substring not found`.
- AC5 — `gotchas.py --for-paths tools/memory-tree/door_fixture.py` listed `one-raising-case-ends-the-whole-run`, the
  `grep -l` printed all four paths, and `check_raised_case` is in `memory/map/generated/symbols.json`.
- AC6 — the `awk` command printed `97 1 1`.
- AC7 — `workspace.py --fixture --plant remote` printed `PASS remote`, its detail holding
  `neither refs/remotes/origin/nosuch nor refs/heads/nosuch`, in 3.2 s (PINNED 2026-12-19). With the raise
  conditional on `not branch` it printed `FAIL remote`, the named case `NOT refused` and a build branch left in `b`.
- AC8 — the `ask` row read `CLOSED` by `TOOL-dWellOiledMachine-997`. The `grep -LE` printed this spec alone before its
  header was set CLOSED, and nothing after. The diff of specs 997 and 998 since `1304074ed` printed only added rows of
  the generated records region.

**Owed to the close (M6):** the `tools/runtime/dispatch.test.sh` arm's RED and GREEN, which only that suite shows and
no leg runs; the reading of 'runtime workspace fixtures' that replaces 97 in its budget row; and the legs of the
spec's section 7, the widened 'runtime bindings fixtures' and the whole 'record door fixtures' run among them.

No deviation from the spec was needed: each path, symbol and line it cites held at the base.
