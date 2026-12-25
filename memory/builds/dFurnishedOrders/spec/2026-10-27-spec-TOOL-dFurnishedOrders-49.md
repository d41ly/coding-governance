# TOOL-dFurnishedOrders-49 — the fifth spec audit's 6 roles-suite, budget and write-set minors: a disjointness read from what units 45 and 46 wrote, a budget note that names where its reading will stand and the rule that prices it, and an interrupt probe that names a stub that never started

**Status:** CLOSED · rev-3 · 2026-12-23 · node d · Tier-2 · base e8b9b07c · streams tooling · order 27 · advances TOOL-dFurnishedOrders-21

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-27-build-TOOL-dFurnishedOrders-47-round5-fix-return.md](../build/2026-10-27-build-TOOL-dFurnishedOrders-47-round5-fix-return.md) | research | TOOL-dFurnishedOrders-47 TOOL-dFurnishedOrders-48 |
| [2026-10-27-build-TOOL-dFurnishedOrders-49-deviation-491.md](../build/2026-10-27-build-TOOL-dFurnishedOrders-49-deviation-491.md) | deviation | — |
| [2026-10-28-build-TOOL-dFurnishedOrders-1-agent-ledger.md](../build/2026-10-28-build-TOOL-dFurnishedOrders-1-agent-ledger.md) | log | TOOL-dFurnishedOrders-1 TOOL-dFurnishedOrders-2 TOOL-dFurnishedOrders-3 TOOL-dFurnishedOrders-4 TOOL-dFurnishedOrders-5 TOOL-dFurnishedOrders-6 TOOL-dFurnishedOrders-7 TOOL-dFurnishedOrders-8 TOOL-dFurnishedOrders-9 TOOL-dFurnishedOrders-10 TOOL-dFurnishedOrders-11 TOOL-dFurnishedOrders-12 TOOL-dFurnishedOrders-13 TOOL-dFurnishedOrders-14 TOOL-dFurnishedOrders-15 TOOL-dFurnishedOrders-16 TOOL-dFurnishedOrders-17 TOOL-dFurnishedOrders-18 TOOL-dFurnishedOrders-19 TOOL-dFurnishedOrders-20 TOOL-dFurnishedOrders-22 TOOL-dFurnishedOrders-23 TOOL-dFurnishedOrders-24 TOOL-dFurnishedOrders-25 TOOL-dFurnishedOrders-26 TOOL-dFurnishedOrders-27 TOOL-dFurnishedOrders-28 TOOL-dFurnishedOrders-29 TOOL-dFurnishedOrders-30 TOOL-dFurnishedOrders-31 TOOL-dFurnishedOrders-32 TOOL-dFurnishedOrders-33 TOOL-dFurnishedOrders-34 TOOL-dFurnishedOrders-35 TOOL-dFurnishedOrders-36 TOOL-dFurnishedOrders-37 TOOL-dFurnishedOrders-38 TOOL-dFurnishedOrders-39 TOOL-dFurnishedOrders-40 TOOL-dFurnishedOrders-41 TOOL-dFurnishedOrders-42 TOOL-dFurnishedOrders-43 TOOL-dFurnishedOrders-44 TOOL-dFurnishedOrders-45 TOOL-dFurnishedOrders-46 TOOL-dFurnishedOrders-47 TOOL-dFurnishedOrders-48 TOOL-dFurnishedOrders-50 TOOL-dFurnishedOrders-51 TOOL-dFurnishedOrders-52 TOOL-dFurnishedOrders-53 TOOL-dFurnishedOrders-54 TOOL-dFurnishedOrders-55 TOOL-dFurnishedOrders-56 TOOL-dFurnishedOrders-57 TOOL-dFurnishedOrders-58 TOOL-dFurnishedOrders-59 TOOL-dFurnishedOrders-60 TOOL-dFurnishedOrders-61 |
| [2026-12-23-build-TOOL-dFurnishedOrders-49-1-acceptance-ledger.md](../build/2026-12-23-build-TOOL-dFurnishedOrders-49-1-acceptance-ledger.md) | journal | — |
| [2026-12-23-build-TOOL-dFurnishedOrders-49-widen-62.md](../build/2026-12-23-build-TOOL-dFurnishedOrders-49-widen-62.md) | widen | — |
| [2026-12-24-build-TOOL-dFurnishedOrders-1-runlog-f4d57a71.md](../build/2026-12-24-build-TOOL-dFurnishedOrders-1-runlog-f4d57a71.md) | log | TOOL-dFurnishedOrders-1 TOOL-dFurnishedOrders-2 TOOL-dFurnishedOrders-3 TOOL-dFurnishedOrders-4 TOOL-dFurnishedOrders-5 TOOL-dFurnishedOrders-6 TOOL-dFurnishedOrders-7 TOOL-dFurnishedOrders-8 TOOL-dFurnishedOrders-9 TOOL-dFurnishedOrders-10 TOOL-dFurnishedOrders-11 TOOL-dFurnishedOrders-12 TOOL-dFurnishedOrders-13 TOOL-dFurnishedOrders-14 TOOL-dFurnishedOrders-15 TOOL-dFurnishedOrders-16 TOOL-dFurnishedOrders-17 TOOL-dFurnishedOrders-18 TOOL-dFurnishedOrders-19 TOOL-dFurnishedOrders-20 TOOL-dFurnishedOrders-22 TOOL-dFurnishedOrders-23 TOOL-dFurnishedOrders-24 TOOL-dFurnishedOrders-25 TOOL-dFurnishedOrders-26 TOOL-dFurnishedOrders-27 TOOL-dFurnishedOrders-28 TOOL-dFurnishedOrders-29 TOOL-dFurnishedOrders-30 TOOL-dFurnishedOrders-31 TOOL-dFurnishedOrders-32 TOOL-dFurnishedOrders-33 TOOL-dFurnishedOrders-34 TOOL-dFurnishedOrders-35 TOOL-dFurnishedOrders-36 TOOL-dFurnishedOrders-37 TOOL-dFurnishedOrders-38 TOOL-dFurnishedOrders-39 TOOL-dFurnishedOrders-40 TOOL-dFurnishedOrders-41 TOOL-dFurnishedOrders-42 TOOL-dFurnishedOrders-43 TOOL-dFurnishedOrders-44 TOOL-dFurnishedOrders-45 TOOL-dFurnishedOrders-46 TOOL-dFurnishedOrders-47 TOOL-dFurnishedOrders-48 TOOL-dFurnishedOrders-50 TOOL-dFurnishedOrders-51 TOOL-dFurnishedOrders-52 TOOL-dFurnishedOrders-53 TOOL-dFurnishedOrders-54 TOOL-dFurnishedOrders-55 TOOL-dFurnishedOrders-56 TOOL-dFurnishedOrders-57 TOOL-dFurnishedOrders-58 TOOL-dFurnishedOrders-59 TOOL-dFurnishedOrders-60 TOOL-dFurnishedOrders-61 TOOL-dFurnishedOrders-63 TOOL-dFurnishedOrders-72 TOOL-dFurnishedOrders-73 |
| [2026-12-24-build-TOOL-dFurnishedOrders-49-deviation-927.md](../build/2026-12-24-build-TOOL-dFurnishedOrders-49-deviation-927.md) | deviation | — |
| [2026-12-24-build-TOOL-dFurnishedOrders-49-red-fix-39.md](../build/2026-12-24-build-TOOL-dFurnishedOrders-49-red-fix-39.md) | red-fix | — |
| [2026-10-27-prompt-TOOL-dFurnishedOrders-47-round5-fix-brief.md](../prompts/2026-10-27-prompt-TOOL-dFurnishedOrders-47-round5-fix-brief.md) | research | TOOL-dFurnishedOrders-47 TOOL-dFurnishedOrders-48 |
| [2026-10-28-prompt-TOOL-dFurnishedOrders-1-parents-crosscheck.md](../prompts/2026-10-28-prompt-TOOL-dFurnishedOrders-1-parents-crosscheck.md) | research | TOOL-dFurnishedOrders-1 TOOL-dFurnishedOrders-2 TOOL-dFurnishedOrders-3 TOOL-dFurnishedOrders-4 TOOL-dFurnishedOrders-5 TOOL-dFurnishedOrders-6 TOOL-dFurnishedOrders-7 TOOL-dFurnishedOrders-8 TOOL-dFurnishedOrders-9 TOOL-dFurnishedOrders-10 TOOL-dFurnishedOrders-11 TOOL-dFurnishedOrders-12 TOOL-dFurnishedOrders-13 TOOL-dFurnishedOrders-14 TOOL-dFurnishedOrders-15 TOOL-dFurnishedOrders-16 TOOL-dFurnishedOrders-17 TOOL-dFurnishedOrders-18 TOOL-dFurnishedOrders-19 TOOL-dFurnishedOrders-20 TOOL-dFurnishedOrders-22 TOOL-dFurnishedOrders-23 TOOL-dFurnishedOrders-24 TOOL-dFurnishedOrders-25 TOOL-dFurnishedOrders-26 TOOL-dFurnishedOrders-27 TOOL-dFurnishedOrders-28 TOOL-dFurnishedOrders-29 TOOL-dFurnishedOrders-30 TOOL-dFurnishedOrders-31 TOOL-dFurnishedOrders-32 TOOL-dFurnishedOrders-33 TOOL-dFurnishedOrders-34 TOOL-dFurnishedOrders-37 TOOL-dFurnishedOrders-39 TOOL-dFurnishedOrders-41 TOOL-dFurnishedOrders-42 TOOL-dFurnishedOrders-45 TOOL-dFurnishedOrders-46 TOOL-dFurnishedOrders-48 TOOL-dFurnishedOrders-50 TOOL-dFurnishedOrders-52 TOOL-dFurnishedOrders-53 TOOL-dFurnishedOrders-54 TOOL-dFurnishedOrders-55 TOOL-dFurnishedOrders-56 TOOL-dFurnishedOrders-58 TOOL-dFurnishedOrders-59 TOOL-dFurnishedOrders-60 TOOL-dFurnishedOrders-61 |
| [2026-12-23-prompt-TOOL-dFurnishedOrders-48-landed-arms.md](../prompts/2026-12-23-prompt-TOOL-dFurnishedOrders-48-landed-arms.md) | research | TOOL-dFurnishedOrders-48 |
| [2026-10-27-review-TOOL-dFurnishedOrders-47-spec-audit-round1.md](../reviews/2026-10-27-review-TOOL-dFurnishedOrders-47-spec-audit-round1.md) | spec-audit | TOOL-dFurnishedOrders-47 TOOL-dFurnishedOrders-48 |
| [2026-12-24-review-TOOL-dFurnishedOrders-1-closing-diff-review-round1.md](../reviews/2026-12-24-review-TOOL-dFurnishedOrders-1-closing-diff-review-round1.md) | diff-review | TOOL-dFurnishedOrders-1 TOOL-dFurnishedOrders-2 TOOL-dFurnishedOrders-3 TOOL-dFurnishedOrders-4 TOOL-dFurnishedOrders-5 TOOL-dFurnishedOrders-6 TOOL-dFurnishedOrders-7 TOOL-dFurnishedOrders-8 TOOL-dFurnishedOrders-9 TOOL-dFurnishedOrders-10 TOOL-dFurnishedOrders-11 TOOL-dFurnishedOrders-12 TOOL-dFurnishedOrders-13 TOOL-dFurnishedOrders-14 TOOL-dFurnishedOrders-15 TOOL-dFurnishedOrders-16 TOOL-dFurnishedOrders-17 TOOL-dFurnishedOrders-18 TOOL-dFurnishedOrders-19 TOOL-dFurnishedOrders-20 TOOL-dFurnishedOrders-22 TOOL-dFurnishedOrders-23 TOOL-dFurnishedOrders-24 TOOL-dFurnishedOrders-25 TOOL-dFurnishedOrders-26 TOOL-dFurnishedOrders-27 TOOL-dFurnishedOrders-28 TOOL-dFurnishedOrders-29 TOOL-dFurnishedOrders-30 TOOL-dFurnishedOrders-31 TOOL-dFurnishedOrders-32 TOOL-dFurnishedOrders-33 TOOL-dFurnishedOrders-34 TOOL-dFurnishedOrders-35 TOOL-dFurnishedOrders-36 TOOL-dFurnishedOrders-37 TOOL-dFurnishedOrders-38 TOOL-dFurnishedOrders-39 TOOL-dFurnishedOrders-40 TOOL-dFurnishedOrders-41 TOOL-dFurnishedOrders-42 TOOL-dFurnishedOrders-43 TOOL-dFurnishedOrders-44 TOOL-dFurnishedOrders-45 TOOL-dFurnishedOrders-46 TOOL-dFurnishedOrders-47 TOOL-dFurnishedOrders-48 TOOL-dFurnishedOrders-50 TOOL-dFurnishedOrders-51 TOOL-dFurnishedOrders-52 TOOL-dFurnishedOrders-53 TOOL-dFurnishedOrders-54 TOOL-dFurnishedOrders-55 TOOL-dFurnishedOrders-56 TOOL-dFurnishedOrders-57 TOOL-dFurnishedOrders-58 TOOL-dFurnishedOrders-59 TOOL-dFurnishedOrders-60 TOOL-dFurnishedOrders-61 TOOL-dFurnishedOrders-63 |

