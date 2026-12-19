**Serves:** research TOOL-aTetheredBrood-40
**Caused-by:** TOOL-aTetheredBrood-40

kind: research-return

# TOOL-aTetheredBrood-40 — what ends the Git Bash identity read with exit 256 inside a bar

Run on node a on 2026-11-28, against the brief `2026-11-28-prompt-TOOL-aTetheredBrood-40-brief.md`.
A gov-researcher read the code and the Cygwin and Git sources. Another session's lander held the node,
so it ran no live test and built the instruments. The main loop ran the live probes, each a one-leg bar of
`tools/run-gates/run-gates.sh` in a scratch clone at `a08fb4f39`, under `GATE_LEGS`, with the regen check
and the turnstile off for the instrument alone. Every figure below is PINNED to those runs unless it says
DERIVED. The instruments are beside this record: `-40-probe.py`, the researcher's canary and body
probe; `-40-bisect.py`, one shell per body variant; `-40-targets.py`, one shell per target; and
`-40-conkill.py`, the console-host kill.

## Settled

- The read dies only inside the runner. `owner.MSYS_BODY` under a one-leg bar exited 256 in 6 of 10
  starts, through Git's wrapper and directly alike. Three other bodies under the same leg read 0 deaths
  in 5 of 5 starts each: a trap-first exit, a staged body that prints its ctty, pgid and masks, and a
  sleep with HUP at its default (PINNED, run m1).
- It is not a delivered SIGHUP. The body's first command is `trap '' HUP`, and the staged body read
  `SigIgn` with HUP's bit set and `ctty` empty, pgid equal to sid, and ppid 1 (PINNED, m1).
- One step kills it. A loop reading `/proc/<pid>/environ` of every process with `mapfile` died 4 of 11
  times. The same loop over `cmdline`, which takes the same cross-process request, died 0 of 11. So did the
  file reads (winpid, ppid, sid, status), 0 of 11, and the `find` over `fd`, 0 of 11 (PINNED, run b1).
  `LC_ALL=C` and a print per row change nothing: 6 of 48 dead with and without either (PINNED, run b2).
- No single target does it. Each of 87 environs read alone in a fresh shell answered (PINNED, run c1).
- The rate moves with the host. Twenty minutes after b2, the same loop died 0 of 65 times (PINNED, run b3),
  while another session's bar still ran.
- A console close does not do it. Killing the console host of a reader this probe started ended that
  reader with exit 0 (PINNED, 1 of 1).
- A second defect, separate from the read. Inside a bar the leg's serial re-run crashed in `run_pool` on
  `os.makedirs` of the bar's reused `tmp\leak` (`FileExistsError`), so the re-run never tested the read
  (PINNED, the researcher's reading of run `...-2440765` leg 129).

## Not settled

The mechanism inside Cygwin is not named, and the death is not reproducible on demand outside a full
bar. Run b4 re-ran the comparison to the end on a node no other bar held. It ran the plain environ loop,
one subshell per environ read, and `MSYS_BODY`, beside the nine legs that kept the leak shapes leg
company in both blind bars. All three read 0 deaths in 7 runs each (PINNED, run b4), while five of the
company legs timed out under the load. So the fix cannot be chosen by a run that makes the death happen.
It has to hold for a death at any row, which a staged death can show.

## What a stopped bar leaves

Stopping b4 from outside, by the tool's task stop and then `taskkill /T` on its runner, left two leg
groups running. These were `timeout -k 5s 2400 bash tools/gate-lint/fork-count.sh`, Cygwin pgid 2719734,
which was still starting a memory-hygiene child, and `timeout ... check-pass-order.sh`, pgid 2719731, with
a git child. The runner puts each leg under GNU `timeout`, which leads its own process group, and Cygwin
starts it by exec hand-off. So its Windows parent is a fork that has already exited, and a Windows tree
walk never reaches it. Each group was ended by its Cygwin pgid after a check that its cwd was the clone,
with a single-pid taskkill on each member. The groups' command lines carried relative paths, so a sweep
by command line missed them, and a sweep by `/proc/<pid>/cwd` found them.

The runner's own end does the same. Run b4's second attempt was ended by an outer `timeout 3000`
(exit 124) while two legs were inside their ceilings. The runner's TERM trap ended the runner, and the
pass-order leg's group (`timeout -k 5s 5400 bash tools/unattended/check-pass-order.sh`) and a
transition-audit retry's group (`timeout -k 5s 900 ...transition-audit.test.sh`) ran on. Both were
ended by their Cygwin pgid after a cwd check.
A sweep after a 20 s settle read 0 left (PINNED, run b4).

## Candidates, and the test that could reject each

| Id | Change | Rejecting test | Result |
|---|---|---|---|
| F1 | read each environ in its own subshell, so a death costs one row read UNSURE, not the whole read | under a one-leg bar in a death-prone window, the subshell loop dies as often as the plain loop | not decided: b4 read no death in either; costs a fork per process |
| F4 | a read that dies resumes: keep the complete records it printed, start a new read at the next row, and leave the row it died on unread, within a bound of resumes | a death staged at the Nth `mapfile` (a function that clears the HUP trap and signals itself) ends the read blind, or a row past the death reads no identity | recommended: holds for a death at any row, costs nothing without a death |
| F5 | the runner ends its legs' `timeout` groups when it ends | a runner ended inside a leg's ceiling leaves that leg's group running | separate from the read; observed in run b4 |
| F2 | run `usr/bin/bash.exe` directly with `DETACHED_PROCESS` | detached readers still exit 256 in the bar | not run |
| F3 | a fresh `leak` top directory per `run_pool` attempt | two runs under one owned TMP raise `FileExistsError` | not run; separate from the read |
| R1 | a longer retry of the whole read | both starts died on every read of both 11-27 bars | rejected |
