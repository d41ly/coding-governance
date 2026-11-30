# TOOL-aTetheredBrood-3 — end-of-owner cleanup: a watcher that outlives its owner ends what the owner left, through handles that cannot name another process

**Status:** CLOSED · rev-2 · 2026-11-25 · node a · Tier-2 · base 3d6c1702 · streams tooling · order 2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-11-25-build-TOOL-aTetheredBrood-1-1-research.md](../build/2026-11-25-build-TOOL-aTetheredBrood-1-1-research.md) | research | TOOL-aTetheredBrood-1 TOOL-aTetheredBrood-2 TOOL-aTetheredBrood-4 TOOL-aTetheredBrood-5 TOOL-aTetheredBrood-6 TOOL-aTetheredBrood-7 |
| [2026-11-25-build-TOOL-aTetheredBrood-3-1-acceptance-ledger.md](../build/2026-11-25-build-TOOL-aTetheredBrood-3-1-acceptance-ledger.md) | journal | — |
| [2026-11-25-prompt-TOOL-aTetheredBrood-1-brief.md](../prompts/2026-11-25-prompt-TOOL-aTetheredBrood-1-brief.md) | research | TOOL-aTetheredBrood-1 TOOL-aTetheredBrood-2 TOOL-aTetheredBrood-4 TOOL-aTetheredBrood-5 TOOL-aTetheredBrood-6 TOOL-aTetheredBrood-7 |
| [2026-11-25-prompt-TOOL-aTetheredBrood-2-spec-brief.md](../prompts/2026-11-25-prompt-TOOL-aTetheredBrood-2-spec-brief.md) | research | TOOL-aTetheredBrood-1 TOOL-aTetheredBrood-2 TOOL-aTetheredBrood-4 TOOL-aTetheredBrood-5 TOOL-aTetheredBrood-6 TOOL-aTetheredBrood-7 |
| [2026-11-25-prompt-TOOL-aTetheredBrood-3-1-spec-writer.md](../prompts/2026-11-25-prompt-TOOL-aTetheredBrood-3-1-spec-writer.md) | journal | — |
| [2026-11-25-prompt-TOOL-aTetheredBrood-3-2-builder.md](../prompts/2026-11-25-prompt-TOOL-aTetheredBrood-3-2-builder.md) | journal | — |
| [2026-11-25-prompt-TOOL-aTetheredBrood-3-revision-brief.md](../prompts/2026-11-25-prompt-TOOL-aTetheredBrood-3-revision-brief.md) | research | — |
| [2026-11-26-review-TOOL-aTetheredBrood-1-closing-diff-round1.md](../reviews/2026-11-26-review-TOOL-aTetheredBrood-1-closing-diff-round1.md) | diff-review | TOOL-aTetheredBrood-1 TOOL-aTetheredBrood-2 TOOL-aTetheredBrood-4 TOOL-aTetheredBrood-5 TOOL-aTetheredBrood-6 TOOL-aTetheredBrood-7 TOOL-aTetheredBrood-8 |
| [2026-11-26-review-TOOL-aTetheredBrood-1-closing-diff-round2.md](../reviews/2026-11-26-review-TOOL-aTetheredBrood-1-closing-diff-round2.md) | diff-review | TOOL-aTetheredBrood-1 TOOL-aTetheredBrood-2 TOOL-aTetheredBrood-4 TOOL-aTetheredBrood-5 TOOL-aTetheredBrood-6 TOOL-aTetheredBrood-7 TOOL-aTetheredBrood-8 TOOL-aTetheredBrood-9 TOOL-aTetheredBrood-10 |

<!-- /gen:spec-records -->

## 1. Goal

When a session, a call of it or a declared launcher ends in any way, the processes it left end within
`PROCMON_OWNER_BOUND_S` with nobody asking. `tether.py` is the one program that writes the registry,
asks unit 2 for verdicts, ends what is `LEFTOVER` and reads back whether it ended. It ends nothing it
cannot prove, and it says so.

## 2. Scope (IN)

- **S1** — `tools/process-monitor/tether.py`, standard library and ctypes only, with the verbs
  `register`, `sweep`, `watch` and `status`. It imports `owner.py`, `scope.py` and `reap.py` when it
  starts and never later, so a running watcher survives the loss of its worktree. Every verb takes
  `--root <dir>`, by default `PROCMON_ROOT` and then the current directory. Observed by AC1 and AC12.
- **S2** — `register`, in its session and launcher forms, and the registry it writes. The record
  shapes, the archive rule, the printed chain and the refusals are in §4, "The registry".
  Observed by AC1 and AC2.
- **S3** — The five conf keys, declared in `process-monitor.template.conf` with the reason beside each:
  `PROCMON_OWNER_MODE` `report`, `PROCMON_OWNER_BOUND_S` `120`, `PROCMON_OWNER_TICK_S` `20`,
  `PROCMON_OWNER_GRACE_S` `40`, `PROCMON_KEEP` blank. `read_owner_conf` is their one reader. It defaults
  nothing, and `status --check-conf` prints its answer. Observed by AC3.
- **S4** — `scope.py` gains `read_conf_value`, the value rule `read_roots` already holds, and
  `read_roots` calls it, so the two readers of one conf cannot disagree. Observed by AC4.
- **S5** — `derive_targets`, pure over its inputs: which verdicts this caller may act on, and which of
  them have been `LEFTOVER` at two reads a grace apart. Observed by AC5 and AC6.
- **S6** — `run_end`: every confirmed target is pinned by one handle, its creation time is read through
  that handle, the whole population is judged again while the handles are held, and each target that
  is still `LEFTOVER` of the same owner is ended through its handle, in the order §4 states.
  Observed by AC7, AC8 and AC9.
- **S7** — Verification is a second read of the process table. A survivor is reported, never claimed.
  Observed by AC8 and AC13.
