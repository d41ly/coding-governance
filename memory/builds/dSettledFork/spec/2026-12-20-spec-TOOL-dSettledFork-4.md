# TOOL-dSettledFork-4 — the close lands a held leg a red fix names as OWED, named in the record

**Status:** CLOSED · rev-3 · 2026-12-20 · node d · Tier-2 · base 21816741 · streams tooling · order 3 · ratified 2026-12-20

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-20-build-TOOL-dSettledFork-1-reuse-scout.md](../build/2026-12-20-build-TOOL-dSettledFork-1-reuse-scout.md) | research | TOOL-dSettledFork-1 TOOL-dSettledFork-2 TOOL-dSettledFork-3 TOOL-dSettledFork-5 TOOL-dSettledFork-6 |
| [2026-12-20-build-TOOL-dSettledFork-4-1-acceptance-ledger.md](../build/2026-12-20-build-TOOL-dSettledFork-4-1-acceptance-ledger.md) | log | — |
| [2026-12-20-build-TOOL-dSettledFork-4-deviation-8.md](../build/2026-12-20-build-TOOL-dSettledFork-4-deviation-8.md) | deviation | — |
| [2026-12-20-build-TOOL-dSettledFork-4-widen-7.md](../build/2026-12-20-build-TOOL-dSettledFork-4-widen-7.md) | widen | — |
| [2026-12-20-build-TOOL-dSettledFork-4-widen-8.md](../build/2026-12-20-build-TOOL-dSettledFork-4-widen-8.md) | widen | — |
| [2026-12-21-build-TOOL-dSettledFork-1-agent-ledger.md](../build/2026-12-21-build-TOOL-dSettledFork-1-agent-ledger.md) | log | TOOL-dSettledFork-1 TOOL-dSettledFork-2 TOOL-dSettledFork-3 TOOL-dSettledFork-5 TOOL-dSettledFork-6 TOOL-dSettledFork-7 TOOL-dSettledFork-8 |
| [2026-12-21-build-TOOL-dSettledFork-1-runlog-cc1e3ce7.md](../build/2026-12-21-build-TOOL-dSettledFork-1-runlog-cc1e3ce7.md) | log | TOOL-dSettledFork-1 TOOL-dSettledFork-2 TOOL-dSettledFork-3 TOOL-dSettledFork-5 TOOL-dSettledFork-6 TOOL-dSettledFork-7 TOOL-dSettledFork-8 |
| [2026-12-21-build-TOOL-dSettledFork-4-red-fix-14.md](../build/2026-12-21-build-TOOL-dSettledFork-4-red-fix-14.md) | red-fix | — |
| [2026-12-20-prompt-TOOL-dSettledFork-1-brief.md](../prompts/2026-12-20-prompt-TOOL-dSettledFork-1-brief.md) | research | TOOL-dSettledFork-1 TOOL-dSettledFork-2 TOOL-dSettledFork-3 TOOL-dSettledFork-5 TOOL-dSettledFork-6 |
| [2026-12-20-prompt-TOOL-dSettledFork-4-spec-brief.md](../prompts/2026-12-20-prompt-TOOL-dSettledFork-4-spec-brief.md) | research | — |
| [2026-12-21-prompt-TOOL-dSettledFork-4-fold.md](../prompts/2026-12-21-prompt-TOOL-dSettledFork-4-fold.md) | research | — |
| [2026-12-21-review-TOOL-dSettledFork-1-closing-diff-round1.md](../reviews/2026-12-21-review-TOOL-dSettledFork-1-closing-diff-round1.md) | diff-review | TOOL-dSettledFork-1 TOOL-dSettledFork-2 TOOL-dSettledFork-3 TOOL-dSettledFork-5 TOOL-dSettledFork-6 |

<!-- /gen:spec-records -->

## 1. Goal

