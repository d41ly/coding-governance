# TOOL-dMendedMail-8 — the placement suite names each case as it ends, holds its three red plants, and is budgeted from its runner reading

**Status:** CLOSED · rev-2 · 2026-12-23 · node d · Tier-1 · base e0f261ed · streams tooling · order 1 · closes TOOL-aTetheredBrood-28 TOOL-dBoundRoles-101 · ratified 2026-12-23

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-23-build-TOOL-dMendedMail-1-agent-ledger.md](../build/2026-12-23-build-TOOL-dMendedMail-1-agent-ledger.md) | log | TOOL-dMendedMail-1 TOOL-dMendedMail-2 TOOL-dMendedMail-3 TOOL-dMendedMail-4 TOOL-dMendedMail-5 TOOL-dMendedMail-6 TOOL-dMendedMail-7 TOOL-dMendedMail-9 TOOL-dMendedMail-10 TOOL-dMendedMail-11 TOOL-dMendedMail-12 TOOL-dMendedMail-13 TOOL-dMendedMail-14 TOOL-dMendedMail-15 TOOL-dMendedMail-16 TOOL-dMendedMail-17 |
| [2026-12-23-prompt-TOOL-dMendedMail-1-brief.md](../prompts/2026-12-23-prompt-TOOL-dMendedMail-1-brief.md) | research | TOOL-dMendedMail-1 TOOL-dMendedMail-2 TOOL-dMendedMail-3 TOOL-dMendedMail-4 TOOL-dMendedMail-5 TOOL-dMendedMail-6 TOOL-dMendedMail-7 TOOL-dMendedMail-9 TOOL-dMendedMail-10 TOOL-dMendedMail-11 TOOL-dMendedMail-12 TOOL-dMendedMail-13 TOOL-dMendedMail-14 TOOL-dMendedMail-15 TOOL-dMendedMail-16 TOOL-dMendedMail-17 |
| [2026-12-23-prompt-TOOL-dMendedMail-8-1-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-dMendedMail-8-1-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dMendedMail-8-2-spec-writer.md](../prompts/2026-12-23-prompt-TOOL-dMendedMail-8-2-spec-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dMendedMail-8-3-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-dMendedMail-8-3-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dMendedMail-8-4-builder.md](../prompts/2026-12-23-prompt-TOOL-dMendedMail-8-4-builder.md) | log | — |
| [2026-12-23-review-TOOL-dMendedMail-1-diff-review-round1.md](../reviews/2026-12-23-review-TOOL-dMendedMail-1-diff-review-round1.md) | diff-review | TOOL-dMendedMail-1 TOOL-dMendedMail-2 TOOL-dMendedMail-3 TOOL-dMendedMail-4 TOOL-dMendedMail-5 TOOL-dMendedMail-6 TOOL-dMendedMail-7 TOOL-dMendedMail-9 TOOL-dMendedMail-10 TOOL-dMendedMail-12 TOOL-dMendedMail-13 TOOL-dMendedMail-14 TOOL-dMendedMail-15 |

<!-- /gen:spec-records -->

## 1. Goal

The held suite `loop placement fixtures` was killed at its 284s bound on run 51049694464 and its log
holds no case line, because the shared case loop's per-case lines sit in a pipe buffer the kill
discards. This unit flushes each case's line as the case ends, so a killed run names the cases that
finished. It repairs the three plants the same run's foreign-prefix job shows red, and reprices the
suite's budget row from that job's PINNED 349s reading of the whole suite on the runner.

## 2. Scope (IN)

- **S1** — `tools/loop/loop_lib.py#run_selftest_cases` prints each case's `PASS` and `FAIL` line with
  `flush=True`. No line's text changes, and the summary line is unchanged. Every loop suite that
  runs its cases through this loop gains the same flush, `placement.py --fixture` among them.
  Observed by AC1 and AC2.
- **S2** — `tools/loop/placement.py#check_reenters_item` and `tools/loop/placement.py#check_ask_filed`
  format `read_build_records().ID.pattern` into their regex, in place of the bare `ID`. The
  `late-answer` and `refusals` plants then hold. Observed by AC3, AC4 and AC5.
