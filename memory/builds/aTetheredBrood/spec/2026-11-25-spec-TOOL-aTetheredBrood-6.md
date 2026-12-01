# TOOL-aTetheredBrood-6 — the truth a session reads: the hook starts the watcher, reports its heartbeat, and the unattributable count is the population its documents describe

**Status:** CLOSED · rev-2 · 2026-11-25 · node a · Tier-1 · base 3d6c1702 · streams tooling · order 3

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-11-25-build-TOOL-aTetheredBrood-1-1-research.md](../build/2026-11-25-build-TOOL-aTetheredBrood-1-1-research.md) | research | TOOL-aTetheredBrood-1 TOOL-aTetheredBrood-2 TOOL-aTetheredBrood-3 TOOL-aTetheredBrood-4 TOOL-aTetheredBrood-5 TOOL-aTetheredBrood-7 |
| [2026-11-25-build-TOOL-aTetheredBrood-6-1-acceptance-ledger.md](../build/2026-11-25-build-TOOL-aTetheredBrood-6-1-acceptance-ledger.md) | journal | — |
| [2026-11-25-prompt-TOOL-aTetheredBrood-1-brief.md](../prompts/2026-11-25-prompt-TOOL-aTetheredBrood-1-brief.md) | research | TOOL-aTetheredBrood-1 TOOL-aTetheredBrood-2 TOOL-aTetheredBrood-3 TOOL-aTetheredBrood-4 TOOL-aTetheredBrood-5 TOOL-aTetheredBrood-7 |
| [2026-11-25-prompt-TOOL-aTetheredBrood-2-spec-brief.md](../prompts/2026-11-25-prompt-TOOL-aTetheredBrood-2-spec-brief.md) | research | TOOL-aTetheredBrood-1 TOOL-aTetheredBrood-2 TOOL-aTetheredBrood-3 TOOL-aTetheredBrood-4 TOOL-aTetheredBrood-5 TOOL-aTetheredBrood-7 |
| [2026-11-25-prompt-TOOL-aTetheredBrood-4-revision-brief.md](../prompts/2026-11-25-prompt-TOOL-aTetheredBrood-4-revision-brief.md) | research | TOOL-aTetheredBrood-4 TOOL-aTetheredBrood-5 |
| [2026-11-25-prompt-TOOL-aTetheredBrood-6-1-builder.md](../prompts/2026-11-25-prompt-TOOL-aTetheredBrood-6-1-builder.md) | journal | — |
| [2026-11-26-review-TOOL-aTetheredBrood-1-closing-diff-round1.md](../reviews/2026-11-26-review-TOOL-aTetheredBrood-1-closing-diff-round1.md) | diff-review | TOOL-aTetheredBrood-1 TOOL-aTetheredBrood-2 TOOL-aTetheredBrood-3 TOOL-aTetheredBrood-4 TOOL-aTetheredBrood-5 TOOL-aTetheredBrood-7 TOOL-aTetheredBrood-8 |
| [2026-11-26-review-TOOL-aTetheredBrood-1-closing-diff-round2.md](../reviews/2026-11-26-review-TOOL-aTetheredBrood-1-closing-diff-round2.md) | diff-review | TOOL-aTetheredBrood-1 TOOL-aTetheredBrood-2 TOOL-aTetheredBrood-3 TOOL-aTetheredBrood-4 TOOL-aTetheredBrood-5 TOOL-aTetheredBrood-7 TOOL-aTetheredBrood-8 TOOL-aTetheredBrood-9 TOOL-aTetheredBrood-10 |

<!-- /gen:spec-records -->

## 1. Goal

A session learns what was found, ended, kept and not attributable without asking, and a watcher that
is missing, stale, blind or off is said and never reads as a clean machine. The session hook starts
that watcher. The `unattributable` figure of `scope.py` counts the rows its documents describe, which
today it does not: it read 68 over a machine holding 911 parentless `tail` processes.

## 2. Scope (IN)