A red fix may name a held leg, a self-test the plain bar does not run. Today the close then blocks until
the owner types a slow-suite line, and its message sends the run to a hand-off. That stopped build
dEarlyVerdict, as ask TOOL-dEarlyVerdict-12 records.

After this unit the close says that leg is OWED, records it by name as the run's own pick, and lands. A
leg that ran red, or an OWED leg the bar itself runs, still blocks.

## 2. Scope (IN)

Preconditions this unit calls, each read at `21816741` unless a unit is named:

| Precondition | Where | The shape this unit relies on |
|---|---|---|
| the red-fix reading | `tools/memory-tree/build_records.py#check_red_fix_seen` | per record, one line `<say> · <record id> · <leg> · <state> · <where> · <why>`, its `<where>` reading `held` or `bar`; then `<n> record(s) · <s> seen · <o> owed · <r> red`; it exits clean when all are SEEN, with one code for any OWED or RED and another for an unreadable population |
| the close's reading of it | `tools/unattended/unattended.sh#check_red_fixes_seen` | called at each MET return of the `gates-green` arm of `tools/unattended/unattended.sh#dod_met`, and by `tools/unattended/unattended.sh#print_red_fixes_seen` |
| the record's writer | `tools/unattended/unattended.sh#park` | `park <file> <kind> <item> <reason>` appends one row, the reason line-final, and refuses a line end in any field |
| the close's write section | `tools/unattended/unattended.sh#verb_close` | the `gates-run` and `gates-inherited` facts are written after every item is met, at one site for a hand-off node and one for a landing node |
| the picked tail | TOOL-dSettledFork-1 | a `decision` row whose reason ends ` · pick <text>` is the run's own resolution, settles itself, and is left out of the count `parked-decisions-surfaced` compares |

- **S1** — The verdict. `check_red_fixes_seen` returns 0 where the verb exits 1 and every record it
  counts as unseen is a held OWED one. It prints the verb's lines and one line saying what becomes of a
  held OWED leg. Any RED record, any OWED record of a leg the bar runs, and any reading that could not
  be made return 1 with `DOD_OUT` set, as at the base. Observed by AC1, AC2 and AC3.
- **S2** — The record. `check_red_fixes_seen` leaves what it read in a new global, `GG_FIX_ROWS`. A new
  `write_red_fix_rows` turns it into `decision` rows through `park`, called at both write sites of
  `verb_close`. A held OWED leg gets one row naming the red-fix record and the leg, its reason saying no
  run was allowed or made, ending ` · pick land with the leg OWED`. A close that repeats the same
  reading writes nothing. Observed by AC1, AC4 and AC6.
- **S3** — The correction. A close that reads a leg SEEN, where that leg's last row says OWED, writes
  one more row for the same item ending ` · pick land with the leg seen green`. The last row of an item
  is the one that stands. Observed by AC4.
- **S4** — The words. No message of the red-fix reading names `--handoff`. The move into VERIFYING and a
  resume there print the same line as the close and write nothing. The comments above
  `check_red_fixes_seen` and `print_red_fixes_seen` say what the functions now do. The message and the
  comment of `tools/unattended/unattended.sh#write_grant_authority` stop saying the close needs the
  owner's line, and say the suite is named OWED without it. Observed by AC1, AC5 and AC6.
- **S5** — The docs. The `gates-green` row of the protocol's Definition of Done, the verbs guide's
  account of the owed flagged bar under its Close heading, `help/red-fix-lane.md` and
  `help/slow-suites.md` state the rule. The rendered copies come from the kit's adopter. Observed by AC7.
- **S6** — The arms, in `tools/unattended/unattended.test.sh`, declared in section 7. The suite is slow
  and is named OWED; a direct probe makes the same observations. Observed by AC1, AC2, AC3, AC4 and AC5.

## 3. Non-goals (OUT)

- Running any leg, or setting `GATE_SELFTESTS` anywhere in the driver. Landing a leg OWED runs nothing,
  so it never overrides an owner's typed refusal of slow suites.
