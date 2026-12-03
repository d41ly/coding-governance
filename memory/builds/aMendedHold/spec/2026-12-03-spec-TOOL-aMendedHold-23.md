# TOOL-aMendedHold-23 — the wrong-shell refusal is the pre-push hook's first act, and the exit table holds the two exits it lacked

**Status:** CLOSED · rev-1 · 2026-12-03 · node a · Tier-1 · base 41554698 · streams tooling · order 22

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-03-build-TOOL-aMendedHold-23-widen-2.md](../build/2026-12-03-build-TOOL-aMendedHold-23-widen-2.md) | widen | — |
| [2026-12-02-prompt-TOOL-aMendedHold-1-brief.md](../prompts/2026-12-02-prompt-TOOL-aMendedHold-1-brief.md) | research | TOOL-aMendedHold-1 TOOL-aMendedHold-3 TOOL-aMendedHold-4 TOOL-aMendedHold-5 TOOL-aMendedHold-6 TOOL-aMendedHold-7 TOOL-aMendedHold-8 TOOL-aMendedHold-9 TOOL-aMendedHold-10 TOOL-aMendedHold-11 TOOL-aMendedHold-12 TOOL-aMendedHold-13 TOOL-aMendedHold-14 TOOL-aMendedHold-15 TOOL-aMendedHold-16 TOOL-aMendedHold-17 TOOL-aMendedHold-18 TOOL-aMendedHold-19 TOOL-aMendedHold-20 TOOL-aMendedHold-21 TOOL-aMendedHold-22 TOOL-aMendedHold-24 TOOL-aMendedHold-25 TOOL-aMendedHold-26 TOOL-aMendedHold-27 TOOL-aMendedHold-28 TOOL-aMendedHold-29 TOOL-aMendedHold-30 |
| [2026-12-03-review-TOOL-aMendedHold-1-diff-review-round1.md](../reviews/2026-12-03-review-TOOL-aMendedHold-1-diff-review-round1.md) | diff-review | TOOL-aMendedHold-1 TOOL-aMendedHold-3 TOOL-aMendedHold-4 TOOL-aMendedHold-5 TOOL-aMendedHold-6 TOOL-aMendedHold-7 TOOL-aMendedHold-8 TOOL-aMendedHold-9 TOOL-aMendedHold-10 TOOL-aMendedHold-11 TOOL-aMendedHold-12 TOOL-aMendedHold-13 TOOL-aMendedHold-14 TOOL-aMendedHold-15 TOOL-aMendedHold-16 TOOL-aMendedHold-17 TOOL-aMendedHold-18 TOOL-aMendedHold-19 TOOL-aMendedHold-20 TOOL-aMendedHold-21 TOOL-aMendedHold-22 TOOL-aMendedHold-24 TOOL-aMendedHold-25 TOOL-aMendedHold-26 TOOL-aMendedHold-27 TOOL-aMendedHold-28 TOOL-aMendedHold-29 TOOL-aMendedHold-30 |

<!-- /gen:spec-records -->

## 1. Goal

The leg `pre-push run-log line` fails its exit-scan arms, because two exits landed in
`.githooks/pre-push` with no row in the suite's exit table, and one of them sits below the EXIT
trap without the clean-exit mark the hook promises of every exit there. The wrong-shell refusal
moves to the top of the hook, where it refuses before the hook reads or writes anything, and the
table gains a row for each exit. The leg's bypass arm fails on a second cause this unit does not
own, which section 4 states with its evidence.

## 2. Scope (IN)

- **S1** — In `.githooks/pre-push` the inlined `refuse_wrong_shell` block and its call line move,
  byte for byte, to directly below `set -u`. Observed by AC1, AC2 and AC3.
- **S2** — The exit table of `.githooks/pre-push.runlog.test.sh` gains one row of count 1 for
  `refuse_wrong_shell || exit 2`, an exemption naming the refusal as above the journal root.
  Observed by AC4.
- **S3** — The same table gains one row of count 1 for `write_refusal policy-unrecorded "$why";
  RUNLOG_CLEAN=1; exit 1`, an exemption naming `.githooks/pre-push.test.sh` as the suite that arms
  it. Observed by AC4.
- **S4** — The leg's exit-scan arms read no unknown, unmarked or miscounted site, and its staged
  cases read the staged exit alone. Observed by AC5.

