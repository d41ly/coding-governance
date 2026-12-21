# TOOL-dSettledFork-8 — the open-decision rule has one copy, every reader branch has an arm, and every remedy and exit list says what the verb does

**Status:** CLOSED · rev-2 · 2026-12-21 · node d · Tier-2 · base 720fb892 · streams tooling · order 6

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-21-build-TOOL-dSettledFork-1-agent-ledger.md](../build/2026-12-21-build-TOOL-dSettledFork-1-agent-ledger.md) | log | TOOL-dSettledFork-1 TOOL-dSettledFork-2 TOOL-dSettledFork-3 TOOL-dSettledFork-4 TOOL-dSettledFork-5 TOOL-dSettledFork-6 TOOL-dSettledFork-7 |
| [2026-12-21-build-TOOL-dSettledFork-1-runlog-cc1e3ce7.md](../build/2026-12-21-build-TOOL-dSettledFork-1-runlog-cc1e3ce7.md) | log | TOOL-dSettledFork-1 TOOL-dSettledFork-2 TOOL-dSettledFork-3 TOOL-dSettledFork-4 TOOL-dSettledFork-5 TOOL-dSettledFork-6 TOOL-dSettledFork-7 |
| [2026-12-21-build-TOOL-dSettledFork-8-1-acceptance-ledger.md](../build/2026-12-21-build-TOOL-dSettledFork-8-1-acceptance-ledger.md) | log | — |
| [2026-12-21-build-TOOL-dSettledFork-8-deviation-12.md](../build/2026-12-21-build-TOOL-dSettledFork-8-deviation-12.md) | deviation | — |
| [2026-12-21-build-TOOL-dSettledFork-8-red-fix-12.md](../build/2026-12-21-build-TOOL-dSettledFork-8-red-fix-12.md) | red-fix | — |
| [2026-12-21-build-TOOL-dSettledFork-8-red-fix-13.md](../build/2026-12-21-build-TOOL-dSettledFork-8-red-fix-13.md) | red-fix | — |
| [2026-12-21-build-TOOL-dSettledFork-8-red-fix-16.md](../build/2026-12-21-build-TOOL-dSettledFork-8-red-fix-16.md) | red-fix | — |
| [2026-12-21-build-TOOL-dSettledFork-8-widen-16.md](../build/2026-12-21-build-TOOL-dSettledFork-8-widen-16.md) | widen | — |
| [2026-12-21-build-TOOL-dSettledFork-8-widen-17.md](../build/2026-12-21-build-TOOL-dSettledFork-8-widen-17.md) | widen | — |
| [2026-12-21-build-TOOL-dSettledFork-8-widen-18.md](../build/2026-12-21-build-TOOL-dSettledFork-8-widen-18.md) | widen | — |
| [2026-12-21-build-TOOL-dSettledFork-8-widen-19.md](../build/2026-12-21-build-TOOL-dSettledFork-8-widen-19.md) | widen | — |
| [2026-12-21-build-TOOL-dSettledFork-8-widen-20.md](../build/2026-12-21-build-TOOL-dSettledFork-8-widen-20.md) | widen | — |
| [2026-12-21-prompt-TOOL-dSettledFork-8-1-prompt-writer.md](../prompts/2026-12-21-prompt-TOOL-dSettledFork-8-1-prompt-writer.md) | log | — |
| [2026-12-21-prompt-TOOL-dSettledFork-8-2-spec-writer.md](../prompts/2026-12-21-prompt-TOOL-dSettledFork-8-2-spec-writer.md) | log | — |
| [2026-12-21-prompt-TOOL-dSettledFork-8-3-prompt-writer.md](../prompts/2026-12-21-prompt-TOOL-dSettledFork-8-3-prompt-writer.md) | log | — |
| [2026-12-21-prompt-TOOL-dSettledFork-8-4-spec-writer.md](../prompts/2026-12-21-prompt-TOOL-dSettledFork-8-4-spec-writer.md) | log | — |
| [2026-12-21-prompt-TOOL-dSettledFork-8-fold.md](../prompts/2026-12-21-prompt-TOOL-dSettledFork-8-fold.md) | research | — |
| [2026-12-21-prompt-TOOL-dSettledFork-8-spec-brief.md](../prompts/2026-12-21-prompt-TOOL-dSettledFork-8-spec-brief.md) | research | — |

<!-- /gen:spec-records -->

## 1. Goal

