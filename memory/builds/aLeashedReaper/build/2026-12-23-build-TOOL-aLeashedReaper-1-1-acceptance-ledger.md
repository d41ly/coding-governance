# TOOL-aLeashedReaper-1 — acceptance ledger

**Serves:** log TOOL-aLeashedReaper-1
**Caused-by:** TOOL-aLeashedReaper-1

Two sets of observations, both of 2026-12-23 on node a. The builder ran functions and blocks cut from the built files, since the
role gate refuses the runner to a role agent. The main loop then ran the whole scripts over a scratch repository holding the built
kits, with a `ps` first on the path that never returns. Every planted process was started by the probe, and the survivors were ended
by the probe.

The closing review's fixes then moved the code. The lines for AC3, AC5, AC6 and AC8 hold what the folding pass saw of the moved parts,
again over functions cut from the built files. The main loop then ran its whole scripts once more over the fixed code: the run's own
leftover was ended and logged and the bar read GREEN, the two others lived, and a runner stuck before its first leg gave `NOT-STARTED`.

**Evidences:** TOOL-aLeashedReaper-1
- AC1 — `check_residue_gone`, `remove_descendants`, `scan_group` — each returned inside its bound with the hanging `ps` first on the
  path, and the stub was started 0 times. With one listing put back on `ps` the same call ran into its limit. In the main loop's
  whole bar the stub was never started either.
- AC2 — `write_start_record` — the bounded leg's record held its group, start, limit, session and cause; the unbounded one held `-` and
  `0` and was there while the leg ran. The whole bars wrote the same five fields.
- AC3 — `remove_group_residue` — with each `kill -9` made a no-op, the member that ignores TERM was named in `RESIDUE_LEFT`,
  `RESIDUE_ENDED` was 3, and one `tree-killed` line of source `run-gates` said so. The runner sends no end by a Windows id: the second
  `tether.py residue` call proved the member this run's own, ended it and logged one line of source `tether`. With a record of another
  session, and with the record not written again before the call, the member stayed alive and its condition was named.
- AC4 — `tether.py residue` — `residue ended`, one candidate and one end, with one `tree-killed` line of source `tether`. In the main
  loop's run a bar found the leftover of its own earlier bar, ended it, logged it and read GREEN with exit 0.
- AC5 — `residue left` — the plant survived each case and the line named the condition that failed. In the whole bar the leftover of
  another session and one with no record were both alive afterwards. A child whose live parent had called `exec` was no candidate and
  lived; once that parent was gone it was ended. A leftover of a removed scratch copy was ended with a matching record and named without
  one. Over stubs, each guard of the verb kept its one case, and with that guard cut in a copy the case went red.
- AC6 — `run-gates: NOTE` — a hang, an exit 1 and an absent `timeout` each gave one NOTE and exit 0; an absent kit, and a kit with no
  `tether.py`, gave none.
- AC7 — `NOT-STARTED` — exit 1 and one FINDING line naming `sleep` and its pid; the runner and its child were gone and a sleeper beside
  them was alive. The main loop saw the same from the whole wrapper over the whole runner, stuck before its first leg.
- AC8 — `NOT-STARTED` — absent where the runner ended by itself, whose own code stood, and where a leg started in time and ran past the
  limit. TERM to the wrapper, whose runner waited on a long child, gave exit 143 with neither left.
  It took 1 s, 12 s where the runner ignored TERM, and 40 s with the unbounded wait put back (PINNED 2026-12-23).
  In the main loop's rerun a healthy run at the shipped limit read `gates GREEN` with exit 0.
- AC9 — `grep -c "One exception: at its start a bar"` — 1 in the template and 1 in the live copy. The diff under `tools/unattended` names
  the two templates alone.
- AC10 — `grep -c "NOT-STARTED"` — 2 and 2; `residue` 5, 3 and 2; the old sentence on the exit code is gone.

The fixes of the second review, built at 4fe77d2718 and 5c521fe963, were observed on 2026-12-24 by probes over functions cut from the
scripts, each signal going only to a process the probe had started:

- AC5 — `its leg still runs` — over stubs, a candidate whose group's leader is still listed, with a whole or a partial row, was left with
  that reason; with the guard cut the case went red. The real end answered `reused` for a start that differs and for one that could not be
  read, and ended the test's own idle process by its true start.
- AC7 — `remove_runner_tree` — over the shipped code before the fix, a `-9` went to the runner's pid after its end. After it none did, and a
  second entry sent nothing. With the git dir missing, a live runner still read as live.
- AC8 — `NOT-STARTED` — absent where the runner ended by itself right at the limit, whose own code stood. Red with that rule cut.
- In the main loop, a healthy run on a host at full load was ended at the 300 s limit (PINNED 2026-12-24): the proof of the generated files
  alone had taken 229 s (PINNED 2026-12-24). The owner was asked to raise the limit and answered "Land as is".

What this does not check: the arms in `run-gates.test.sh`, `run-gates.evidence.test.sh` and the kit's `selftest.py` as suites, which start
only on the owner's typed opt-in, and the `ps` fallback of a host whose `/proc` has no `pgid` file, which never ran here.
