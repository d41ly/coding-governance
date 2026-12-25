# TOOL-aLeashedReaper-3 — the session watchers of one repository share one Git Bash scan per tick

**Status:** CLOSED · rev-3 · 2026-12-24 · node a · Tier-2 · base 2199c446 · streams tooling · order 3

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-23-build-TOOL-aLeashedReaper-1-agent-ledger.md](../build/2026-12-23-build-TOOL-aLeashedReaper-1-agent-ledger.md) | log | TOOL-aLeashedReaper-1 TOOL-aLeashedReaper-2 |
| [2026-12-23-build-TOOL-aLeashedReaper-3-research-shared-scan.md](../build/2026-12-23-build-TOOL-aLeashedReaper-3-research-shared-scan.md) | research | — |
| [2026-12-24-build-TOOL-aLeashedReaper-3-1-acceptance-ledger.md](../build/2026-12-24-build-TOOL-aLeashedReaper-3-1-acceptance-ledger.md) | log | — |
| [2026-12-24-build-TOOL-aLeashedReaper-3-deviation-8.md](../build/2026-12-24-build-TOOL-aLeashedReaper-3-deviation-8.md) | deviation | — |
| [2026-12-24-build-TOOL-aLeashedReaper-3-deviation-9.md](../build/2026-12-24-build-TOOL-aLeashedReaper-3-deviation-9.md) | deviation | — |
| [2026-12-23-prompt-TOOL-aLeashedReaper-3-1-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-aLeashedReaper-3-1-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-aLeashedReaper-3-brief.md](../prompts/2026-12-23-prompt-TOOL-aLeashedReaper-3-brief.md) | research | — |
| [2026-12-24-prompt-TOOL-aLeashedReaper-3-1-prompt-writer.md](../prompts/2026-12-24-prompt-TOOL-aLeashedReaper-3-1-prompt-writer.md) | log | — |
| [2026-12-24-prompt-TOOL-aLeashedReaper-3-2-spec-writer.md](../prompts/2026-12-24-prompt-TOOL-aLeashedReaper-3-2-spec-writer.md) | log | — |
| [2026-12-24-prompt-TOOL-aLeashedReaper-3-3-prompt-writer.md](../prompts/2026-12-24-prompt-TOOL-aLeashedReaper-3-3-prompt-writer.md) | log | — |
| [2026-12-24-prompt-TOOL-aLeashedReaper-3-4-builder.md](../prompts/2026-12-24-prompt-TOOL-aLeashedReaper-3-4-builder.md) | log | — |
| [2026-12-24-review-TOOL-aLeashedReaper-3-diff-review-round2.md](../reviews/2026-12-24-review-TOOL-aLeashedReaper-3-diff-review-round2.md) | diff-review | — |
| [2026-12-24-review-TOOL-aLeashedReaper-3-diff-review-round3.md](../reviews/2026-12-24-review-TOOL-aLeashedReaper-3-diff-review-round3.md) | diff-review | — |

<!-- /gen:spec-records -->

## 1. Goal

Each session's watcher walks every Git Bash process of the machine by itself on every tick, so many sessions slow the machine
together. After this unit one watcher takes that walk and leaves it for the others. About one full scan then runs per tick,
and what gets ended is unchanged.

## 2. Scope (IN)

- **S1** — `owner.py` can hand out the raw text of a Git Bash read, and can judge over a read taken earlier. A row whose
  start that read did not see is unread, and a row with no readable start takes nothing from it. Observed by AC3 and AC6.
- **S2** — A watcher takes the Git Bash half of its tick from `scan.json` when it may use that scan, and else scans under a
  lock and leaves its scan there. The tick judges over that scan and walks nothing again. Observed by AC1, AC3 and AC4.
- **S3** — A watcher that can use no shared scan reads for itself, whatever the file or the shared read raises. A scan that was
  refused makes that watcher blind for the tick, as today. Observed by AC3 and AC4.