- **S3** — The `loop placement fixtures` row of `tools/run-gates/selftest-budgets.txt` reads 524.
  Its note opens with the runner reading it is priced from, names the node d sum beside it, keeps
  exactly one `plants=34` token, says the whole reading alone is OWED, and keeps the earlier notes
  after an `Earlier:` marker. Observed by AC6 and AC7.
- **S4** — `tools/loop/placement.py#run_placement_command` takes `user=None`, and sets `USERNAME` to
  it in the child's environment where given. The `predicate-fails` plant's re-placement, the one
  step that draws on the pre-claim budget, runs with `user=read_fleet_user()`, so the draw's record
  door resolves a fleet tag on any host. Observed by AC8.

## 3. Non-goals (OUT)

- The leg's manifest `ceiling` of 200 in `tools/gate-legs.json`. It is the hang bound the bar applies
  when an opted-in run executes the leg, and both readings below exceed it. Earlier rows of this
  file leave a ceiling raise to the owner, and so does this unit (Edges).
- The held job's bound rule in `.github/workflows/remote-ci.yml` and
  `tools/run-gates/ceiling-margin.txt`. The bound follows the row, so repricing the row moves it.
- A started line per case, or a per-case wall time in the line. The finished line names every case
  that ended, and the killed case is the next key of `tools/loop/placement.py#PLANTS` in order.
- A whole `--fixture` reading of the suite on node d. It runs only on the owner's typed
  `slow suites:` line, so the row says OWED, and the main loop re-prices from that reading at the
  close if the owner types it.
- `SlugPattern` in `tools/memory-tree/id_grammar.py`. A `__str__` that returns the pattern would mend
  this class in place, but it changes the shared memory-tree kit's grammar module, which
  TOOL-dMendedMail-1's non-goals also leave untouched (§4, Alternatives rejected).
- The record door's `no-session` answer, the driver's `resolve_gov_door`, and the fleet tag reader
  `resolve_fleet_tag` in `tools/unattended/lib-unattended.sh`. They refuse a write that names neither
  a session nor a node, which is their job. The plant supplies the user, as its siblings do.
- The placement leg's foreign-prefix probe marker. The leg ran whole there and read `RED, exit 1`;
  whether it should stop after one arm is the foreign-prefix leg's question, not this unit's.
- Any other plant or suite. Every other loop suite's case lines change only in when they reach the
  pipe.
- A page under `help/`. The flush changes no output text. The two repaired checks restore the
  `reenters` and ask-disposition behaviour that `help/loop.md` already describes, and S4 changes a
  fixture only.

### Edges

- **hands-off** external — the leg's manifest ceiling, PINNED at 200s in `tools/gate-legs.json`, is
  under both the 206.1s node d sum and the 349s runner reading, each PINNED below. An opted-in run
  of the leg under the bar may then be killed at that ceiling before it ends. Raising it, and the matching row
  of `tools/run-gates/ceiling-evidence.txt`, which still reads 79.2, is the owner's.
- **hands-off** external — the main loop's whole reading of `python tools/loop/placement.py --fixture`
  alone, under the owner's `slow suites: loop placement fixtures` line, re-prices the row.

## 4. Design

### The kill, as observed

Run 51049694464 read `dcfa9270`. Its `held loop placement fixtures` job printed
`held: loop placement fixtures, bound 284s` at 12:01:22Z and `KILLED at its 284s bound, exit 124` at
12:06:06Z. Its uploaded log is PINNED at 180 bytes by the job's upload step, the `held:` line
alone, and no case line. The job runs the leg's argv through
`timeout -k 5 "$HELD_BOUND" bash -c "$argv" < /dev/null 2>&1 | tee`
(`.github/workflows/remote-ci.yml@66d4b6a07059:371`). Its stdout is a pipe, so Python buffers it
in blocks.

