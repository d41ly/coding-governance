# TOOL-dRedeemedHarness-7 — the driver can be sourced twice, and the driver suite's leftover arms read the driver as it is

**Status:** SPECCED · rev-1 · 2026-12-24 · node d · Tier-2 · base ecaffd7a · streams tooling · order 11 · closes TOOL-dTrueNorth-106 TOOL-aLevelledCopy-20 TOOL-dTrueNorth-104 TOOL-dCalibratedLens-54 TOOL-aBriskPreflight-16 TOOL-aPairedSlots-19 TOOL-aPrimedIndex-14 TOOL-dWitnessedBar-1000 TOOL-aBriskPreflight-17 TOOL-aPairedSlots-20 TOOL-aPrimedIndex-15 TOOL-aLevelledCopy-21

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-24-prompt-TOOL-dRedeemedHarness-1-spec-brief.md](../prompts/2026-12-24-prompt-TOOL-dRedeemedHarness-1-spec-brief.md) | research | TOOL-dRedeemedHarness-1 TOOL-dRedeemedHarness-2 TOOL-dRedeemedHarness-3 TOOL-dRedeemedHarness-4 TOOL-dRedeemedHarness-5 TOOL-dRedeemedHarness-6 TOOL-dRedeemedHarness-8 TOOL-dRedeemedHarness-9 TOOL-dRedeemedHarness-10 TOOL-dRedeemedHarness-11 |

<!-- /gen:spec-records -->

## 1. Goal

Once the fixtures of units 1, 8, 9, 10 and 11 are right, the driver suite still holds reds of its own.
One is a defect of the driver: a subshell that sources it a second time dies at a read-only assignment,
so 38 lines of shard 8, a count DERIVED by `grep`, run nothing. The rest are arms that lift, call or
quote the driver as it was. This unit mends the driver line and each arm, and drops no property an arm
graded.

## 2. Scope (IN)

S1 is in `tools/unattended/unattended.sh`. Everything else is in `tools/unattended/unattended.test.sh`.

- **S1** — The driver stamps `DRIVER_T0_US` only where the shell does not already hold it read-only, so
  a second sourcing keeps the first stamp and goes on. Observed by AC1.
- **S2** — The two runners of the `TOOL-dFreeFlow-3` block hold `ROOT` local, as `run_h9b` does.
  Observed by AC2.
- **S3** — The `GH37` block extracts the three lock functions from `lib-unattended.sh`, where they live,
  and its first staged break names the line as that file spells it. Observed by AC3.
- **S4** — The `DPR16` AC13 arm lifts the whole `if` block that writes the stamp, and asserts that the
  writer moved the stamp. Observed by AC4.
- **S5** — `write_landed_dependent` hands `render_edges` the keys it reads, and the `WOM60` block calls
  that function in place of its own copy. Observed by AC5.
- **S6** — `run_offer_arm` is defined beside `run_lease_arm`, above its first caller. Observed by AC6.
- **S7** — The suite's helper `read_claim_ref` becomes `read_claim_tip`, because the driver now defines
  the old name and each re-sourcing replaces the helper. A tail arm names any other shadow. §4 "The
  shadowed helper" has both. Observed by AC7.
  **Readers:** by name: the claim arms of `tools/unattended/unattended.test.sh`, all renamed with it.
  by value: NO VALUE READERS — the name is a shell function of one suite.
- **S8** — The `--status` arms read the verb's two parts: one status line, then the position engine's
  lines. Their fixture commits a READY spec for the unit they expect. Observed by AC8.
- **S9** — The `--plan` arms of §4 follow the engine's `next:` and read past the `breakpoint:` lines.
  Observed by AC9.
- **S10** — Every arm that reads what a met item announces closes over a Definition of Done whose other
  items are overridden, so the close reaches the pass that announces. Observed by AC10.
- **S11** — Three arms that grade the driver's source read it by structure: the launcher scan, the
  `ls-remote` scan and the bypass-guard rule. Observed by AC11.
- **S12** — The top-level exit `refuse_wrong_shell || exit 2` is declared in `TOPLEVEL_EXITS` and driven
  by an arm. Observed by AC12.