The driver's two readers of an open decision row apply one settle rule, so the tails-only fallback no
longer admits an owner-decision hand-off over a fork the run already picked. Each reader branch the
closing review found unarmed gets an arm that fails when the branch breaks. The park remedies the
driver prints are built from the owner's policy at print time, so following one is never refused. The
`--pay-leg` exit list and the red-fix switch section say what the code does.

## 2. Scope (IN)

- **S1** — One settle rule (review M2). A new awk function `measure_decision` inside
  `tools/unattended/unattended.sh#AWK_DECISION_TAIL` holds the rule that a later pick settles earlier
  untailed rows of its whole item. `tools/unattended/unattended.sh#measure_owed_parked` and the fallback
  of `tools/unattended/unattended.sh#check_open_decision` both call it. The header of
  `check_open_decision` names the one divergence left from the position engine: no disposition record
  is read. Observed by AC1 and AC2.
- **S2** — The fallback is told from the primary reader (review M3). The suite's owner-decision arm
  asserts the loop-kit NOTE absent on its primary readings. A new arm drives the fallback with the
  position engine's resolver shadowed, and a primary reading over a pick the owner overruled is
  admitted. Observed by AC1 and AC3, and by the arm section 7 declares.
- **S3** — The legacy veto branch is armed (review M4). A new arm plants untailed veto rows by
  `printf` and asserts that the close holds the READY ask, and that a later pick of the same whole item
  settles it. Observed by AC4, through the arm section 7 declares.
- **S4** — The park remedies follow the policy (review L2). A new function `render_park_clause` builds
  the park clause from `tools/unattended/unattended.sh#read_owner_question` at print time. Fail 104,
  the STALLED remedy and fail 91 print it in place of their fixed `--park` text. Observed by AC5 and AC6.
- **S5** — The switch section (review L3). The paragraph of `help/red-fix-lane.md` that lists the parts
  running whatever `bar.inline-red-fixes` reads gains the three parts added by TOOL-dSettledFork-5.
  Observed by AC7.
- **S6** — The `--pay-leg` exit list (review L4). Exit 2 joins the list in
  `tools/unattended/VERBS.template.md`, its rendered copy, `help/red-fix-lane.md` and the signature
  comment of `tools/unattended/unattended.sh#run_leg_payment`. Observed by AC7.
- **S7** — The checklist cases (review M4 and L3 left-shift gates). Each of the two existing bug-class
  records the review classed these findings under gains a "Where it bit" entry for this build, and the
  catalogue index is re-rendered. Observed by AC8.
- **S8** — The arms of section 7, the updated pins of the three remedy texts among them. Observed by
  AC3, AC4 and AC6 through direct checks; the slow suite that holds them is named OWED.

## 3. Non-goals (OUT)

- `tools/hooks/`, which is TOOL-dSettledFork-7's write set, and the review's M1 and L1.
- `tools/loop/position.py`. Its reader stays the primary one, and its own suite holds its arms.
- `tools/unattended/unattended.sh#check_hold_decision`'s rule. It asks which row holds an ask, not
  whether a row is open, so it keeps its own awk and gains only an arm.
- A remedy that already spells `--withheld <class>`, as the authorization-reachable line and the chain
  ceiling line do. `verb_park` admits that form under every value of `run.on-owner-question`.
- The two checker-shaped left-shift gates, the harness-arms fallback rule (M3) and the exit-list
  compare (L4). Each is a gate of its own, so each is filed as an ask (section 8, F5).
- The pre-push hook, the lander, the bar runner, `tools/roles/`, `tools/playbook/` and the
  `check_suite_grant` block.
- A change to `run.on-owner-question`, `flow.on-exhausted` or their defaults, and any rewrite of a
  landed run's record.

### Edges

- **consumes-from** external — TOOL-dSettledFork-1, landed: the decision row's tail, `parse_row`,
  `measure_owed_parked` and `verb_park`'s policy refusals, which `render_park_clause` must agree with.
- **consumes-from** external — TOOL-dSettledFork-2, landed: `check_open_decision`, fail 91 and
  `check_hold_decision`, whose fallback and branches this unit arms.
- **consumes-from** external — TOOL-dSettledFork-5, landed: `run_leg_payment` and the `--pay-leg`
  pages, whose exit list this unit completes.
- **hands-off** external — the two asks of F5, filed with their `KEEP` rows by the main loop, which
  mints their ids.

## 4. Design

### Where the code was read

