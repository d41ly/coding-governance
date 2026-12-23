# Two concept tests: proving a wedged process is the run's own, and the quick check's low fork count

**Serves:** research TOOL-aLeashedReaper-1 TOOL-aLeashedReaper-2
**Caused-by:** TOOL-aCountedHours-13

kind: research-return

Every figure is PINNED 2026-12-23 on node a, which eight other sessions kept busy. The only process ended in these tests was one
the test started.

## The kill: what proves a wedged process is ours

One leg script was started under `timeout`, as the runner starts a leg, and left a child that ignores the polite signal. The child
was then suspended from Windows for 6 seconds, twice, to stand in for a wedge. (PINNED 2026-12-23)

- C1. The orphan had parent 1 and a dead Windows parent, and its group id was still the id of the `timeout` that led the leg. So a
  group id written down when a leg starts proves, later, that a leftover belongs to that leg.
- C2. While suspended, `/proc/<pid>/pgid`, `ppid`, `winpid`, `sid` and `exename` all answered through bash builtins.
- C3. While suspended, `/proc/<pid>/environ` gave no environment. So the environment cannot prove the starter of a wedged process.
  The tether (`tools/process-monitor/tether.py`) proves an owner from it, which is why it left December's wedge alone.
- C4. The Windows command line still carried the full path of the script while `/proc/<pid>/cmdline` held only the shell's name.
- C5. `kill -9` was accepted while the process was suspended, and the process was gone after it resumed.
- C6. The Windows process table reads in 0.01 s and a git-bash read of every process takes 1.76 s. (PINNED 2026-12-23) Of 55 git-bash
  processes on the host, most without a parent named no session in their Windows environment either. (PINNED 2026-12-23)

Not reproduced: a wedge that hangs `ps` for every reader, as December's did. A suspended process does not do that. A test plants
it as a `ps` on the path that never returns.

**Decision.** The runner writes one small start record per leg, holding the group id, the start time, the limit, the session and the
cause. A leftover is the run's own only when its group id matches such a record of the same session or the same unattended run, and it
started inside that leg's window. The candidate that reads the process environment is dropped, because C3 shows it cannot answer.

**What still hangs.** The runner lists processes with `ps` at five places with no bound, so a wedge would stop a bar before any kill
could run. They read `/proc` through builtins instead, or a bounded call.

## The start limit

The runner's own start to its first leg took about 42 s on this loaded host (PINNED 2026-12-23), so the ruled two minutes leave room.
The start records above are also the sign that a leg started, so no second marker is needed.

## The fork count

- C7. `--spawn-idioms` over the bar's whole population: exit 0 in 9.9 s. (PINNED 2026-12-23)
- C8. Over `tools/unattended/unattended.sh` alone, as the quick check runs it: exit 1 in 7.1 s, saying the ledger declares 42 sites
  at `pure-fn-subst` and the scan measures 41. This is the fault. (PINNED 2026-12-23)
- C9. Over that file and `tools/unattended/lib-unattended.sh`: 11.4 s, with no such finding. (PINNED 2026-12-23)

The scan resolves a sourced function only among the files it was given. Two repairs were weighed: teach the scan to pull in each
sourced library, or scan the bar's own population and keep the findings that name a touched file.

**Decision.** Scan the bar's population and keep the touched files' findings. It costs about 3 s more (PINNED 2026-12-23), it cannot differ from the bar, and
it removes the narrowed try and its retry instead of adding a library lookup.