<!-- /gen:spec-records -->

## 1. Goal

The spec audit of the round-4 promotions
(`memory/builds/dFurnishedOrders/reviews/2026-10-27-review-TOOL-dFurnishedOrders-43-spec-audit-round1.md`)
confirmed 21 MEDIUM and 11 LOW findings beside its one HIGH. BUILD-METHOD M4 batches the minors, and
they split into two disjoint write sets by M6 (`TOOL-dFurnishedOrders-48` §4 "Why two units").
`TOOL-dFurnishedOrders-48` takes the 26 that land on the govkit step, unit 44's arm, the guard and the
ratchet. This unit takes the other 6. Each report id is named once below and closed by its own scope
item.

| Report item | Report id | Severity | Lands on | Scope item |
|---|---|---|---|---|
| L3 | 6 | LOW | unit 46 §4 Files touched; unit 45 §4 "Why two units" clause 1 | S1 |
| L3 | 27 | LOW | unit 46 §4 Files touched, §7 | S2 |
| L4 | 7 | LOW | unit 46 AC4 | S3 |
| L7 | 16 | LOW | unit 46 S4, AC4 | S4 |
| L7 | 20 | LOW | unit 46 S4, AC4 | S5 |
| L9 | 26 | LOW | unit 46 AC17 | S6 |