- **S1** — `tools/process-monitor/procmon-hook.js` at SessionStart runs
  `tether.py register --watch` for the payload's session, bounded at 20 s. A refusal, a hang and a (PINNED)
  python that does not start are each one printed line. Observed by AC1 and AC6.
- **S2** — Off the throttle the hook reads the session's heartbeat file and classifies it into the
  closed set of §4. Every state but `fresh` prints exactly one line naming it. For `missing`, `stale`
  and `unreadable` the hook also runs S1's command once, which starts a watcher again, and the line says
  whether that worked. Observed by AC3.
- **S3** — Over a `fresh` heartbeat the hook prints the counts line, `found = ended + kept + unsure`, when
  `found` or `ended_total` is above zero, and names each unsure process with its reason, eight at most
  and then the number left and the command that prints them all. Figures that do not add up are said
  as such. Observed by AC4.
- **S4** — Silence means a fresh heartbeat that read everything and found nothing, together with a census
  that flagged nothing. Observed by AC5.
- **S5** — The throttled path is unchanged in what it starts: nothing. It reaches its return before any
  line of this unit runs. Observed by AC2.
- **S6** — Every path exits 0 and no path blocks a call. The owner half and the census half are
  independent: a fault in one is reported and the other still runs. Observed by AC6.
- **S7** — Where the conf assigns no `PROCMON_OWNER_` key the hook registers nothing and starts nothing.
  It prints one line at SessionStart, that the owner cleanup is undeclared, and nothing after.
  Observed by AC7.
- **S8** — `scope.py#derive_scope` counts as `unattributable` every row in no closure that has no live
  parent in `build_edges`, whatever its command line. The last line of `reap.py`'s sweep report stops
  saying the kit cannot see those rows and says what they are: in no declared root's tree, with no
  live parent. Observed by AC8.
- **S9** — The hook's header comment states the new behaviour, the states, and that the hook itself ends
  nothing while the watcher it starts may, under the conf's mode. NOT OBSERVED: a comment, which the
  closing diff review reads.

## 3. Non-goals (OUT)

- Attribution, verdicts, the registry, the heartbeat's contents, the watcher and its rules. Units 2 and
  3 own them. The hook computes no count.
- Ending anything. `PROCMON_REAP_MODE` and what the census half prints stay as they are.
- A throttle window per session. §7 F1.
- A change to either settings fragment or to `.claude/settings.json`. Both events are wired already.
- A hook on session end. The research record rejects hooks as the only mechanism, and the watcher
  reads the end from the process table.
- The help page, the READMEs, the adopter's check and the cost measurement. Unit 7 owns them.
- Counting what `census.py` reads, or a name on a row it has none for.

### Edges

- **consumes-from** `TOOL-aTetheredBrood-2` — the verdict counts, the reasons and the blind list, as the heartbeat carries them
- **consumes-from** `TOOL-aTetheredBrood-3` — `register --watch`, which returns at once and is safe to repeat, the heartbeat's keys and path, its freshness rule, and `status`, the command the remainder line names
- **hands-off** `TOOL-aTetheredBrood-1` — the line for a missing heartbeat, which one truth case reads
- **hands-off** `TOOL-aTetheredBrood-7` — the session lines the page explains and the hook whose cost is measured

## 4. Design

### Where the code was read

At `c48afa90e`, whose product files equal the base. Blobs: `procmon-hook.js` `225cb1fc8a5f`, `scope.py`
`384fd787cf94`, `reap.py` `4e2c0a67f1de`, all under `tools/process-monitor/`.

- `procmon-hook.js#main` returns on the throttle before it starts anything, except at SessionStart, and
  writes its stamp after the work. `#resolveStamp` finds the git common dir by reading files.
- `scope.py#derive_scope` counts a row only when it is out of scope and has no command line at all, while
  the module's docstring and the kit's README say: no declared root in its command line, and a dead
  ancestry.
- The owner keys are in every hook's environment (research record, "What an orphan still carries").

Measured by this writer on node a on 2026-11-25, PINNED, in one read of 280 census rows: the figure
today is 65, the corrected one 23, and 16 of those 23 have a command line, so the present count leaves
out every one of them. The 65 are mostly protected system processes whose parent is alive.