- The ledger row a granted suite run leaves, which is what pays the leg: TOOL-dSettledFork-5.
- The grammar of the picked tail, the `--park` flags and the position engine's reading of a row:
  TOOL-dSettledFork-1. This unit spells the tail and reads none.
- The verb `seen red-fix`, its states and its exits. The close alone decides what an OWED leg means.
- The flagged bar a touched self-test surface owes, which
  `tools/unattended/unattended.sh#print_selftests_owed` announces. The run already closes with the plain
  bar and names that one OWED in the wrap-up.
- `tools/run-gates/run-gates.sh`, `tools/push-main.sh`, `.githooks/pre-push` and the `check_suite_grant`
  block.

### Edges

- **consumes-from** `TOOL-dSettledFork-1` — the ` · pick <text>` tail and the rule that a picked row settles itself; without it the close's own row would stop the build it just let land
- **hands-off** `TOOL-dSettledFork-5` — the verdict a held OWED leg gets at the close, and the held line that names a granted suite run
- **hands-off** `TOOL-dSettledFork-6` — the close that meets over a held OWED leg and records it as a pick

## 4. Design

### The verdict

`check_red_fixes_seen` keeps its resolution of the kit, its pinned-base test and its bounded run of the
verb. After the run it walks the verb's lines once, in the shell, with no new process:

- A line holding ` · OWED · held · ` adds one to a local count and one `OWED` entry to `GG_FIX_ROWS`.
- A line holding ` · SEEN · ` adds one `SEEN` entry.
- Any other line adds nothing.

An entry is the state, a tab and the item. The item is `<record id> leg <leg name>`, with any ` · `
inside the leg name written ` - `, because ` · ` separates the fields of the row and opens its tail. The record id comes
first because `tools/loop/position.py#DECISION_ROW` reads an item by its first word.

The verdict is then a case over the exit and the text:

| Verb's answer | Returns | `GG_FIX_ROWS` | What is said |
|---|---|---|---|
| exit 0 | 0 | the SEEN entries | the verb's lines, as at the base |
| exit 1, the summary reading `<count> owed · 0 red` with the held OWED lines as the count | 0 | every entry | the verb's lines and the held line |
| exit 1 beside any other summary | 1 | emptied | `DOD_OUT`: the verb's lines, the held line where a leg is held, and the base's line for a RED leg or an OWED leg the bar runs |
| anything else, a missing base fact included | 1 | emptied | `DOD_OUT` naming what could not be read, as at the base |

The test reads the summary and not a list of admitted lines. A record the walk could not place makes the
two counts differ, and the item blocks. On a return of 0 the function leaves `DOD_OUT` alone, since the
inherited-red MET return sets it just before the call.

The held line, the same at the close and at VERIFYING:

```text
unattended: red-fix seen — a held OWED leg can be paid by its own granted suite run before the close; unpaid, the close lands it OWED, with one decision row naming it
```

`GG_FIX_ROWS` is emptied on entry of `check_red_fixes_seen` and on entry of `verb_close`, beside
`GG_RUN_FACT`. `print_red_fixes_seen` declares its own local of that name, as it does `DOD_OUT`, so a
report leaves nothing behind for a writer.

### The record

`write_red_fix_rows <run-state file>` walks `GG_FIX_ROWS`. For each item it reads the file once, in the
shell, and keeps the reason of the last `decision` row of exactly that item:

| This close reads | The item's last row | Written |
|---|---|---|
| OWED | the OWED reason | nothing |
| OWED | none, or any other reason | the OWED row |
| SEEN | the OWED reason | the paid row |
| SEEN | none, or any other reason | nothing |

The two rows, timestamps aside:

```text
decision · item <record id> leg <leg> · reason no green run of this held leg at or after its fix stands on this branch, as none was allowed or none was made · pick land with the leg OWED
decision · item <record id> leg <leg> · reason a green run of this leg at or after its fix now stands, so the row above that names it OWED is answered · pick land with the leg seen green
```