- **S13** — Six arms quote the refusal or the count the driver prints now. §4 "Moved texts" lists them.
  Observed by AC13.
- **S14** — The parity table gives `register-task` and `release-task` the state each needs on both
  sides, and `render_stable` normalises the `last-move:` age. Observed by AC14.
- **S15** — The dead-ticket take-over arm dates its planted ticket in the past, and the spec-token block
  starts from a run-state file with no `dispatch` and no `draw` row. Observed by AC15.

## 3. Non-goals (OUT)

- No other driver change. `check_dod_items`, the position engine, the rework budget, the record door and
  every refusal text stay as they are; the arms follow them.
- `write_mail_post` and `derive_message_id` stay as they are.
- The other causes in the same shards: kit copies are `TOOL-dRedeemedHarness-1`'s, writer bindings and
  identities `TOOL-dRedeemedHarness-8`'s, READY specs `TOOL-dRedeemedHarness-9`'s, the gates-green and
  held-ask arms `TOOL-dRedeemedHarness-10`'s, and the settle arms `TOOL-dRedeemedHarness-11`'s.
- An arm that an earlier unit has already moved is left as that unit wrote it. The builder says so.
- No kit version bump; the lander mints it.

### Edges

- **consumes-from** external — the fixtures of units 1, 8, 9, 10 and 11 of this build. This unit's own
  criteria hold without them, but no shard goes green without them.
- **hands-off** external — the twelve asks close when driver shards 1 to 8 are green on the daily held
  job at the default branch's tip. That run comes after the landing.

## 4. Design

### What was read

The causes were read off the logs of the held run 51577803004, then probed on 2026-12-24. No suite ran.
Each probe lifted one block or one fixture function into a scratch shell, or called the shipped driver in
a scratch repository. Results are PINNED to that day.

| Lead or log line | What the probe showed |
|---|---|
| `DRIVER_T0_US: readonly variable` | at file scope the sourcing goes on; inside `$( )` or `( )` the subshell ends there with status 1 |
| `ROOT: unbound variable` | no assertion of the block fails once `ROOT` is held |
| `eval` syntax errors, 200 | the arm passed all the same: the writer never wrote, and `read 0` was true of a file nobody touched |
| the lock functions | extracted from the library, the block passes; its first staged break needs the new spelling |
| `next (no non-terminal unit)` | the fixture tracks no spec, so `--plan` refuses with check 19; with one, `next ARCH-tRun-1` |
| no `skipped —` line | the close refused before the bar, where a met item is silent; with the four overrides the count is 4 |
| the dead-ticket take-over | the ticket is an untracked file of the work tree, so `--liveness` read `last-move-source: write` |
| `loop: budget · exhausted` | the sixth dispatch of one unit is refused; the draws are rows of the run-state file |

### The driver's stamp

`tools/unattended/unattended.sh#DRIVER_T0_US` is taken first and made read-only, so that the conf sourced
later cannot move it. The new first branch does nothing when the variable already carries the read-only
attribute:

```
if [[ ${DRIVER_T0_US+${DRIVER_T0_US@a}} == *r* ]]; then :
elif [ -n "${EPOCHREALTIME:-}" ]; then DRIVER_T0_US=${EPOCHREALTIME//[!0-9]/}
```

A shell cannot import that attribute from its environment, so an inherited value is still replaced. The
probe exported one and read a fresh stamp. The line `readonly DRIVER_T0_US` keeps its spelling, because an
arm of shard 5 edits it.

### The shadowed helper

The helper prints the claim's sha on the fixture origin. The driver's `read_claim_ref` takes three
arguments, so after the re-sourcing in the `GH37` block the suite's calls die on `$3: unbound variable`.
The namespace arm in the tail compares driver definitions and cannot see a lost helper.

The new tail arm lists each function the suite defines at column 0 under a driver or library name. Each
must be ended by an `unset -f` naming it, or stand in a declared list. That list holds the four inlined
canonical functions and the three doubles a re-sourcing ends. A stale row of the list reds too.

### The status and plan arms

