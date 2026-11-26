# TOOL-aTetheredBrood-10 — the closing review's mediums and lows: a stale watcher yields its slot, an old off heartbeat reads stale, the shim's checks fail when removed, a quoted substitution is read, a protected row is not counted, and the owed figures are measured

**Status:** CLOSED · rev-1 · 2026-11-26 · node a · Tier-2 · base 3d6c1702 · streams tooling · order 7

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-11-26-build-TOOL-aTetheredBrood-10-1-acceptance-ledger.md](../build/2026-11-26-build-TOOL-aTetheredBrood-10-1-acceptance-ledger.md) | journal | — |
| [2026-11-26-build-TOOL-aTetheredBrood-10-red-fix-6.md](../build/2026-11-26-build-TOOL-aTetheredBrood-10-red-fix-6.md) | red-fix | — |
| [2026-11-26-build-TOOL-aTetheredBrood-10-sig9.py](../build/2026-11-26-build-TOOL-aTetheredBrood-10-sig9.py) | journal | — |
| [2026-11-26-prompt-TOOL-aTetheredBrood-10-1-builder.md](../prompts/2026-11-26-prompt-TOOL-aTetheredBrood-10-1-builder.md) | journal | — |
| [2026-11-26-prompt-TOOL-aTetheredBrood-9-brief.md](../prompts/2026-11-26-prompt-TOOL-aTetheredBrood-9-brief.md) | research | TOOL-aTetheredBrood-9 |
| [2026-11-26-review-TOOL-aTetheredBrood-1-closing-diff-round2.md](../reviews/2026-11-26-review-TOOL-aTetheredBrood-1-closing-diff-round2.md) | diff-review | TOOL-aTetheredBrood-1 TOOL-aTetheredBrood-2 TOOL-aTetheredBrood-3 TOOL-aTetheredBrood-4 TOOL-aTetheredBrood-5 TOOL-aTetheredBrood-6 TOOL-aTetheredBrood-7 TOOL-aTetheredBrood-8 TOOL-aTetheredBrood-9 |

<!-- /gen:spec-records -->

## 1. Goal

Closes M1 to M5, L1 and L2 of the closing review's round 1
(`reviews/2026-11-26-review-TOOL-aTetheredBrood-1-closing-diff-round1.md`), each with a
criterion whose red case is the defect the review describes. The fixes are the review's own, the
skeptic's corrected fix for L1, and its class-level fix for M5. M4 and L2 are the main loop's, and
this spec names them as acceptance.

## 2. Scope (IN)

- **S1** — M1: `tether.py#check_watch_held` holds the slot only for a fresh heartbeat. It asks
  `check_fresh` in place of its own liveness test, so a hung older watcher no longer blocks a new one.
  Observed by AC1 and AC2.
- **S2** — M2: `procmon-hook.js#readHeartbeat` reads an `off` heartbeat as `off` only while it is at
  most three of its ticks old. An older one falls to the staleness test, so the hook registers a
  watcher again. Observed by AC2 and AC3.
- **S3** — M3: case 57 of `tools/push-main.test.sh` gains three stub answers: `x:y`, a valid chain
  that does not name this lander, and a hang. A `timeout` stub records the bound the shim passes.
  Observed by AC4 and AC5.
- **S4** — M5: `leak-rows.js` scans the body of every command substitution bash runs that its view
  hides: `$(...)` and backticks inside double quotes, the same inside a heredoc whose delimiter is
  unquoted, and an unquoted backtick pair. Observed by AC6 and AC7.
- **S5** — M5: `scratch-guard.js` hands its heredoc spans to `leak-rows.js` through one function,
  `scanHeredocBodies`. `buildCommandView` uses the same function. Observed by AC7.
- **S6** — L1: `owner.py`'s step-3 keep gives a rule-2 row and a rule-5 row different reasons.
  `tether.py#PROTECTED_REASON` reads the rule-2 one, so `derive_counts` does not count it.
  Observed by AC8 and AC9.
- **S7** — The help page says what S2 and S4 change for a person. Observed by AC10.
- **S8** — M4: the main loop runs the long forms of unit 7's AC9 and AC10 and the
  `TOOL-aReapedSpinner-13` probe, and records their figures. Observed by AC11, AC12 and AC13.
- **S9** — L2: the main loop corrects roster row 5 and the unit count of the build README.
  Observed by AC14.

## 3. Non-goals (OUT)

