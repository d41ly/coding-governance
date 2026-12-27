# Process cleanup — what a session leaves behind

**What it is.** A command an agent runs can start a process that outlives it: a `sleep` sent to the
background, a `tail -f` feeding a pipe whose reader has gone, a gate runner stopped half way. The
process-monitor kit finds such a process by what it INHERITED, the session, call or launcher it was
started for, and never by its name, its age or a missing parent. A process is a **leftover** when
that owner has ended, or when its call has ended and nothing of the call is alive. Leftovers are
ended for you; a few idioms that always leave one are refused before they run.
<!-- usage: entry:process-monitor -->

The kit's own reference is [its README](../tools/process-monitor/README.md). Every key below is
declared in `.process-monitor.conf` at the repository root, and what each one means, with its closed
set of values, is the comment beside it in `process-monitor.template.conf` in the kit. This page
names keys and never their values.

## What is refused, and what to write instead

Before a Bash command runs, the `scratch-guard` hook refuses two idioms for every caller, the main
session included, because each one always leaves a process behind:

| Row | Refused | Write instead |
|---|---|---|
| R1 | a process substitution, `<(...)` or `>(...)`, holding a following `tail`, a lone `sleep`, or an endless loop with no `break`, `exit` or `return` | `wait.py`, below |
| R2 | a following `tail` (`-f`, `-F`, `--follow`) with neither `--pid` nor an enclosing `timeout` | `wait.py`, or `timeout <seconds> tail -f <file>`, or `tail --pid=<pid> -f <file>` |

Each row is read in a command substitution bash runs as well: a `$(...)` or a backtick pair
inside double quotes or in the body of a heredoc whose delimiter is unquoted, as in
`x="$(tail -f log | grep -m1 READY)"`, and an unquoted backtick pair. Text in single quotes, in a
comment or in a heredoc whose delimiter is quoted is not run, and is not refused.

A role agent is also refused a poll: a following `tail` anywhere, a `sleep` inside a loop, and a long
`sleep` ([the hooks README](../tools/hooks/README.md), rows P1 to P3). The refusal prints the
replacement command with this checkout's path.

`wait.py` waits for one condition in one process and always ends at its bound: exit 0 when the
condition is met, 124 when the bound passed, 2 for a bad call. It starts nothing for a file condition. <!-- usage: script:tools/process-monitor/wait.py 6ee98664 -->

<!-- run: no — runs a kit by its path in gov's checkout, absent from a scratch adopter -->
```bash
python tools/process-monitor/wait.py --bound 300 --exists build/done.txt
python tools/process-monitor/wait.py --bound 300 --every 2 --matches build/run.log "^PASS"
```

## What is ended, and when

At the start of each session the reporting hook registers the session and starts its **watcher**, one
background process that reads the process table every `PROCMON_OWNER_TICK_S` seconds. A launcher of
this repository, the lander, the pre-push hook and the post-merge bar, registers itself the same way
and its children inherit its name. Under `PROCMON_OWNER_MODE` set to `reap`, a watcher ends a process
when two reads `PROCMON_OWNER_GRACE_S` apart both found it a leftover. `PROCMON_OWNER_BOUND_S` is the
target for how soon after the end everything an ended owner left is gone. A shared scan up to two ticks old,
or a wait for a slow scanner, can make an end later than that. After its own owner ends, a watcher goes on
for that bound and then exits.

On Windows the watchers of one repository share one scan of the machine's Git Bash processes: one watcher
takes it and leaves it in `scan.json` of the registry, with the owner names and the output paths of those
processes and no command line. Normally about one scan runs per tick however many sessions are open. When a
scan fails, or takes longer than one and a half ticks, other watchers scan for themselves, so a busy machine
can show several per tick. Before a watcher ends anything, it reads everything again for itself.

Each end goes through one handle that pins the process, so a reused process number is never ended in
its place, and each is logged in `sweeps.log` of the registry under the git common directory.

### A bar's own wedged leftover

A process that hangs so hard that nobody can read what it inherited is no watcher's to end. A merge bar
ends such a process when it can prove that the process is this same run's own. It looks at its start, and
again when a leg that ran out of time leaves a process that no signal ended. All four of these must hold: it
has no living parent, it runs a script of this repository, it is past the time limit of the leg that started
it and that leg's `timeout` is gone, and the start record of that leg names this session or this unattended run.
<!-- usage: script:tools/process-monitor/tether.py#residue 91d43e1a -->

The bar prints one line for each such process, and goes on whatever the answer is:

```text
tether: residue ended <winpid> <script> group <group>
tether: residue left <winpid> <script>: <the condition that did not hold>
tether: residue: <n> candidate(s), <n> ended, <n> left
```