`TOOL-dDeclaredLoop-7` made `--status` print the engine's lines after the status line, as the driver's
usage header says. `check_status_one_line` keeps its name and its callers. It now asserts that the first
line is the only one opening `unattended: `, and that every later one opens `position — `, `unit — `,
`next — ` or `interrupt — `. It prints the first line alone, which also mends the shard 7 comparison.

The `next` field holds the unit's id with no title, so `want_unit` is cut at ` — `. The spec comes from
unit 9's `write_ready_spec`, committed before the arm's `--preflight`, or in `build_landed_fixture`.

| Arm | Reads now |
|---|---|
| the landed build's `--status`, shard 1 | `next ARCH-tRun-1`: a unit typed CLOSED with no pass commit is not built |
| `--plan` over a CLOSED spec that grades THIN | `next: ARCH-tPlan-1 (THIN)`, for the same reason |
| the count of MISSING rows | the unit rows alone, not the `next:` line |
| `--plan --paths` beside a MISSING unit | `next: ARCH-tPlan-7 (MISSING - spec it first)`, the least-advanced unit |
| the padded and `--paths` line counts and order | the padded side without its `breakpoint: ` lines |

`tools/loop/position.py#derive_unit_step` decides the first two, and its `typed-status` plant grades it.

### The announcing close

Since `TOOL-dLeanLanding-4` a close judges every item but the bar first and refuses there. A met item
speaks only in the pass after. So `BAR_OVR` is split: `CARRY_OVR` holds its closing-review,
keepalive and parked-decisions pairs, and `BAR_OVR` adds the `build-complete` pair.

| Arms | Overrides |
|---|---|
| the four skip announcements of `tModeOk` | `BAR_OVR` |
| the two `asks-disposed` skips, `tDispF` and `tDispN` | `BAR_OVR` |
| the two carried closes of `tCarry`, and `read_sr_close` | `CARRY_OVR`, since `build-complete` is the subject |

A met close writes LANDING. After each `tCarry` close the arm puts the run-state file back as committed.

### The source scans

- **Launcher.** The scan drops a trailing ` # ` comment after it drops quoted strings.
- **`ls-remote`.** A quoted string that opens no command substitution is dropped before the test, so a
  message that names the command is prose. A call inside `"$( )"` or backticks still reads as a call.
- **Bypass guard.** A function that parks is guarded where it carries `BYPASS_BAN`, or where a line above
  its first `park` calls a function that carries it and parks nothing. Two functions park closed values
  only, and are declared with the token that closes them: `run_fix_pass` with `_ids_of`, and
  `run_exhausted` with `EXHAUSTED_CAUSES`. The token must stand above the `park`. The existing
  `write_preflight_record` pair stays.

Tried over the driver, all three name nothing. With `check_step_fields` cut from `verb_propose` the third
names that function, and with `_ids_of` cut from `run_fix_pass` it names that one.

### Moved texts

| Arm | Reads now |
|---|---|
| `DPR8`, no spec given | the form with `[--any-status]` |
| `DPR1`, a bogus act | `the act is acquire, renew, release, take-over, offer or flush` |
| `DPR1`, a bogus kind | `the lease kind is build, unit, run or request` |
| `DPR1`, a bogus flag | the line naming `--witness`, `--as`, `--for draw`, `--to` and `--after` |
| `DPR15` S2 | a `run` fence is refused, since a `unit` fence is now legal, with the text naming both forms |
| `KDS5` AC9 | one write spelling, and every other line a fetch refspec, the mirror read or a compare |

### The parity table and the two dated fixtures

The table runs each verb twice, from one reset tree. `reset_tree` does not clear
`.git/unattended/tasks.tRun.tsv`, so the second side met the first side's row. The `register-task` setup
removes that file. The `release-task` setup removes it and registers the task, so both sides release.
`render_stable` also turns `last-move: <digits>` into one token.

The spec-token block removes the `dispatch` and `draw` rows from the fixture's run-state file at its head.

### Inventory

- `read_claim_tip`, a shell function. `lexicon.py --suggest` answers `OK` for it.
- `CARRY_OVR`, a suite variable beside `BAR_OVR`.

