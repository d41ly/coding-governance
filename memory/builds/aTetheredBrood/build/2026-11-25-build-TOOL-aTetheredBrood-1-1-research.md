**Serves:** research TOOL-aTetheredBrood-1 TOOL-aTetheredBrood-2 TOOL-aTetheredBrood-3 TOOL-aTetheredBrood-4 TOOL-aTetheredBrood-5 TOOL-aTetheredBrood-6 TOOL-aTetheredBrood-7
**Caused-by:** TOOL-aTetheredBrood-1

kind: research-return

# aTetheredBrood — the leak shapes reproduced, and the candidate designs measured

Run on node a on 2026-11-25, Windows 11, Git Bash. Every figure below is PINNED to that day and
machine. Nothing but the fixtures' own processes was ended.

## Method

`2026-11-25-build-TOOL-aTetheredBrood-1-leaklab.py` runs each shape under a fake owner process that
has been put in a Windows job object. The job is the ORACLE: its membership is kept by the kernel,
is inherited, and is independent of everything under test (environment, process group, parent
edges). It carries no kill-on-close limit while a shape runs, so it reaps nothing itself. The lab
ends only its own job.

## The shapes on the base

| Shape | How the call ended | Left alive 4 s later (PINNED) |
|---|---|---|
| `read -t 1 < <(tail -f /dev/null)`, three iterations | exit | 3 `tail`, one per iteration |
| `sleep 300 &`, with and without redirects | exit | 1 |
| `python ... &` | exit | 2, a Git Bash stub and python |
| `tail -f /dev/null \| head -c 0` | call hangs, then stopped | 1 `tail` |
| `tail -f file \| grep -m1 hit` | call hangs, then stopped | 1 `tail` |
| `timeout 2 bash -c 'sleep 300 & sleep 300'` | 124 | 0 |
| `timeout 2` over a native child and over a native grandchild | 124 | 0 |
| stopped call whose only child is native | `taskkill /T /F` | 0 |
| stopped call, `bash -c 'python ...'` | `taskkill /T /F` | 3 |
| stopped call, nested bash and `sleep` | `taskkill /T /F` | 3 |
| stopped call that had started three `sleep &` | `taskkill /T /F` | 3 |
| the shell alone killed | `taskkill /F` | 4 |
| `tail -f file \| grep --line-buffered x` stopped | `taskkill /T /F` | 2 |
| `until ...; do sleep 1; done` stopped | `taskkill /T /F` | 0 |
| `nohup sleep &`, `nohup python &`, `disown`, `coproc tail -f` | exit | 1, 2, 1, 1 |
| the owner killed during a call, Git Bash child and native child | owner killed | 4 and 3 |

`setsid` is not installed on node a, so that shape is not reproduced here.

The same was then seen in the real harness, not only in the lab. A background task running
`bash -c 'python ...'`, stopped with the harness's own stop, left bash and python. A Monitor running
`tail -f f | grep --line-buffered x`, stopped the same way, left both members. The 911
`tail` processes were seen first hand; the coordinating session reports it stopped them at 17:16 local
time, none skipped.

## Why the existing tools miss them

- `scope.py` admits a row by a declared root in its own command line, or by a live ancestor that has
  one. A `tail -f /dev/null` names no root and its ancestors are dead.
- `scope.py#derive_scope` counts as `unattributable` only rows with no command line at all, so a
  `tail` that has one is in neither figure.
- `procmon-hook.js` runs `reap.py --sweep --dry-run` in report mode. Nothing runs the kill.
- `classify.py` flags nothing under `PROCMON_AGE_CEILING`, 14400 s (PINNED).
- `scratch-guard.js#checkRoleGate` returns at once for the main loop, so the polling rows bind role
  agents alone, and `scanCommandHeads` does not read inside `<( )`.
- The gate runner's reap and the unattended ledger act only when their own code runs again.

## How often

Counts only, from `2026-11-25-build-TOOL-aTetheredBrood-1-counts.py` over 465 local transcript files
holding 25947 shell commands (25940 Bash, 587 of them in the background, 7 Monitor, 63 task stops).
The patterns are textual, so a command that only mentions an idiom is counted.

| Idiom | Transcript commands | Lines in 403 tracked scripts |
|---|---|---|
| process substitution of a reader that never ends | 22 | 0 |
| `tail` following | 36 | 3, all test data or prose |
| `tail` following into a reader that can exit | 8 | 0 |
| a `&` child | 81 | 253 |
| `nohup` / `setsid` / `disown` / `coproc` | 10 / 5 / 0 / 40 | 12 / 1 / 4 / 2 |
| `timeout` | 1915 | 86 |
| `sleep` | 254 | 224 |

## What an orphan still carries