Both reasons are fixed text. The verb's own `<why>` is left out, because it can quote a record's typed
text. That text could spell a tail of its own, and it would make a repeated reading look new. Each row
written also prints one `unattended: red-fix seen — recorded` line naming the item and the pick.

`verb_close` calls the writer once on each path that writes the bar's facts: on a hand-off node beside
those facts, and on a landing node beside them too, before the phase write and the stage. It runs whether
or not `GG_RUN_FACT` is empty, since a close covered by a recorded green ran no bar and may still hold an
OWED leg. A writer that fails returns 1, as the `set_fact` calls around it do.

### A leg paid after the close

The close can run again before the landing, for example after a push is refused and the merge is prepared
again. That close writes the paid row, so the record's last word on the leg is right at the landing. A
leg paid between the last close and the push gets no row, because no verb writes the record there. The
OWED row then still says what its own close read, and the ledger holds the green.

### What it does not check

- Whether a run of the leg was refused or merely never asked for. The reason covers both.
- A red-fix record whose close ran with an override on `gates-green`. The item is not read then, and the
  override row is the account.
- An owner's disposition record over one of these rows. TOOL-dSettledFork-1 says what re-opens a pick. A
  later close of the same build reads no disposition here and still lands.
- That the wrap-up reads both rows of a leg that was OWED and then paid. TOOL-dSettledFork-1 prints one
  `pick —` line per picked row, in file order, so both show and the later one answers the earlier.

### The probe

One scratch script, under the run's scratchpad, with its fixture repository at a short path under
`%TEMP%`. The arms repeat it inside the suite. It does this:

- It makes a repository whose `.memory-tree.conf` sets `MEMORY_ROOT`, `FAMILIES` and `LEG_MANIFEST`. The
  manifest holds one leg whose `chunk` is `selftests` and one with another chunk. It also writes a
  `.unattended.conf` reading `RUN_CLAIMS="off"` at the fixture root, since `load_driver_conf` exits naming
  the missing file where there is none, and the check would never be reached. It commits both as the base.
  The suite arms make the same two files.
- It makes one fix commit per case, with its `Red-fix:` trailer, and writes that fix's red-fix record by
  hand with the fields `Leg`, `Red line`, `Commit`, `Files`, `Rerun` and `Caused-by`.
- It writes the run-state file of build `tFix`, with `phase` and `base` under `## Run facts` and an empty
  `## Parked`, and commits.
- It sources the driver, calls `load_driver_conf` in the same shell, then calls `check_red_fixes_seen`
  and, on a return of 0, `write_red_fix_rows`.

The base reading is the same script run before the pass's first edit, where `write_red_fix_rows` does not
exist and the script skips it. This was prototyped while this spec was written. On the driver at
`21816741` the held case returned 1 with the hand-off text. With the two functions of this section
substituted it returned 0, and the rows came out as the table above says. The RED, bar and mixed cases
returned 1 on both.

### Inventory

| Identifier | Kind | Graded by |
|---|---|---|
| `write_red_fix_rows` | shell function in `tools/unattended/unattended.sh` | `lexicon naming predicates` |
| `GG_FIX_ROWS` | shell global in `tools/unattended/unattended.sh` | AC2 |

### Migration

None. A record already written keeps its rows, and a hand-off already taken stands.

### Rollout

TOOL-dSettledFork-1 lands first, in this build's order. The held line names a granted run that pays the
leg. TOOL-dSettledFork-5 makes that true, and both reach the default branch in one landing. The kit's
version line is not moved here: the lander mints it, as F5 below records.

### Files touched (estimate)