Probed on node a, node v24.22.3, PINNED: a child that node starts detached with its streams ignored
leaves the hook's own output at its end after 0.07 s while the child still runs. The hook uses
`register --watch` all the same, because unit 3 then owns one detached start for hooks and launchers.

### The order in the hook

1. Read the payload, find the root, find the stamp. On the throttle, return 0. As today.
2. The owner half, below, inside its own `try`. A throw prints one line and goes on.
3. The census half, as today, with its own bound and its own lines.
4. Write the stamp.

Today a census that fails returns before anything else could print. The owner half runs first, so it
does not depend on the census.

### The owner half

The session id is the payload's `session_id`, else `CLAUDE_CODE_SESSION_ID`. It must match
`[A-Za-z0-9_-]{8,64}` before it is part of a path, which is unit 3's own rule. With no valid id the half
prints that this session cannot be watched. The common dir is the directory of the stamp that
`resolveStamp` answered, so there is no second derivation, and a null stamp is the same line.

`runTether(root, args)` starts `PROCMON_PYTHON`, else `python`, on the `tether.py` beside the hook, with
`--root <root>`, a 20 s bound (PINNED: the research record's costs are under 100 ms), and answers the
first line of what went wrong or an empty string. A kit with no `tether.py` beside the hook answers
that it is absent.

| State | When | Printed | Registers again |
|---|---|---|---|
| `undeclared` | no line of the conf opens `PROCMON_OWNER_` | one line, at SessionStart only | no |
| `young` | no heartbeat, and the session record is under 60 s old | nothing | no (PINNED) |
| `missing` | no heartbeat, and no session record or an older one | one line | yes |
| `unreadable` | the file does not parse, or lacks a key the hook reads | one line | yes |
| `off` | its `mode` is `off` | one line, the conf key named | no |
| `stale` | written longer ago than three of its own `tick`, or no process has its `pid` | one line with the age | yes |
| `blind` | `blind` is not empty | one line with the first three entries and the number left | no |
| `fresh` | none of those | the counts line of S3, or nothing | no |

First match wins, in the table's order. At SessionStart the hook registers first and then classifies
what is there, so a first start reads `young` and prints nothing.

The age is the file's modification time. A heartbeat is one rename per tick on this machine, so that
time is the write's own, and the hook parses no timestamp. The pid is tested with `process.kill(pid, 0)`,
where a permission refusal means alive. The start time is not tested here, because JavaScript has no
read of it that starts no process: a reused pid reads as alive until the modification time passes three
ticks. The 60 s of `young` is three of the shipped tick, a fixed figure, because with no heartbeat there (PINNED)
is no declared tick to read. A `ponytail:` comment names both ceilings.

The conf is read for the presence of a key and never for its value, so `read_owner_conf` stays the one
reader. The mode the hook shows is the heartbeat's.

`renderHeartbeat(state, hb, age, again)` is pure and returns the lines:

```
process-monitor: found 5 = ended 1 + kept 1 + unsure 3 (ended since the watcher started: 7, mode reap)
  unsure 4312 tail.exe: an older live call could own it
process-monitor: BLIND, so nothing was counted or ended: git-bash, ...
process-monitor: no watcher for this session, so what it leaves behind is not cleaned up; started again
```

No printed line contains a command line, an environment value or the word clean. A heartbeat whose
`found` is not the sum prints `the watcher's counts do not add up` with the four figures. An unsure count
that differs from the number of names prints the same.

### The count

```python
"unattributable": sum(1 for r in rows
                      if r["winpid"] not in scope and not edges[r["winpid"]]),
```

`build_edges` already drops a parent younger than its child, so a row whose parent id was reused counts.
A row under a live parent does not count, even where that parent is itself counted: the top of each such
tree is one entry. A desktop program whose starter has exited is one too, because this fence reads no
owner and cannot tell; the owner figures above are the ones that can.

S8 changes what a counted name's value holds and retires no name.
**Readers:**
by name: `tools/process-monitor/scope.py`, `tools/process-monitor/reap.py` and
`tools/process-monitor/selftest.py`, the files under `tools/` spelling the key (DERIVED 2026-11-25 by
`grep`), and `tools/process-monitor/README.md`, whose sentence becomes true.
by value: NO VALUE READERS, since the two reports print the figure and the one test stubs it at 0.

### Inventory

| Identifier | Kind | Cell |
|---|---|---|
| `runTether`, `readHeartbeat`, `renderHeartbeat` | functions | `lexicon naming predicates`, `js.function` (graded: satisfy) |

`main` runs only as the program: the file ends `if (require.main === module) process.exit(main())` and
exports `readHeartbeat` and `renderHeartbeat`, so an arm can hand them a table.

### Files touched (estimate)

- `tools/process-monitor/procmon-hook.js`
- `tools/process-monitor/scope.py`
- `tools/process-monitor/reap.py`
- `tools/process-monitor/selftest.py`
- `memory/map/generated/symbols.json`, regenerated

The unit regenerates the map's `symbols.json` by `gen_map.py --write` in its own commit, because the
`codebase-map coverage + freshness` leg refuses a stale one at the commit. Two concurrent passes each
do, and the merge tool, `tools/unattended/pass-tree.sh`, re-renders it.
The new arms are Python, so no shell-role row moves and the write set meets unit 5's in that generated file alone.

### Alternatives rejected

- Running `tether.py status` in every window. It is one more python start for what one file read gives,
  and it is the command the line names for the whole list.
- Reporting at SessionEnd. Nobody reads a line printed into a session that has ended.
- Counting every row out of scope as unattributable. 231 of 280 rows, and the figure would say nothing (PINNED).

## 5. Acceptance criteria

Every fixture is a `git init` repository under a short folder of `%TEMP%` holding a copy of the kit and a
conf from the template. Its environment carries neither `CLAUDE_PID` nor `CLAUDE_CODE_SESSION_ID` of the
live session. The hook runs as `node procmon-hook.js` with a payload on standard input and the copy's
root in `CLAUDE_PROJECT_DIR`. A heartbeat is planted as a file where the criterion says so, and the
census half is stubbed by a `reap.py` that prints nothing, beside the copied hook.

- **AC1** — When `procmon-hook.js` is fed a SessionStart payload with a fixture owner's pid in
  `CLAUDE_PID`, its output pipe reaches its end while the watcher is alive,
  `<common-dir>/procmon/sessions/<session>.json` holds that pid, a heartbeat is there within three ticks, and the hook
  printed nothing.
  Red when: the watcher holds the hook's output, or the registration is not run.
  fixture: `tether.py` and `owner.py` as landed; the owner and the watcher are ended by handle.
- **AC2** — When `procmon-hook.js` is fed a PostToolUse payload beside a fresh stamp, with
  `PROCMON_PYTHON` naming no program, an empty `PATH` and no heartbeat, it prints nothing, exits 0, and
  its job object counts one process. Beside an old stamp it prints the missing-watcher line.
  Red when: the owner half runs above the throttle's return.
- **AC3** — When `renderHeartbeat` and the hook are given, in turn, no heartbeat with an old session
  record, one cut short, one of mode `off`, one written four ticks ago, one whose pid is dead, and one
  with two `blind` entries, each prints exactly one line naming its own state, and a stub `tether.py`
  records one call for the missing, unreadable and stale ones and none for the others.
  Red when: any of the six prints nothing, or `off` starts a watcher.
- **AC4** — When a fresh heartbeat with found 5, ended 1, kept 1, unsure 3 is planted, `procmon-hook.js`
  prints the counts line and three names; with twelve unsure it prints eight names and a line saying
  four are left and naming `tether.py status`; with found 6 over the same parts it prints that the counts
  do not add up.
  Red when: an unsure process is neither named nor in the number left.
- **AC5** — When a fresh heartbeat with `found` 0, `ended_total` 0 and an empty `blind` is planted,
  `procmon-hook.js` prints no byte. With `found` null and `blind` empty it prints the unreadable line.
  Red when: a null figure reads as zero.
- **AC6** — When `tether.py` beside the copied hook exits 1, sleeps 60 s, or is absent, and when `reap.py` (PINNED)
  raises, `procmon-hook.js` exits 0, prints one line for the half at fault, prints the other half's
  lines, and returns within the 20 s bound plus 5 s (PINNED).
  Red when: a fault in one half silences the other, or the exit is not 0.
- **AC7** — When the conf holds no `PROCMON_OWNER_` line, `procmon-hook.js` prints one undeclared line at
  SessionStart and nothing at a later PostToolUse, and no `procmon` directory is made.
  Red when: an install that never declared the cleanup starts a watcher.
- **AC8** — When `derive_scope` runs over a row table holding a parentless `tail` with a command line, a
  parentless row with none, a row whose parent is younger than it, a row under a live parent out of
  scope, and a parentless declared root, `unattributable` is 3. `python tools/process-monitor/scope.py`
  on node a prints a figure equal to a probe's own count over the same census rows.
  Red when: a row with a command line is left out, as at the base, where the same table gives 1.
  figure: 3 and 1 are DERIVED from the table in the arm.

## 6. Gates

The kit's own suites are held, so the main loop runs them directly at the close.

`process-monitor census selftest` · `process-monitor adopter selftest` · `process-monitor wiring` · `lexicon naming predicates` · `codebase-map coverage + freshness` · `kit version markers` · `measure-legs selftest` · `recall floor` · `recall floor arms`

New arm: tools/process-monitor/selftest.py · covers AC3 AC4 AC5 · one planted heartbeat per state, the state's branch taken out of a copy of the hook · none
New arm: tools/process-monitor/selftest.py · covers AC2 AC6 AC7 · the owner half moved above the throttle, then its `try` taken out · none
New arm: tools/process-monitor/selftest.py · covers AC8 · the base's predicate in a copy of the module · none

The existing hook arms of `adopt-process-monitor.test.sh` stay as they are: their fixtures declare the
conf of this repository, which assigns no owner key until unit 7, and unit 7 edits that suite.

## 7. Open questions

- **F1 — one throttle window for the repository, or one per session?** Options: (a) the shared stamp, as
  today; (b) a stamp per session for the owner half. With (a) a busy sibling session can win the window
  again and again, so another session's lost watcher is reported late. (b) leaves one file per session
  that nothing prunes. A lost watcher's leftovers are ended by any other live watcher either way, and
  the brief's I6 says off the throttle. Recommendation (a), the limit said in the header.
  RESOLVED (agent, 2026-11-25, delegated): (a).
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18 · widens: none · relaxes: none
- **F2 — what does an install with no owner key read?** Options: (a) one line at SessionStart and no
  watcher; (b) a watcher whose heartbeat is blind, reported in every window. (b) is noise on every
  upgraded adopter for a choice they have not made, and unit 7's adopter check names the absence too.
  Recommendation (a).
  RESOLVED (agent, 2026-11-25, delegated): (a).
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18 · widens: none · relaxes: none

## 8. Revision log

- rev-1 · 2026-11-25 · initial draft.
- rev-2 · 2026-11-25 · folded `2026-11-25-prompt-TOOL-aTetheredBrood-4-revision-brief`: in §4
  the map's `symbols.json` is regenerated in the unit's own commit and joins Files touched, and §6 names
  the two legs that path trips. Nothing else moved.

## 9. Reuse audit

- `python tools/codebase-map/reuse_lookup.py "session hook reports a monitor heartbeat and starts a detached background process"`
  ranked the hook itself, `procmon-hook.js`, on both events, which is the seam extended, with its
  `resolveStamp` for the common dir and its fail-open shape. No heartbeat reader exists. The count's
  seam is `scope.py#build_edges`.
- Recall returned `TOOL-aMeasuredDrag-5`, which made the throttled path start nothing, and
  `TOOL-aReapedSpinner-5`, the hook's own contract of three distinguishable states, which §4's table
  extends.
- Recall terms used: `procmon-hook SessionStart throttle stamp unattributable census report orphan heartbeat watcher silent blind`