- Any finding's optional or left-shift part not named in §2: the hook reading the heartbeat again
  after registering, an acceptance-ledger check for observed rows with no arm, and a hygiene check
  refusing `Status: CLOSED` over an owed row.
- Any edit of `tools/lib/launcher-owner.sh` or of its three copies. M3 is missing checks, not wrong
  code.
- A heredoc fed to a shell, `bash <<EOF`. Its body stays text the hook does not read, as the
  `leak-rows.js` header says. Only the substitutions inside it, which the outer shell runs, are read.
- Any edit of unit 7's spec, records or instruments. A CLOSED spec is frozen.
- Rule 2's fixture rows and the `build_kit_copy` factory. They are TOOL-aTetheredBrood-9's.

### Edges

- **consumes-from** `TOOL-aTetheredBrood-9` — the owner fixture with rows 131 to 135, and the
  `build_kit_copy` factory in `tools/process-monitor/selftest.py`. This unit edits that file after
  unit 9 lands, and AC8 adds its row to the tree that fixture builds.
- **hands-off** external — AC11 to AC14 are runs and edits of the main loop, which owns the build
  README, the backlog and the bar.

## 4. Design

### Where the code was read

At `0a8c61518`. The blobs: `tether.py` `3ea9988b`, `procmon-hook.js` `13e59057`, `owner.py`
`bec8c1cb`, `leak-rows.js` `dbb36783`, `scratch-guard.js` `343c8614`, `launcher-owner.sh`
`0b6d904d`, `push-main.test.sh` `747266ac`. These are the blobs the review cites. Every probe below
ran on node a on 2026-11-26 from a scratch script. None started a process.

### S1, the held slot

`check_watch_held` (`tools/process-monitor/tether.py@3ea9988b:566`) answers True for an older,
not-exiting heartbeat of the same owner process whose pid and start are ALIVE. It never reads the
beat's `at`. `check_fresh` (`tools/process-monitor/tether.py@3ea9988b:557`) is that liveness test
plus `now - at <= 3 * tick`. The last clause of `check_watch_held` becomes
`check_fresh(beat, table, time.time())`, which already holds the liveness test it replaces.

An older watcher that recovers after a newer one took the slot writes again, since a younger beat
never holds against it. The newer one then reads the older fresh beat as held, and `run_tick`
returns 0 at its next tick (`tools/process-monitor/tether.py@3ea9988b:637`). Two watchers overlap
for at most one tick, and each end goes through a handle that re-reads the pid and start.

### S2, the off heartbeat

`readHeartbeat` (`tools/process-monitor/procmon-hook.js@13e59057:193`) tests `hb.mode === 'off'`
before the staleness test. The off test becomes `hb.mode === 'off' && age <= 3 * hb.tick`.

The pid is left out on purpose. A watcher that reads `off` writes an `exiting` heartbeat and ends
(`tools/process-monitor/tether.py@3ea9988b:609`), so an off heartbeat's pid is dead within seconds.
Testing the pid would read every off heartbeat as stale, and the hook would print a false stale line
at every window while the owner wants the cleanup off. By age alone, the hook prints `off` for
three ticks after the last watcher. It then registers one, which exits at once while the conf still
says off, or runs when the conf says reap.

### The cross table, S1 and S2 together

One arm stages a heartbeat for each pair of a mode, an age and a pid. The modes are `tether.MODES`
and null, null being the mode a watcher writes when it could not read its conf. The age is 0 s or (PINNED)
80 s, at a tick of 20. The pid is this process or one that has exited. That makes sixteen beats, (PINNED)
DERIVED from `MODES`. Each beat is read twice: by the hook, run under one `HookFixture` with
`write_beat`, and by `check_watch_held`. The watcher's call uses a table that lists the pid at its
start only when the pid is alive, and a `me` one younger than the beat. Every beat is not exiting
and names the same owner process.

| mode | hook | watcher |
|---|---|---|
| any but `off` | `stale` exactly where the watcher reads not held, `fresh` elsewhere | held only when young and alive |
| `off` | `off` when young, `stale` when old, whatever the pid | as above |

At the base, an old beat whose pid is alive reads `stale` to the hook and held to the watcher, which
is M1. An old `off` beat reads `off`, which is M2.

### S3, the shim's checks

The stub `tether.py` of case 57 (`tools/push-main.test.sh@747266ac:2196`) exits 3 whenever `LO_FAIL`
is set. It gains three values of that variable. `shape` prints `x:y`. `other` prints `call:4:5`, a
valid chain that names no `push-main:<pid>:`. `hang` sleeps 60 s. Any other value exits 3, as today. (PINNED)