- **S8** — `watch`: the loop, its one-per-owner rule, its heartbeat, its exit, and the pruning of a
  spent record. Observed by AC10, AC11 and AC14.
- **S9** — `register --watch` starts the watcher detached, with no owner key in its environment and
  nothing of the caller's held open. Observed by AC12.
- **S10** — The counts. `found = ended + kept + unsure`, and every unsure process is named with its
  reason. An `UNSURE` process with no owner is counted and named by every caller and ended by none. A
  blind read has no counts at all. Observed by AC6, AC14 and AC20.
- **S11** — The logs: one line per target with an outcome in `sweeps.log`, capped, and one `tree-killed`
  health line per owner per pass through `reap.py#add_health_event`. Observed by AC13.
- **S12** — `status`: each registered owner, its heartbeat's age and figures, and every blind reason. It
  ends nothing and never prints a word that means clean. Observed by AC15.
- **S13** — POSIX: a pidfd where the kernel has one. Where it has none, the start time is read again
  immediately before the signal and the report says `unpinned`. Observed by AC16.
- **S14** — The arms of §7 live in `tools/process-monitor/selftest.py`, and `tether.py` joins the guard
  of the leg that runs it: the `process-monitor census selftest` row of `tools/govkit/registry.toml`,
  with `tools/gate-legs.json` rendered from it. No ceiling moves. Observed by AC17.
- **S15** — The kit carries the `resolve_bash_py` block once, in `owner.py`. The suite's own copy goes and
  the suite imports `scan_bash` from `owner`, as `TOOL-dWitnessedBar-57` S7 did for the memory-tree kit.
  Every reader and every copy named in §4, "The one bash block", still resolves. Observed by AC18 and
  AC19.

## 3. Non-goals (OUT)

- Deciding what is whose. The verdict and its reason are unit 2's, and this unit holds no second copy
  of an ownership rule.
- Any hook, launcher or settings change. Units 5 and 6 call these verbs.
- Declaring `reap` in this repository's conf, the README, the help page and the adopter's check, which
  are unit 7's. Until unit 7 the mode here is undeclared, so nothing is ended: that is the dark switch.
- Replacing `reap.py`. Its age and root sweep answers another question, and the gate runner and the
  unattended ledger still call it. Nothing of it is deleted here, because nothing here replaces it.
- A signal a process may answer before it is ended. `TerminateProcess` and SIGKILL only, as `reap.py`.
- Restarting a watcher that was ended. Every other live watcher and the next session start cover it.
- Ending anything while any source of the read is blind.

### Edges

- **consumes-from** `TOOL-aTetheredBrood-2` — `read_process_table`, `read_identities` with its blind list, `derive_ownership` with its final verdicts, `read_registry`'s dict of `sessions`, `launchers` and `blind`, `derive_owner_state` over a table keyed on winpid, the edges dict of `build_owner_edges`, the shapes `SESSION_SHAPE` and `KIND_SHAPE`, and `scan_bash`; without the edges the git order of §4 cannot be kept
- **hands-off** `TOOL-aTetheredBrood-1` — the verbs, the registry layout and `sweeps.log`, which its live runner drives and reads
- **hands-off** `TOOL-aTetheredBrood-5` — the launcher form of `register`, the chain it prints and its watcher rule, and the order that ends no process git started while that git is alive
- **hands-off** `TOOL-aTetheredBrood-6` — the detached start of the watcher, the heartbeat's keys and its freshness rule
- **hands-off** `TOOL-aTetheredBrood-7` — the template's keys, the one reader with its command-line check, and a watcher that exits at its next tick under the mode `off`

## 4. Design

### Where the code was read

At `c48afa90e`, whose product files equal the base, and `owner.py` as unit 2 landed it, at `0e553d00c`.
Every other figure is PINNED to `2026-11-25-build-TOOL-aTetheredBrood-1-1-research.md`, "Candidates" and
"What an orphan still carries".

- `tools/process-monitor/reap.py#run_kill` takes a mapping and refuses a bare set, because a flattened
  type once made the caller's own session a target. `run_end` keeps that rule.
- `reap.py#check_settled_survivors` waits for a census to stop listing a member, up to
  `reap.py#SETTLE_S`, and never reads a signal's exit status. `run_end` verifies the same way over
  `read_process_table`, which costs milliseconds where the census costs a PowerShell start.
- `reap.py#resolve_health_log` asks git for the common dir, caches it and answers an empty string on
  failure. The registry is `procmon/` beside the file it names, so there is no second derivation.
- `tools/process-monitor/scope.py#read_roots` holds the conf's value rule: one assignment, a quoted value
  ends at its matching quote, `#` opens a comment only after whitespace.
- `owner.py#read_process_table` answers a list of rows and raises `OwnerRefused`, never empty.
  `owner.py#derive_owner_state` takes the dict `{winpid: row}`, so `tether.py` keys the list once per read.
- `owner.py#read_registry` answers one dict of `sessions`, `launchers` and `blind`. An absent `procmon/`,
  an absent `sessions/` and an absent `launchers/` are each one `blind` line. It reads only names ending
  `.json`, and a record whose `owner_start` or `start` is no integer is a `blind` line too.
- `owner.py#build_owner_edges` answers one dict alone, winpid to its set of live parent winpids.
  `owner.py#scan_kin` walks it.
- `owner.py#derive_ownership` answers `(verdict, owner, reason)`. `owner` is None,
  `("session", id, pid, start)`, `("call", id, pid, start)` or `("launcher", kind, pid, start)`. It adds
  `registry["blind"]` to its `blind` argument itself.
- Its closing order is step 1, step 2, step 3, step 2 again, each stub, step 4. The second step 2 lets
  what the join found kept or unsure protect what stands under it. A row the join kept says
  `kept by rule 2 or 5` and not which.