Every citation was read at BASE `720fb892`. The tree under `tools/` and `help/` is the same at the
build's head `cd756b4e`.

| Fact | Where |
|---|---|
| The fallback counts every row whose kind is not `pick` open, and prints a NOTE on stderr first | `tools/unattended/unattended.sh#check_open_decision` |
| `measure_owed_parked` counts untailed rows per item and lets a pick settle them with itself | `tools/unattended/unattended.sh#measure_owed_parked` |
| The position engine settles earlier untailed rows of a pick's whole item, but only a pick no record overruled | `tools/loop/position.py#read_open_decisions` |
| `parse_row` sets `item`, `why`, `kind` and `tail` from the last tail token | `tools/unattended/unattended.sh#AWK_DECISION_TAIL` |
| An untailed row naming `veto 2` or `veto 3` holds a READY ask until a later pick of its item | `tools/unattended/unattended.sh#check_hold_decision` |
| `verb_park` refuses a bare `--park` under `resolve`, refuses `--pick` under every other value, and admits `--withheld <class>` under all, the reader not being asked then | `tools/unattended/unattended.sh#verb_park` |
| While the reader refuses, `verb_park` refuses the bare form and `--pick` alike | `tools/unattended/unattended.sh#verb_park` |
| The reader of `run.on-owner-question` answers `resolve` where no roles kit resolves, with a NOTE on stderr | `tools/unattended/unattended.sh#read_owner_question` |
| Fail 104 says `park a decision with --park` | `tools/unattended/unattended.sh#check_handoff_override` |
| The STALLED remedy says `record why with --park` | `tools/unattended/unattended.sh#print_task_audit` |
| Fail 91 says `record it with --park --pick` | `tools/unattended/unattended.sh#run_handoff` |
| `run_leg_payment` reaches `print_env_failure`, which exits 2, at three sites | `tools/unattended/unattended.sh#run_leg_payment` |
| The owner-decision arm drives no row, a pick, and a pick beside a withheld row | `tools/unattended/unattended.test.sh@b5e5b909:13357` |
| The pins of the three remedy texts | `tools/unattended/unattended.test.sh@b5e5b909:10984`, `tools/unattended/unattended.test.sh@b5e5b909:13359`, `tools/unattended/unattended.test.sh@b5e5b909:25386` |
| The precedent for a shadowed resolver in a subshell | `tools/unattended/unattended.test.sh#run_kd44_landed` |
| The precedent for a printf plant of untailed rows | `tools/unattended/unattended.test.sh@b5e5b909:6828` |
| The precedent for a stub roles kit beside a driver copy | `tools/unattended/unattended.test.sh#run_stub_dispatch` |

The review names the `unattended-build self-test` leg as the home of its arms. That leg runs
`tools/workflows/unattended-build.test.sh`, the build harness's suite. Every `--handoff`, `--close` and
`--park` arm of the driver lives in `tools/unattended/unattended.test.sh`, which the self-test sweep runs,
so the arms go there (F7).

### One settle rule (S1)

`AWK_DECISION_TAIL` gains one function after `parse_row`:

```awk
function measure_decision() { # after parse_row: counts the row, and a pick settles itself and the untailed rows of its item before it
  decisions++
  if (kind == "legacy") legacy[item]++
  else if (kind == "pick") { settled += 1 + legacy[item]; legacy[item] = 0 }
}
```

`measure_owed_parked` replaces its two `kind ==` lines with `{ parse_row($0); measure_decision() }`. Its
output, `n - settled` and `settled`, does not change, since `decisions` is not read there.

The fallback of `check_open_decision` becomes:

```awk
/^[0-9][0-9-]*T[0-9:]*Z decision · item / { parse_row($0); measure_decision() }
END { exit !(decisions - settled) }
```

An open row is then a withheld row, or an untailed row no later pick of its whole item settled. That is
the position engine's rule with no record read. The header comment of `check_open_decision` says so in
these words: the fallback applies `measure_decision`, the rule `measure_owed_parked` applies, and the one
divergence left from the position engine is that no disposition record is read, so a pick the owner
overruled reads settled and still settles the untailed rows before it, and an answered row reads open.
The comment above `AWK_DECISION_TAIL` names `measure_decision` and its two callers.

### The fallback told from the primary reader (S2)

The arm at `tools/unattended/unattended.test.sh@b5e5b909:13357` gains
`miss "$out" "could not be read through the loop kit"` on its picked reading and on its withheld reading.