For the hang, a `timeout` stub sits first on the `PATH` of that one landing. It writes its first
argument to a file and runs the host's real `timeout`, resolved when the stub is written, with a
bound of 2 s and the rest of its arguments. The shim's `type -P timeout` (PINNED)
(`tools/lib/launcher-owner.sh@0b6d904d:19`) finds the stub. The arm then asserts the recorded bound
is `30`, and that the landing ends in less than 50 s. That figure is PINNED as a choice: it sits
below the stub's 60 s and far above the 2 s of the stub. With no real `timeout` on the host, the arm (PINNED)
says `bad`, never skip. Each of the three runs asserts what the exit-3 run asserts today: exit 0,
one not-registered line, and `lo_env` equal to `unset `.

### S4 and S5, the quoted substitution

`buildLeakView` (`tools/hooks/leak-rows.js@dbb36783:34`) blanks every quoted run and every heredoc
body, and `scanSegments` splits on parentheses. So an unquoted `$(...)` is read as segments of its
level, and nothing else is. `scanLeaks` was run over these:

| command | today | after |
|---|---|---|
| `x="$(tail -f log \| grep -m1 READY)"` | none | R2 |
| `read -t 5 <<< "$(tail -f /dev/null)"` | none | R2 |
| `echo "$(read -t 5 < <(tail -f /dev/null))"` | none | R1 and R2 |
| `` x=`tail -f x \| head -1` `` | none | R2 |
| `cat <<EOF`, a body of `$(tail -f x)`, `EOF` | none | R2 |
| `cat <<'EOF'`, the same body | none | none |
| `x=$(tail -f x \| head -1)` | R2 | R2 |

A new function of `leak-rows.js`, `scanExpansions(text, sg)`, answers `[{ text, at }]`: the body of
each substitution in the three contexts, with its offset in `text`. It is one left-to-right walk that
tracks single quotes, double quotes, backslashes and the nesting of `$(`. A `$(` met inside double
quotes is a substitution, and its body ends at the parenthesis that closes it, past any quotes
inside. A `$(` met unquoted is left to the segments that read it today, but the walk enters it, so a
double-quoted substitution inside it is found. A backtick pair outside single quotes is found
anywhere. The spans of comments and of heredocs whose delimiter is quoted are skipped. A heredoc
whose delimiter is unquoted is walked as if double-quoted.

`scanLevel` calls `scanExpansions` and scans each body by `scanLevel` at the same depth and with the
level's `timed`. A `timeout` before the command does not enclose the substitution, because bash
expands it before `timeout` starts. Only a `timeout` that encloses the whole `-c` level, as today,
excuses R2. `scanLeaks` drops a hit whose row and offset repeat an earlier one. A double-quoted body
the view misreads can already be scanned as a segment, and would then be found twice.

The heredoc spans come from `scratch-guard.js`. Its loop in `buildCommandView`
(`tools/hooks/scratch-guard.js@343c8614:327`) becomes `scanHeredocBodies(cmd)`, answering
`[{ from, to, quoted }]`. `buildCommandView` blanks each span as today, so its output does not
change. The function joins `module.exports` and the object `main` passes to `checkLeak`
(`tools/hooks/scratch-guard.js@343c8614:2382`). That is the whole diff to `scratch-guard.js`, which
this build keeps small.

The AC1 table of `scratch-guard.test.sh` gains rows generated by crossing two idioms with every
context. The idioms are `read -t 5 < <(tail -f /dev/null)`, R1, and `tail -f x | grep -m1 y`, R2.
The contexts in which bash runs the command are unquoted `$(...)`, double-quoted `$(...)`, unquoted
backticks, double-quoted backticks, an unquoted heredoc and a process substitution. Each wants the
idiom's row, and R1 in a process substitution. The contexts in which bash does not run it are single
quotes, a quoted heredoc and a comment, and each wants none. That makes eighteen rows, DERIVED by the
cross. Two plain rows join them: `timeout 60 bash -c 'x="$(tail -f y)"'` wants none, and
`timeout 60 bash -c 'x="$(read -t 1 < <(tail -f /dev/null))"'` wants R1. The table's `steps` gain
`the expansion scan`, the `scanExpansions` call of `scanLevel` taken out, and its red twin must
answer wrong. The suite's count of verdict lines moves by the rows and the twin added.