- A stub takes its native child's final verdict and owner, and its reason opens
  `8 its native child <pid>: `. Of several children it takes the one earliest in the order `UNSURE`,
  `LIVE`, `KEPT`, `FOREIGN`, `LEFTOVER`. Step 1 does not reach a stub, so a `LEFTOVER` stub can have a
  start of None.
- Probed by this writer on node a on 2026-11-25, PINNED, over one child of the probe: after
  `TerminateProcess` the child is in no ToolHelp snapshot even while a handle to it is held, and
  `GetProcessTimes` on that handle still answers its creation time. So the verifying read needs no
  handle closed first.

### The registry

`<git-common-dir>/procmon/`, as I2 states. Every file is written to a temporary name in its own folder
that does not end `.json`, so `read_registry` never reads a half-written one, and renamed over. A rename
refused because a reader holds the file is tried again for one second, then reported on stderr.

| File | Keys |
|---|---|
| `sessions/<session>.json` | `session`, `owner_pid`, `owner_start`, `owner_image`, `root`, `registered` |
| `sessions/<session>.<owner_pid>-<owner_start>.json` | the same, archived |
| `launchers/<kind>-<pid>-<start>.json` | `kind`, `pid`, `start`, `detached`, `registered` |
| `watch/<session>.json`, `watch/launcher.<kind>-<pid>-<start>.json` | the heartbeat, below |
| `sweeps.log` | TAB fields: utc, owner, winpid, start, image, outcome |

**The archive.** A resumed session keeps its id and gets a new harness process. Overwriting the record
would drop the old pair, and everything the killed process left would read `FOREIGN` for good. So a
registration whose current record names another owner process first renames that record to the
archived name. Every file under `sessions/` is one record, and a
record is known by its pair of `session` and `owner_pid`, and among equal pairs by its `owner_start`, as
unit 2 matches it, never by its file name. `register` makes `procmon/`, `sessions/`, `launchers/` and
`watch/` in either form, because `read_registry` names each of the first three as blind while it is
absent.

**The session form.** `register [--session <id>] [--pid <n>]` defaults to `CLAUDE_CODE_SESSION_ID`
and `CLAUDE_PID`. The id must match `owner.py#SESSION_SHAPE` whole, `[A-Za-z0-9_-]{8,64}`, which is
imported and not spelled again. That is the shape unit 2 keeps from an environment and accepts in a
record, so an id no row could match is never an owner. It admits no separator, no dot and no colon, so
an id of it cannot name another folder, an archived record or a launcher's heartbeat. The pid must be in
the process table with a start that can be read, since a record without one is blind to every reader.
Its start and image are read there, never taken from the caller. Registering the same owner again
rewrites the same record.

**The launcher form.** `register --launcher <kind> --pid <n> [--detached]`, the kind matching
`owner.py#KIND_SHAPE`, `[a-z][a-z-]*`, and the pid read as in the session form. It prints one line: the
owner chain it inherited, then `;` where that is not empty, then `<kind>:<pid>:<start>`. The chain's environment name and its parser are unit 2's, settled by unit
5's F1, and are imported. An inherited chain that is not of the grammar is dropped and said on stderr.
It starts a watcher for the launcher when it is detached, or when the caller's environment names no
registered session whose owner is alive and whose heartbeat is fresh.

Any refusal exits 1, writes nothing and says why on stderr.

### The conf

`read_owner_conf(root)` answers the five values or raises `TetherRefused`. It refuses: no conf; a key
of the first four that is absent or assigned twice; a mode outside `reap`, `report`, `off`; a number
that is not a positive whole number; and a grace plus two ticks that is not under the bound. The last
is the arithmetic of the bound: an owner ends, the next tick sees the leftover first, and it is ended
at the first tick a grace later. The verifying read is the slack above it. `PROCMON_KEEP` alone may be
absent, and is a whitespace-separated list of image names, handed to unit 2 as `repo["keep"]`.

A refusal is a blind read: nothing is judged, nothing is ended, and the heartbeat's `blind` carries the
refusal's line. The conf is read at every tick, so a changed mode needs no restart.

### Whose leftovers a caller may act on

| Caller | Owners |
|---|---|
| `watch --session <id>` | every session whose record names this session's own owner process, and every session or launcher of this repository whose owner is gone |
| `watch --launcher <stem>` | every session or launcher whose owner is gone |
| `sweep` | the same |
| `sweep --session <id>` | the same, and that session |

A verdict belongs to the record its own `owner` names: the pair and start of a `session` or a `call`, the
kind, pid and start of a `launcher`. So a joined row belongs to the owner of the leftover it stands
under, and a stub to its child's. "Gone" is unit 2's `GONE`, asked of `derive_owner_state` over
`{winpid: row}`: no such pid, or that pid with another readable start. An unreadable start is `UNKNOWN`
and is not gone. Every other verdict is out of the caller's authority, whatever it is, and a verdict
whose `owner` is None is in no caller's to end. So a watcher never ends anything of a live session other than
its own. A `/clear` gives one harness process a second session id, which
is why the first row speaks of the owner process and not of the id.

`derive_targets(verdicts, rows, registry, authority, seen, now, grace)` returns the confirmed targets
and the new `seen`. `registry` is `read_registry`'s dict. `seen` maps `(winpid, start)` to the owner and
the monotonic time of the first read that said `LEFTOVER`. The owner is unit 2's tuple, compared whole,
so a `call` that becomes a `session` when its owner ends waits its grace from that end. An entry leaves it when a read says anything else, names another owner, or is
blind. A target is confirmed when its entry is a grace old. `seen` also holds each `UNSURE` row whose owner
is None, its entry's owner None, under the same rule. Such an entry is for the counts and is never a
target, and a row that then reads `LEFTOVER` names another owner and starts its grace anew. `sweep` takes two reads and sleeps the grace
between them. `sweep --dry-run` takes one, names what it would confirm, and says that it waited for
nothing.

