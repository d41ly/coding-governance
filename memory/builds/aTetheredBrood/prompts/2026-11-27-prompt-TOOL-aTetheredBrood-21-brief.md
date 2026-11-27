# Brief — TOOL-aTetheredBrood-21: the Git Bash identity reader survives the bar's own load

**Serves:** research TOOL-aTetheredBrood-21
**Caused-by:** TOOL-aTetheredBrood-21

## The prompt

The whole prompt is the record `2026-11-25-prompt-TOOL-aTetheredBrood-1-brief.md`; its passage this unit serves:

> - D2 The catalogue is a permanent gate leg.

## Owner confirmation

Asked: Which way should the held landing go?
Answer: Fix reader first

## The brief

### Goal
Find why `owner.py`'s Git Bash read goes blind under load on node a, then make it read under the bar's own
load as it reads alone, so the leak shapes leg reads green inside the full bar. The leg reads 33 shapes and
14 cases ok when it runs alone on a quiet node. Under the bar it reds on members the read cannot answer for.

### What is observed (node a, 2026-11-26, PINNED)
1. A whole read blind: one lone leak shapes run read every shape blind, its line being
   `git-bash: C:/Program Files/Git/bin/bash.exe: exit 256`. A native parent sees exit 256 for a Git Bash child
   ended by SIGHUP. The read's `MSYS_BODY` sets `trap '' HUP` as its first line (TOOL-aTetheredBrood-8), and the
   comment there says reads "died of it for minutes, and what sends it is unknown". The next lone run read
   every shape ok.
2. Single members blind: under the bar, and sometimes alone, shapes `nohup`, `bar-stopped`, `bar-wall` and
   `post-merge-detached` read some `bash.exe` or `nohup.exe` member UNSURE
   `8a no reader's answer for its environment could be taken`. In `read_identities`' join, that reason is a
   Git Bash image whose shell row is missing (`seen is None`) or carries an empty environment
   (`not seen["count"]`). `read_settled` (TOOL-aTetheredBrood-18) re-reads twice, a tick apart, and a member can
   stay unread across all three reads.
3. One mechanism is ruled out. After `bash -c 'exec sleep 60'`, the original Windows `bash.exe` is a stub with
   no shell row, and its child `sleep.exe` reads `both`. Widening rule 8's stub join from `source == "windows"`
   to `("windows", "both")` was probed and did not cure observation 2: `nohup` stayed red in 4 of 4 runs.
4. The load: other sessions' bars and suites, and the bar's own eight-wide width. One leg read a spawn cost of
   30.6x the clone's floor.

### Questions
1. What sends SIGHUP to the reader shell, and can the read survive it from before its first line? For
   example, it could be started with the signal already ignored, or as a native process that runs the shell
   with HUP ignored.
2. For each 8a member: is its shell row missing or empty, and why? Is it an exec stub, a process that is still
   starting or ending, a `/proc` entry that does not answer under load, or the read running past its own
   bound?
3. Which candidate fixes each cause, and what test would reject it? Every candidate keeps C1: a read that
   cannot answer stays blind or UNSURE and ends nothing.

### Items
The research record `2026-11-27-build-TOOL-aTetheredBrood-21-1-research.md` measured both causes and names the
candidates. This unit takes its recommendation, each with the test the record says could reject it:
1. A2 with A1: in `owner.py#read_identities`, a row whose pid and start are gone at the second table read gets
   no identity and no verdict, instead of an `unread` one; in `leak_shapes.py#read_settled`, a member that a
   later read lacks and the job no longer lists is dropped, instead of kept at its stale answer.
2. D1: a lone `<defunct>` environment reads as no environment, so that row is unread and UNSURE, never FOREIGN.
3. B3: one immediate retry of the Git Bash read on exit 256 alone; a second 256 stays blind and names 256.

### Acceptance
Each item has a criterion whose red case is the defect the record measured, staged in a fixture. The leak shapes
leg reads green over the whole catalogue under the record's load, 16 burners and 8 Git Bash fork loops, in
three runs of three. The unit's diff goes to an adversarial review before the bar, because the read decides
what is ended.

### Gates
The spec-format check; the census selftest and leak shapes at the close.

### Non-goals
Naming the SIGHUP sender, which the record could not measure and which an ask carries; widening rule 8's stub
join, rejected by observation 3; any fixed wait; any change outside the process-monitor kit.

### Constraints
C1 to C9 of the build's prompt. Never end a process you did not start. Every probe runs in a kill-on-close job
with the session's CLAUDE_* and PROCMON_* keys scrubbed, and leaves nothing behind. Never change Claude Code or
anything outside this repository. A figure with a unit carries PINNED or DERIVED on its line.

### Reuse
`owner.py#read_identities` and its `MSYS_BODY`, `leak_shapes.py`'s shapes and `read_settled`, and the
instruments under `memory/builds/aTetheredBrood/build/`.
