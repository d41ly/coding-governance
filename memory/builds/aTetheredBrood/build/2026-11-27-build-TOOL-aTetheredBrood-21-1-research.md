**Serves:** research TOOL-aTetheredBrood-21
**Caused-by:** TOOL-aTetheredBrood-21

kind: research-return

# TOOL-aTetheredBrood-21 — why the Git Bash identity read goes blind under load

Run on node a on 2026-11-27 by a gov-researcher, against the brief
`2026-11-27-prompt-TOOL-aTetheredBrood-21-brief.md`. Every figure below is PINNED to that run unless it says
DERIVED. Every probe ran in a kill-on-close job with the session's CLAUDE_* and PROCMON_* keys removed, and
nothing was left running. The instruments are beside this record: `-21-probe.py` reads under suspended targets
and under load, `-21-shape.py` runs one shape's worker in-process under load and logs each 8a member,
`-21-canary.py` keeps a HUP-trapping process beside a loop of real reads, `-21-close.py` kills the reader's own
console host, and `-21-defunct.py` reads a suspended target's environment.

## Observation 2, the 8a members: a member that ended during the read

- Reproduced: the `nohup` shape, run in-process under 16 CPU burners and 8 Git Bash fork loops, read
  `nohup.exe UNSURE 8a` in 2 of 6 runs, and in 0 of 1 on a quiet node (PINNED).
- The instrumented red member, `nohup.exe` 31132, was in the table when the read began, had no shell row
  (`seen is None`), and was gone at the read's end, 4.79 s after the member list was taken (PINNED). Its child
  `sleep.exe` 34536 read `both` with Git Bash pid 1774638, the pid nohup's exec handed on.
- `read_identities` turns a row gone by its second table read into `build_identity()`, whose source is
  `unread`, and rule 8a then says "no reader's answer". The reader did answer: the process had ended.
- Cygwin's exec waits for the new program to start, then the old Windows process exits when its parent is a
  Cygwin process (`spawn.cc`). Under load that hand-off falls inside a read that took 3.1 to 19.1 s (PINNED).
- `read_settled` keeps a member's earlier answer when a later read lacks it, so the two re-reads, at 5.26 s and (PINNED)
  5.59 s, left the ended member UNSURE (PINNED).
- Rule 8's stub join reads its children from the table taken when the read starts. The exec'd `sleep.exe` was
  born during the read, so widening that join could not cure it, which is why observation 3's probe stayed
  red (DERIVED: the first table's view of `sleep.exe` was not logged).
- An empty environment was not reproduced: 0 count-0 rows among 20 live Git Bash sleepers over 13 reads, quiet,
  under 32 burners, and under 24 burners with 8 fork loops (PINNED). `bar-stopped` read 0 reds in 3 runs under
  that load, so its 8a members stay unexplained; `post-merge-detached` was not run, its launcher leaving the
  job by design.

## A C1 gap beside the observed reds: an unanswering process reads FOREIGN

A Git Bash process that does not answer Cygwin's environment request reads `<defunct>` from `/proc/<pid>/environ`:
count 1, session None (PINNED, 1 of 1 suspended target; Cygwin's `format_process_environ`, a 1000 ms request
timeout). The join takes that as an answered environment naming no owner, so the process falls to rule 1,
FOREIGN, rather than UNSURE. Nothing is ended by it, and it is miscounted. Each suspended target slowed a read by
about 1.6 s (DERIVED, 7.49 s to 12.36 s for three); six suspended targets took the read past its bound, blind
(PINNED). One read under 32 burners took 19.09 s against `SHELL_BOUND_S` of 20 s (PINNED).

## Observation 1, exit 256: SIGHUP, sender not measured

- A native parent sees signal 1, shifted eight bits, for a process Cygwin did not start (`pinfo::exit`): 256 is
  SIGHUP.
- Not a console close: Cygwin sends SIGHUP on a console close only to a process with a controlling terminal
  (`exceptions.cc`), and `/proc/$$/ctty` was empty in all 6 arms; killing the reader's own `conhost.exe` with no
  trap set still ended with exit 0 (1 of 1) (PINNED).
- No broadcast seen: a HUP-trapping canary received 0 HUPs in 240 s beside 52 reads that all answered, median (PINNED)
  4.36 s, max 9.92 s, while another session's bar ran (PINNED).
- Pid reuse is unlikely: the Git Bash pid counter is near 1.77M of `MAX_PID` 4194304 (DERIVED).
- What remains: a Cygwin `kill` aimed at the reader's own pid or group, or a broadcast in an unsampled window.
  The bar's own suites send HUP only to pids they recorded.
- The read cannot ignore the signal from birth: Git's `bin/bash.exe` is native, so the first Cygwin process
  always has a window before `trap '' HUP` runs.

## Candidates, and the test that could reject each

| Id | Change | Rejecting test | Result |
|---|---|---|---|
| A2 | `read_identities`: a row whose pid and start are gone at the second table read gets no identity and no verdict, not an `unread` one | under load, an 8a member the job still lists at the read's end; or a selftest that wants a verdict for a row that ended mid-read | the red member had ended, so A2 cures it; no such test was found |
| A1 | `read_settled`: a member a later read lacks and the job no longer lists is dropped, not kept at its stale answer | the same | cures the measured instance |
| A3 | rule 8's stub join widened to `both` | observation 3 | rejected: `nohup` red in 4 of 4 runs |
| A4 | a longer settle before the check | red 4.79 s after the member list, reads of 3 s to 19 s (PINNED) | rejected: a fixed wait loses to a 30.6x spawn cost |
| A5 | read only the rows asked for | an exec hand-off inside a short read still reds | narrows the window only; not run |
| D1 | a lone `<defunct>` environment reads as count 0, so the row is unread and UNSURE | a suspended Git Bash target carrying owner names must read UNSURE | today it reads count 1, session None |
| B1 | start the read through a HUP-ignoring Git Bash go-between | it moves the window to the go-between's own start, and a `nohup.exe` in the reader's tree reads as declared detachment | rejected on mechanism |
| B2 | start the read with no console | the console-close probe | rejected: that path sends no HUP |
| B3 | one immediate retry of the read on exit 256 alone; a second 256 stays blind and names 256 | a HUP staged on every spawn leaves the read blind; one staged on the first spawn alone lets it answer | not built; loses if HUPs keep coming |

## Recommendation

A2 with A1, the root cause of the observed reds; D1, the C1 gap; B3 for exit 256, with the canary run through a
full bar before anything beyond the retry is decided.