### The end

`run_end(targets, judge)` takes the mapping `winpid -> (start, owner)` and a function that reads the
table, the identities and the registry again. That function answers the verdicts, the edges dict of
`build_owner_edges`, and the `blind` lines of the identities and of the registry as one list. `run_end`
refuses a bare list or set. One pass:

1. **Pin.** Open one handle per target: `PROCESS_TERMINATE`, `PROCESS_QUERY_LIMITED_INFORMATION` and
   `SYNCHRONIZE`. A refused open is `denied`, and an open that finds no such pid is `already gone`.
2. **Re-identify.** Read the creation time through the handle. One that differs from the recorded start
   is `reused`: the handle is closed and the target is dropped. A recorded start of None, which a stub can
   carry, equals no creation time and is dropped the same way.
3. **Judge again, with the handles held.** An open handle keeps its pid from being given away, so a
   read by pid in this step is a read of the pinned process. This is what makes the identity read
   through the one handle true for a Git Bash process too, whose environment is readable only in
   `/proc`. One `judge()` serves the whole batch, because one Git Bash start per target would put a
   burst of 911 past the bound. The verdict compared is the final one, after the second step 2, the
   stubs and step 4. A target no longer `LEFTOVER` of the same owner is `changed` and dropped. A blind
   answer drops them all, and so does a `judge` that raises `OwnerRefused`.
4. **Order.** Youngest first, by start. A child is never older than its parent, so this puts every
   descendant before its ancestor without a walk, and a cycle in the edges cannot stall it.
5. **Git goes first.** On Git for Windows a hook ended by `TerminateProcess` reads as success to the git
   that waits on it, so ending a hook first lands an ungated push
   (`memory/gotchas/signal-killed-hook-reads-as-success.md`, and unit 5's measurement over six exit
   codes). Targets whose image is `git`, `git.exe` or opens with `git-` are ended before all others,
   oldest first, each waited on. A target with a live git among its ancestors, `owner.py#scan_kin` over
   the edges of step 3, is ended only when every such git was ended in this pass. Otherwise it is `held by git`. The rule is
   applied on every platform.
6. **End.** Immediately before each end: the handle must not be signalled, else the target is
   `already gone`; then the creation time is read through the handle once more; then
   `TerminateProcess` on that handle with exit code 1. This process and its own ancestors are refused
   here too, though `derive_ownership` makes none of them `LEFTOVER`.
7. **Verify.** `read_process_table` is read again until no ended `(winpid, start)` is listed or
   `reap.py#SETTLE_S` passes. One still listed is a `survivor`. A read that raises makes the outcome of
   the whole batch `unverified`, never `ended`.

Every handle is closed on every path out. The handles of one batch are ended microseconds apart, so a
loop shell seldom starts another child between its child's end and its own. One that does leaves a
process that waits its own grace, which can pass the bound. A `ponytail:` comment names that ceiling in
the code, and the catalogue's loop shapes measure it.

On POSIX the handle is a pidfd, the start is field 22 of `/proc/<pid>/stat` read after the pidfd is
open, and the end is `signal.pidfd_send_signal` with SIGKILL. Without `os.pidfd_open` the start is read
again immediately before `os.kill`, and the report counts the target as `unpinned`. The interpreter on
node a has no `os.pidfd_open`, so no POSIX end is exercised there.

### The counts

Over the caller's authority, and over the unowned rows below, and over nothing else:

- `found` is every row whose verdict is `LEFTOVER`, `KEPT` or `UNSURE`, less the rows of unit 2's
  rule 2, told by the reason it gives them: the harness, an owner process and the caller's own chain
  are leftovers of nobody. The reason opens `2 `, or it opens so after a stub's
  `8 its native child <pid>: `. A row the join kept by rule 2 or 5 is counted, since its reason does not
  say which.
- `kept` is the `KEPT` rows among them, and `ended` is what step 7 verified in this pass.
- `unsure` is every other one, each named as `winpid`, `start`, `image`, `owner` and `why`. `why` is
  unit 2's reason for an `UNSURE`, and for a `LEFTOVER` that was not ended one of `in its grace`,
  `report mode`, `dry run`, `denied`, `changed`, `held by git`, `survivor` or `unverified`.

**The unowned rows.** An `UNSURE` row whose owner is None is one nobody can attribute: an environment no
reader could take, or half of a session pair. It joins `found` and `unsure` of every caller, named with
an empty `owner` and unit 2's reason, so it never vanishes from every count. No caller may end it. It is
counted only when it read so at every read for a grace, two reads at least, because a process that
starts or ends between the two tables of one read reads `UNSURE` once and is no leftover. The memory of
the first read is the row's entry in `seen`, held by the watcher's process, or by `sweep` between its two
reads, and written nowhere. So a new watcher counts none for its first grace. `sweep --dry-run` has one
read, counts none, and its line that says it waited for nothing says how many it read. Every watcher of
the machine names the same row, so the figures of two heartbeats are never added.

`reused` and `already gone` are no longer found. Under any blind source the four figures are null and
not zero. No command line and no environment value is ever written, logged or printed.

### The watcher

One tick: read the conf; read the table; find whether the owner is alive by `derive_owner_state`, where
`UNKNOWN` is not gone; read identities and registry; derive verdicts; `derive_targets`; under `reap`,
`run_end`; prune; write the heartbeat. A read is blind when the identities' list or the registry's
`blind` has a line, and the heartbeat's `blind` holds the lines of both.
`run_tick` is one tick over injected readers, and `run_watch` is the loop. An exception in a tick
becomes one `blind` entry naming its class, and the loop goes on.