- **S4** — Two reads count as a grace apart only when the watcher's own clock and the times of their scans both say so.
  Observed by AC3 and AC4.
- **S5** — The read right before anything is ended is the watcher's own. Observed by AC2 and AC3.
- **S6** — A watcher prunes a spent record only on a scan of its own, and its last tick borrows nothing. The bound of a gone
  owner and of an unreadable table counts from the clock that goes with the table. Observed by AC5.
- **S7** — The header of `tether.py`, the kit README and the help page say that the scan is shared and what the file holds. Each
  shipped text that turns the bound or the tick into a promise says what a shared scan does to it. Observed by AC7.
- **S8** — The self-test holds the safety cases, and its one helper that passes a clock passes a pair. The arms are written
  and owed, and the direct checks observe the same cases. Observed by AC3, AC4, AC5 and AC6.

## 3. Non-goals (OUT)

- Any change to the mode, bound, tick or grace values. The template's comments on
  the bound and the tick change, and its values do not.
- Any change to `tools/process-monitor/leak_shapes.py`, or any other that makes the leak check easier to pass.
- Sharing the scan with `sweep`, `status`, `owner.py --print`, `residue` or the leak check.
- Sharing the process table or the Windows half of a read. They cost about 1 s of a tick (PINNED 2026-12-23, node a).
- Restarting a watcher of a live session, and any landing.
- A new conf key or switch. The two new figures are constants.

### Edges

none

## 4. Design

### Current code

| Fact | Where |
|---|---|
| A tick reads its clock, the conf and the process table, then judges | `tools/process-monitor/tether.py#run_tick` |
| The judgement reads the identities and the registry each time it is asked | `tools/process-monitor/tether.py#build_readers` |
| The read before an end goes through the same reader, over a new table | `tools/process-monitor/tether.py#run_judged_end` |
| One number is the time of a read, and two of them a grace apart confirm a leftover | `tools/process-monitor/tether.py#derive_targets` |
| The same test decides which rows the counts take in | `tools/process-monitor/tether.py#derive_counts` |
| A spent record is pruned a bound after its owner went, by any watcher | `tools/process-monitor/tether.py#run_pass` |
| The walk runs in up to six bounded shells, and a start a hangup ended is resumed | `tools/process-monitor/owner.py#read_msys_identities` |
| The parser refuses a text whose rows do not match its end line plus the kept rows | `tools/process-monitor/owner.py#parse_msys_identities` |
| A row whose start was refused is made unread by one line | `tools/process-monitor/owner.py#read_identities` |
| A record is written whole or not at all, by a rename | `tools/process-monitor/tether.py#write_record` |

The walk takes 6 to 11 s and is the cost of a tick (PINNED 2026-12-23, node a). So the walk alone is shared, and each watcher
still judges for itself.

### Data model

Both files stand in the registry, `<git-common-dir>/procmon/`. The record kind `record.session-registry` in
`tools/memory-tree/record-kinds.toml` has the home `<git-common-dir>/procmon/*` and the writer `tether.py`, so it covers them
already.

`scan.json` is one object with four keys:

| Key | Value |
|---|---|
| `taken` | wall-clock seconds, read before the scan began |
| `starts` | each pid that ran both before and after the scan, with its start |
| `text` | the scan's own print, with the rows kept from ended starts in front |
| `kept` | how many rows those are, the count `parse_msys_identities` needs to vouch for the text |

`text` holds what the shell prints today and nothing more. For each Git Bash process of the machine that is:

- its msys and Windows pid, its parent, its session leader and its hangup mask;
- the number of its environment entries;
- the checked values of `CLAUDE_CODE_SESSION_ID`, `CLAUDE_PID` and `PROCMON_OWNERS`;
- the paths its standard output and error point to.

`scan.lock` is an empty file. The scanning watcher locks one byte of it. Windows drops the lock when its process ends.

### 1. The read, in `owner.py`