## 2. Scope (IN)

Each item is read against `a8c03114cd`, where units 45 and 46 are landed. "Held" means the item stands
there, so the pass owes its observation alone; "Left" names what is still to build. Neither unit's ledger
owes an answer: units 45 and 46 were restated before they were built, and each criterion reads true as its
ledger answers it.

- **S1** — id 6. The disjointness of units 45 and 46, read from what they wrote. Held. The record that
  settles M6 is the pass commits themselves: the paths outside `memory/` touched by every commit carrying the
  `Pass: TOOL-dFurnishedOrders-45` trailer, and the same set for `Pass: TOOL-dFurnishedOrders-46`. The first
  is the step, its suite and `tools/govkit/upgrade_steps.py`; the second holds paths under `tools/lib/`; the
  two share none. The pass owes the observation alone. Observed by AC1.
- **S2** — id 27. Unit 46's recorded write set names its arm's file. Held: unit 46's `dispatch` row in
  `memory/builds/dFurnishedOrders/RUN.md` names `tools/lib/resolve-python.test.sh`, where its §7 places
  AC9's arm, and so does its Files touched. The pass owes the observation alone. Observed by AC2.
- **S3** — id 7. The bound as an expression. Held: unit 46 AC4 spells it as the row's value at `59a8b7ad9f`
  plus `ceil(1.5 * S)`, which parses one way, `S` being the cost of the arms and cases its note prices. No
  reading `R` stands in it, since none was retained (unit 46 §8 F4). The pass owes the observation alone and
  leaves the figure as it stands. Observed by AC3.