`tools/loop/placement.py#main` runs `--fixture` through `tools/loop/loop_lib.py#run_selftest_cases`.
That loop prints one `PASS` or `FAIL` line per case with a bare `print`
(`tools/loop/loop_lib.py@4381a69d73b1:2313` and `:2316`). A line holds its label and up to 200
characters of the case's own line, so no line reaches the pipe until about thirty of them fill a
block or the process ends. A kill at the bound ends it without a flush. The same run's green
`loop claims fixtures` log shows the shape: its six `PASS` lines and the summary line all carry the
one timestamp 11:54:50.765Z.

A plant run alone was never the lost line. `tools/loop/placement.py#run_placement_plant` prints its
one line and the process exits, which flushes it. The framing's `python -u` observation cannot red
either way, because `-u` turns the buffer off, so AC1 and AC2 observe the case loop under a pipe.

### The same run's whole reading

The run's `held foreign-prefix parity` job ran the whole suite once, and it ended. That job clones
`dcfa9270`, moves the tool root to `scripts/`, and re-spells 342 declaration files. It then runs
every row in a pool of width 4, so three other suites shared the runner with this one. Its row
reads `[scripts] loop placement fixtures · probe · rc 1 · 349s · RED, exit 1`, finished at
12:11:50.99Z. Its tail ends `placement: fixtures · FAIL · 34 case(s) · 3 failed: refusals
late-answer predicate-fails`. The tail starts at `declare-held`, so no earlier case's line, and no
miss text of the three, is in the log or in the job's artifact. `tools/loop/` is unchanged from
`dcfa9270` to base `e0f261ed`, so the defects read at base are the ones that run met.

The same pool's readings of another loop suite put its load at about 1.5 times a job alone.
`loop probe fixtures` read 144s in the pool, PINNED by its row, against 96.8s alone in its held
job, PINNED by that job's `held:` and `PASS` lines. The same suite's 18 plants summed 105.9s,
PINNED by direct CLI on node d on 2026-12-23.

What this does and does not show:

- The runner can run the whole suite past 284 seconds. It did, at 349s in the pool, PINNED by that
  row.
- That reading is not the held job's. It ran at prefix `scripts`, in a pool of 4, with no spawn floor
  recorded on the runner, so its hang bounds were unscaled. Two of its three red plants also fail
  faster than they hold: `late-answer` failed in 0.46s at base and held in 6.9s once patched. A
  green run in that pool costs more than the PINNED 349s.
- The runner is slower than node d for this suite, unlike the probe suite. Pooled, placement read
  349s against node d's 206.1s sum, all PINNED above, and probe 144s against 105.9s. Why is
  UNVERIFIED: no case-level timing of either job exists.
- Whether the held job alone ran past its PINNED bound of 284 seconds or hung in one case is
  UNVERIFIED. Scaling the PINNED 349s by the probe suite's pool ratio gives about 234s, DERIVED and
  under the bound, but one ratio from another suite is no reading. The flushed log of the next
  held run names the last case that ended, and that answers it.

### The flush

Each per-case `print` in `run_selftest_cases` gains `flush=True`. It runs after the case's
`contextlib.redirect_stdout` block closes, so it flushes the real stdout. Under a caller that itself
redirects stdout, it flushes a `StringIO`, which is harmless. The per-case flush is the house pattern:
`tools/memory-tree/door_fixture.py@859e8abf706e:970` and `tools/roles/roles_lib.py@3dadfa6de777:3121`
print each case's line with `flush=True` already.

### The two unit-id plants

Run by direct CLI on node d on 2026-12-23 at `e63f57de`, whose `tools/` equals base `e0f261ed`'s,
`late-answer` and `refusals` print `MISSED` and exit 1. `late-answer` names
`'TOOL-tFix-1#F2' is no <unit id>#<F-id> item`, and `refusals` names
`no ask of dLive the evidence names is filed`.