- `read_msys_text()` is the body of today's `read_msys_identities`. It returns `(text, kept)`: what the shells printed and the
  count of rows kept from ended starts. `read_msys_identities()` parses its answer and is otherwise as today.
- `read_identities(rows, scan=None)` calls `scan()` for its Git Bash half when it is given one. `scan()` answers
  `(starts, listed)` or raises `OwnerRefused`, which becomes the `git-bash:` blind line. With no `scan` nothing changes.
- With a scan, a row whose start differs from `starts` is unread. It goes through the line that already does this for a
  refused start. This pairs each pid with its start, so a reused pid gets nobody else's identity. A process born after the
  scan is unread too, and waits for the next one.
- With a scan, a row whose own start cannot be read takes nothing from it. `starts` leaves out each pid whose start was
  refused, so None would match None, and the row would get whatever an older scan held for that pid. It keeps its Windows
  identity, `denied` as a rule. The lines stand right after the `continue` of the condition above:

  ```python
  if starts is not None and row["start"] is None:
      seen = None
  ```

  Such a row is not made unread. That turned 61 system processes from FOREIGN to UNSURE (PINNED 2026-12-24, node a).

### 2. The shared scan, in `tether.py`

`SCAN_AGE_TICKS` is 2 and `SCAN_WAIT_TICKS` is 1.5. Both are choices of this spec (PINNED 2026-12-23).

`read_scan(path, me, used, limit)` answers `(taken, starts, listed)`, or None in each of these cases:

- the file is absent, is no whole record, or its text does not parse with its `kept`;
- it is no newer than the last scan this watcher used;
- it is from the future, or older than `limit` seconds;
- `starts` does not hold this watcher's own pid and start. This also refuses a scan from before a reboot;
- reading it raises anything else. The `try` covers the `read_record` call and catches `Exception`, because a deeply nested file
  raises `RecursionError`. A damaged file therefore means an own scan, and the first one that succeeds writes a
  whole file over it.

`add_scan(path, clock)` reads, in this order and right before the shells start: the watcher's own clock, the wall clock and the
process table. Then it takes the text, and the table once more for `starts`. It writes every scan that parsed whole, through
`write_record`, and answers `(at, rows, starts, listed)`. `at` is the pair `(own clock, taken)` and `rows` is the first table. A
scan that was refused raises, and nothing is written.

`read_shared(watch, conf, clock)` answers `(at, rows, scan, own)`. `own` says whether this watcher took the scan.

1. It tries the lock, then `read_scan` with a limit of two ticks. A scan it may use is borrowed.
2. With the lock and no such scan, it scans.
3. With neither, it tries again each 0.5 s. After 1.5 ticks it scans without the lock, and leaves that scan too.
4. A refused scan is handed on as a `scan` that raises the refusal. The watcher is then blind for this tick, and nothing it
   saw before counts any more, as today.

| The scan | `at` | `rows` |
|---|---|---|
| its own | the own clock and `taken`, both from before the scan | the table the scan began with |
| borrowed | the own clock now, after any wait, and the scan's `taken` | None |
| its own, refused | the own clock and the wall clock now. A blind tick uses neither | None |

So the clock and the table belong together in every case. Two own reads are spaced by their starts, as they are today, however
long each scan took.

`watch["used"]` holds the time of the last scan used, and starts at 0.

### 3. The tick

`build_readers` gains `share`, which is `read_shared` on Windows and None elsewhere. Its `judge` takes the optional `scan`.
`run_tick` asks for the shared scan before it has a process table:

```python
at, rows, scan, own = (now, now), None, None, True
if conf and read.share:
    lent = None
    if now - watch["gone"].get(who, now) < conf["bound"]:
        try:
            lent = read.share(watch, conf, read.clock)
        except Exception:  # no lock file, or anything else: this tick scans for itself
            pass
    at, rows, scan, own = lent or ((read.clock(), time.time()), None, None, True)
```