- **A Git Bash process** keeps its exported environment in `/proc/<pid>/environ`, its directory in
  `/proc/<pid>/cwd`, its session in `/proc/<pid>/sid`, its ignored signals in `/proc/<pid>/status` and
  its open files in `/proc/<pid>/fd`. All of them survived the death of every ancestor. The session
  leader is the tool call's own shell.
- **Its Windows environment block is nearly empty**, five variables, so a reader of that block alone
  sees no owner.
- **A native process** started from bash carries the full exported environment in its Windows block.
- **A Git Bash stub** that only waits for a native child carries neither. It ends when that child ends.
- **The owner keys** `CLAUDE_CODE_SESSION_ID` and `CLAUDE_PID` are in every tool shell and every hook.
  Processes the harness starts for itself (a console host, `git.exe`) carry no `CLAUDE_PID`.
- **The call**: file descriptor 2, and 1 where it was not redirected, is
  `.../<session id>/tasks/<task id>.output`, one file per call.
- **Detachment**: `nohup` shows as SIGHUP ignored in a Git Bash process. Over a native child the mask
  is gone, and the live Windows parent is a stub whose image is `nohup.exe`.
- Of the 22 shapes run, the owner was readable on every leftover except the stubs above, in 2 of them.

## Candidates, and what could reject each

Written before the runs.

| Candidate | The test that could reject it |
|---|---|
| A. a kill-on-close job object around each launch | a fixture still has a member once its owner ends, or the launch cannot be reached |
| B. inherited identity, plus an end-of-owner sweep by a watcher | a leftover that carries no identity, or a cost over the bound |
| C. refusal of leaking idioms alone | a leaking shape that no text names |
| D. an owner token injected into each call, plus a launch ledger | the injection point needs something this build may not do |
| E. sweeps from hooks alone, with no watcher | a shape whose owner's end fires no hook |
| F. one job around the harness process, for membership only | it must attach to the owner's program |

Results.

- **A** left 0 on 20 of 22 shapes and failed both shapes in which the owner was killed, 5 and 4
  members left, because the wrapper outlives the owner. It also ends `nohup` work at the end of its
  call. A tool call is launched by the harness, so the wrapper could be inserted only by a harness
  setting that would put a Python start, 43 ms median, and a point of failure in front of every call
  (C4). REJECTED for calls.
- **B** ended every leftover of every shape, 22 of 22, in 0.3 to 0.7 s, through one handle per
  process. Costs: 7.5 ms for a process snapshot, 28 ms for every readable Windows environment block,
  77 ms for every Git Bash environment in one shell. PICKED.
- **C** names the process substitution and the following `tail`. No text names a stopped task, a
  killed session or a killed shell. REJECTED alone, KEPT as the prevention half.
- **D** needs `CLAUDE_ENV_FILE`, a rewritten command, or `CLAUDE_CODE_SHELL_PREFIX`. The harness
  refuses an agent's direct write to the first, saying a person may add such a hook. A rewritten
  command changes what permission rules match. The third is A's point of failure again. REJECTED
  without an owner; B needs none of them.
- **E** has no event after a session is killed or when no other session opens. REJECTED as the only
  mechanism; the watcher covers it, and a session start covers a watcher that was itself killed.
- **F** would attach to a program of the owner's. REJECTED by C2, not run.

## The design chosen

B for attribution and cleanup, C for prevention, and the declared owner token for gov's own
launchers, read by the same attribution. Recorded forks, each the safer reversible option:

- **Session owner**: a process is a leftover of a session when that session's harness process is
  gone, judged by pid and creation time against the session's own registration.
- **Call owner**: while the session lives, a process is a leftover of a call only when it is cut off
  from every live process of the session and no live direct child of the harness that is older than
  it could own it. A harness output file that differs from an older live child's refutes that child.
- **Declared detachment keeps a process until its session ends**: SIGHUP ignored, or a live
  `nohup.exe` parent. A listening socket does too, since a server an agent started is in use.
- **Reported and never ended**: a graphical program, the harness itself, a process standing in another
  repository, a shared daemon named in the conf, anything whose evidence is incomplete.
- **A gov launcher that detaches on purpose** declares itself an owner, so a post-merge bar outlives
  the session that landed.

## Spawn cost, the observation the prompt calls not proven

The coordinating session reported ten `/usr/bin/true` at 3.6 s before its cleanup and 0.27 s after,
uncontrolled. `spawncost.py`, not kept, measured the same over 0, 102, 204 and 306 idle `tail` processes of its
own, in one kill-on-close job, twice. First run: 0.71, 0.73, 2.40, 2.25 s, then 0.49 s after. Second
run: 2.71, 0.95, 1.04, 1.69 s, then 0.34 s after. The runs disagree, and the cost with none of its own
processes alive ranged from 0.34 to 2.71 s while other sessions worked. NOT PROVEN either way; no unit
rests on it.