What S4 does not see is unchanged otherwise: an idiom built at run time, inside `eval`, inside a
script the command runs, in the body of a heredoc fed to a shell, or in text an apostrophe in a
comment makes the walk misread. The `leak-rows.js` header says so in place of its sentence that
quoted text is not a command.

### S6, the kept count

`owner.py` gives both step-3 keeps one reason, `step 3 under leftover %d, kept by rule 2 or 5`
(`tools/process-monitor/owner.py@bec8c1cb:935`). The branch splits in two, each in the shape its rule
line gives:

```
step 3 under leftover %d, 2 an owner process, or this reader's own chain
step 3 under leftover %d, 5 another repository, a graphical program or the keep list
```

`PROTECTED_REASON` (`tools/process-monitor/tether.py@3ea9988b:65`) becomes
`(?:8 its native child [0-9]+: )?(?:step 3 under leftover [0-9]+, )?2 `, the skeptic's corrected fix.

The prototype tree is `build_owner_tree` plus row 617: a child of leftover 610 with no evidence of its
own, and the live owner of a session record `{"session": SO, "owner_pid": 617, "owner_start":
6617}`. `derive_ownership` keeps 617 by step 3, and `derive_counts` under the watch caller counted
kept 8 with it and 7 without it. Counted with the fix, 617 must change nothing.

The rule-2 text now stands in two places of `owner.py`. The second arm of AC9 compares them:
every reason `derive_ownership` emits over both owner fixtures, and each again behind
`8 its native child 1: `, matches `PROTECTED_REASON` exactly when it holds the rule-2 text. The
rule-2 text is read from the reason of fixture row 104, which the table wants KEPT by rule 2, and
never typed in the suite. So the regex and its oracle share no spelling.

### S8, what the main loop runs

Unit 7's ledger lists three rows as owed at the close
(`2026-11-25-build-TOOL-aTetheredBrood-7-1-acceptance-ledger.md`, its line 11).
The build status is generated from its units, so with this unit open the build index stops reading
CLOSED. Unit 7's spec stays as it is. This unit closes only when its ledger carries the three
figures, which answers the review's "keep the build not CLOSED".

### Inventory

| name | where | graded by |
|---|---|---|
| `scanExpansions` | `tools/hooks/leak-rows.js` | `lexicon naming predicates`, cell `js.function` |
| `scanHeredocBodies` | `tools/hooks/scratch-guard.js` | the same |
| `test_hook_and_watcher_read_a_heartbeat_alike` | `tools/process-monitor/selftest.py` | the same, cell `py.function` |
| `test_tether_counts_no_protected_row_under_a_leftover` | `tools/process-monitor/selftest.py` | the same |

### Files touched (estimate)

- `tools/process-monitor/tether.py`
- `tools/process-monitor/procmon-hook.js`
- `tools/process-monitor/owner.py`
- `tools/process-monitor/selftest.py`
- `tools/hooks/leak-rows.js`
- `tools/hooks/scratch-guard.js`
- `tools/hooks/scratch-guard.test.sh`
- `tools/push-main.test.sh`
- `help/process-cleanup.md`
- `memory/map/generated/symbols.json`, regenerated by the map's generator with `--write`

The main loop's edits under S8 and S9 are `memory/builds/aTetheredBrood/BACKLOG.md`, the build
README and this unit's ledger.

### Alternatives rejected

- **A hook that tests an off heartbeat's pid**: it reads every off beat as stale, as S2 says.
- **The watcher deleting its heartbeat when it exits for off**: the hook would then print "no watcher"
  and register at every window while the owner wants the cleanup off.
- **A 30 s hang the arm waits out**: it adds 30 s to every green run of the lander's suite. The (PINNED)
  `timeout` stub reads the same bound in 2 s. (PINNED)
- **Scanning double-quoted substitutions only**: the finder's fix, which the skeptic judged
  INSTANCE-ONLY. An unquoted heredoc and an unquoted backtick pair stay unseen.
- **A heredoc grammar of its own in `leak-rows.js`**: it would be a second copy of the one in
  `buildCommandView`.
- **`tether.py` reading the rule-2 text from `owner.py` in place of the regex**: it drops the spelling
  class too, but the brief asks for the skeptic's fix, and AC9's second arm guards the spelling.

## 5. Production-readiness checklist

- security — no new write path, surface or grant. M1 changes who may write a heartbeat, never what is
  ended; every end still re-reads its target through its handle. M5 refuses more commands, never fewer.