- The tick judges over `rows` when it has them. Otherwise it calls `read.table()` right after these lines, inside the `try`
  that names a table nobody could read, as today.
- Two paths do not share: a `share` that raised, as it does when the lock file cannot be opened, and a watcher whose owner has
  been gone for the bound. Both take the own clock and the wall clock right before their table. With `share` None the pair is
  `(now, now)`. The own read of such a tick runs inside `run_pass`, which turns its failure into a blind line, as today.
- Three stamps take `at[0]`, the clock that goes with the table: the first sight of a gone owner in `run_tick`, the same in
  `run_pass`, and the first unreadable table. With `now` an owner that ended during the wait would count as gone from before it
  ended, and its watcher would exit that much short of the bound.
- Every comparison with the bound, and the check before `share`, stay on `now`. They then agree within a tick, so a tick that
  borrowed is never the last one. A first difference is zero or negative, which is under the bound.
- `at` goes to `derive_targets` and `derive_counts` in the place of `now`. `check_aged(first, now, grace)` compares both
  numbers of two such pairs, and each difference must reach the grace.
- `run_pass` takes `at`, `scan` and `own`, passes `scan` to its first judgement alone, and prunes only where `own` holds.
- `run_judged_end` does not change. It passes no scan, so every end still rests on a full read of the watcher's own.
- `cmd_sweep` passes its one clock twice and keeps its own reads.

### 4. What this spec corrects in the prototype

The code proved four points of the first prototype wrong. The first was measured, and the prototype has it by now. The other three
were seen in a probe that drove `run_tick` over stubbed readers, and they went away with the lines above (2026-12-24). The points that
the closing review found in the built kit are folded into the parts above, and section 9 names them.

| The first prototype | What it did | Here |
|---|---|---|
| It left only a scan that one shell printed whole | In some periods a hangup ends every first shell. Then no scan was left, and five watchers started 4.0 shells per tick (PINNED 2026-12-24, node a) | A resumed scan is left too, with `kept`. It is what a watcher judges on today, and the row the hangup hit reads unread |
| A tick with no lock file stamped its scan with the monotonic clock | Two scans of the same second passed as a grace apart, and in the other order a leftover never came of age | The second number of the pair is wall-clock time in every tick that can share |
| The own clock was read before the wait for the scanner | Two process tables 21 s apart passed for a grace of 40 s (PINNED 2026-12-24, node a) | The own clock is read after the wait, right before the table the tick judges over: before an own scan, and after a borrowed one is in hand |
| The last tick of a watcher could borrow | It exited and left its own record and heartbeat behind, since a borrower prunes nothing | A watcher whose owner has been gone for the bound reads for itself |

### Rollout

No switch. A running watcher keeps the code it started with until its session ends. An old and a new watcher of one repository
work side by side: the old one scans for itself, and neither reads nor writes the two new files. Nothing needs a restart. The
number of scans falls as sessions end and new ones start.

This repository does not bump a kit version per unit. The lander mints it into the landing, which the header of
`tools/push-main.sh` states. Units 1 and 2 left `process-monitor@0.30` as it was, and so does this one.

### What it does not check

These lines join the limits in the header of `tether.py`:

- The POSIX path was not run. Nothing is shared there, since that read walks no shell.
- A hang of the machine's file locks. The lock call is a try that returns at once, and nothing bounds it if it does not.
- A step of the wall clock. A step back makes shared scans and earlier reads count for less, so an end can come later. A step
  forward can bring two scans closer than a grace. The own clock and the own read before an end still hold.
- An end inside `PROCMON_OWNER_BOUND_S`. The bound is the target. A shared scan up to two ticks old, or a wait for a slow
  scanner, can make an end later than it, and `read_owner_conf` leaves no room for either.

### Inventory

