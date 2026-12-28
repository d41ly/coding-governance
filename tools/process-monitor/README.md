# process-monitor — find, report and kill the processes an agent session forgot

<!-- gov:kit process-monitor@0.34 -->

Every deadline a repo like this owns bounds a command a CHECKER launched. Nothing bounds a process
an AGENT launched — a `Bash run_in_background` job, a `Monitor` pipeline, a suite invoked by hand —
and those are the majority of the processes a set of agents creates.

One sweep on the machine this kit was built on found, live at once: two `until grep -q …; do :; done`
spin loops 11.4 hours old holding 46221 CPU-seconds between them, waiting on a file no writer was
left to make; nine copies of a test script where one was started; five `tail -f` processes 52 to 61
hours old whose parents were long dead, still holding pipes; and a gate runner still running 7.5
hours after it was stopped, with its children.

## What it does

**Census → fence → classify → reap.** Four stages, each its own module, each usable alone.

| stage | question | file |
|---|---|---|
| census | what is running, with what parents, age and CPU | `census.py` |
| fence | which of those are OURS | `scope.py` |
| classify | which of ours are dead weight, and why | `classify.py` |
| reap | kill a tree and PROVE each member died | `reap.py` |

Attribution is a property of the TREE, not of a row: a process is yours because its ancestry starts
at a path you declared, which is what makes a `sleep 900` with a bare argv reapable and an unrelated
editor invisible.

Every kill is logged: `reap.py` appends one `tree-killed` line per kill target, after the read-back,
to the health log under the git common dir that the orientation card counts (`TOOL-aGraftedHelix-8`).
The line format is the header of the `health_log_py` block in `reap.py`.

## Adopting it

```bash
cp -r <this kit> <your repo>/<prefix>/process-monitor
cp <prefix>/process-monitor/process-monitor.template.conf .process-monitor.conf   # then EDIT it
bash <prefix>/process-monitor/adopt-process-monitor.sh
bash <prefix>/process-monitor/adopt-process-monitor.sh --check
```

You declare `PROCMON_ROOTS` and nothing else is required. The conf carries the reason for every key
beside it.

## The owner cleanup

`tether.py` ends what an ENDED owner left behind: a session, one call of it, or a launcher that
registered itself. Whose process it is comes from what the process inherited (`owner.py`), so it
reaches a process with no declared root and a dead ancestry as long as it carries an owner's names.
Each session's watcher, started by the SessionStart hook, ends a leftover once two reads a grace
apart agree, through a handle that pins it.

On Windows the watchers of one repository normally share one Git Bash scan per tick: one takes it and leaves
it in `scan.json` of the registry `procmon/` under the git common directory, and the others judge over it. A
watcher that can use no shared scan takes its own. The file holds the owner names and the output paths of
every Git Bash process of the machine, and no other environment value and no command line. The read right
before an end is always the watcher's own.

It is on only where the conf assigns its keys: `PROCMON_OWNER_MODE`, `PROCMON_OWNER_BOUND_S`,
`PROCMON_OWNER_TICK_S`, `PROCMON_OWNER_GRACE_S` and, optionally, `PROCMON_KEEP`. Copy the block "the
owner's leftovers" of `process-monitor.template.conf`, which states each key's meaning and its value
set; nothing here restates them. A conf older than the cleanup assigns none of them, and `--check`
then prints one line saying so and where the block is, and stays green. A conf that assigns any of
them is read by `tether.py status --check-conf`, the keys' one reader, and its refusal is `--check`'s.

### A bar's own leftover — `tether.py residue`

A wedged process gives up no environment, so the watcher cannot tell whose it is. A bar of the run-gates
kit therefore asks another way (TOOL-aLeashedReaper-1), at its start and where a timed-out leg left a
process that no signal ended, with
`python <prefix>/process-monitor/tether.py residue --root <dir> --cause <run cause>`. It ends a Git Bash
process only when all four hold:

| Condition | Its proof |
|---|---|
| it has no parent | no live parent in either process graph, and its msys parent id is 1 or names no listed process |
| it runs this repository's own script | its Windows command line names a file of this repository, run by `bash`, `sh`, `python`, `python3` or `node`; a deleted file counts only in a scratch copy `<git common dir>/<name>.<digits>/` |
| it is past its limit | the start plus the limit of its leg's start record has passed, and msys lists no process with the group's id: the leg's `timeout`, which leads the group, is gone |
| this run started it | every start record that holds its process group and its start time is of this session, or of this `run:<slug>` cause |

It obeys `PROCMON_OWNER_MODE`: `reap` ends, `report` names what it would end, `off` reads nothing. An image
`PROCMON_KEEP` names is left. Each end is one `tree-killed` line of source `tether` in the health log, and
each candidate one output line, `residue ended` or `residue left` with the condition it failed. Exit 0
when it ran to its end, 1 on a refusal. A conf that assigns no `PROCMON_OWNER_` key is one line and exit 0.
It does nothing off Windows. It does not reach a leftover whose script was deleted anywhere but in such a
copy, nor a Windows `python` or `node` while the `bash.exe` that Git Bash forked to start it still stands,
which is a live parent. The module's header lists the rest.

The leak shapes the cleanup is measured against are gov's own gate and are not shipped. The page for
a person at a session is `help/process-cleanup.md` in gov.

## Taking it out

