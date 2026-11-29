# Brief — TOOL-aTetheredBrood-40: who sends SIGHUP to the Git Bash identity read inside the full bar

**Serves:** research TOOL-aTetheredBrood-40
**Caused-by:** TOOL-aTetheredBrood-40

## Owner confirmation

Asked: How should the held landing go?
Answer: Research SIGHUP first

## The prompt

The whole prompt is the record `2026-11-25-prompt-TOOL-aTetheredBrood-1-brief.md`; its passage this unit serves:

> - D2 The catalogue is a permanent gate leg.

## The brief

### Goal
Find what ends the Git Bash identity read with SIGHUP (exit 256) inside a full bar on node a, so the leak shapes leg can read its verdicts there. Name the sender, or the condition that makes Cygwin raise SIGHUP, with a test that reproduces it and one that removes it.

### Evidence
- Two close bars on 2026-11-27 read every leak shape NOT EXERCISED: `a blind sweep, twice: tether: BLIND ... git-bash: C:/Program Files/Git/bin/bash.exe: exit 256`. The runs are `unattended-179578842115945925925-2307621`, beside another session's bar, and `unattended-1795801130993636943-2440765`. The second read blind on its first run and on its serial re-run (PINNED, those runs' leg 129 outputs).
- The same leg run directly, `python tools/process-monitor/leak_shapes.py --check` in a kill-on-close job, read 0 NOT EXERCISED beside another session's bar (PINNED, 2026-11-27). AC7's load wrapper, under 16 burners and 8 fork loops, read 3 of 3 green (PINNED).
- `research/2026-11-27-build-TOOL-aTetheredBrood-21-1-research.md`, observation 1, rules out a console close and a broadcast in 240 s quiet (PINNED, that record). It names a Cygwin `kill` aimed at the reader's pid or group as what remains.
- The bar's suites signal HUP only to their own `$$`. `reap.py` signals with `-9` and a taskkill backstop.

### Items
1. Reproduce inside the runner with the least of the bar. Run `tools/run-gates/run-gates.sh` with a leg manifest that holds the leak shapes leg alone, then the leg beside the legs that run with it in the bar's chunk. Find the smallest set that turns the read blind.
2. Find the sender, or the condition: a HUP-trapping canary process beside the read, per-process exit status, and what the runner does around a leg (`timeout`, process groups, its traps, its teardown reap).
3. Name the candidate fixes and the test that could reject each one, as `-21-1-research.md` did.

### Acceptance
The record names the cause with a reproducing run and a removing run, or says it was not found and what was ruled out. Every figure is PINNED to a run.

### Gates
None; the research writes no repository file.

### Non-goals
- Any edit to the repository.
- Any change to the runner, `tools/loop/position.py` or `tools/memory-tree/routed_commits.py`.
- Any process of this machine ended but the fixtures the research starts.

### Limitations
C1 to C9 of the build's prompt. C8: no bar subset while another session's bar or lander runs on node a, and no leftover from the research.