### Files touched (estimate)

- `tools/unattended/unattended.sh`
- `tools/unattended/unattended.test.sh`

### Alternatives rejected

- **Restoring from the suite's saved definitions, with no second sourcing.** It would leave the 38
  subshell sourcings broken, and any other caller that sources the driver twice.
- **Dropping `readonly`.** The conf could then move the stamp the preflight ceiling is measured from.
- **A spec for `ARCH-tRun-1` in the suite's base commit.** Every arm that writes its own spec, or grades a
  build with none, would change.
- **One `ROOT` for the whole suite.** It would hide the next function that reads `ROOT` unset.

## 5. Production-readiness checklist

- security — no guard loosens. The bypass rule still reds an unguarded free-text park.
- perf / scale — one test per sourcing. Shard 8 now runs the subshells that used to die, and the closes
  of S10 run their stub bar, so both walls rise. The daily run shows by how much against each bound.
- error / empty / loading states — each extraction still fails by name when it finds nothing.
- observability — the held logs lose the `readonly variable` lines, which hid the lines that matter.
- risks — an arm that now runs can meet a further cause. The daily run is what shows it.
- testing — the probes of §6 at the pass, and driver shards 1 to 8 on the daily held job.
- migration — N/A — no stored state changes.
- user docs — N/A — no page under `help/` describes the stamp or the suite.

## 6. Acceptance criteria

Every probe runs in the run's scratch folder and starts no suite. A lifted block is cut out of the suite
by its own marker lines, after the fixture prologue it reads.

- **AC1** — When a shell sources the driver as `$SCRIPT` and then runs
  `a=$( . "$SCRIPT" >/dev/null 2>&1; echo after )`, `a` is `after` and nothing is printed about
  `DRIVER_T0_US`. A shell started with `DRIVER_T0_US=5` in its environment holds a 16-digit stamp after
  sourcing.
  Red when: the first branch is absent, where `a` is empty, as it is at the base.
- **AC2** — When the lifted `TOOL-dFreeFlow-3` block runs in a shell that never set `ROOT`, it prints no
  `FAIL` line and no `ROOT: unbound variable`.
  Red when: either runner drops its `ROOT`.
- **AC3** — When the lifted `GH37` block runs, it prints no `FAIL` line, its four staged breaks included.
  Red when: the extraction reads `unattended.sh`, where three `could not extract` lines print.
- **AC4** — When the lifted `DPR16` AC13 arm runs over a scratch directory whose `gov-last-fetch` reads
  `2026-11-19T00:00:00Z`, it reads `read 0`, prints no `syntax error`, and the file no longer holds that
  stamp.
  Red when: the block is cut by a line count, where the stamp stands still.
- **AC5** — When the lifted `write_landed_dependent` runs in a scratch build with the claim fixture's
  helper stubbed, the README of `tRun` gains a `gen:build-edges` region naming `tDep` and no `Traceback`
  prints. `grep -c 'render_edges({'` over the suite prints 1.
  Red when: `relations` or `relation_types` is missing from the call.
- **AC6** — When `grep -n 'run_offer_arm'` reads the suite, the definition is the first line that is not a
  comment.
  Red when: a call stands above it.
- **AC7** — When `grep -cw read_claim_ref` reads the suite, it prints 0, and the tail arm's predicate,
  lifted and run over the suite, names nothing. Over a copy with a column-0 `read_claims()` helper added
  after the last block, it names `read_claims`.
  Red when: a helper takes a driver function's name with no `unset -f` and no declared row.
- **AC8** — When a scratch repository built by the lifted fixture commits a READY `ARCH-tRun-1` spec and
  is preflighted, the lifted `check_status_one_line tRun` prints one line whose `extract_next` value is
  `ARCH-tRun-1`, and prints no `FAIL`.
  Red when: the spec is not tracked, or the driver prints a second `unattended: ` line.
- **AC9** — When the `--plan` and `--status` rows of §4 "The status and plan arms" are read back
  from the shipped driver over the lifted `mkspec` fixtures, each prints the text its arm expects.
  Red when: the CLOSED, THIN build is expected to read `none - every tracked spec is terminal`.