- **Life.** While the owner lives, then for `PROCMON_OWNER_BOUND_S` after the first tick that found it
  gone, then exit 0. Under `off` it writes its heartbeat and exits at that tick. When the process table
  alone could not be read for a whole bound it exits 1, because it can no longer tell that its owner
  ended. Where the conf is refused, the bound it last read applies, and 120 s where it read none. Its (PINNED)
  stale heartbeat says so.
- **One per owner.** The heartbeat names the watcher's own `pid` and `start` and its owner. Each tick,
  before writing, a watcher reads the heartbeat. If it names another watcher of the same owner that is
  alive by pid and start and is older, this one exits 0 and writes nothing. Two that start together
  settle within two ticks, and a doubled pass is harmless, since each end goes through its own handle.
  A watcher whose owner process has several session records writes one heartbeat for each. A watcher
  whose session record was archived exits, and the new one's watcher covers it once it is gone.
- **The bound is the watcher's, not the machine's.** A leftover an ended watcher missed is ended by any
  other live watcher of this repository, or by the next session start, which starts one.
- **Pruning.** A record is removed, with its heartbeat, by a watcher that has seen the owner gone for a
  whole bound and whose last read, blind in no source, attributed nothing to it.

The heartbeat's keys: `owner`, `pid`, `start`, `at`, `tick`, `mode`, `found`, `ended`, `kept`, `unsure`,
`unsure_names`, `ended_total`, `blind`, `exiting`. It is fresh while its `at` is at most three of its
own `tick` old and its watcher is alive by pid and start. A session registered less than three ticks ago
may have none yet.

### The detached start

`register --watch` starts `python tether.py watch --root <root> --session <id>` and exits, so the
watcher's parent is gone at once and a walk of the harness's Windows tree does not reach it.

- Its environment is the caller's, less `CLAUDE_CODE_SESSION_ID`, `CLAUDE_PID` and the owner chain.
  Without that the watcher is itself a leftover of the session it watches, and a sibling ends it.
- Its current directory is the registry folder. A watcher standing in a worktree would hold that folder
  on Windows and block its removal.
- Its three streams are the null device and no other handle is inherited, so a caller reading the
  output reaches its end.
- `CREATE_NO_WINDOW`, so the Git Bash reads show no window, `CREATE_NEW_PROCESS_GROUP`, and
  `CREATE_BREAKAWAY_FROM_JOB` first. Where the caller's job forbids that, it starts without and says so
  on stderr. On POSIX `start_new_session=True`. Whether any harness job ends a watcher that could not
  break away is UNVERIFIED. The next session start covers it.

### Exit codes

`register`, `sweep` and `status` exit 0 or 1. `sweep` exits 1 on a refusal, a blind source, a survivor,
a denied open or an unverified batch. `status` exits 1 when a live owner's heartbeat is missing, stale
or blind, and 0 otherwise.

### The one bash block

`tools/process-monitor/owner.py` and `tools/process-monitor/selftest.py` each carry `resolve_bash_py`.
`tools/memory-tree/tree_lib.py` is the precedent of one copy for a kit. The suite's block, from its `>>>`
marker to its `<<<` marker, is replaced where it stood by `from owner import scan_bash  # noqa: E402`, the
form `tools/memory-tree/corpus_ids.py` uses. `owner.py` does not change. The parity row in
`tools/lib/resolve-python.test.sh` finds its copies by marker, so it needs no edit.

Every reader of the block in the suite, read at `0e553d00c`:

| Reader | After the import |
|---|---|
| `resolve_launcher`, `test_a_failed_shell_read_is_blind`, `test_a_cut_off_process_names_its_owner` | each calls `scan_bash` by name at run time and reads the imported one; the docstring of the first names `owner.py` in place of "above" |
| `build_owner_without` and the keep-test copy of `test_a_live_ancestor_protects_and_the_tree_joins` | each compiles `owner.py`'s whole source under its real path, so the copy holds its own block |
| `run_owner` | starts an interpreter that imports `owner` from the kit, and reads nothing of the suite |
| the throwaway kits of `tools/process-monitor/adopt-process-monitor.test.sh` | one copies the kit whole, so `owner.py` is beside the suite; the others copy named files and neither of these two |

A copy of `tether.py` that an arm or a probe makes is compiled the same way, `__file__` set to the kit's
own path, so that `import owner` resolves. The block judges the wrong shell by the file that hosts it,
which stays in this kit's directory. No other tool reads the suite's copy.

The suite's `wrong_shell_at` is one definition the lexicon counts as an offender. With `owner.py` landed
the tree stands one over `VERB_OFFENDER_PIN`, and without the suite's copy it stands at the pin. So the
pin is not moved, and a second copy that comes back reds `lexicon naming predicates`.

### Inventory

| Identifier | Kind | Cell |
|---|---|---|
| `TetherRefused` | class | `lexicon naming predicates`, `py.type` |
| `read_owner_conf`, `read_conf_value` | functions | `py.function` |
| `write_record`, `write_heartbeat`, `remove_spent`, `add_sweep_line` | functions | `py.function` |
| `derive_targets`, `derive_counts`, `derive_order` | functions | `py.function` |
| `run_end`, `run_tick`, `run_watch`, `run_detached`, `check_gone`, `check_watch_held` | functions | `py.function` |
| `cmd_register`, `cmd_sweep`, `cmd_watch`, `cmd_status`, `render_status`, `main` | functions | `py.function` |
| `PROCMON_OWNER_MODE`, `PROCMON_OWNER_BOUND_S`, `PROCMON_OWNER_TICK_S`, `PROCMON_OWNER_GRACE_S`, `PROCMON_KEEP` | conf keys | none; `read_owner_conf` is the one reader |
| `SWEEP_LOG_CAP_LINES` | constant, 2000, a PINNED choice | none |

`SWEEP_LOG_CAP_LINES` is two bursts of the size the prompt saw. At the cap the newest half is kept
through a rename, as `reap.py#add_health_event` does.

### Migration

