# Brief — aLeashedReaper: a run ends its own wedged process, and the quick check counts what the bar counts

**Serves:** research TOOL-aLeashedReaper-1 TOOL-aLeashedReaper-2
**Caused-by:** TOOL-aLeashedReaper-1

## The prompt

> Start all fixes that can run in parallel, dont wait

## The brief

### Goal
A run ends a wedged process of its own, logs it, and goes on; a pass-leg run that starts nothing says so and stops. The
quick check of a unit reports the fork count the merge bar reports.

### Items
1. A run may end a process itself only when the process has no parent, runs this repository's own script, is past its declared limit and was started by that same run. Every kill is logged. Another run's process is left alone, and so is one whose starter cannot be proved.
2. A pass-leg run in which no leg starts within two minutes fails and names what it waits on.
3. The quick check and the bar count the same fork sites of one file, whether or not the library it sources was touched.

### Acceptance
- A planted wedged process of the run is ended and logged, and neither hangs nor reds a bar.
- A planted wedged process of another run survives, and so does one whose starter cannot be proved.
- A pass-leg run that starts no leg exits non-zero with a named reason, and its record holds that verdict.
- The quick check and the bar report the same count for `tools/unattended/unattended.sh` with its library touched and untouched.

### Gates
The legs guarded by the files each unit touches, through `tools/run-gates/pass-legs.sh`, then the full bar once at the end.

### Non-goals
- Ending a process of another run, a process with a live parent, or anything found by a sweep of the machine.
- Changing what the tether or the process monitor's existing verbs end.
- Any change to the fork ledger's rows, and any other edit under `tools/unattended/` than the protocol sentence that lets a run end a process.
- Any landing.

### Limitations
- Many processes of other live sessions run on this machine, so every kill test targets a process the test itself started.
- `tools/unattended/` belongs to a sibling session, so the edit there is the ruled sentence in its two templates alone.
- Held self-test suites run only on the owner's typed opt-in: their arms are written and named as owed, not run.
- Other builds' folders are not edited.

### Reuse
The pinned kill of `tools/process-monitor/tether.py` (`WindowsPin`), the process table and the identity reads of
`tools/process-monitor/owner.py`, `add_health_event` in `tools/process-monitor/reap.py`, the group cleanup of
`tools/run-gates/run-gates.sh`, and the one scan entry of `tools/gate-lint/sh_hygiene.py`. The concept tests are in
`memory/builds/aLeashedReaper/build/2026-12-23-build-TOOL-aLeashedReaper-1-research-concept-tests.md`.

## Drawn from the session

> The owner asked for the fixes to start in parallel and nine sessions each build one group of its open asks. That is the owner's go for this scope.
— agent, 2026-12-23, the group order of the session that started this one

> build exactly this and nothing wider
— agent, 2026-12-23, the group order, on the ruling of 2026-12-22

## Owner confirmation

Asked: the group order names nine sessions, each building one group of the open asks of aCountedHours, this one TOOL-aCountedHours-13 and TOOL-aCountedHours-40.
Answer: Start all fixes that can run in parallel, dont wait