A process of another run is left alone, and so is one whose starter cannot be proved. One whose script was
deleted is not found at all, unless it ran in a copy that `pass-legs.sh --at` made. `report` and `off`
of `PROCMON_OWNER_MODE` hold here too. To see what a bar would end, set the mode to `report` and run this
inside the session that ran the bar, or add `--cause run:<slug>` for an unattended run:

<!-- run: no — runs a kit by its path in gov's checkout, absent from a scratch adopter -->
```bash
python tools/process-monitor/tether.py residue
```

Anywhere else it can prove nothing, reads no process and prints this line:

```text
tether: residue: no session and no run cause, so no process can be proved this run's
```

## What is only reported

- **Under `report`**, nothing is ended: leftovers are counted and named.
- **Kept, whoever left it**: a process an owner process is, another repository's, a graphical
  program, and an image `PROCMON_KEEP` names.
- **Kept while its session lives**: a `nohup` child or one that ignores the hangup, and a process
  listening on a socket. It is ended once its session has ended.
- **Live while its launcher lives**: what a launcher of this repository started. A launcher declared
  detached, the post-merge bar, outlives its session, and so does what it started.
- **Unsure**: a process whose evidence cannot settle it, such as one an older live call could own, or
  one whose environment could not be read. It is named and never ended.
- **Old processes in scope**: the census half of the hook still lists a process past
  `PROCMON_AGE_CEILING` under the declared roots, whoever started it.

A dry run sweeps once, waits for no grace and ends nothing; it prints the same figures a watcher
would. The status verb prints one line per registered owner, its heartbeat and its figures, and exits
1 when a live owner's watcher is missing, stale or blind. <!-- usage: script:tools/process-monitor/tether.py#sweep b1190028 --> <!-- usage: script:tools/process-monitor/tether.py#status e5dd19bf -->

<!-- run: no — runs a kit by its path in gov's checkout, absent from a scratch adopter -->
```bash
python tools/process-monitor/tether.py sweep --dry-run
python tools/process-monitor/tether.py status
python tools/process-monitor/tether.py status --check-conf
```

The catalogue of every leak shape this cleanup is measured against is gov's own gate,
`leak_shapes.py --list` in the kit, one line per shape with its cause.

## What a session line means

The reporting hook is wired on two events: at session start, where it registers the session and
starts its watcher, <!-- usage: hook:procmon-session 0cb0f7e9 --> and after each Bash or PowerShell
call, where it reads the watcher's heartbeat and takes a census at most once per
`PROCMON_THROTTLE_S`. <!-- usage: hook:procmon-report d582f544 --> It prints a line only when there
is something to say:

| Line opens with | Means | What to do |
|---|---|---|
| `the owner cleanup is undeclared` | the conf carries no `PROCMON_OWNER_` key | copy the block "the owner's leftovers" of the template |
| `the owner cleanup is off` | the mode is `off` | nothing, or turn it on |
| `no watcher for this session` | none was found; the hook started one | nothing, unless it says starting it failed |
| `the watcher of this session is stale` | its heartbeat is old or its process has ended; started again | as above |
| `the heartbeat ... is unreadable` | the file does not parse; started again | as above |
| `BLIND, so nothing was counted or ended` | a source could not be read; the reasons follow | read the reasons: a blind watcher ends nothing |
| `git-bash: ... on msys pid N, which is wedged` | the Git Bash read hung on process N, and a probe of its own `/proc` entry hung too; `not wedged` means the probe answered and the host was slow | find what process N is before you end it; the watcher never ends it for you |
| `found N = ended N + kept N + unsure N` | the last read's figures, each unsure process named after it | nothing; an unsure process is yours to judge |
| `N process(es) past the declared ceiling` | the census half: old processes in scope | `reap.py --sweep --dry-run`, as the line says |
| `could NOT run` | the census failed or was too slow, so old processes were not looked for; it is tried again once `PROCMON_THROTTLE_S` has passed | `reap.py --sweep --dry-run`, to look by hand |

Nothing is printed when the figures are all zero.

## Switching it off

Set `PROCMON_OWNER_MODE` to `report` to stop every end and keep the figures, or to `off` to stop
every watcher at its next tick. Under `off` the session line says so for three ticks after the last
watcher ended; past that the heartbeat reads stale and the hook starts a watcher again, which ends at
once while the mode is still `off`. Taking the kit out of a repository is
[the README's "Taking it out"](../tools/process-monitor/README.md#taking-it-out).

## What it cannot do

- It sees only what a process inherited. A process started with none of a session's names, by a
  program outside this repository, carries no owner evidence and is not this cleanup's; the census
  half reports it only while it stands under a declared root.
- A watcher that is itself killed ends nothing until another session's watcher of the same repository
  reads the table, so a lone session killed with its watcher is cleaned up at the next session.
- One idiom refused is a text match: an idiom built at run time, inside `eval` or inside a script the
  command runs passes the hook.
- POSIX hosts are written for and were not exercised where this was built.