- `tools/unattended/unattended.sh`: S1, S2, S3 and S4
- `tools/unattended/unattended.test.sh`: S6
- `tools/unattended/PROTOCOL.template.md`: the `gates-green` row
- `tools/unattended/VERBS.template.md`: the Close heading's account of the owed flagged bar
- `memory/guides/UNATTENDED-PROTOCOL.md`, rendered by `bash tools/unattended/adopt-unattended.sh`
- `memory/guides/UNATTENDED-VERBS.md`, rendered by the same command
- `help/red-fix-lane.md`: the passage on the close's reading and the VERIFYING notice
- `help/slow-suites.md`: the sentence saying the close needs the owner's line
- `memory/map/generated/symbols.json`, by the main loop
- `memory/project/shell-role.txt`, the rows of the two shell files, through the widen door, by the main loop
- `memory/builds/dSettledFork/build/` widen records and this unit's acceptance ledger (new)
- `memory/builds/dSettledFork/spec/2026-12-20-spec-TOOL-dSettledFork-4.md`

The protocol gains one clause, at the end of that row: a held leg a red fix names, with no green run
since, lands OWED and is named in the record as the run's own pick. The size leg of that file warns on
growth, and this unit does not move its recorded ceiling.

### Alternatives rejected

- A third state of the verb for a held leg that may land. The verb reports what ran, and the same list at
  VERIFYING must still call the leg OWED.
- A run fact holding the OWED legs. The wrap-up lists picks from the parked rows, so a fact would be a
  second home for one answer.

## 5. Production-readiness checklist

- security — no new write path: the rows go through `park`, into the run-state file the close already
  writes. Their text is fixed but for the record id and the leg name. The leg name loses any field
  separator, and `park` refuses a line end.
- perf / scale — no new process in the verdict; one shell read of the run-state file per record entry.
- error / empty / loading states — no red-fix record in the range leaves `GG_FIX_ROWS` empty and writes
  nothing. An unreadable population blocks, never met by default.
- observability — the verb's lines and the held line at VERIFYING and at the close, one printed line per
  row written, and the rows themselves.
- risks — a red fix can land with its leg never seen green. That is what the owner's ask accepts, and the
  row is how a reader finds it. TOOL-dLinkedLibrary-114 chose the opposite, and F1 below says why it moves.
- testing — the probe of section 4 and the arms of section 7; the slow suite is named OWED.
- migration — none.
- user docs — `help/red-fix-lane.md` and `help/slow-suites.md`, S5.

## 6. Acceptance criteria

- **AC1** — When the section 4 probe runs its held case, a red-fix record naming the `selftests` leg with
  no `gate-ledger.tsv` row, `check_red_fixes_seen` returns 0, prints that leg's `OWED · held` line and the
  held line, and the run-state file gains a row ending ` · pick land with the leg OWED`.
  Red when: the driver is the one at `21816741`, where the same probe returns 1 and `DOD_OUT` holds
  `--handoff tFix --code owner-decision`.
  fixture: built by the probe. The base reading is taken before the pass's first edit.
- **AC2** — When the probe runs its RED case, a ledger row reading `fail` at a head after the fix, its bar
  case, an OWED leg whose `chunk` is not `selftests`, and its mixed case, one OWED leg of each kind,
  `check_red_fixes_seen` returns 1 in every case on the base and after. After the change `GG_FIX_ROWS` is
  empty too, and no `decision` row is written.
  Red when: the verdict tests for a held OWED line and not for the summary's counts, which meets the
  mixed case.
- **AC3** — When the probe runs with a red-fix record whose `Commit` field is damaged, and again with no
  `base:` fact, `check_red_fixes_seen` returns 1 and `DOD_OUT` says the answer is unknown.
  Red when: an unreadable record or an unread range falls into the met branch.
- **AC4** — When the probe's held case calls the check and `write_red_fix_rows` twice, then plants an `ok`
  ledger row at `HEAD` and calls both twice, then empties the ledger and calls both once,
  `grep ' decision · '` over the probe's run-state file shows the OWED row, the paid row and the OWED row,
  in that order and no more. In a fixture whose leg is SEEN from the start it shows none.
  Red when: the writer compares with any earlier row, which drops the last one, or with no row, which
  doubles the first.