- perf / scale — the walk is linear in the command. The cross table adds sixteen hook runs to the
  census suite, measured at the build against its ceiling.
- error / empty / loading states — an unterminated `$(` or backtick ends its body at the end of the
  text, as the view ends an unterminated quote. A beat that does not parse stays `unreadable`.
- observability — the hook's lines are unchanged; an old off beat now prints the stale line with
  "started again", which is then true.
- risks — S1 lets two watchers overlap for one tick after a hung one recovers, as §4 says. S4 can
  refuse a command that used to pass: the help page says which.
- testing — AC1 to AC10 each with its break; the four arms declared in §7, observed red then green.
- migration — none. No data, record or conf changes shape.
- user docs — `help/process-cleanup.md`, AC10.

## 6. Acceptance criteria

Each probe calls the kit's own functions from a scratch script and starts no process but its own
`node` and the fixtures named.

- **AC1** — When `tether.check_watch_held` reads a not-exiting heartbeat of the same owner, older
  than `me`, alive in the table, with `at` 80 s ago at a tick of 20, it answers False. When (PINNED)
  `write_heartbeat` then runs for the younger watcher, it answers True and writes its beat.
  Red when: the last clause asks only for ALIVE, and the call answers True, as at the base.
- **AC2** — When the hook, run in a `HookFixture`, and `tether.check_watch_held` each read the sixteen
  beats §4 stages, every pair answers as §4's table says.
  Red when: either S1 or S2 is undone, and the old live beat or the old off beats answer wrong.
  figure: sixteen is DERIVED from `tether.MODES`.
- **AC3** — When the hook runs over an `off` heartbeat of an exited pid, 80 s old at a tick of 20, it (PINNED)
  prints the stale line ending `; started again` and calls `tether.py` once. Over the same beat 0 s (PINNED)
  old it prints `the owner cleanup is off` and calls nothing.
  Red when: the off test stands above the staleness test, and the old beat prints the off line with
  no call.
- **AC4** — When case 57 lands with `LO_FAIL=shape`, and again with `LO_FAIL=other`, each landing
  exits 0, prints one not-registered line, and the hook reads `lo_env` as `unset `.
  Red when: the shim's test is `[ -n "$out" ]`, and `lo_env` holds `x:y`, then `call:4:5`.
- **AC5** — When case 57 lands with `LO_FAIL=hang` and the `timeout` stub first on its `PATH`, the
  stub recorded `30`, the landing ended in under 50 s, and it asserts as AC4 does. (PINNED)
  Red when: `b=(timeout 30)` is taken out of push-main's copy, and no bound is recorded and the landing
  outlasts the stub's 60 s. (PINNED)
  figure: 50 s is PINNED as a choice, below the stub's 60 s.
- **AC6** — When `checkLeak` reads the review's three commands, `x="$(tail -f log | grep -m1 READY)"`,
  `read -t 5 <<< "$(tail -f /dev/null)"` and `echo "$(read -t 5 < <(tail -f /dev/null))"`, it answers
  R2, R2 and R1.
  Red when: `scanLevel` does not call `scanExpansions`, and all three answer null, as at the base.
- **AC7** — When `checkLeak` reads each command of §4's cross of two idioms with every context, each
  running context answers its idiom's row and each other context answers null. A copy of
  `leak-rows.js` without the `scanExpansions` call answers wrong. `buildCommandView` answers the same
  view as at the base for every command of the cross.
  Red when: the walk skips heredoc bodies, and the unquoted-heredoc rows answer null.
  figure: eighteen generated rows, DERIVED by the cross.
- **AC8** — When `tether.derive_counts` runs under the watch caller over `derive_ownership` of the
  owner tree with row 617, its `kept` equals the same count with 617 left out. With 612 left out
  instead, `kept` is one lower.
  Red when: `PROTECTED_REASON` is the base's, and 617 is counted kept.
- **AC9** — When `derive_ownership` runs over that tree, 617's reason starts
  `step 3 under leftover 610, 2 ` and 612's `step 3 under leftover 610, 5 `. Every reason over both
  owner fixtures, alone and behind `8 its native child 1: `, matches `PROTECTED_REASON` exactly when
  it holds row 104's rule-2 text.
  Red when: the reasons are split and the regex is left at the base's, and 617's reason holds the text
  without a match.