## 3. Non-goals (OUT)

- **The bypass arm is not closed by this unit.** `check_byp_refused` fails six assertions on a
  cause apart from the exit table, and the exit-scan's decision join reads `refuse-bypass` unseen
  while it does. The leg's exit stays 1 after this fix. Section 4 holds the diagnosis and a probed
  route. The build's rule is one cause to one unit.
- No change to the call line's spelling. `tools/lib/refuse-wrong-shell.sh --coverage` finds each
  member by the exact line `refuse_wrong_shell || exit 2`, and section 4 says what that rules out.
- No run-log decision for the wrong-shell refusal or for `policy-unrecorded`. The first is above
  the journal root, and the hook states the second pairs with none.
- No placement assertion for the new exemption row. The table's `exit 2` row, the `--decide`
  refusals, is an exemption above the journal root with none, and this row matches it.
- No edit to `scan_exit_sites`, to `check_exit_table`, or to any existing row of the table.
- No speed-up of the leg and no change to its row in `tools/gate-legs.json`.

## 4. Design

### The reading, diagnosed

The leg was read alone on 2026-12-03 under the owner's `slow suites: all`. It exits 1. The record
is `memory/builds/aMendedHold/build/2026-12-02-build-TOOL-aMendedHold-1-alone-base-lines.md`. Its
exit-scan lines name two sites.

| Site | Hook line | Table row | Clean-exit mark | Arrived with |
|---|---|---|---|---|
| the wrong-shell call | 926 | none | none, and it is below the trap | 8b3aa5783, TOOL-dWitnessedBar-27 |
| the `policy-unrecorded` refusal | 1202 | none | present | ec4f22215, TOOL-dDeclaredLoop-2 |

Both lines are read at `.githooks/pre-push@71e2aba90001`. The table is written at
`.githooks/pre-push.runlog.test.sh@4b4848d62fa4:1259` and its counts sum to 27, while the scan
finds 29 sites. Each arm that compares the scan with the table then fails: the site count, the
unknown sites, the unmarked sites, and the staged cases, which read the two sites beside the exit
they stage.

The hook installs its EXIT trap at `.githooks/pre-push@71e2aba90001:651` and states the rule on
the next lines: from there on, every exit sets `RUNLOG_CLEAN=1` immediately before it. The trap
writes `exit=unclean` for any exit without the mark (`.githooks/pre-push@71e2aba90001:450`). The
wrong-shell call sits 275 lines (PINNED) below the trap and carries no mark, so a wrong-shell refusal is
journalled as an unclean end.

By that line the hook has also acted. Under WSL's bash on a Windows checkout, the case the refusal
exists for, it has run git to find the work tree, resolved the default branch, read the ref lines,
deleted the three verdict files and appended a START line to the push journal.

The second site is a recorded gap. Deviation 24 of TOOL-dDeclaredLoop-2,
`memory/builds/dDeclaredLoop/build/2026-11-15-build-TOOL-dDeclaredLoop-2-deviation-24.md`, says the
leg reds on the new exit until one exempt row of count one joins the table, armed by the AC19 arm
of `.githooks/pre-push.test.sh`. The hook's own comment says the token pairs with no run-log
decision (`.githooks/pre-push@71e2aba90001:1169`). The row was never added.

### Product or suite

Both, one site each.

The wrong-shell exit is a defect in the product. The hook breaks its own stated rule at that line,
and the suite's arm `every exit after the trap carries the clean-exit mark` is the grader reading
it correctly. TOOL-dWitnessedBar-27 placed the block beside the other inlined blocks, which in this
file sit below the trap.

The `policy-unrecorded` exit is a defect in the suite. The exit is marked and deliberate, and the
table went stale against a landed product change whose own record names the missing row.

### The fix

**The hook.** The eighteen lines from the `# >>> refuse_wrong_shell` marker through the call line
`refuse_wrong_shell || exit 2` move to directly below `set -u`
(`.githooks/pre-push@71e2aba90001:49`), unchanged. The block reads `BASH_SOURCE`, `PWD` and
`WSL_DISTRO_NAME`, the first and last defaulted, so it runs under `set -u` before anything else is
defined. The
refusal is then the hook's first act: it precedes the signal traps, the first git command, the
`--decide` branch and the journal root, so it writes nothing and no later line runs under the
wrong shell. The first `resolve_python` call stays below it, which the coverage check requires.