A new arm follows it. Its runner saves `resolve_position_engine` under another name, as
`run_kd44_landed` does, and runs `main --handoff tRun --code owner-decision` in a subshell whose
`resolve_position_engine` answers 1 for `position.py` and calls the saved one for every other script.
Over rows planted by `printf` into `memory/builds/tRun/RUN.md` and committed by `fixture`:

| Rows | Reading |
|---|---|
| one picked row | fail 91 and the NOTE |
| an untailed row, then a pick of its whole item | fail 91 and the NOTE |
| one untailed row | `phase HELD · code owner-decision · until owner` and the NOTE |
| one `withheld safety` row | `phase HELD · code owner-decision · until owner` and the NOTE |

A primary reading follows, with the real resolver. A picked row is written by `--park --pick`. A
disposition record for its tag, `item.parked.<its stamp, lowered, colons to dashes>`, is written by
`build_records.py new disposition` for the build `tRun` and a unit of its roster, with the word
`overruled` and the channel `terminal`, and committed.
The hand-off is then admitted, `phase HELD`, and the output holds no NOTE. Each reading restores the
tree with `build_hold_fixture` before the next.

### The legacy veto branch armed (S3)

A new arm sits after the `TOOL-dSettledFork-2 AC9` lines of the F3 block at
`tools/unattended/unattended.test.sh@b5e5b909:15981`. After `dispreset` and the same `BLOCKED` hold and
preflight, it appends by `printf` to `memory/builds/tDisp/RUN.md` one untailed row,
`<stamp> decision · item EXMP-aFoo-3 cannot be answered here · reason veto 2: it changes a carrier no unit of this build scopes`,
and commits it. `--close tDisp` then prints no `no parked decision names the withheld class`. It
appends a second row of the same whole item ending ` · pick leave it held`, commits it, and `--close`
prints that line. The arm's comment names the staged break: deleting the `veto [23]` line of
`check_hold_decision` turns the first reading red, and deleting `delete held[item]` turns the second.

### The park clause (S4)

`render_park_clause <slug>` prints one clause on stdout and returns 0. It calls
`read_owner_question fork`, the kind `verb_park` asks, and prints by its answer:

| The reader | The clause |
|---|---|
| `resolve` | `--park <slug> --item <the question> --reason <why> --pick <the resolution this run takes>, or --withheld <class> in its place for an act the protocol's section What still waits for the owner names` |
| any other value `<v>` | `--park <slug> --item <the question> --reason <why> and neither --pick nor --withheld, since run.on-owner-question answers <v> and the owner decides` |
| refused, its words `<w>` | `--park <slug> --item <the question> --reason <why> --withheld <class>, the one form --park admits while the reader of run.on-owner-question refuses; --pick, or neither flag, waits on its answer: <w>` |

`<slug>` is the slug given. The other placeholders are printed as written. The reader's stderr NOTE,
where no roles kit resolves, passes through.

The three sites:

- **Fail 104.** `check_handoff_override` takes the slug as its second argument, and both calls in
  `verb_close` pass `"$slug"`. Its text keeps every word but the park clause:
  `...; park a decision with $(render_park_clause "$2"), or end the run with --handoff --code owner-landing once the Definition of Done is met: $LN_WHY`.
- **The STALLED remedy.** `print_task_audit` renders the clause once per call, at its first STALLED
  task, by `_pc=$(render_park_clause "$slug")` into a local, and the remedy reads
  `... stop the task, record why with <the clause>, or a Decided: line, release it with --release-task, ...`.
- **Fail 91.** Its remedy becomes
  `...so there is nothing for an owner to decide: record a fork with $(render_park_clause "$slug"); a picked row is settled and the run goes on to land; what still waits for the owner is the protocol's section of that name: $_od_note`.

No `fail` site is added, so the count of sites the driver holds does not move.

The three pins in the suite are rewritten to the `resolve` clause for their slug, which is the
fixture's default. Region 8 of the suite keeps only the rewritten pin of fail 104. The new arm sits in
region 4, after the `TOOL-dSettledFork-1 AC6` block, in an `in_shard 4` block of its own opened at that
top-level seam. `write_tracking_policy`, and the driver copy with its stub roles kit, are defined only
inside region 4's block, so an arm in region 8 could reach neither when its shard runs alone. The seam
also keeps the region's blocks under the suite's own block-length arm. The arm calls
`render_park_clause tRun` in process under `resolve` and under `park-item` set by
`write_tracking_policy`. Its refusing-reader reading sits beside `run_stub_dispatch`'s stub reader over
the driver copy: the copy's own `render_park_clause`, sourced, under the stub that exits 1. After each
reading it runs `--park` with the flags that clause names first, and asserts that the row is parked.