- **AC10** — When `grep -n "inside double quotes" help/process-cleanup.md` and
  `grep -n "three ticks" help/process-cleanup.md` run, each prints a line: the first under "What is
  refused", the second under "Switching it off".
  Red when: S2 or S4 lands with the page unchanged.
- **AC11** — When the main loop runs `python memory/builds/aTetheredBrood/build/2026-11-25-build-TOOL-aTetheredBrood-7-soak.py`
  with its defaults on node a, at the sha this unit lands, it exits 0 with at least 200 launches,
  0 leftovers and equal process counts at its ends. This unit's ledger carries those figures.
  Red when: a member outlives the bound, the end count is above the start, or the ledger has no figure.
  cost: 30 minutes plus one bound.
  permission: the main loop runs it.
- **AC12** — When the main loop runs the cost instrument of the same folder,
  `2026-11-25-build-TOOL-aTetheredBrood-7-cost.py --base 3d6c1702`, at its default 60 rounds, the
  throttled counts at base and head are equal, and the median added time of the two hooks is at most
  50 ms. This unit's ledger carries the figures.
  Red when: the median is over 50 ms, or the ledger has no figure.
  figure: 50 ms is the prompt's, PINNED.
  permission: the main loop runs it.
- **AC13** — When `python tools/memory-tree/gen_build_index.py --asks --build aReapedSpinner --all`
  runs after the main loop's signal-9 probe, a fixture bar ended by signal 9 while a second waits,
  `TOOL-aReapedSpinner-13` reads CLOSED, or KEEP with the measured wait in seconds.
  Red when: its row in `memory/builds/aTetheredBrood/BACKLOG.md` still reads `KEEP, owed`.
  permission: the fixture bar runs in the main loop only.
- **AC14** — When `grep -n "the unattended driver publish" memory/builds/aTetheredBrood/README.md`
  runs, it prints nothing, and row 5 of the roster names the lander, the pre-push hook and the
  post-merge bar. The rules section names the unit count the roster lists.
  Red when: either line stands as the review quotes it.
  permission: the build README is the main loop's.

## 7. Gates

The kit's suites are the main loop's to run at the close, with the leak catalogue's scan.

`process-monitor census selftest` · `scratch-guard self-test` · `push-main self-test` · `leak shapes (every leftover ends within its bound)` · `hook destinations self-test` · `format-guard self-test` · `agent-cap self-test` · `verifier fan-out self-test` · `review-join self-test` · `policy fixtures` · `lexicon naming predicates` · `codebase-map coverage + freshness` · `recall floor` · `recall floor arms`

New arm: tools/process-monitor/selftest.py · covers AC1 AC2 AC3 · `test_hook_and_watcher_read_a_heartbeat_alike`, run over the base `tether.py` and hook, where the old live beat and the old off beats answer wrong · none
New arm: tools/process-monitor/selftest.py · covers AC8 AC9 · `test_tether_counts_no_protected_row_under_a_leftover`, run over the base `owner.py` and `tether.py`, where 617 is counted kept · none
New arm: tools/push-main.test.sh · covers AC4 AC5 · case 57's three stub modes, run against a shim copy whose test is `[ -n "$out" ]` and one without `timeout 30` · none
New arm: tools/hooks/scratch-guard.test.sh · covers AC6 AC7 · the generated rows and the twin, run over the base `leak-rows.js`, where every hidden context answers null · the count of verdict lines

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-11-26 · initial draft.

## 10. Reuse audit

- `python tools/codebase-map/reuse_lookup.py "read a command substitution inside double quotes or a heredoc as a command, and a stale watcher heartbeat yields its slot"`
  ranked generic helpers. The seams extended are the ones §4 reads: `tether.py#check_fresh`,
  `procmon-hook.js#readHeartbeat` with the suite's `HookFixture`, case 57's stub, `scanLevel` of
  `leak-rows.js` with `scratch-guard.js#buildCommandView`, and the step-3 branch of
  `owner.py#derive_ownership` with `tether.py#derive_counts`.
- `python tools/codebase-map/reuse_lookup.py` ranked no seam for the walk; no existing seam fits a
  quote-aware substitution walk, since `buildCommandView` blanks and does not nest, so S4 mints
  `scanExpansions` beside the `scanLevel` that calls it.
- Recall terms used: `heartbeat check_watch_held check_fresh readHeartbeat off-mode stale launcher-owner timeout-30 command-substitution double-quoted heredoc backtick buildCommandView PROTECTED_REASON step-3`