Both are one defect. `read_build_records().ID` is
`tools/memory-tree/build_records.py@d031be55bc90:247`, a `SlugPattern` that compiles at first use.
Commit `202a354a4b` (TOOL-dTotalRecall-5) made it one on 2026-11-22, replacing a pattern string.
`"%s" % ID` formats the object's repr, `<id_grammar.SlugPattern object at 0x...>`, into the regex,
so no unit id ever matches. The two sites are `tools/loop/placement.py@3d44b2937e25:303` and `:836`.
`tools/loop/probe.py@d7b391a62044:322` formats the same attribute as `br.ID.pattern`, which is the
form S2 adopts. Both sites are live verbs as well as plants: `place --reenters` refuses every item,
and `check` finds no filed ask for an ask disposition.

A candidate predicate over the tree, `git grep -nE "% read_build_records\(\)\.ID[,)]" -- tools`,
prints exactly these two lines. A wider grep for `%`, `+`, f-string or `.format` use of each of the
fourteen `SlugPattern` bindings `git grep -n "= SlugPattern(" -- 'tools/*.py'` lists found no other
site. The other hits were string-typed attributes of the same names.

With both sites patched on a scratch copy of the tree, `late-answer` held in 20.6s and `refusals` in
29.1s, run alone by direct CLI on node d on 2026-12-23. Within the sweep below they took 6.9s and
21.1s, so the box's speed varied between runs. Both also held at prefix `scripts` under
`USERNAME=runneradmin`, the runner's user.

### The `predicate-fails` plant and the host's user

`predicate-fails` holds on node d at both prefixes: run alone by direct CLI on 2026-12-23 it held at
`tools/` in the sweep, and at `scripts/` in a scratch clone of HEAD moved and re-spelled as the
foreign-prefix job does. Its re-spelling touched 342 files, PINNED, as that job's did. It held
there with no git identity too, under an empty `GIT_CONFIG_GLOBAL` and `GIT_CONFIG_NOSYSTEM=1`. Run with `USERNAME=runneradmin`, it MISSED at `tools/`, exit 1:

```
placement: predicate-fails · refuse exit 1 · re-placed exit 2 · named right exit 1 · MISSED re-placed: exit 2, owed 0 holding 'draw · route-back · item.entry.place · 1/4' and 'placed — new': ... request-draw — 3f9c2a71d0e4 · not drawn · door — refused · refs/gov/requests/3f9c2a71d0e4 · no-session
```

The chain is this. The plant's re-placement after a refused check runs `place` through
`tools/loop/placement.py#run_placement_command` under the session id `absent`
(`tools/loop/placement.py@3d44b2937e25:1389`). That `place` draws on the pre-claim budget through the
driver's `--request-draw`, whose `run_request_draw` writes the row through the record door that
`resolve_gov_door` builds. The door is given `--node <tag>` only where `resolve_fleet_tag` answers a
tag (`tools/unattended/unattended.sh@7de7ef2f72af:3544`). That reader matches `USERNAME`, else
`USER`, against `tools/playbook/fleet.toml`'s rows. On node d the user `d41ly` is row `d`'s, so the
door takes the node route. On the runner the user `runneradmin` is no row's, so the door has neither
a session nor a node and refuses `no-session`.

The loop kit already answers this for its other draw plants. `tools/loop/placement.py#read_fleet_user`
returns the first fleet row's user, "whom a pre-claim draw plant runs as", and three sibling fixtures
set `USERNAME=read_fleet_user()` before they run the driver: `tools/loop/budget.py@255b7cc0e70b:800`,
`tools/loop/claim.py` and `tools/loop/loop_transition.py`. The placement plant never did. S4 gives
`run_placement_command` the same variable for the one call that draws. With that patch on the
scratch clone at `scripts/`, the plant held under `USERNAME=runneradmin` and under `USERNAME=d41ly`.

### The budget, and the bound it drives