- **AC10** — When `unattended.sh --close tModeOk` runs with `BAR_OVR` over the lifted fixture, it prints
  four lines opening `unattended: skipped — `. The `tDispF` close prints the `asks-disposed` skip, and the
  one-unit `tSpec` close with `CARRY_OVR` prints `carried forward — ARCH-tSpec-1`.
  Red when: the overrides are dropped, where the close prints `refused before the merge bar`.
- **AC11** — When the three scans of S11, lifted, read `tools/unattended/unattended.sh`, each names
  nothing. Over a copy with a bare `python x.py`, a bare `out=$(git ls-remote origin)`, and
  `check_step_fields` cut from `verb_propose`, each names its own planted break.
  Red when: a scan's exclusion also hides the planted line.
- **AC12** — When a copy of `unattended.sh` whose `_rws_p` is pinned to a path under a `/mnt/c` mount runs
  `--version` with `WSL_DISTRO_NAME=fx`, it exits 2 and prints `refuse_wrong_shell: WSL's bash is running`.
  The lifted exit scan then finds no undeclared exit.
  Red when: the `TOPLEVEL_EXITS` row is missing, where the scan names the line.
- **AC13** — When the shipped driver answers each call of §4 "Moved texts", its output holds the text the
  arm expects, and the `KDS5` AC9 count over the driver is one write and no unknown spelling.
  Red when: the arm quotes the old list of acts, kinds or flags.
- **AC14** — When the two `task` rows' setups and argv, lifted, run twice from one reset tree, both runs
  print the same line and exit 0. `render_stable` prints one text for `last-move: 2081` and
  `last-move: 2084`.
  Red when: the setup is `:`, where the second side is refused with check 88.
- **AC15** — When the lifted take-over arm runs, `--resume tRun --keepalive-id kC` prints `INTERRUPTED — a
  turnstile ticket names a pid that is not running`. When a run-state file with four `draw` rows has them
  and its `dispatch` rows removed, the next `--dispatch` prints `dispatch declared`.
  Red when: the ticket keeps its own time, where the resume is check 58, or the rows stay, where the
  dispatch is refused as `exhausted`.

## 7. Gates

Driver shards 1 to 8 are owed their run. It runs on the daily held job, or at the close where the owner's
typed opt-in covers it. No pass runs them. An arm not listed below is red at the base, which is its
failing case.

`driver populations (verbs rowed, free-text verbs driven, conf keys defaulted)` · `lexicon naming predicates` · `memory hygiene` · `scratch-guard self-test` · `tier2-review self-test`

New arm: `tools/unattended/unattended.test.sh` · covers AC1 · the first branch of the stamp cut from a scratch copy, whose second sourcing in a subshell then prints nothing · shard 1's assertion floor, by the arm's assertions
New arm: `tools/unattended/unattended.test.sh` · covers AC4 · the stamp writer cut, so the file keeps its planted stamp · shard 8's assertion floor, by one
New arm: `tools/unattended/unattended.test.sh` · covers AC7 · a planted helper under a driver function's name, in a copy of the suite · every shard's assertion floor, by the tail arm's assertions
New arm: `tools/unattended/unattended.test.sh` · covers AC12 · a driver copy pinned to a `/mnt/c` path under `WSL_DISTRO_NAME` · shard 1's assertion floor, by the arm's assertions and the row's

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-24 · initial draft.

## 10. Reuse audit

Probe result: the seams are the suite's own. `run_h9b` already holds `ROOT` local for the cause S2 meets,
and the `WOM60` block already passes the
keys S5 needs. `BAR_OVR`, `render_stable`, `check_status_one_line` and `TOPLEVEL_EXITS` are extended in
place, and `write_ready_spec` is unit 9's. No existing seam fits the shadowed helper: the namespace arm
compares the driver's definitions, and its own comment says a static scan cannot judge a double, which is
why the new arm asks only that each one be ended or declared.

Recall terms used: slice_fn unattended.test.sh DRIVER_T0_US readonly re-source subshell namespace arm
status one line position engine breakpoint BAR_OVR held red
