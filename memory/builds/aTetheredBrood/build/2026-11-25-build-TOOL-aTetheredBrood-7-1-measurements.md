# TOOL-aTetheredBrood-7 — the measurements: cost (T5), soak (T6), false refusals (T7), adoption (T8)

**Serves:** journal TOOL-aTetheredBrood-7
**Caused-by:** TOOL-aTetheredBrood-7

Machine: node a, Windows 11, Git Bash, 2026-11-26. Pass base and head `15a1b4ce`; the working tree
held this unit's uncommitted edits, none of them to a hook or an engine file. Each instrument is in
this folder, named `2026-11-25-build-TOOL-aTetheredBrood-7-<name>.py`, prints its own figures, and runs
every process it starts inside one kill-on-close job it holds, in a fixture repository under the temp
directory, with no owner name in any child's environment. These are the SHORT forms, run so each
instrument is proven to run. OWED AT THE CLOSE, by the main loop: the long forms, `soak.py` with its
defaults (AC9) and `cost.py --base 3d6c1702` at 60 rounds (AC10), whose figures this record then gains.

## T5 — cost

Command: `python <this folder>/2026-11-25-build-TOOL-aTetheredBrood-7-cost.py --base 3d6c1702 --rounds 8`,
base `3d6c1702afb6`, head `15a1b4ceb8f0`. Exit 0.

- Throttled pair, scratch-guard then the report hook: base median 393.9 ms, min 146.3 ms; head median 195.6 ms, min 124.0 ms (PINNED).
- Median added time -82.1 ms against the 50 ms bound (PINNED).
- First call, off the throttle, as information: base median 2977.3 ms, head median 2781.3 ms (PINNED).
- Processes, each hook in a job of its own: throttled scratch-guard 5 and report hook 5 at both trees, 10 in all; first call 8 at both, so the counter moves (PINNED).
- The staged break, `--rounds 1 --stage-spawn`, head's report hook starting one process first: throttled 11 at head against 10 at base, exit 1 (PINNED).
- An earlier `--rounds 3` read a median added +261.8 ms, exit 1 (PINNED).
- A per-hook probe between the two runs saw single calls of either hook from about 50 ms to 313 ms (PINNED).
  Eight rounds are too
  few to settle the sign on a loaded host; the 60 rounds at the close decide AC10's time half. The
  process half held in every run.

## T6 — soak

Command: `python <this folder>/2026-11-25-build-TOOL-aTetheredBrood-7-soak.py --minutes 4 --launches 24 --seed 7`,
head `15a1b4ce`, the kit copied into the fixture. Exit 0.

- 24 launches over 3 owners, 2 ended by a kill: owner 1 a session killed at 80 s with 3 launches, owner 2 a launcher killed at 161 s with 7, owner 3 a session that exited at 240 s with 14 (PINNED).
- 33 shapes of this host, in seed 7's order; no 15 s sample held a member past the 120 s bound (PINNED).
- Owner 3's 14 members were all gone by the sample at 300 s, 60 s after its end; the last sample was 0 0 0 (PINNED).
- The fixture's own processes, watchers included: 0 before the first owner, 0 at the end, at 376 s (PINNED).

The long form at the close, the defaults, head `c57b53595`, mode reap, seed 486868766: exit 0.
- 200 launches over 1800 s and 3 owners, 2 ended by a kill: owner 1 a session killed at 601 s with 23, owner 2 a launcher killed at 1201 s with 55, owner 3 a session that exited at 1800 s with 122 (PINNED).
- No sample held a member past the 120 s bound; the last sample was 0 0 0, and the fixture's own processes were 0 at the start and 0 at the end (PINNED).
- An earlier long form, before units 11 to 13, ended red by its own stricter rule on one leftover that lived 221 s past its call's end in a busy session; that is TOOL-aTetheredBrood-14 (PINNED).

The staged break, the same command with `--mode report`: exit 1, 13 leftovers named by shape and
owner, among them `procsub-wait-loop`, `pipe-grep-m1`, `nohup`, `stop-script-bg` and `post-merge-detached`.
- Each leftover was from 140 s to 335 s past its end when last sampled (PINNED).
- The last sample was 1 3 26, and 30 fixture processes stood at the end (PINNED).

## T7 — false refusals

Command: `python <this folder>/2026-11-25-build-TOOL-aTetheredBrood-7-refusals.py`. Exit 0. Counts only:
no command text was printed or written.

- Transcripts: 582 files, 30818 Bash and Monitor commands, 30807 of them Bash (PINNED).
- Refused Bash commands: R1 24, R2 0 (PINNED).
- R1 by sub-shape: a following `tail` in a substitution 22, leaking 21 and ordinary 1; a lone `sleep` 2, leaking 2; an endless loop 0 (PINNED).
- Monitor commands the predicate would refuse, which the hook does not read: R1 0, R2 4 (PINNED).
- Textual bounds by `counts.py`'s expressions over the same commands: process substitutions 46, following `tail` 75, so R1 24 and R2 0 sit under them (PINNED).
- Tracked scripts: 409 files, 0 hits; the planted file 3 hits, R1 once and R2 twice (PINNED).

The judgement is mechanical, since no command may be read out: a refused command holding a `kill`
word is counted ordinary. The one ordinary refusal stays refused: a `kill` later in the same command
is skipped whenever a step before it fails, and `wait.py` waits with nothing left to kill. A `yes`
inside a substitution is no sub-shape here: `leak-rows.js` does not refuse it, since a writer whose
reader has gone is ended by its next write, where the spec's section 4 listed it.

## T8 — adoption

Command: `python <this folder>/2026-11-25-build-TOOL-aTetheredBrood-7-adoption.py`. Exit 0, in 30 s (PINNED).

- The clean install, the kit and the merger copied into a fixture and both fragments wired: `adopt-process-monitor.sh --check` exit 0, printing the reader's mode line.
- After the README's five take-out steps: `settings-merge.py --check --fragment` exit 1 for both fragments, no settings command naming `procmon-hook.js`, no kit directory, conf, stamp or registry left, and 0 processes of the fixture's job alive (PINNED).
- `--skip-step 1` to `--skip-step 5`, each run alone: exit 1 every time, naming the registry and a live watcher for steps 1 and 2, the wiring for step 3, the kit and the conf for step 4, and the stamp and the registry for step 5.
- `--fragments`, over this repository: 5 fragments graded under `tools/process-monitor/` and `tools/hooks/`, 0 in drift, exit 0 (PINNED).

## What POSIX did not exercise

Node a is Windows, and so is remote CI. Not exercised: the soak over the catalogue's Linux oracle, a
subreaper and a walk of `PPid`; `adoption.py` and `cost.py`, whose job half is a Windows job object and
which exit 2 elsewhere; the POSIX ends of `tether.py` the soak drives; and the `setsid` and
`native-new-session` shapes, which are POSIX rows and were not in the Windows mix.