- **AC5** — When the probe calls `print_red_fixes_seen` on the held case, it prints the held line, the
  output holds no `--handoff`, and `git diff --quiet` over the run-state file exits 0.
  Red when: the report writes a row, or keeps the base's remedy line.
- **AC6** — When `grep -n 'check_red_fixes_seen\|write_red_fix_rows\|GG_FIX_ROWS\|slow suites: line at the close' tools/unattended/unattended.sh`
  runs at the pass tip, it shows `check_red_fixes_seen` before each MET return of the `gates-green` arm,
  `write_red_fix_rows` at both write sites of `verb_close` and above its LANDING phase write,
  `GG_FIX_ROWS` emptied on entry of `verb_close`, and no hit for the old message.
  `bash -n tools/unattended/unattended.sh` exits 0.
  Red when: the hand-off node's path or the landing path writes the bar's facts and no row.
- **AC7** — When `bash tools/unattended/adopt-unattended.sh` has rendered the copies and
  `grep -n 'lands OWED\|lands it OWED\|named OWED' memory/guides/UNATTENDED-PROTOCOL.md memory/guides/UNATTENDED-VERBS.md help/red-fix-lane.md help/slow-suites.md`
  runs, each of those files shows a line this pass wrote, and
  `grep -n 'owner-decision' help/red-fix-lane.md` shows none.
  Red when: a template was not edited, or a rendered copy was edited in its place and the render undid it.

## 7. Gates

The close runs the plain bar once, after the last unit is terminal. No pass runs it, and no pass runs a
self-test suite.

`memory hygiene` · `spec tokens (a spec's own names resolve)` · `lexicon naming predicates` · `unattended kit gate` · `unattended skill wiring` · `unattended protocol size` · `driver populations (verbs rowed, free-text verbs driven, conf keys defaulted)` · `portability (shell lines only shrink)` · `shell hygiene (a fork spent on builtin work)` · `install-prefix (shipped surface)` · `kit epoch (shipped bytes move, the version moves)` · `docs` · `help page commands` · `codebase-map coverage + freshness` · `scratch-guard self-test` · `tier2-review self-test` · `adopt program selftest` · `adopt instructions selftest` · `recall floor` · `recall floor arms`

The self-test legs on that line are held from the plain bar, and the close names them OWED.

New arm: tools/unattended/unattended.test.sh · covers AC1 AC2 AC3 · the probe's fixture after the deviation-ask block, the held, RED, bar, mixed, damaged-record and no-base cases over the sourced `check_red_fixes_seen`; red on the held case against the driver at 21816741 · FLOOR_ASSERTIONS and the floor of the shard holding that block, each raised by the arm's assertions
New arm: tools/unattended/unattended.test.sh · covers AC4 AC5 · the row sequence over one fixture, owed twice, paid twice, owed again, then the report leaving the file unchanged; red with the writer's last-row compare replaced by `check_row_recorded`, which drops the last row · the same floors, raised by its assertions

`tools/unattended/unattended.test.sh` is a slow suite the owner has not opted into. It is named OWED, and
the main loop observes each arm RED and then GREEN through the section 4 probe.

## 8. Open questions