| Name | Kind | Cell | Lexicon answer |
|---|---|---|---|
| `read_msys_text` | function in `tools/process-monitor/owner.py` | `py.function` | OK |
| `check_aged`, `read_scan`, `add_scan`, `read_shared` | functions in `tools/process-monitor/tether.py` | `py.function` | OK |
| `SCAN_AGE_TICKS`, `SCAN_WAIT_TICKS` | constants in `tools/process-monitor/tether.py` | none declared | not graded |
| `scan.json`, `scan.lock` | registry files | none declared | not graded |

The answer is `python tools/lexicon/lexicon.py --suggest <name> --as py.function`, run on 2026-12-24.

### Files touched (estimate)

- `tools/process-monitor/owner.py`
- `tools/process-monitor/tether.py`
- `tools/process-monitor/selftest.py`
- `tools/process-monitor/README.md`
- `tools/process-monitor/process-monitor.template.conf`
- `help/process-cleanup.md`
- `memory/project/code-purpose-pending.txt`

The header of `tether.py` lists the registry's contents and says that no environment value is written. It gains the two files,
and that sentence becomes exact: `scan.json` holds the values of the three owner names and the output paths, and no other
environment value and no command line. The README and the help page get one or two sentences each.

These shipped texts turn the bound, the tick or the number of scans into a promise, and change with it:

| Text | What it says after |
|---|---|
| the paragraph of `help/process-cleanup.md` on what is ended and when, the limits of `tether.py`, and the comment on `PROCMON_OWNER_BOUND_S` in the template | the bound is the target, and a shared scan up to two ticks old, or a wait for a slow scanner, can make an end later than it |
| step 2 of "Taking it out" in the README | the watcher exits when its current tick ends, which can take one and a half ticks plus one scan |
| the paragraph of `help/process-cleanup.md` on the shared scan, in place of "more sessions do not mean more scans" | normally about one scan runs per tick however many sessions are open. When a scan fails, or takes longer than one and a half ticks, other watchers scan for themselves, so a busy machine can show several per tick |
| the comment on `PROCMON_OWNER_TICK_S` in the template | on Windows a read also takes a Git Bash start, normally one per tick for all the watchers of a repository, and no longer one for each live owner |

The template is in the write set for those two comments alone.

The pending list is generated by `python tools/playbook/code_enrich.py --write`. It gains a row for a new function with no
docstring, such as the inner `scan` of `read_shared`. The dossier `memory/map/features/process-monitor.md` does not move: no
gate leg, hook or kit is added. The pass commit also carries the unit's records and the indexes the pre-commit hook asks for.

### Alternatives rejected

- **One elected watcher scans and the others only read.** It needs no lock, but when its scan fails every other one scans at
  once.
- **A scanner process of its own.** It is one more process to start, watch and end.
- **The heartbeat files as the carrier.** A heartbeat is per session and the hook reads it, so the scan's rows do not belong
  there.
- **The own clock read after an own scan, before a new table.** Two own reads would then count from the ends of two scans of
  different length, and a leftover would often wait one more tick. In the driver's model of the ticks the slowest end moves
  from 76 s to 95 s with scans of 11 s, against a bound of 120 s (PINNED 2026-12-24).

## 5. Production-readiness checklist

- security — `scan.json` holds more owner names than the registry's records do: those of every Git Bash process of the machine,
  other repositories' sessions included. It stands where the session ids stand already, under the git common directory, and is
  never committed. No other environment value reaches it, because the shell prints none. A forged or damaged file cannot end
  anything alone, since the read before an end is the watcher's own.
- perf / scale — Normally one walk per tick for all watchers of a repository. A failed or slow scan makes others scan too. A
  borrower pays one process table and the Windows half.
- error / empty / loading states — Each file that cannot be used means an own scan, whatever reading it raises, and so does any
  exception of the shared read. A refused scan is a blind tick. A hung scanner is waited for 1.5 ticks, and a dead one frees
  the lock.