Additive. A conf with none of the keys is refused by the reader, so nothing is judged and nothing is
ended. The adopter's line about it is unit 7's.

### Files touched (estimate)

- `tools/process-monitor/tether.py` (new)
- `tools/process-monitor/scope.py`
- `tools/process-monitor/process-monitor.template.conf`
- `tools/process-monitor/selftest.py`
- `tools/govkit/registry.toml`
- `tools/gate-legs.json`, rendered
- `memory/guides/SESSION-KICKOFF.md`, whose watch line names the manifest: `last-audit` re-stamped
- `memory/map/generated/symbols.json`, regenerated

`tether.py` carries the kit's version marker at the version its siblings hold. The lander mints the
move. `.governance/install.json` is the install's record and is not edited by hand.

### Alternatives rejected

- **A kill-on-close job per owner**, the research record's candidate A. It left 5 and 4 members alive on
  the two shapes whose owner was killed.
- **`reap.py#run_kill` as the ender.** It signals by number through `kill` and `taskkill`, so a pid
  reused between the census and the signal is hit, and it walks descendants, which would reach a
  `KEPT` child. Its verify shape, health line and mapping rule are kept.
- **A walk of parent edges for the order.** Creation time gives the same order with no graph, and the
  edges of a dead tree are the ones that are missing.
- **Parents first, so that a loop shell cannot start another child.** The brief states descendants
  first, and the batch makes the window microseconds.
- **One Git Bash read per target.** At 77 ms each a burst of 911 takes 70 s, most of the bound, on an (PINNED)
  idle node.
- **A lock file for the one-watcher rule.** A killed watcher leaves it, and judging it stale needs the
  same pid and start the heartbeat already holds.
- **A handle on the owner held by the watcher.** It would see the end at once, and it attaches to a
  program of the owner's, which the research record's candidate F was rejected for.

## 5. Production-readiness checklist

- security — ids and kinds are matched against a closed grammar before they are a file name; a pid's start and image come from the table and not from the caller; no environment value or command line is stored; every end needs unit 2's positive verdict twice, a handle and a third read
- perf / scale — one tick is a snapshot and the two identity reads, 7.5, 28 and 77 ms (PINNED, research record), every 20 s per live owner; unit 2 measured its shell read at 0.2 to 2.8 s on a loaded node, which the 40 s between grace plus two ticks and the bound holds; one such read more per batch, whatever its size
- error / empty / loading states — every failed read is blind, with null figures and nothing ended; an unparsable record is blind and named; a refused open is denied and named
- observability — the heartbeat, `sweeps.log`, one health line per owner per pass, `status`
- risks — ending a wanted process: unit 2's verdict, the grace, the held re-judge and the authority table each stand alone, and unit 1 breaks each; an ungated push: step 5; a watcher ended by its own sibling: the scrubbed environment
- testing — pure tables for targets, counts and order; live fixtures this run starts, each found by its own handle; no POSIX end exercised on node a, and the report says so
- migration — additive; dark until a conf declares a mode
- user docs — the reasons beside each template key here; the rest is unit 7's

## 6. Acceptance criteria

Every fixture repository sits under a short folder of `%TEMP%`. Every probe's environment carries
neither `CLAUDE_PID` nor `CLAUDE_CODE_SESSION_ID` of the live session, and no name opening `GOV_` or
`PROCMON_`. Probes live in the run's scratch, import `tether.py`, and end only processes they started.
Live probes use a conf of bound 12, tick 1 and grace 3.

- **AC1** — When `tether.py register --session <id> --pid <n>` runs for a live fixture process, the
  record holds the six keys with the start and image of the table. A second run for another owner
  process leaves both records, the first archived, and `read_registry` over the result names nothing
  blind. An id of the shape that is no UUID is accepted. A dead pid, a pid whose start the table
  answers as None, the sessions `../sessions-x` and `dotted.name`, one of seven characters and one of
  sixty-five, and a root outside any repository each exit 1 and leave no new file.
  Red when: the second registration overwrites the pair, a refused id reaches a path, or `launchers/` is
  absent after a session registered.
- **AC2** — When `tether.py register --launcher push-main --pid <n>` runs, its one line on stdout is
  `push-main:<n>:<start>`; with a well-formed inherited chain that chain and `;` come before it, and a
  malformed one is dropped with a stderr line. A watcher is started with no session in the environment
  and with `--detached`, and none where a registered session's heartbeat is fresh.
  Red when: a detached launcher relies on the session's watcher, or the inherited chain is lost.
- **AC3** — When a probe calls `read_owner_conf` over one conf per row, it refuses an absent mode, a
  mode `kill`, a tick of `0` and of `2x`, a doubled key, and a grace of 80 with a tick of 20 under a
  bound of 120, and accepts the shipped template with the mode `report`. `status --check-conf` exits 1
  and 0 to match, its first line naming the key or the mode.
  Red when: any refused row answers a value, or the arithmetic admits equality.
- **AC4** — When a probe runs `scope.py#read_roots` at the base and at this unit over the confs of the
  kit's existing tests of that reader, the answers and refusals are equal.
  Red when: the extraction changes a quoted, commented, spaced or doubled assignment.
- **AC5** — When a probe hands `derive_targets` tables of verdicts, it confirms a target only at the
  second read a grace later. One read, a read that said `UNSURE` between, another owner, the same winpid
  with another start, and a blind read each confirm nothing.
  Red when: the `seen` entry is keyed on the winpid alone or survives a blind read.
- **AC6** — When a probe hands `derive_targets` and `derive_counts` a table holding this session, a live
  sibling session, a gone session and a gone launcher, each row of §4's authority table acts on exactly
  the owners it names, and in every case `found` equals `ended` plus `kept` plus `unsure` with one name
  per unsure. With a blind entry the four figures are null.
  Red when: a live sibling's leftover is a target, or a blind read counts zero.