- **F1 — What does a held leg with no green run since its fix do to the close?** Options: (a) it meets,
  with the leg printed and recorded OWED as the run's pick; (b) it blocks until the owner's typed line or
  a hand-off, as TOOL-dLinkedLibrary-114 resolved it. The owner's words in TOOL-dEarlyVerdict-12 ask for
  the first: named OWED, and landed. (b) is the stop this build exists to end.
  RESOLVED (agent, 2026-12-20, delegated): (a), the option the owner's ask names.
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18
- **F2 — Where is the row written?** Options: (a) in the close's write section, beside the bar's facts, on
  a hand-off node too; (b) inside `check_red_fixes_seen`, at the MET return. (b) writes before the other
  items are read, so a close that another item refuses leaves a row saying the leg landed. Under
  `in-place` it also dirties the record above the carry check, whose refusal promises nothing was written.
  RESOLVED (agent, 2026-12-20, delegated): (a).
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18
- **F3 — How does a leg paid before the landing stop reading OWED, and which row decides?** Options: (a) a
  further row for the same item, the last one standing, the writer comparing with the last row; (b) the
  same further row, the writer asking `check_row_recorded`, as the brief suggests; (c) the OWED row edited
  in place. The gate ledger holds one row a leg, so a leg can read SEEN and then OWED again when another
  branch's run replaces that row. Under (b) the third reading finds the first row and writes nothing, and
  the record ends saying the leg is paid. (c) edits a region every other writer only appends to.
  RESOLVED (agent, 2026-12-20, delegated): (a). It also holds the brief's rule that a repeated close
  writes no second row.
  options: (a) > (b) > (c) · pick: (a) · admitted-by: principle.p18
- **F4 — What proves that every unseen record is a held OWED one?** Options: (a) the held OWED lines
  counted, equal to the summary's owed count, beside a red count of zero; (b) every line matched against a
  list of admitted shapes. A stray line on the verb's error stream would block under (b) with nothing owed.
  (a) still blocks on a record it could not place, because the counts then differ.
  RESOLVED (agent, 2026-12-20, delegated): (a).
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18
- **F5 — Does this unit move the kit's version line?** Options: (a) no, the lander mints it into the
  prepared merge; (b) yes, at this pass. The brief's rules list the version file among the files to touch.
  The code answers otherwise: the header of `tools/memory-tree/check-verdict-epoch.sh` says the bump is
  minted by the lander and not made on a branch, and the last unit to change this driver,
  TOOL-dEarlyRed-12, moved none.
  RESOLVED (agent, 2026-12-20, delegated): (a).
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18

## 9. Revision log

- rev-1 · 2026-12-20 · initial draft, from the spec brief
  2026-12-20-prompt-TOOL-dSettledFork-4-spec-brief, read at `21816741`.
- rev-2 · 2026-12-20 · §3 Edges · the two hands-off edges TOOL-dSettledFork-5 and TOOL-dSettledFork-6
  consume, from `2026-12-20-prompt-TOOL-dSettledFork-1-4-spec-writer`.
- rev-3 · 2026-12-21 · §4 The probe · folds `2026-12-20-build-TOOL-dSettledFork-4-deviation-8`: the probe's
  repository, and the suite arms', also carries a `.unattended.conf` reading `RUN_CLAIMS="off"`. No status,
  criterion label or criterion number moves.

## 10. Reuse audit

No existing seam fits a close that meets over a named debt: each arm of `gates-green` either meets in
silence, meets over an inherited red, or blocks. The seams extended are
`tools/unattended/unattended.sh#check_red_fixes_seen` for the verdict, the `GG_RUN_FACT` and `GG_INH_FACT`
pattern of `tools/unattended/unattended.sh#verb_close`, a value held from the item to the close's write
section, and `tools/unattended/unattended.sh#park` for the row.
`tools/unattended/unattended.sh#check_row_recorded` was read and not used, for the reason F3 gives.
`python tools/codebase-map/house_index.py` listed no entry naming `park` or a decision row, and no reuse
scout record names this unit.

The recall query found TOOL-dLinkedLibrary-114, whose second fork this unit reverses on the owner's words,
TOOL-dUnstuckLanding-3, which asked for the hand-off the old message named, and the run record of
dLinkedLibrary, where the owner's refusal of slow suites left the same debt to a hand-off. Each agreed with
the code at `21816741`.

Recall terms used: `python tools/memory-recall/query.py "How does the unattended close treat a held leg that a red fix names and that has no green run since the fix?" --terms "red-fix seen OWED held leg gates-green close flagged bar owner-decision hand-off parked decision row ledger"`