- observability — A blind line reads as today. The age of the file `scan.json` shows when the last scan was left.
- risks — An end can come later than today. A borrowed scan can be up to two ticks old, and a process born after it waits for
  the next one. In the worst case that passes `PROCMON_OWNER_BOUND_S`, and the shipped texts now say so. The live run over the
  build of rev-1 took 49 s against 62 s over the old kit, with a bound of 120 s (PINNED 2026-12-24, node a). A
  watcher that scans for itself keeps today's spacing of its reads. A tick that waits for a hung scanner and then hangs itself can take longer than three ticks, and its
  heartbeat then reads stale until the next one.
- testing — Direct checks over a copy of the built kit in a scratch directory. The new self-test arms are written and owed.
- migration — N/A: both files are new and an absent one means an own scan. To go back, restore the code. The two files are
  then read by nobody, and go when the registry directory does.
- user docs — `help/process-cleanup.md`, `tools/process-monitor/README.md` and the two comments in the template.

## 6. Acceptance criteria

The checks of the concept test are the direct checks here: `bench.py`, `live.py`, `cases.py` and `mutate.py` in
`C:/Temp/claude/s/479035074671/scratchpad/u3/`. Each takes the kit directory it grades, so the builder points it at a copy of
the built kit. Every process they end is one they started, in a scratch repository. What rev-2 added is in none of the four. A
probe of the same shape observes it, over a copy of the built kit, each new case once green and once red with its guard staged.

- **AC1** — When `bench.py <kit> <n> 80 <out>` runs with 1, 5 and 15 watchers over the old kit, which is the kit at
  d73dd901, and over the built kit, the built kit takes at most 2 whole scans per tick at each count. With 15 watchers the old
  kit takes at least 5, and the built kit uses fewer cores. No heartbeat is blind that is not blind over the old kit too.
  Red when: a resumed scan is not left, or a borrower scans as well.
  cost: about two minutes for each of the six runs, on a machine whose load other sessions change.
  figure: DERIVED at observation time. A whole scan is a line of the bench's log that ends in `ok`, since a start that a hangup
  ended is no scan. The concept test read 1.0 to 1.2 per tick with 15 watchers, against 10.7 and more (PINNED 2026-12-23).
- **AC2** — When `live.py <kit> <out>` runs five watchers in mode `reap` and ends one of its five owners, `sweeps.log` names
  the same three processes over the old kit and the built one: that owner's shell, the shell's child and the `sleep` under them.
  They are gone within `PROCMON_OWNER_BOUND_S`, and the four shells of the living owners are alive.
  Red when: an identity of an old scan is given to a new process, or a borrowed scan makes every tick blind.
  cost: about three minutes for each kit.
- **AC3** — When `cases.py <kit>` runs over the built kit it prints `all pass`. When `mutate.py` takes out one guard at a time in
  a copy, the case beside it in the table below fails. The last three rows are rev-2's, and the probe takes their guards out.
  Red when: a guard can go and its case still passes.

  | Guard | Case that fails without it |
  |---|---|
  | a watcher uses one scan once | one scan twice |
  | both clocks must show the grace | scans under a grace apart, each clock alone |
  | a scan is at most two ticks old | too old |
  | a scan from the future is refused | from the future |
  | the reader ran when the scan was taken | reader younger than the scan |
  | `kept` is written as it was counted | a resumed scan is shared |
  | the wait for the scanner ends | a hung scanner |
  | the watcher that gets the lock scans at once | a dead scanner |
  | the read before an end takes no shared scan | read again is its own |
  | a row whose start the scan did not see is unread | a reused id |
  | the file holds four keys | written, four keys only |
  | a file that raises anything at all is no scan | a deeply nested file, which must be scanned over |
  | a row with no readable start takes nothing from the scan | such a row, absent from `starts`, with an old entry in `listed` |
  | `starts` holds what ran both before and after the scan | a pid reused during the scan, and a pid that only the second table has |

  The row with no start takes no `session`, `owner_pid` or `msys_pid`, and its source stays
  `denied`. The written `starts` holds this process alone, and `starts = after` in the place of the comparison fails that case.

  These pass too, with no guard of their own to take out: half a file, a text with no end line, rows that the count does not
  vouch for, and a refused scan, which makes its watcher blind and leaves no file.