1. Set `PROCMON_OWNER_MODE` to `off`.
2. Let each watcher exit. It does so when its current tick ends, which can take one and a half times
   `PROCMON_OWNER_TICK_S` plus one scan, since a tick may wait for another watcher's scan: a watcher stands
   in the registry directory, which Windows will not remove under it. While a session still runs, its
   hook starts a watcher again once the last off heartbeat is three ticks old, and that watcher exits
   at once; this repeats until step 3 unwires the fragments, since nothing refreshes an off beat.
3. Unwire both hook fragments through the settings merger, once each:
   `python <prefix>/settings-merge.py --unwire --fragment <prefix>/process-monitor/procmon-hook.fragment.json`
   and the same with `procmon-session.fragment.json`.
4. Remove `<prefix>/process-monitor/` and `.process-monitor.conf`.
5. Remove the throttle stamp `procmon-stamp` and the registry directory `procmon/`, both under the
   git common directory (`git rev-parse --git-common-dir`).

## What this kit does NOT check

Stated because a structural check reads as a semantic one to everybody who did not write it, and
because a monitor that seems to cover more than it does is worse than one that covers less.

- **It does not know what a process is DOING.** It knows how old it is, how much CPU it has used,
  and whether its parent is gone. A process past its deadline doing useful work looks exactly like
  one that is stuck; only the declared ceiling separates them, and choosing that ceiling is yours.
- **It cannot attribute a process whose command line names no declared root, whose ancestry is
  dead, AND which carries no owner evidence.** Owner evidence is a session's or a launcher's names
  in the process's inherited environment; with it, the owner cleanup reaches the process whatever
  its roots and ancestry. Without it the population is real — on the build machine a 7.5-hour
  `sleep 27200` and three `tail -f /tmp/…` were unattributable — and the report NAMES the count
  rather than passing over it. Declare more roots, or accept that those are invisible.
- **It does not see every process's command line.** On Windows a large minority report none at all
  — protected and system processes — and those cannot be ROOTS, though they can still be
  descendants of one. The share is a property of YOUR machine, not a constant: `census.py --print`
  reports the live count, and no figure for it is written here because a number typed beside a
  population it does not derive is wrong on the next boot.
- **"Parentless" is not "abandoned".** On Windows a parent exiting neither reparents its children
  nor clears the field, so `explorer.exe`, `csrss.exe` and every long-lived desktop process reads
  parentless. The SCOPE FENCE is the only thing separating those from a genuine orphan — which is
  why the fence runs before the classifier and why an over-broad `PROCMON_ROOTS` is the one
  misconfiguration that matters.
- **It does not verify that your declared roots are correct**, only that they are not obviously
  dangerous — not a filesystem root, not the system temp directory. A root naming somebody else's
  project is accepted.
- **The adopter's `--check` grades the DECLARATION, not the result.** Whether your roots actually
  admit your own work is a separate arm, because answering it needs a census and a closure. When
  that arm finds a well-formed conf and nothing live under its roots, it is an ANNOUNCED SKIP and
  not a pass: the engine exits 3, `--check` prints the line naming the unexercised arm and still
  exits 0. Only a declaration fault or a census that cannot run refuses. A verdict that went the
  other way would withdraw a correctly installed kit for what happened to be running at the time.
- **The hook reports no old process where a census is slower than its budget.** The hook ends inside the
  `budget-ms` of the fragment that serves the event, and a census cut off there, or not started for want
  of time, is one `could NOT run` line and no list. After a call that budget is the smaller one; at
  session start it is larger, so a slow machine may get its list only there. The next try comes after
  `PROCMON_THROTTLE_S`, and `reap.py --sweep --dry-run` has no such bound.
- **It never restarts, reschedules or cleans up after anything it killed.**
- **The POSIX backend is unexercised on the machine this was built on.** MSYS `ps` rejects `-o`
  entirely, so that path is graded by captured fixtures only, and its arms say so.

## Why it is not simpler than it looks

Each of these was measured on Windows, and each one killed an obvious design:

- `kill -9 <top>` leaves the descendants alive. `taskkill /T` prints `SUCCESS` and killed one
  process of four, because it walks the WINDOWS process tree and MSYS parent edges are a different
  graph. A leaves-first walk of the right graph killed 5 of 5.
- A process the MSYS shell did not spawn cannot be signalled by MSYS `kill` at all — it answers
  `No such process` — and dies only to `taskkill /PID`. The predicate is not "native", it is "not
  an MSYS child", which is every orphan worth reaping.
- Every descendant of a test tree shared the CALLER's own process group, so a group kill reaps the
  session running the sweep.
- One census re-read after the kill is not verification. Leaves-first still cascades, so a shell
  whose foreground child just died is exiting on its own when the walk reaches it; MSYS answers
  `Permission denied` to a signal for an exiting process, and an immediate re-read still lists it.
  That reported a survivor and a signal error for a member that died, in two of three scheduled
  remote runs and one of six on node a, at unchanged bytes. Verification therefore re-reads until
  the kill set is gone or `SETTLE_S` passes, and a refused signal on a member the final read shows
  gone counts as already gone. A member still listed at the deadline stays a survivor and an error.

The kit therefore keys on the Windows pid, carries both parent graphs, and chooses its signal per
row. None of that is defensive programming; each replaced something that measured false.