The held plan derives each suite's bound as `budget + ceil(max(floor, fraction x budget))`
(`.github/workflows/remote-ci.yml@66d4b6a07059:274`). The margin row is floor 120 and fraction 1.0
(`tools/run-gates/ceiling-margin.txt@171003169672:26`). A budget of 120 or more therefore doubles,
and the row's 142 gave the bound of 284 seconds the run printed, DERIVED by that rule. The row's
142 was never a reading. Its note says it is 137 scaled by 34/33, itself scaled down a chain from
a 79.2s sum of 29 plants on 2026-11-21, when 8 of 29 plants MISSED.

There are two readings now:

| Reading | Where | Figure | x1.5, ceiled |
|---|---|---|---|
| 34 plants summed by direct CLI, every plant held, S2 patched | node d, 2026-12-23, prefix `tools/` | 206.1s | 310 |
| the whole suite in the foreign-prefix pool of 4, 3 plants red | runner, run 51049694464, prefix `scripts/` | 349s | 524 |

The 34-plant sum ran over a scratch copy of base with S2's two sites patched. The same sweep over the
unpatched tree summed 208.7s, with `late-answer` and `refusals` MISSED. The mean case is 6.1s, and
the cases range from 1.3s to 21.1s, `refusals` the slowest. The prompt's figure of 2.6 to 3.3s a
case is not what this reading found. The box's load was not measured, and other sessions were live
on it.

The runner reading prices the row. It is the worst observed reading, and the file's header calibrates
from the worst observed reading x1.5. It is also the only reading on the host whose bound killed the
suite. The row becomes 524, and its held bound becomes 1048 seconds, DERIVED by the rule above. That
bound clears the reading by 699 seconds, DERIVED, where the house margin owes headroom equal to the
evidenced maximum, 349 seconds PINNED. It also clears the held job's PINNED 284s kill point. The
foreign-prefix leg kills a row at three times its budget, DERIVED to move from 426 to 1572
seconds. The note reads, as its opening:

```
PINNED reading 349s on the runner, run 51049694464 at dcfa9270, not a reading of the leg alone: the whole suite in the foreign-prefix leg's pool of width 4 at prefix scripts, 3 of 34 plants red, so a green run there costs more; x1.5 is 524. Beside it, PINNED proxy r 206.1s on node d 2026-12-23: its 34 plants run one at a time by direct CLI over base e0f261ed with TOOL-dMendedMail-8's fixes patched on a scratch copy, every plant held; x1.5 is 310, under the runner's. plants=34. The whole --fixture reading of the leg alone is OWED to the owner's typed slow suites: line; re-price from the main loop's first reading of the leg alone. Over the leg's 200s ceiling, the owner's to raise. TOOL-dMendedMail-8 Earlier:
```

The old note follows `Earlier:` with its own `plants=34` token removed, so the row keeps exactly one.
`check_plant_tokens` in `tools/run-gates/run-selftests.sh` reds a row with two
(`tools/run-gates/run-selftests.sh@3ee7b2fd0a2c:816`).

### Alternatives rejected

- **Flush only in `placement.py`.** Every loop suite prints through the one case loop, and a copy
  there would leave the other held suites buffered. The class lives in the shared loop, so the fix
  does too.
- **Set `PYTHONUNBUFFERED` or `-u` in the held job.** It changes the workflow for every held suite,
  bash ones included, and leaves the bar's own runs and a local pipe buffered.
- **Give `SlugPattern` a `__str__`.** It mends every formatting site at once, but it edits the
  shared memory-tree kit's grammar module. The probe found two sites, both in `placement.py`, and
  the sibling form `.pattern` is already the house use.
- **Set `GOV_NODE` for the draw.** `resolve_fleet_tag` honours it, but the sibling fixtures set
  `USERNAME` from `read_fleet_user`, and a second way to name the node in the kit's fixtures is a
  second spelling of one fact.
- **Set `USERNAME` for every placement plant.** Only the one draw needs it, and the other driver
  plants held on the runner as written.
- **Price from the node d sum.** It is lower than a reading the runner took, so the held bound it
  derives, 620 seconds DERIVED, has less headroom above the PINNED 349s than the house margin owes.
- **Price from the row's own chain.** The chain was scaled, never read, so it is the defect this
  unit closes.

### Files touched (estimate)