- **AC4** — When a probe drives `run_tick` over stubbed readers with a clock of its own, a leftover is not of age in three cases:
  - after a tick whose `share` raised `OSError` and one whose scan was taken in the same second;
  - after two borrowed scans a grace apart, whose tables were read half a grace apart because the first tick waited for the
    scanner;
  - after two reads a grace apart by one clock alone.

  It is of age in two: after two own scans whose starts are a grace apart, the second scan much shorter than the first, and after
  a borrowed scan and a later tick with no lock file, two graces apart. A tick on an own scan never calls `read.table`, and each
  other tick calls it once. With `share` None the two numbers of the pair are the same clock. When the probe calls `read_shared`
  over a stubbed shell, an own scan reads the clock, the table, the shell and the table in that order and hands back the first
  table. A borrowed one hands back no rows.

  A tick whose `share` raised `RuntimeError` judges over its own table and writes its heartbeat. The judge gets the very `scan`
  that `share` returned, for a borrowed scan and for an own one. With the readers taken from `build_readers`, over a stubbed
  shell and table, a tick that borrows starts no shell. A refused scan there gives a heartbeat with a `git-bash:` blind line and
  an empty `seen`.
  Red when: the tick with no lock file stamps the monotonic clock, the own clock of a borrowed scan is read before the wait, the
  own clock of an own scan is read after it, `run_tick` catches `OSError` alone, `run_pass` or `read_verdicts` drops the `scan`,
  or `build_readers` has `share=None`.
- **AC5** — When the same probe gives `run_tick` a gone owner past its bound that no verdict names, a tick that borrowed leaves
  the record of another such owner in place, and a tick on its own scan removes it. A watcher whose own owner is gone for the
  bound never calls `share`, exits 0, and its record and heartbeat are gone.

  When an owner disappears while the tick waits for a scanner, the watcher's own or another, its first stamp in `gone` is not
  earlier than the clock read that goes with the table. The same holds for `unread` when the table first fails to read after the
  wait. A tick that starts under the bound and waits past it on a borrowed scan does not exit, and the next one, on an own read,
  does.
  Red when: `and own` is cut from the prune, the last tick may borrow, one of the three stamps is `now`, or a comparison with the
  bound is made on `at[0]`.
- **AC6** — When `git diff --exit-code 2199c446 -- tools/process-monitor/leak_shapes.py .process-monitor.conf` runs, it prints
  nothing and exits 0. When `git diff -U0 2199c446 -- tools/process-monitor/process-monitor.template.conf` is filtered by
  `grep -E '^[+-][^#+-]'`, nothing is left, so only comment lines of the template moved. `read_identities` called with no `scan`
  over the probe's own process answers as over the old kit.
  Red when: the leak check moved, or a value of the conf or of its template did.
- **AC7** — When `grep -c "scan.json"` runs over `tools/process-monitor/tether.py` and `tools/process-monitor/README.md`,
  each prints at least 1. `help/process-cleanup.md` says that the watchers of one repository share one scan. The header of `tether.py` no longer says that
  no environment value is written, and names what `scan.json` holds. `grep -c "two ticks old"` prints at least 1 over
  `help/process-cleanup.md`, `tools/process-monitor/tether.py` and `tools/process-monitor/process-monitor.template.conf`, so
  the words stand on one line there. `grep -c "seconds at most"` prints 0 over the README, and `grep -c "do not mean more scans"` prints 0 over the help page.
  Red when: a page still says that each watcher reads everything by itself, or a text still promises the bound, the wait of one
  tick or the one scan with no condition.

## 7. Gates

The legs the touched files trip run through `tools/run-gates/pass-legs.sh`. The bar runs once, at the close. No pass runs a suite.