- **AC7** — When a probe hands `run_end` a live fixture process with its start off by one, the process
  is alive afterwards and the outcome is `reused`. With the right start and a `judge` that answers
  `LIVE`, `UNSURE`, another owner or a blind entry, it is alive and no handle stays open. Each assertion
  turns red when its comparison is taken out of a scratch copy of `tether.py`.
  Red when: the creation time is not read through the handle, or the second judgement is not asked.
- **AC8** — When a probe hands `run_end` a live three-deep fixture tree, all three are gone from
  `read_process_table`, the recorded order is youngest first, and no call's result is read as proof:
  with the terminate call stubbed to answer success and do nothing, the outcome is `survivor`. A `set`
  is refused before any handle is opened.
  Red when: `ended` is taken from the call's result.
- **AC9** — When a probe hands `derive_order` a push tree of a shell, `git.exe`, a hook shell and the
  hook's own `git.exe`, the outer git is first, the inner second, the rest youngest first. With the
  outer git live and not a target, or denied, the hook shell and everything under it are `held by git`.
  A live fixture, the real `git.exe` running a shell alias that sleeps, observes the hold on the alias's
  shell while that git is no target, and both gone, git first, when it is one.
  Red when: the hook is ended while its git lives, which lands the push.
- **AC10** — When a fixture owner that left a cut-off child is ended through its handle while
  `tether.py watch` runs for it under `reap`, the child is gone within 12 s, the watcher exits 0, and (PINNED)
  the record and the heartbeat are removed. Under `report` the child is alive and named in
  `unsure_names`. Under `off` the watcher exits at its next tick and the child is alive.
  Red when: the watcher stops at the owner's end, or a mode other than `reap` ends anything.
- **AC11** — When two `tether.py watch` start at once for one owner, one is left after two ticks. When
  that one is ended, the watcher of a second session of the same repository ends the first owner's
  leftover after the first owner is ended. A cut-off child of the live second session is never ended by
  the first's watcher.
  Red when: the rule reads the pid without the start, or a watcher acts outside its authority.
- **AC12** — When a probe runs `tether.py register --watch` with its output on a pipe, the pipe reaches
  its end at once. The watcher is alive, its parent is gone, its current directory is the registry
  folder, and its environment read by unit 2's reader holds no owner key. After the probe's fixture
  worktree is removed by `git worktree remove`, the watcher still writes a heartbeat, blind for want of
  its conf.
  Red when: a key is left in, a stream is inherited, or a module is imported late.
- **AC13** — When one pass ends two fixture processes of one owner and a third denies the open,
  `sweeps.log` gains three lines, `health.log` gains one `tree-killed` line whose figures match, the
  third is named as `denied`, and neither file holds the fixtures' command line. At 2000 lines the log (PINNED)
  keeps its newest half. A verifying read stubbed to raise gives `unverified` and `ended` 0.
  fixture: the denied open is a stub of the open call, since a run makes no protected process.
  Red when: the log grows past its cap, or an unverified batch is counted as ended.
- **AC14** — When `tether.py watch` runs in a fixture with `GOV_BASH` naming no file, the heartbeat's
  `blind` names the source and its figures are null, nothing is ended and no record is pruned. When a
  probe drives `run_tick` through a confirmed grace, one blind read and then good reads, the target is
  confirmed a whole grace after the blind read. A record file holding `{` is blind and named.
  Red when: the figures read zero, or a grace counted before the blindness still counts.
- **AC15** — When `tether.py status` runs with a fresh heartbeat, a stale one, a missing one and a blind
  one, it names each owner and its state, exits 1 for the last three and 0 for the first, ends nothing,
  and no output of any verb contains the word `clean`.
  Red when: a missing heartbeat prints as no finding.
- **AC16** — When a probe on node a calls the POSIX end path with `os.kill` and the stat read stubbed and
  no `os.pidfd_open`, a start that changed before the signal sends nothing, and one that did not is
  reported `unpinned`.
  permission: the pidfd path runs on a POSIX host only, and no pass of this build has one.
  Red when: the unpinned path signals without the second read, or is not announced.
- **AC17** — When `grep -c "process-monitor/tether.py" tools/gate-legs.json` runs, it prints at least 1,
  the `ceiling` of `process-monitor census selftest` is unchanged against the base, and
  `python tools/run-gates/leg_factory.py --write` moves no byte of the manifest.
  Red when: the guard omits the module, so a change to it skips the leg that grades it.
- **AC18** — When `grep -c '^# >>> resolve_bash_py' tools/process-monitor/*.py` runs, it prints 1 for
  `owner.py` and 0 for every other file, and `VERB_OFFENDER_PIN` in `.lexicon.conf` equals the base's.
  When `python tools/lexicon/lexicon.py --check` runs with the unit's files in the index, it exits 0.
  Red when: the suite keeps a copy, which stands one over the pin, or the pin is raised to admit it.
- **AC19** — When a probe imports `selftest` and `owner` from the kit, `selftest.scan_bash` is
  `owner.scan_bash`, `selftest.resolve_launcher()[0]` equals `owner.scan_bash()[0]` and is not empty, and
  `selftest.build_owner_without("rule 1").scan_bash()[0]` equals it too. The same holds in a scratch git
  repository holding the kit copied whole.
  Red when: a reader resolves a name the removed block defined, or a copy cannot find `owner.py`.
- **AC20** — When a probe hands `derive_targets` and `derive_counts` tables with a row that is `UNSURE`
  with the owner None, the first read counts it nowhere. A read a grace later counts it once in `found`
  and once in `unsure` under every row of §4's authority table, names it with unit 2's reason, and keeps
  `found` equal to `ended` plus `kept` plus `unsure`. It is never a target. A row that reads so once and
  is then gone, `FOREIGN` or `LIVE` is counted at neither read. A blind read between starts its grace
  anew, and so does a `LEFTOVER` after it, which is confirmed a whole grace after its own first read.
  Red when: the row is left out of `found`, is counted at its first read, or lends its time to a target.