- `tools/loop/loop_lib.py`
- `tools/loop/placement.py`
- `tools/run-gates/selftest-budgets.txt`

## 5. Acceptance criteria

- **AC1** — When
  `timeout 8 python -c "import sys, time; sys.stdout.reconfigure(encoding='utf-8'); sys.path.insert(0, 'tools/loop'); import loop_lib; loop_lib.run_selftest_cases(lambda a: (print('probe: one held'), 0)[1] if a == ['one'] else time.sleep(60), [('one', ['one'], 0, 'probe: one', 'held'), ('two', ['two'], 0, 'probe: two', 'held')], 'probe')" | cat`
  runs, it prints `probe · PASS one · exit 0 · probe: one held` before the kill, and the pipe's
  first status is 124.
  Red when: the `PASS` line is printed without a flush, so the kill discards it and nothing prints,
  as observed at base on 2026-12-23.
  cost: 8 seconds, PINNED as the `timeout` bound the second case waits out.
- **AC2** — When the AC1 command runs with the first case's lambda returning 1 in place of 0, it
  prints `probe · FAIL one · exit 1, owed 0` before the kill.
  Red when: the `FAIL` branch's `print` carries no flush, while the `PASS` branch does.
  cost: 8 seconds, PINNED as AC1's bound.
- **AC3** — When `python tools/loop/placement.py --fixture --plant late-answer` runs, it prints
  `placement: late-answer · TOOL-tFix-1 refused:` and ends `· held`, exit 0.
  Red when: `check_reenters_item` formats the bare `ID`, so the plant prints
  `MISSED the plant could not run: reenters: 'TOOL-tFix-1#F2' is no <unit id>#<F-id> item`, as
  observed at base on 2026-12-23.
  cost: 43 seconds, PINNED as the worst of three runs on 2026-12-23.
- **AC4** — When `python tools/loop/placement.py --fixture --plant refusals` runs, it prints
  `ask filed exit 0` and ends `· held`, exit 0.
  Red when: `check_ask_filed` formats the bare `ID`, so the plant prints
  `MISSED ask filed: exit 1` naming `no ask of dLive the evidence names is filed`, as observed at
  base on 2026-12-23.
  cost: 57 seconds, PINNED as the worst of three runs on 2026-12-23.
- **AC5** — When `git grep -nE "% read_build_records\(\)\.ID[,)]" -- tools` runs, it prints nothing and
  exits 1.
  Red when: either site still formats the bare `ID`, which prints `tools/loop/placement.py@1f9ee891:303` and
  `:836` at base.
- **AC6** — When
  `grep -nP "^loop placement fixtures\t524\t\tPINNED reading 349s on the runner, run 51049694464" tools/run-gates/selftest-budgets.txt`
  runs, it prints the one row. That row holds `PINNED proxy r 206.1s on node d 2026-12-23`,
  `The whole --fixture reading of the leg alone is OWED` and exactly one `plants=34`. The command
  `grep "^loop placement fixtures" tools/run-gates/selftest-budgets.txt | grep -o "plants=[0-9]*"`
  shows the last by printing one line.
  Red when: the row still reads 142, it is priced from the node d sum, the note does not say the
  whole reading is OWED, or the old note's `plants=34` is kept beside the new one, so
  `check_plant_tokens` reds on two tokens.
  figure: PINNED — 349s read on the runner in run 51049694464, and 524 its x1.5, ceiled.
- **AC7** — When the held plan's rule is applied to the row as the file holds it,
  `awk -F'\t' '$1 == "loop placement fixtures" { print $2 + ($2 > 120 ? $2 : 120) }' tools/run-gates/selftest-budgets.txt`
  prints 1048, the bound the next held run's `held-plan:` line owes for `loop placement fixtures`.
  It is at least 698, the runner reading plus the house margin's headroom above it.
  Red when: the row is not repriced, so the command prints 284, as observed at base on 2026-12-23,
  or it is priced from the node d sum and prints 620.
  figure: DERIVED — from the row's budget, with floor 120 and fraction 1.0 PINNED from
  `tools/run-gates/ceiling-margin.txt@171003169672:26`.