### The switch section (S5)

The paragraph of `help/red-fix-lane.md` under "The switch" that names the `seen red-fix` verb gains these
sentences. With the key `off` the `--pay-leg` verb still runs its leg and writes its ledger row. The move
into `VERIFYING` still prints each `is payable here` line. The close still writes its `OWED` and paid
`decision` rows. None of the three reads the key.

### The exit list (S6)

Each of the three texts gains the same fact. The verb exits 2 where the leg could not be started, where
`HEAD` or the manifest could not be read, or where the ledger row could not be written. It then writes
no row and leaves the leg as it read. The signature comment of `run_leg_payment` reads
`# slug · leg -> 0 a green row or nothing owed, 1 a refusal or a red row, 2 the leg never started or a read or the row's write failed, 77 the suite refused to start`.
`memory/guides/UNATTENDED-VERBS.md` is rendered from the template by
`bash tools/unattended/adopt-unattended.sh`.

### The checklist cases (S7)

- `memory/gotchas/off-switch-leaves-new-output-standing.md` gains a "Where it bit" entry. dSettledFork
  added the `--pay-leg` verb, the `is payable here` line and the close's `OWED` rows beside the switch, and
  the section listed none of them, the closing review's L3.
- `memory/gotchas/rule-stated-with-no-check-that-fails.md` gains a "Where it bit" entry and one sentence
  under "The fix". A verb change that makes a row shape unwritable through the verb owes a `printf` plant
  for every reader branch that still accepts that shape, the closing review's M4.

Each entry cites `memory/builds/dSettledFork/reviews/2026-12-21-review-TOOL-dSettledFork-1-closing-diff-round1.md`.
`python tools/memory-tree/gotchas.py --write` re-renders `memory/gotchas/INDEX.md`.

### The probes

Scripts live in the run's scratchpad. Each driver copy holds `unattended.sh` and `lib-unattended.sh`
only, taken by `git show <rev>:tools/unattended/<file>` for `<rev>` the base or the worktree's own files.
A copy has no loop kit and no roles kit beside it, so both readers fall back. The decision probe
sources the copy and calls a function over a run-state file in the scratchpad.

Prototyped on the base while this spec was written: `check_open_decision` over legacy-then-pick rows
returned 0 with the NOTE. `check_hold_decision` read the five row sets of AC4 as the table there says,
and each staged break turned its reading. `check_handoff_override 1` printed `park a decision with --park`
with no roles kit, and with a stub reader printing `park-item`.

### Inventory

| Identifier | Kind | Graded by |
|---|---|---|
| `render_park_clause` | a shell function in `tools/unattended/unattended.sh` | `lexicon naming predicates` |
| `measure_decision` | an awk function inside `AWK_DECISION_TAIL` | none, since the shell tokenizer reads no definition inside a string; its verb `measure` is a declared one |

### Migration

None. Every row keeps its shape. `--status`, `--close` and `--landed` read the same counts.

### Rollout

No switch. The fallback runs only where the loop kit does not answer, and the remedy texts change at
once.

### Files touched (estimate)

- `tools/unattended/unattended.sh`
- `tools/unattended/unattended.test.sh`
- `tools/unattended/VERBS.template.md`
- `memory/guides/UNATTENDED-VERBS.md`, rendered by the unattended kit's adopter
- `help/red-fix-lane.md`
- `memory/gotchas/off-switch-leaves-new-output-standing.md`
- `memory/gotchas/rule-stated-with-no-check-that-fails.md`
- `memory/gotchas/INDEX.md`, rendered by the memory-tree kit's catalogue writer, as section 4 says
- `memory/map/generated/symbols.json`, regenerated by the codebase-map kit's generator with its write
  flag and carried by the pass commit, as `2026-12-20-build-TOOL-dSettledFork-5-deviation-10` records
- `memory/LIVE.md` and `memory/builds/dSettledFork/README.md`, the rows the pre-commit index regeneration
  stages when the spec's status moves, carried by the same commit
- `memory/project/shell-role.txt`, the rows of the two shell files above, through the widen door, by
  the main loop
- `memory/builds/dSettledFork/build/`, this unit's widen records and acceptance ledger