- **S4** — id 16. The source that reproduces a reading. Left: the note of the `roles adopter self-test` row
  of `tools/run-gates/selftest-budgets.txt` asks for a new price from the main loop's first reading of the leg
  alone, and does not say where that reading will stand. The pass adds one sentence to the note, naming the
  command that prints it from any directory of any worktree:
  `C=$(git rev-parse --git-common-dir); grep -h '^roles adopter self-test' "$C"/gate-run/*/*.leg "$C"/worktrees/*/gate-run/*/*.leg`,
  and the date on which it printed no row. The seconds are the fourth tab-separated field. Observed by AC4.
- **S5** — id 20. The worst reading, by the file's own rule. Left, in the same sentence: the rule that prices
  the row once a reading is there, `max(60, ceil(1.5 * R))`, with `R` the worst reading that command prints of
  a suite holding the arms the note prices. No `S` is added to it, since that suite runs them. The pass writes
  no figure: no window retains a reading of this leg, and the readings this item once named are gone with
  their windows, taken of a far smaller suite (§8 F2). Observed by AC4.
- **S6** — id 26. The interrupt is placed after a readiness marker. Held: in the case `interrupt` of arm 75 of
  `tools/roles/adopt-roles.test.sh`, the patched `subprocess.Popen.wait` polls until the stub's pid file is
  there, for 45 s at most (PINNED, unit 46's bound), and only then raises `KeyboardInterrupt`. The stub writes
  the file under another name and renames it, so it is never read empty, and the case passes only where the
  file names the live child.
  Left: a stub that never wrote its file fails the case under the words of a wrong pid. The pass makes it say
  `DEAD PROBE: stub never started`, and the landed bound stands. Observed by AC5.

## 3. Non-goals (OUT)

- The HIGH finding of the same report: `TOOL-dFurnishedOrders-47`.
- The other 26 minors: `TOOL-dFurnishedOrders-48`.
- Rewording the spec text of units 45 and 46, or their ledgers. Each item states the built tree's end state.
- Pricing the row from a reading. The main loop takes it at the close, by S5's rule.
- Writing the run-state file. S2 reads unit 46's `dispatch` row, which the main loop's `--dispatch`
  wrote.
- The report's left-shift spec-lint rules: no clause of this build names them.

### Edges

- **consumes-from** `TOOL-dFurnishedOrders-45` — §4 clause 1's write-set record, which S1 re-reads from the pass commits (id 6)
- **consumes-from** `TOOL-dFurnishedOrders-46` — Files touched, the dispatch row, S4's reading and AC4's bound, and AC17's interrupt probe, which S1 to S6 settle (ids 6, 27, 7, 16, 20, 26)
- **hands-off** `TOOL-dFurnishedOrders-51` — S6's patched wait and AC5, whose stub, pid and live read unit 51 S1 to S5 pin (id 24 of the sixth audit)
- **hands-off** `TOOL-dFurnishedOrders-52` — S1, S4 to S6, AC3, AC4 and the roles row's note, which unit 52 S12 to S15, S19 to S21, S24 and S25 settle (ids 8, 26, 22, 9, 4, 5, 11, 15, 16 of the sixth audit)

## 4. Design

### Why this half is disjoint

`TOOL-dFurnishedOrders-48` §4 "Why two units" states the three clauses once. This half writes
`tools/run-gates/selftest-budgets.txt` and `tools/roles/adopt-roles.test.sh`, neither of them a
watched path, and reads the pass commits of units 45 and 46, unit 46's spec and the run-state file's rows.

### How an item closes

The pass builds what reads "Left" in §2 and observes what reads "Held".

### The budget row, after this unit

```
roles adopter self-test  <the figure unit 46 left>
    <the note unit 46 left>
    + A reading is a row that `C=$(git rev-parse --git-common-dir); grep -h '^roles adopter self-test'
      "$C"/gate-run/*/*.leg "$C"/worktrees/*/gate-run/*/*.leg` prints, its seconds the fourth field; on
      <the pass's date> it printed none. At the first one of a suite holding these arms the row is
      max(60, ceil(1.5 * R)), R the worst, with no S added. TOOL-dFurnishedOrders-49
```

The row stays one physical line of four tab-separated fields, the note the last, and the sentence holds no
tab.

### The interrupt probe, after this unit

```
patched Popen.wait(self, timeout=None), its first call:                                      held
    until the pid file exists, or the landed bound is past: sleep 0.05
    the file names self.pid and self is alive -> recorded
    raise KeyboardInterrupt
case interrupt, on a failure:
    the pid file is absent -> "DEAD PROBE: stub never started"                               S6
    else                   -> what was raised, whether the file named the child, whether it ended   held
```

### Inventory

Minted: the printed token `DEAD PROBE: stub never started`. No function, flag or file.

### Migration

None: one budget row's note and one suite arm, neither stored data.

### Rollout

Live at landing, at order 27, beside unit 48 and after units 45 and 46, whose commits S1 reads. The pass
moves no version line; the lander mints what a landing owes.

### Files touched (estimate)

- `tools/run-gates/selftest-budgets.txt`
- `tools/roles/adopt-roles.test.sh`

### Alternatives rejected

- **Read the write sets from the specs' estimates (ids 6, 27).** The pass commits are a stronger record than
  an estimate, and they are there to read.
- **Take any row the command prints as `R` (S5).** A window of another worktree may hold a reading of the
  suite before the arms the note prices, and it would lower the row below their cost.
- **A fixed sleep before the interrupt (S6).** A sleep places no signal, and it is the class the
  report's checklist entry names.

## 5. Production-readiness checklist

- security — none moved: a budget row's note and a test arm.
- perf / scale — S6 adds no wait: the arm's own stub starts, and the bound is the landed one.
- error / empty / loading states — S6 names a stub that never started. S5 says what an empty answer means:
  no price, and the proxy stands.
- observability — S4's and S5's sentence names the command, the date and the rule.
- risks — S1 reads `Pass:` trailers. A pass commit missing its trailer drops out of the set, which
  AC1's non-empty check on each set catches.
- testing — AC1 to AC5 by probes; the arm of §7 at the close.
- migration — none.
- user docs — none: no user-facing step changes.

## 6. Acceptance criteria

- **AC1** — When `python -c` collects `git log --name-only` over the commits whose `Pass:` trailer
  names `TOOL-dFurnishedOrders-45`, and again for `TOOL-dFurnishedOrders-46`, it drops paths under
  `memory/` and intersects the two sets. The intersection is empty, both sets are non-empty, and unit 46's
  set holds a path under `tools/lib/`.
  Red when: the two minors units wrote a shared path while their record called them disjoint. It observes S1,
  held at `a8c03114cd`.
- **AC2** — When `grep -n -E "dispatch · item [0-9a-f]+ TOOL-dFurnishedOrders-46 · reason "
  memory/builds/dFurnishedOrders/RUN.md` runs, some row it prints names the resolver's suite file, the
  `.test.sh` sibling of `tools/lib/resolve-python.sh` that unit 46 §7 places AC9's arm in. The
  observation reads the recorded row and runs no suite.
  Red when: unit 46's recorded write set omits the file its own §7 arm edits. It observes S2, held at
  `a8c03114cd`.
- **AC3** — When `python -c` reads the `^roles adopter self-test` row of
  `tools/run-gates/selftest-budgets.txt` at `59a8b7ad9f` by `git show` and on the tree, and the `S = <n>s` of
  the note `TOOL-dFurnishedOrders-46` wrote, the row's budget is the first one plus `ceil(1.5 * n)`; and `git
  grep -n -F "ceil(1.5 * S)"` over unit 46's spec prints its AC4 line.
  Red when: the bound is written as prose that parses two ways, or this pass moves the figure with no reading.
  It observes S3, held at `a8c03114cd`.
  figure: `S` and both budgets are DERIVED from the rows read.
- **AC4** — When S4's command runs from the repository root and again from the main checkout, it prints the
  same lines, none of them a reading of a suite holding the arms the row's note prices; and with `govkit
  selfcheck` in place of the leg's name it prints rows, so an empty answer is a real one. The `^roles adopter
  self-test` row of `tools/run-gates/selftest-budgets.txt` holds the budget it has at `a8c03114cd`, and its
  note holds that command, the date of the pass and `max(60, ceil(1.5 * R))`.
  Red when: the note asks for a reading and names no source for it, as at `a8c03114cd`, or a figure is written
  from a source that holds none.
  figure: no reading is PINNED; `R` is DERIVED by the main loop at the first one.
- **AC5** — When `python -c` runs the body of the case `interrupt` over the canonical `run_bounded` with a
  stub that writes its pid and sleeps 60 s, `KeyboardInterrupt` reaches the caller after the pid file names
  the live child, and the child has ended within 15 s. With a stub that exits before writing, the case fails
  and prints `DEAD PROBE: stub never started`.
  Red when: a stub that never reached its write passes as a killed child, or fails under another name, as at
  `a8c03114cd`. The first half observes what S6 holds.
  fixture: two stub scripts and a pid file under `%TEMP%`.
  cost: the second half waits out the bound S6 names, under a minute.

## 7. Gates

`roles adopter self-test` · `every held leg is budgeted, every budget row resolves` · `leg ceilings clear their evidenced maximum` · `lexicon naming predicates` · `memory hygiene` · `spec tokens (a spec's own names resolve)`

New arm: tools/roles/adopt-roles.test.sh · covers AC5 · no new check: the case `interrupt` of arm 75 names a stub that never started, staged by a stub that exits before writing its pid, after deleting `tools/roles/__pycache__` and running Python with `-B` · none

## 8. Open questions

- **F1 — How many units do the minors take?** RESOLVED (agent, 2026-10-27, delegated): two, by
  `TOOL-dFurnishedOrders-48` §8 F1, rung 1, BUILD-METHOD M4's two-unit clause. widens: none ·
  relaxes: none
- **F2 — What prices the roles suite (S5)?** Options: (a) 59.737 s, the worst reading retained on
  2026-10-27, plus the arms added since, picked that day; (b) 51.124 s, the figure unit 46 S4 then pinned; (c)
  unit 46's proxy as it stands, with the note naming where a reading will stand and the rule it is priced by.
  (a) and (b) are readings of a far smaller suite, and no window holds either now; each would undo unit 46 F4.
  RESOLVED (agent, 2026-12-23, delegated): (c), rung 3, the survivor that yields to that fork. options: (c) >
  (a) > (b) · pick: (c) · admitted-by: principle.p18. widens: none · relaxes: none
- **F3 — Which binding line does a unit the spec audit promoted carry?** RESOLVED (agent,
  2026-10-27, delegated): `**Derived:**` naming `PLAY-dClosedLoop-2`, rung 3, the precedent
  `TOOL-dBoundRoles-39` §8 F1 records. widens: none · relaxes: none
- **F4 — How does this unit meet the units it lands on?** Units 45 and 46 are built. RESOLVED (agent,
  2026-10-27, delegated): each item is re-grounded on them and records what a landed unit already closed,
  rung 1, the brief's rule, as §2 does over `a8c03114cd`. widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-27 · initial draft, the spec audit of the round-4 promotions' roles-suite, budget and
  write-set minors batched: 6 LOW.
- rev-2 · 2026-10-27 · §3 · the Edges block gains the **hands-off** bullets mirroring TOOL-dFurnishedOrders-51, TOOL-dFurnishedOrders-52, promoted from the spec audit of the round-5 promotions (`memory/builds/dFurnishedOrders/reviews/2026-10-27-review-TOOL-dFurnishedOrders-47-spec-audit-round1.md`); nothing else moved.
- rev-3 · 2026-12-23 · title, §2 to §8, §10 · re-grounded on units 45 and 46 at `a8c03114cd`: S1 to S3 read held and no ledger owes an answer; S4 and S5 owe one sentence of the budget note, the command that prints a reading and the rule it is priced by, and no figure; S6 owes the name of a stub that never started, over the landed wait; a pass moves no version line, so the kit-epoch leg leaves the leg line; F2 is resolved again; by the brief 2026-12-23-prompt-TOOL-dFurnishedOrders-48-landed-arms.

## 10. Reuse audit

The seams extended, each read at `a8c03114cd`:

- The calibration rule in the header of `tools/run-gates/selftest-budgets.txt` and the retained `gate-run`
  windows it names, for S4 and S5, with the note unit 46 S4 wrote.
- The `Pass:` trailer that joins a pass commit to its unit (BUILD-METHOD M6), for S1.
- The `dispatch` rows the unattended driver's `--dispatch` records, for S2.
- The case `interrupt` of arm 75 in `tools/roles/adopt-roles.test.sh`, for S6.

No existing seam derives a budget from a reading: the budgets file's own header rule is the seam, and nothing
beyond `git log` fits a write-set compare over pass commits. The recall probe, run again 2026-12-23, returned
KICK-dKeptSession-81, TOOL-aWokenSentinel-19 and -21, TOOL-aShelvedLeg-1 and -2 and TOOL-dWitnessedBar-42. Each
prices a budget or ceiling from retained readings or asks for one, and none disagrees with the file's rule.

Recall terms used: `python tools/memory-recall/query.py "how is a held suite's budget calibrated from
retained gate-run readings" --terms "selftest-budgets worst reading gate-run windows worktree x1.5
floor roles adopter self-test pid readiness"`