`memory hygiene` · `lexicon naming predicates` · `recall floor` · `recall floor arms` · `process-monitor census selftest` · `docs`

New arm: tools/process-monitor/selftest.py · covers AC3 · every case of `cases.py` over `read_shared` and `read_identities`, with the shell stubbed and the lock holder in a kill-on-close job; staged by each guard of the table taken out through `build_tether_with`, the narrowed catch of `read_scan`, the two lines for a row with no start and `starts = after` among them. The fixture answers a second table that differs from its first · none
New arm: tools/process-monitor/selftest.py · covers AC4 AC5 · ticks over stubbed readers: a lock file that cannot be opened, a wait before a borrowed scan, two own scans of different length with the table each began with, a prune on a borrowed scan and on an own one, a last tick, a share that raises `RuntimeError`, the scan the judge was handed, readers from `build_readers` over a borrowed and a refused scan, an owner that ends during the wait, a table that fails after it, and a tick that waits past the bound; staged by the monotonic stamp, by the clock read before the wait, by the clock read after an own scan, by `and own` cut, by `except OSError`, by `conf, scan)` without its scan, by `read_identities(rows)`, by `share=None`, by each of the three stamps on `now`, and by the comparison on `at[0]` · none

The helper `derive_tether_reads` of that suite passes its clock as a pair, and the arms over it keep what they expect. The suite
starts only on the owner's typed opt-in, so the arms are written here and owed. Its ceiling of 180 s stays (PINNED 2026-12-24).

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-23 · initial draft, from `2026-12-23-prompt-TOOL-aLeashedReaper-3-brief` and
  `2026-12-23-build-TOOL-aLeashedReaper-3-research-shared-scan`. Its section 4 names the four points where it departs from the
  prototype of that test.
- rev-2 · 2026-12-24 · §2 S1 S2 S3 S6 S7 §3 §4 §5 §6 AC3 AC4 AC5 AC6 AC7 §7 · folds all eight items of
  `2026-12-24-review-TOOL-aLeashedReaper-3-diff-review-round2`, which read the build at 48f5d90ed2. H1: any exception of the file
  or of the shared read means an own read. M1: three stamps take the clock of the table. M2, L1 and L2: the texts that promise a
  time or one scan. M3: a row with no start takes nothing from the scan. M4 and M5: the cases that show the scan reaches the
  judge and which processes it vouches for.
- rev-3 · 2026-12-24 · §3 §4 §5 · folds two records. `2026-12-24-build-TOOL-aLeashedReaper-3-deviation-8`: the template's
  comment on `PROCMON_OWNER_TICK_S` changes too, since the shared scan made it untrue. No value moves.
  `2026-12-24-build-TOOL-aLeashedReaper-3-deviation-9`: the step from rev-1 to rev-2, after the code was built at rev-1. Rev-2
  already holds that change, so no text moves for it.

## 10. Reuse audit

This build has no reuse-scout record. The search was a read of the kit and a recall query, whose hits name no
earlier decision to share the scan. Extended seams:
`tools/process-monitor/tether.py#write_record` and `tools/process-monitor/tether.py#read_record` carry the file,
`tools/process-monitor/owner.py#parse_msys_identities` vouches for its text, and the line of
`tools/process-monitor/owner.py#read_identities` that makes a refused start unread takes the new condition. For the lock no
existing seam fits. `tools/runtime/locks.py#hold_lock` and `tools/lib/gov-feed.sh#write_dir_lock_wait` both lock by creating a
name, so a holder that died leaves its lock behind and a rule on its age must break it. A scan has no fixed length, and a
dead scanner must free the others at once. The first is also in another kit, which an adopter of this one may not have. The lock
of `msvcrt.locking` ends with its process and needs no such rule, and it is in the standard library.

Recall terms used: tether watcher owner scan procmon registry heartbeat lock msys identities blind grace tick shared