- **AC8** — When `USERNAME=runneradmin USER=runneradmin python tools/loop/placement.py --fixture --plant predicate-fails`
  runs, it prints `re-placed exit 0` and `named right exit 0` and ends `· held`, exit 0. The same
  command with the host's own user holds too.
  Red when: the re-placement runs without `USERNAME` from `read_fleet_user`, so the draw's door has
  no node and the plant prints `MISSED re-placed: exit 2` naming `door — refused` and `no-session`,
  as observed at base on 2026-12-23.
  cost: 54 seconds, PINNED as the worst of its held runs on 2026-12-23.
  fixture: `runneradmin` is a user no row of `tools/playbook/fleet.toml` names, as the runner's is.

## 6. Gates

`memory hygiene` · `lexicon naming predicates` · `every held leg is budgeted, every budget row resolves` · `loop placement fixtures`

`loop placement fixtures` is held: it runs only on the owner's typed `slow suites:` line, and is
named OWED otherwise. No new arm: the flush changes when existing case lines reach the pipe, and the
three plants are existing cases of `tools/loop/placement.py#PLANTS`.

## 7. Open questions

- **F1** — The suite stays red after the flush and the reprice, because `late-answer` and `refusals`
  MISS on the unit-id format defect. Does this unit fix it, or hand it to a unit of its own?
  - (a) Fix both sites in this unit as S2. The asks this unit closes accept only a green suite, and a
    reading over two fast-failing plants under-prices the row.
  - (b) Keep the unit to its two parts, change `closes` to `advances`, and hand the defect off as a new
    unit.
  Recommendation: (a). The fix is two `.pattern` suffixes in one file, and the build's goal is the
  suite green at its cause.
  RESOLVED (agent, 2026-12-23, delegated): (a), under `handoff.py owner-question --kind fork`, which
  printed `resolve`.
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18

## 8. Revision log

- rev-1 · 2026-12-23 · initial draft.
- rev-2 · 2026-12-23 · §1 · §3 · §4 · S3 · S4 · AC3 · AC4 · AC6 · AC7 · AC8 · folded the driver's
  correction: the same run's foreign-prefix job read the whole suite at 349s, PINNED, red on
  `refusals`, `late-answer` and `predicate-fails`. §4 replaces the claim that the runner is no slower
  for this suite with what that reading shows and leaves unproven. S3, AC6 and AC7 reprice the row
  from that PINNED reading to 524, its bound 1048. S4 and AC8 add the `predicate-fails` fix: its
  draw runs as the fleet's user. The plant was reproduced red under the runner's user at prefix
  `tools/`, and held once patched at prefix `scripts/` under the runner's user and node d's.

## 9. Reuse audit

The seam extended is `tools/loop/loop_lib.py#run_selftest_cases`, the case loop
`tools/loop/placement.py#main` and every other loop suite call. Its flush follows the per-case
`flush=True` that `tools/memory-tree/door_fixture.py` and `tools/roles/roles_lib.py` already print
with. The unit-id fix reuses the `.pattern` form of `tools/loop/probe.py`'s record-name match. The
`predicate-fails` fix reuses `tools/loop/placement.py#read_fleet_user`, which the budget, claim and
transition fixtures already pass as `USERNAME`. No reuse scout record of dMendedMail names this
unit. The seams were found by `grep -n "flush" tools/loop/*.py`, whose hits are a refusal line in
`budget.py` and one in `policy_edit.py` and no case loop. They were also found by
`git grep -n "flush=True" -- tools`, by `git grep -n "= SlugPattern(" -- 'tools/*.py'`, and by
`git grep -n "read_fleet_user\|GOV_NODE" -- tools/loop/`.

Recall terms used: flush, per-case line, case loop, run_selftest_cases, PASS FAIL, pipe buffer, held
bound, killed, SlugPattern, read_build_records ID pattern, read_fleet_user, fleet tag, no-session.