No kit version file is listed; F6 says why.

### Alternatives rejected

- A kit copy for the suite's fallback arm. The copy also loses the roles kit, so the arm would read two
  fallbacks at once, and the hand-off reaches other kit readers a copy may not find.
- Having the fallback call `measure_owed_parked`. That function counts every owed kind, not decisions
  alone, so it would need a second output for one caller.

## 5. Production-readiness checklist

- security — no write path is added. The fallback now refuses one more hand-off, never admits one more.
- perf / scale — one `read_owner_question` call per printed remedy, on refusal paths only. The STALLED
  remedy calls it once per audit.
- error / empty / loading states — a reader that refuses prints the `--withheld` clause and its words.
  A file with no decision row returns before either reader, as now.
- observability — the fallback's NOTE stays. The clause names the policy value it was built from.
- risks — the pins of three remedy texts move together. A pin missed reds the suite, which is OWED.
- testing — the probes above and the arms of section 7; the slow suite is named OWED.
- migration — none.
- user docs — `help/red-fix-lane.md` and the verbs guide.

## 6. Acceptance criteria

- **AC1** — When a probe sources a driver copy and calls `check_open_decision tRun RUN.md` over a
  run-state file holding an untailed row and then a pick of the same whole item, it prints the NOTE
  `could not be read through the loop kit` and returns 1, so `--handoff --code owner-decision` is
  refused. The same probe over a copy taken at `720fb892` returns 0, so the base admits the hand-off.
  Red when: the fallback keeps its own `kind != "pick"` count.
- **AC2** — When the same probe calls `check_open_decision` and `measure_owed_parked` over four
  run-state files, the fallback returns 0 exactly where `OP_OWED` is above zero: a pick alone, a pick
  then an untailed row of its item, a withheld row, and the AC1 rows. Over the AC1 rows with a third
  untailed row of another item and a withheld row appended, `OP_OWED` and `OP_SETTLED` read the same
  as the copy taken at `720fb892`. `grep -c 'legacy\[item\]++' tools/unattended/unattended.sh` prints 1.
  figure: PINNED at `720fb892`, where the one copy sits in `measure_owed_parked`; after the pass it sits
  in `measure_decision`.
  Red when: a second copy of the rule stays in `measure_owed_parked` or the fallback.
- **AC3** — When a probe sources `tools/unattended/unattended.sh` in this worktree and calls
  `check_open_decision dEarlyVerdict memory/builds/dEarlyVerdict/RUN.md`, it returns 1 and prints no
  NOTE. With the function redefined in process by `eval` over `declare -f`, its case label
  `"loop: open decisions · "` replaced, the same call prints the NOTE and returns 0.
  fixture: the landed run-state file of dEarlyVerdict, which holds decision rows the position engine
  reads answered; both readings were taken at `720fb892`.
  Red when: the primary reading prints the NOTE, which the suite's new `miss` lines then catch.
- **AC4** — When a probe sources a driver copy and calls `check_hold_decision "<rows>" EXMP-aFoo-3`
  over five row sets, it returns 0 for an untailed `veto 2` row, 1 for that row then a pick of its whole
  item, 1 for an untailed row naming no veto, 0 for a `withheld safety` row, and 1 for a pick naming
  `veto 2` alone. In a copy whose `veto [23]` line is deleted, the first returns 1. In a copy whose
  `delete held[item]` is deleted, the second returns 0.
  Red when: a staged break leaves its reading unchanged, so the planted rows do not reach the branch.
- **AC5** — When a probe sources a driver copy with no roles kit beside it and calls
  `check_handoff_override 1 tRun` with `LN_STATE=handoff`, fail 104 prints
  `--park tRun --item <the question> --reason <why> --pick <the resolution this run takes>`. With a stub
  `handoff.py` in a roles directory beside the copy, printing `park-item`, it prints `and neither --pick nor --withheld`.
  With a stub that exits 1, it prints `--withheld <class>, the one form --park admits`. A copy taken at
  `720fb892` prints `park a decision with --park, or` in all three.
  Red when: any reading prints a bare `--park` clause, or a `--pick` under `park-item`.
- **AC6** — When `grep -cF '$(render_park_clause "' tools/unattended/unattended.sh` runs, it prints 3, one per
  site. `grep -cF -e 'park a decision with --park,' -e 'record why with --park or' -e 'record it with --park --pick' tools/unattended/unattended.sh tools/unattended/unattended.test.sh`
  prints 0 for each file. `bash -n tools/unattended/unattended.sh` exits 0.
  figure: DERIVED from the site list of section 4, three callers, each a command substitution.
  Red when: a site keeps its fixed text, or a pin still spells it.