## 7. Gates

The close runs these:

`process-monitor census selftest` · `process-monitor wiring` · `govkit selfcheck` · `govkit selftest` · `govkit refusal join` · `govkit acceptance matrix` · `lexicon naming predicates` · `codebase-map coverage + freshness` · `kit version markers` · `measure-legs selftest` · `policy fixtures` · `recall floor` · `recall floor arms` · `run-gates canary` · `run-gates gov canary` · `python resolver (behaviour + inline parity + idiom ban)`

New arm: tools/process-monitor/selftest.py · covers AC3 AC4 AC5 AC6 AC20 · the bound arithmetic admitting equality, then the `seen` key losing its start, then the unowned row left out of `found` · none
New arm: tools/process-monitor/selftest.py · covers AC7 AC8 · the creation-time read taken out of `run_end`, which ends the fixture · none
New arm: tools/process-monitor/selftest.py · covers AC9 · the git-first rule taken out of `derive_order` · none
New arm: tools/process-monitor/selftest.py · covers AC10 AC11 · a watcher that stops at its owner's end, on a conf of bound 12, tick 1 and grace 3 · none
New arm: tools/process-monitor/selftest.py · covers AC12 AC13 AC15 · the environment scrub taken out of `run_detached` · none

## 8. Open questions

- **F1 — what happens to a session's record when the session is resumed by a new harness process?**
  Options: (a) overwrite, as I2's one file per id reads; (b) archive the old record under a second name
  in the same folder. (a) makes what a killed and resumed session left `FOREIGN` for good, against G3.
  Recommendation (b).
  RESOLVED (agent, 2026-11-25, delegated): (b).
  options: (b) > (a) · pick: (b) · admitted-by: principle.p18 · widens: none · relaxes: none
- **F2 — is a conf that declares none of the keys a refusal or a quiet `off`?** Options: (a) refusal,
  blind; (b) `off`. I3 says a value is never defaulted, and (b) is a disabled monitor nobody chose. The
  adopter's softer line for an older conf is unit 7's. Recommendation (a).
  RESOLVED (agent, 2026-11-25, delegated): (a).
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18 · widens: none · relaxes: none
- **F3 — is the identity read once per target through its handle, or once per batch with every handle
  held?** Options: (a) per target; (b) per batch. A Git Bash environment is not readable through a
  Windows handle at all, and (a) costs a shell per target. With the handle held a pid cannot be given
  away, so (b) reads the same process. Recommendation (b).
  RESOLVED (agent, 2026-11-25, delegated): (b).
  options: (b) > (a) · pick: (b) · admitted-by: principle.p18 · widens: none · relaxes: none
- **F4 — may a leftover under a live git be ended?** Options: (a) descendants first with no exception, as
  I3 reads; (b) git first, and held while a git that is no target lives. (a) lands an ungated push, by
  unit 5's measurement. Recommendation (b), the safer.
  RESOLVED (agent, 2026-11-25, delegated): (b).
  options: (b) > (a) · pick: (b) · admitted-by: principle.p18 · widens: none · relaxes: none
- **F5 — how many health lines does a pass write?** Options: (a) one per process; (b) one per owner per
  pass. The health log is capped at 500 lines and one burst under (a) drops every other source's lines (PINNED).
  `reap.py` writes one per target tree, which is (b)'s grain. Recommendation (b).
  RESOLVED (agent, 2026-11-25, delegated): (b), with one line per process in `sweeps.log`.
  options: (b) > (a) · pick: (b) · admitted-by: principle.p18 · widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-11-25 · initial draft.
- rev-2 · 2026-11-25 · folded `2026-11-25-prompt-TOOL-aTetheredBrood-3-revision-brief`. The session id takes
  `SESSION_SHAPE` (§4 "The registry", AC1). §3 Edges and §4 state `read_registry`, `build_owner_edges`,
  `derive_owner_state` and `derive_ownership`'s closing steps as landed, with what follows from them: the
  four folders, the temporary name, the unreadable start, the owner tuple, the stub's start and reason,
  and the two blind lists. S15, §4 "The one bash block", AC18 and AC19 take the block's second copy out of
  the suite. At the coordinator's direction, for the prompt's G4, an `UNSURE` row with no owner is counted
  and named by every caller and ended by none (S10, §4 "Whose leftovers a caller may act on", "The
  counts", AC20).

## 10. Reuse audit

`python tools/codebase-map/reuse_lookup.py "end a process tree whose owner has ended, verified by a second read"`
ranked generic readers and `remove_tree`, and no ender or watcher. No existing seam fits the watcher:
the gate runner's teardown and the unattended ledger act only when their own code runs again, and
`tools/lib/run_tree_kill.py` is a best-effort `taskkill /T` of the caller's own child. The seams
extended, read in source: `reap.py#add_health_event`, `#resolve_health_log`, `#SETTLE_S` and the verify
shape of `#check_settled_survivors`; `scope.py#read_roots`, whose value rule becomes `read_conf_value`
at its second reader; `owner.py#scan_bash`, `#scan_kin` and the two shapes, imported; and the mapping rule of `reap.py#run_kill`, which the process-monitor dossier
names as its affordance. `read_pid_alive` of `tools/lib/owned_scratch.py` answers alive for a reused
pid, so it is not used. Recall returned `TOOL-aReapedSpinner-4`, whose measurements of `taskkill /T` and
of group kills stand, `TOOL-dDerivedDocket-28`, and the `unattributable` finding of the closing review
of `aReapedSpinner`.

Recall terms used: `orphan reap process-monitor census fence unattributable ancestry ledger tail watcher heartbeat killpg taskkill`
