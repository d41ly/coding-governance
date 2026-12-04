# Revision — aLoweredFloor: TOOL-aLoweredFloor-4's fork F1 answered by its probe, option (c)

**Serves:** research TOOL-aLoweredFloor-4
**Caused-by:** TOOL-aLoweredFloor-4

## The prompt

> 4. **`leak shapes` and `spawn budget`.** Diagnose first, by probe. Then fix at the cause so each passes inside the pool and under an agent with the same check. Demoting either to the held tier is a coverage move: propose it to the owner if no fix exists, do not do it.

The passage is lever 4 of the task this build was opened on, quoted whole.

## The brief

### Goal
Resolve TOOL-aLoweredFloor-4's fork F1 with option (c), on the probe record `2026-12-02-build-TOOL-aLoweredFloor-4-1-probe`, and rewrite the spec's design from the rule the probe names. The leg `leak shapes (every leftover ends within its bound)` then returns the same verdict whether the bar is started by a shell or by a native program such as `tools/run-gates/profile_bar.py`.

### Items
1. Section 8: F1 resolved (c), citing the probe record by its file stem. The cause as measured: when the runner is started by a native program, the `bash.exe` launcher stub between that program and the runner has no readable environment and no msys pid, so `tools/process-monitor/owner.py` gives it `UNSURE` under rule 8a in the healthy copy and the broken copy alike. The protected processes of `sibling-session`, `owner-alive` and `reused-owner-pid` are `LIVE` by rule 3 in the healthy copy. In the broken copy they fall to `LEFTOVER`, and closing step 2 (`set_protected`) holds every one of them `UNSURE` because that stub is above them. The broken copy therefore names none of them, and the case reads `the broken copy spares`.
2. Section 4: the design rewritten for that cause. The one-read poll of the earlier draft is not the cause and leaves the spec unless the writer shows it is still owed. The writer reads `scan_kin`, `set_protected`, rule 8 and its `stubs` branch in `tools/process-monitor/owner.py`, and `run_case`, `add_protected` and the fixture's launch in `tools/process-monitor/leak_shapes.py`, and states why a bar started from a shell does not meet the same hold although a launcher stub also stands above it there.
3. The fix sits where the cause is. Candidates the writer weighs, each with the test it could lose: the fixture starting its processes so that no process outside the fixture stands above them in the walk; the case reading the broken copy's verdict from a census limited to the fixture's own tree; a change to rule 8's stub branch in `owner.py` so that a launcher stub above a readable msys child is not `UNSURE`. A change to `owner.py` alters what the kit protects in production, so it is asked of the owner as a fork with its evidence and is never the silent pick.
4. The red line that prints each spared process's reading stays in scope, and gains the process step 2 names with its image and its own reading.
5. An arm that reproduces the cause without a bar: the three cases run under a native parent that starts the leg through the launcher stub, red before the fix and green after.
6. The before-figure is the red of four measured bars of four and of the probe's sixth and seventh runs; the after-figure is the leg green through `tools/run-gates/profile_bar.py`.

### Acceptance
Section 8 carries no unresolved fact question. A fork remains only where the fix would change `owner.py`, loosen an assertion, or mark a case not exercised. Every criterion names the observation that reds it.

### Gates
The spec writer's three gates. No suite run.

### Non-goals
No hold, re-tier, raised ceiling or exemption for the leg. No change to what a case plants or to the verdict it wants. No change to `tools/run-gates/profile_bar.py` that only hides the stub from this leg.

### Limitations
The self-test of the process-monitor kit is a slow suite and runs only on the owner's typed opt-in.

### Reuse
`run_case`, `add_protected`, `build_broken_kit` and the `Fixture` class of `tools/process-monitor/leak_shapes.py`; `scan_kin` and `set_protected` of `tools/process-monitor/owner.py`.

## Drawn from the session

> case owner-alive	RED: the broken copy spares 29672 listed: broken copy UNSURE (8 its native child 35640: step 2 process 29904 above it is UNSURE) source unread, healthy copy LIVE (8 its native child 35640: 3 a live ancestry to its owner); 31072 listed: broken copy UNSURE (step 2 process 29904 above it is UNSURE) source windows, healthy copy LIVE (3 a live ancestry to its owner)
— agent, the sixth probe's leg log, the three cases as a one-leg bar started through `tools/run-gates/profile_bar.py`

> ABOVE 35996 broken ['UNSURE', "8a no reader's answer for its environment could be taken", 'unread'] healthy ('UNSURE', "8a no reader's answer for its environment could be taken") row {'winpid': '35996', 'win_ppid': '23676', 'image': 'bash.exe', 'start': '134407181251182620', 'msys_pid': 'None'}
— agent, the seventh probe's leg log, the same run with the process step 2 names described

> stop waiting and continue with the build
— owner, in this session, 2026-12-02