- **AC7** — When the pass is complete, the section of `help/red-fix-lane.md` from `## The switch` to the
  next `##` holds `--pay-leg`, `is payable here` and `OWED`. The `--pay-leg` entry of
  `tools/unattended/VERBS.template.md`, of `memory/guides/UNATTENDED-VERBS.md` and of the page's
  "Paying a held OWED leg" section each name exit 2, and so does the signature comment of
  `run_leg_payment`. `bash tools/unattended/adopt-unattended.sh --check` and
  `python tools/govkit/docs_leg.py` both exit 0.
  Red when: the rendered copy was edited by hand and the render check reads it stale.
- **AC8** — When `python tools/memory-tree/gotchas.py --check` runs, it exits 0, and
  `grep -l dSettledFork memory/gotchas/off-switch-leaves-new-output-standing.md memory/gotchas/rule-stated-with-no-check-that-fails.md`
  lists both files.
  Red when: `memory/gotchas/INDEX.md` was not re-rendered after the entries.

## 7. Gates

The close runs the plain bar once, after the last unit is terminal. No pass runs it, and no pass runs a
self-test suite.

`memory hygiene` · `spec tokens (a spec's own names resolve)` · `lexicon naming predicates` · `unattended kit gate` · `unattended skill wiring` · `driver populations (verbs rowed, free-text verbs driven, conf keys defaulted)` · `harness arms (fail branches armed or pinned)` · `portability (shell lines only shrink)` · `shell hygiene (a fork spent on builtin work)` · `leak shapes (every leftover ends within its bound)` · `python resolver (behaviour + inline parity + idiom ban)` · `docs` · `help page commands` · `codebase-map coverage + freshness` · `recall floor` · `recall floor arms` · `scratch-guard self-test` · `tier2-review self-test` · `adopt program selftest` · `adopt instructions selftest`

New arm: tools/unattended/unattended.test.sh · covers AC1 AC2 AC3 · the owner-decision arm's `miss` lines on its primary readings, then the shadowed-resolver arm over a pick, legacy-then-pick, an untailed row and a withheld row, and the primary reading over an overruled pick; red on the driver at 720fb892, whose fallback admits legacy-then-pick · FLOOR_ASSERTIONS and the floor of the shard holding the block, each raised by the arm's assertions
New arm: tools/unattended/unattended.test.sh · covers AC4 · the printf-planted `veto 2` row that holds the READY ask and the later pick that settles it; red where the `veto [23]` line or `delete held[item]` is deleted · FLOOR_ASSERTIONS and the shard floor, raised by the arm's assertions
New arm: tools/unattended/unattended.test.sh · covers AC5 AC6 · the three remedy pins rewritten to the `resolve` clause, the fail 104 one left in region 8, and in region 4's `in_shard 4` block after the `TOOL-dSettledFork-1 AC6` block, `render_park_clause` under `resolve` and `park-item`, and beside `run_stub_dispatch`'s stub reader under a refusing reader, each followed by the `--park` form it names; red on the driver at 720fb892, whose fixed remedies the verb refuses under `resolve` · FLOOR_ASSERTIONS and the shard floor, raised by the arm's assertions

`tools/unattended/unattended.test.sh` is a slow suite the owner has not opted into. It is named OWED,
and the main loop observes each arm RED and then GREEN through the probes of section 4.

## 8. Open questions