**The table.** Two rows join it, in the shape of the rows beside them:

```bash
printf '%s\t%s\t%s\n' 'refuse_wrong_shell || exit 2' 1 'exempt: the wrong-shell refusal, the first act of the hook, above the journal root and so unloggable by construction (TOOL-aMendedHold-23)'
printf '%s\t%s\t%s\n' 'write_refusal policy-unrecorded "$why"; RUNLOG_CLEAN=1; exit 1' 1 'exempt: the policy push arm refusal, whose token pairs with no run-log decision and which is reachable only with the loop kit beside the hook, which this suite does not build; armed by pre-push.test.sh AC19 (TOOL-dDeclaredLoop-2)'
```

The table then sums to 29, the count the scan reads. The scan's count does not move, since the
call line is one site before and after. The moved site is above the trap, so the unmarked-site arm
no longer reads it.

The suite asserts as much as it did: no row, arm or needle is removed, and the rule that failed on
the product is met by the product.

Whether `.githooks/pre-push.test.sh` reads the block's position is UNVERIFIED. A search of that
suite for the function's name finds only its own inlined copy.

No help page moves. No page under `help/` states where the hook refuses a wrong shell.

### The second cause, which this unit leaves

`check_byp_refused` fails on its first push: `BYP R lands: expected [0], got [1]`, and the hook run
after it ends `refuse-bar` where the arm owes `refuse-bypass`. A replica of the arm's fixture was
run on 2026-12-03 from a scratch script, with no edit to the tree.

| Fixture layout | Push of R | Hook run | Journal | Refusal token |
|---|---|---|---|---|
| as the suite builds it | exit 1 | exit 1 | START and END, `decision=refuse-bar` | `bar-refused` |
| hook copy and kits inside a directory that is its own git repository, apart from the clone | exit 0 | exit 1 | START, the bypass line, END `decision=refuse-bypass` | `bypass-refused` |

All readings are PINNED, measured 2026-12-03 on node `a`. The second layout meets every
expectation the arm states.

The refusal in the first layout reads `<path>/policy/policy.py is read for verdict.blocks, and it
is not the blob tracked at <sha>`. The suite lays the kits in `$WORK`, beside the hook copy, and
the scratch clone at `$WORK/work`. The hook looks for a kit under the pushing tree first
(`.githooks/pre-push@71e2aba90001:1629`). The resolver's second probe is the parent of the
directory it is handed (`tools/lib/resolve_kit_dir.py@00b26e9490f0:48`), which for a clone with no
kit root is `$WORK`, so it returns the kits laid for the hook. The hook takes that hit as a copy
under the pushing tree and vets it against the pushed commit
(`.githooks/pre-push@71e2aba90001:1632`), which does not track it. The hook's wrapper also prints
a hit in no repository relative to the drive anchor (`.githooks/pre-push@71e2aba90001:980`), a
path that names nothing once joined onto a tree.

The same replica over the hook and kits of commit c8727978d, TOOL-dWitnessedBar-2, which added the
arm, reads the first row. Whether the suite ever printed the arm green is UNVERIFIED.

This cause needs a unit of its own. Its spec has to say whether the fixture's layout or the hook's
lookup is at fault: a kit directory beside a root-installed repository would meet the same
refusal on a real push, which no probe here staged. The table above is its evidence, and the
build's README roster is where the main loop adds it.

### Alternatives rejected

- Marking the call in place, as `refuse_wrong_shell || { RUNLOG_CLEAN=1; exit 2; }`. The coverage
  check matches the call by its exact line (`tools/lib/refuse-wrong-shell.sh@cf5e2b440917:144`),
  so the hook would read as never calling the refusal, and re-spelling that pattern is a grader
  edit. The hook would also still act under the wrong shell before refusing.
- Adding an exemption row for the unmarked exit and leaving it below the trap. The arm that reads
  the mark would stay red, and loosening it is a deleted assertion.
- Fixing the bypass arm here. It is a second cause with a design choice in it.

### Files touched (estimate)

- `.githooks/pre-push`
- `.githooks/pre-push.runlog.test.sh`

## 5. Acceptance criteria

- **AC1** — When `grep -n -x -e 'set -u' -e 'refuse_wrong_shell || exit 2' -e "trap 'write_push_end
  \"\$?\"' EXIT" .githooks/pre-push` runs, it prints three lines in that order, and `bash -n
  .githooks/pre-push` exits 0.
  Red when: the call line sits below the trap line, or the hook no longer parses.
- **AC2** — When `git diff 41554698f -- .githooks/pre-push` runs, it holds 18 removed and 18 added
  lines, and each removed line's text is an added line's text.
  Red when: a byte of the block changed in the move, or another line of the hook moved.
  - `figure:` PINNED. The block is lines 909 to 926 of `.githooks/pre-push@71e2aba90001`, read
    2026-12-03.
- **AC3** — When a scratch clone with `core.hooksPath` at a copy of the hook pushes a commit to its
  default branch under `GOV_GATE_CMD_TEST=1` and a stub bar that exits 0, the push exits 0 and the
  last line of the clone's push journal, `pushes.log` in its git dir's run-log folder, holds
  `ev=end` and `exit=clean`.
  Red when: the moved block stops the hook under Git's bash, or leaves a name unset.
  - `fixture:` a scratch clone and bare remote under `%TEMP%`, built by the pass; the tree holds
    none.
  - `cost:` under a minute.
- **AC4** — When `grep -c "'refuse_wrong_shell || exit 2' 1 'exempt: "
  .githooks/pre-push.runlog.test.sh` runs, it prints `1`, and `grep -c "policy-unrecorded
  \"\$why\"; RUNLOG_CLEAN=1; exit 1' 1 'exempt: " .githooks/pre-push.runlog.test.sh` prints `1`.
  Red when: either exit has no row, or a row names a decision no arm of this suite writes.
- **AC5** — When the leg `pre-push run-log line` runs alone at the fix commit, it prints one line
  beginning `FAIL EXITS`, the decision join naming `[refuse-bypass]`, where the base run printed
  that line and every other exit-scan failure.
  Red when: a line reads `FAIL EXITS the scan sees`, `FAIL EXITS every exit` or `FAIL EXITS
  staged`.
  - `permission:` the main loop runs the leg, under the owner's typed opt-in for this slow suite; a
    role agent runs no suite.
  - `fixture:` the leg's exit stays 1 while the bypass arm fails, so this criterion reads the
    `FAIL EXITS` lines and not the exit.
  - `figure:` DERIVED. Both sets of lines and both assertion counts are read from the two runs'
    own logs.

## 6. Gates

The main loop observes the leg below alone at the close, by its argv in `tools/gate-legs.json`. It
owes one `FAIL EXITS` line at the fix commit against the base run's, and an assertion count not
below the base run's. Its exit is 1 at both, on the second cause section 4 states, and that reading
goes to the owner-decision record or to the unit the main loop adds for it. Both readings land
under `build/`. The unit adds and moves no arm: the exit-scan arms are red at the base and are the
regression arm.

The hook also trips the guards of two legs other units of this build hold: `run-gates gov canary`,
which TOOL-aMendedHold-10 holds, and `measure-legs selftest`, which TOOL-aMendedHold-18 holds. Each
is red at the base on its own cause, so the main loop reads each for no failing line its base run
lacked, and not for its exit.

`pre-push run-log line` · `run-gates gov canary` · `measure-legs selftest`

## 7. Open questions

none

## 8. Revision log

- rev-1 · 2026-12-03 · initial draft.

## 9. Reuse audit

The seam is the exit table of `.githooks/pre-push.runlog.test.sh`, which already holds exemption
rows of the shape both new rows take, and the hook's own inlined block, which moves and is not
rewritten; the unit builds nothing. `tools/codebase-map/reuse_lookup.py "every exit of the
pre-push hook maps to a run-log decision row"` ranked the `rows` helper of the hygiene suite, which
reads no exit. Recall returned deviation 24 of TOOL-dDeclaredLoop-2, which names the missing row,
and leg-tail 29 of build `dQuietDisk`, the same exit-scan failure on 2026-11-23.

Recall terms used: legacy_ledger dead-path waivers DELEGATES import_walk receipt CODEX_MAX charter
cap check-8 exit table RUNLOG_CLEAN refuse_wrong_shell policy-unrecorded bypass