- **F1 — Which remedies take the clause?** The brief names fail 104 and "the one beside `--handoff`'s
  owner-decision refusal". The review names fail 104 and the STALLED remedy. Fail 91 is the
  owner-decision refusal itself, and it spells `--park --pick`, which `verb_park` refuses under every
  value but `resolve`. Options: (a) all three sites; (b) the review's two.
  RESOLVED (agent, 2026-12-21, delegated): (a).
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18
- **F2 — What does the clause say when the reader refuses?** The skeptic's fix names both forms and
  the condition of each. The code says otherwise: while the reader refuses, `verb_park` refuses the bare
  form and `--pick` alike, and admits `--withheld <class>`. Options: (a) the `--withheld` form, as the one
  form admitted now, and that the other two wait on the reader; (b) both forms, as the skeptic wrote,
  each refused when followed.
  RESOLVED (agent, 2026-12-21, delegated): (a).
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18
- **F3 — Where does the shared rule live?** Options: (a) an awk function in `AWK_DECISION_TAIL`, called
  by both readers; (b) the fallback calling `measure_owed_parked`, which counts every owed kind and would
  need a second output.
  RESOLVED (agent, 2026-12-21, delegated): (a).
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18
- **F4 — Does the fallback arm also read a pick the owner overruled on the primary path?** It is the
  one row where the two readers' verdicts still differ, so it tells them apart by verdict as well as by
  the NOTE. Options: (a) yes, through a disposition record written by `build_records.py new disposition`;
  (b) no, leaving it to the loop kit's own arms.
  RESOLVED (agent, 2026-12-21, delegated): (a).
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18
- **F5 — Where do the review's checker-shaped left-shift gates go?** M3's asks the harness-arms leg to
  treat a reader's fallback as a branch owing an arm or a pin. L4's asks the driver-populations leg to
  compare each verb's documented exits with those its function reaches. Each is a gate, and BUILD-METHOD
  M2 makes a gate a unit of its own. M4's and L3's are checklist cases. Options: (a) the checklist cases
  here, in their two bug-class records; the two gates filed by the main loop as asks in
  `memory/builds/dSettledFork/BACKLOG.md`, each with a `KEEP` row saying it outlives this build, so the
  close does not read them as raised and left unanswered. A builder is a fan-out child and mints no id,
  so the main loop files them.
  RESOLVED (agent, 2026-12-21, delegated): (a).
  options: (a) · pick: (a) · admitted-by: principle.p18
- **F6 — Does this unit move the kit's version line?** Options: (a) no, the lander mints it into the
  prepared merge; (b) yes, at this pass, as the brief's notes list. The header of
  `tools/memory-tree/check-verdict-epoch.sh` says the bump is minted by the lander and not made on a
  branch, and TOOL-dSettledFork-4 and TOOL-dSettledFork-5 settled it the same way.
  RESOLVED (agent, 2026-12-21, delegated): (a).
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18
- **FACT-QUESTION · F7 — Which suite holds the arms?** The review names the `unattended-build self-test`
  leg, whose suite is `tools/workflows/unattended-build.test.sh`. The driver's own verb arms all live in
  `tools/unattended/unattended.test.sh`, and the brief names that suite. Options: (a)
  `tools/unattended/unattended.test.sh`; (b) the workflows suite, which drives the build harness and not
  the driver's verbs.
  RESOLVED (agent, 2026-12-21, delegated): (a).
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18

## 9. Revision log

- rev-1 · 2026-12-21 · initial draft, from the spec brief
  2026-12-21-prompt-TOOL-dSettledFork-8-spec-brief and the closing review
  2026-12-21-review-TOOL-dSettledFork-1-closing-diff-round1, read at `720fb892`.
- rev-2 · 2026-12-21 · §4 The park clause (S4), §7 the AC5 AC6 New arm line · folds
  `2026-12-21-build-TOOL-dSettledFork-8-deviation-12`: the park-clause arm sits in region 4's own
  `in_shard 4` block after the `TOOL-dSettledFork-1 AC6` block, its refusing reader beside
  `run_stub_dispatch`'s, and region 8 keeps only the fail 104 pin. No status, criterion label or
  criterion number moves.

## 10. Reuse audit

No reuse scout record of dSettledFork names this unit. The seams extended are
`tools/unattended/unattended.sh#AWK_DECISION_TAIL`, whose `parse_row` both readers already share, for the
settle rule, and `tools/unattended/unattended.sh#read_owner_question`, the driver's one door to the roles
kit's reader, for the clause. The arms reuse the suite's `run_kd44_landed` shadow, `run_stub_dispatch`'s
stub reader, `write_tracking_policy` and the printf plant of the AC7 status arm. No existing seam fits a
renderer of the park form: the two remedies that spell `--withheld permission` inline it.

The recall query found the review and the brief, TOOL-aAnsweredPark-3 and TOOL-aAnsweredPark-6 on the
park row's answer, and TOOL-dBoundRoles-11 on `run.on-owner-question`. Each agreed with the code at
`720fb892`.

Recall terms used: `python tools/memory-recall/query.py "one settle rule for open decision rows shared by the driver's readers, and a remedy that names the park form the policy admits" --terms "decision row tail pick withheld legacy settle open-decisions fallback measure_owed_parked check_open_decision run.on-owner-question park remedy"`
