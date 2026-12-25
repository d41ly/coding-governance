# TOOL-dPlumbTally-1 — the pass-time spawn-idiom scan measures a touched file as the bar's own run of that row does

**Status:** WONTDO · rev-2 · 2026-12-25 · node d · Tier-2 · base 1142b3cb · streams tooling · order 1 · superseded by TOOL-aLeashedReaper-2 (the pass scan runs over the bar's own files)

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-24-build-TOOL-dPlumbTally-1-acceptance-ledger.md](../build/2026-12-24-build-TOOL-dPlumbTally-1-acceptance-ledger.md) | journal | — |
| [2026-12-24-build-TOOL-dPlumbTally-1-widen-1.md](../build/2026-12-24-build-TOOL-dPlumbTally-1-widen-1.md) | widen | — |
| [2026-12-24-prompt-TOOL-dPlumbTally-1-brief.md](../prompts/2026-12-24-prompt-TOOL-dPlumbTally-1-brief.md) | research | TOOL-dPlumbTally-2 |

<!-- /gen:spec-records -->

## 1. Goal

A spawn-idiom finding printed at a pass carries the figure the bar measures for that row, so its
remedy is safe to follow. Today `tools/run-gates/pass_shell.py` narrows the scan to the touched
files, the scan then loads no library they source, and a right registry row reads as one to lower.

## 2. Scope (IN)

- **S1** — `run_scan` of `tools/run-gates/pass_shell.py` takes a spawn-idiom verdict only from a run
  of the row's own argv, with no path appended, and keeps the findings on touched files as it does
  today. §4 "The run" states the order of runs. Observed by AC1, AC2 and AC3.
- **S2** — The `none` verdict keeps its meaning: where the touched paths hold no shell source the row
  grades, the scan prints its NOTE and never reads clean. Observed by AC4.
- **S3** — The module's docstring says how the spawn-idiom row runs, in its step 3, and names under
  WHAT IT DOES NOT CHECK the case §4 "What it does not check" adds. Observed by AC5.
- **S4** — Three documents say the same: the header comment of `tools/run-gates/pass-legs.sh`, the
  section "The shell scans" of `tools/run-gates/README.md`, and `help/pass-legs.md`. Observed by AC5.
- **S5** — Arm 14h2 of `tools/run-gates/run-gates.test.sh` gains the sub-case §4 "The arm" states,
  its skip counts the five new assertions, and `FLOOR_ASSERTIONS` rises by five with its comment
  line. The floor and the skip are observed by AC6. The arm itself is NOT OBSERVED by a criterion:
  it is a suite arm, which the main loop observes red and then green at the close.
- **S6** — The `shell-role` row of `tools/run-gates/run-gates.test.sh` is set to its measured count
  through `ratchet.py widen`, in the unit's commit. The growth is S5's and is named here, so it owes
  the widen record and no deviation record. Observed by AC7.

## 3. Non-goals (OUT)

- No edit under `tools/gate-lint/`: the scanner's classes, population and library resolution stay.
- No change to the shell-role scan, which counts one file at a time and needs no other file.
- No count in `memory/project/spawn-idiom-sites.txt` moves. The three rows the pass misjudges are right.
- No new finding for an untouched file. A touched library that moves the count of an untouched file
  sourcing it is still the bar's to report.
- No change to the exits, the record's words, the remedy lines or `tools/gate-legs.json`.
- No kit version constant moves: the lander mints each kit's bump (`tools/push-main.sh@69a6185a:31`).

### Edges

none

## 4. Design

### What the code does today

`run_scan` builds a list of runs, `tries`, whose first entry is the touched paths
(`tools/run-gates/pass_shell.py@de990b54:120`). A second entry, the row's own argv alone, is added
only where a touched path ends `.test.sh`, and runs only where the first graded nothing
(`tools/run-gates/pass_shell.py@de990b54:121`).

`scan_spawn_tree` resolves each sourced library among the texts it read, which are the product files
under the pathspecs plus the tracked suites (`tools/gate-lint/sh_hygiene.py#scan_spawn_tree`). A
library outside the pathspecs is not among them. Its functions are then unknown, and a `$(f …)` that
calls one is no `pure-fn-subst` site. The error runs both ways:

| The file at the pass | What today's scan says | What the bar says |
|---|---|---|
| at its row, one site calling a library function | the count fell, or the site is gone: lower or delete the row | at its row |
| one site past its row, one site calling a library function | nothing: the two cancel | grown past its row |

Over `--base e0f261ed` at `1142b3cb` the module prints the first error three times, PINNED
2026-12-24: `tools/run-gates/run-gates.sh` 7 against a row of 8, `tools/unattended/unattended.sh` 41
against 42, and `tools/unattended/check-unattended.sh` with no site against its row. A fixture
repository showed the second: with a row of 2, one site calling a library function and two calling the
file's own, today's module exits 0 and a scratch copy with §4 "The run" reports 3 against 2.

### The run

For `--shell-role`, `tries` stays the one run over the touched paths. For `--spawn-idioms` it is one
of two lists:

| Touched paths | Runs, in order |
|---|---|
| none ends `.test.sh` | the row over the touched paths, then the row's own argv alone |
| one or more end `.test.sh` | the row's own argv alone |

The loop goes on to the next run only after an exit of 0 or 1, and the last run made gives the
verdict. That verdict reads as today: exit 2 with `graded NOTHING` is `none` and its NOTE, any other
exit outside 0 and 1 is `refused`, and the rest goes to the filter.

The narrowed run answers one question, whether the row grades a touched path at all. Its findings
are never printed. A run that graded nothing stops the loop, so a pass that touched only a dotless
text file still reads `none`. A touched suite needs no such question, since the scan always adds the
tracked suites to its population.

The bar's run and the pass's then share one argv over one working tree, so their figures agree by
construction. Nothing in the module resolves a library.

### What it does not check

The docstring's list gains one case: a touched library whose function turned pure, or stopped being
pure, moves the count of each untouched file that sources it. That finding names the untouched file,
so the filter leaves it to the bar.

### The arm

The sub-case follows 14h2's spawn-idiom suite case, while the manifest still holds the spawn-idiom
row alone. It adds `fx/lib.sh`, whose one function `pure` runs only `printf`; `fx/use.sh`, which
sources it and holds one `$(pure a)`; and a row of 1 for `fx/use.sh` and `pure-fn-subst` in the
fixture's registry. Every `$(` it writes is spelled `\044(` in the suite, so the suite's own
spawn-idiom rows do not move. Three commits follow, each with one adapter run:

| Commit | Assertions |
|---|---|
| `fx/use.sh` gains a line and no site | no `FINDING shell` line; exit 0 |
| `fx/use.sh` gains a second `$(pure b)` | the finding holds `declares 1 site(s)` and `the scan measures 2`; exit 1 with the record's `shell` reading `red` |
| `fx/NOTES`, a dotless file of plain words, is added | the NOTE `no shell source among the touched paths` |

The first commit must leave `fx/lib.sh` untouched, or the narrowed scan loads it and the case passes
on today's module. The second case is the first's liveness: the same manifest and registry do red.
The arm's closing clean-up takes the three new fixture files with the rest.

### Inventory

The unit mints no function, key or file name outside its test fixture.

### Files touched (estimate)

- `tools/run-gates/pass_shell.py`
- `tools/run-gates/pass-legs.sh`, comment lines alone, so its `shell-role` count holds
- `tools/run-gates/run-gates.test.sh`
- `tools/run-gates/README.md`
- `help/pass-legs.md`
- `memory/project/shell-role.txt`, the suite's row, through the widen door
- under the build's `build/` folder, the widen record and the unit's acceptance ledger (new)
- `memory/builds/dPlumbTally/spec/2026-12-24-spec-TOOL-dPlumbTally-1.md`

The commit also carries what the index generator renders: the generated regions of the build's
README and of this spec, `memory/LIVE.md`, and the month's ledger.

### Alternatives rejected

- One run of the row's own argv for every pass. It is one process cheaper, but a touched file the
  row does not grade would then read `clean`, an empty population read as coverage. A scratch copy
  run on AC4's dotless file lost the NOTE.
- Appending the libraries a touched file sources. The module would need its own copy of the
  scanner's resolution, which also depends on a base name being unique in the whole population.
- Printing that the pass cannot judge a `pure-fn-subst` row. It is honest, but growth in that class
  would then wait for the bar, which is what the scan was added to end.
- Loading out-of-scope libraries inside `scan_spawn_tree`. It edits the scanner, a non-goal.

## 5. Production-readiness checklist

- security — N/A: no new write path, input or surface; the runs read tracked files as today.
- perf / scale — a pass that touches a product shell file pays one more scan of the whole
  population. The leg's recorded cost is 3.0 s, PINNED 2026-11-13 in
  `tools/run-gates/pass-leg-evidence.txt`. The run sits outside the timed runner call, so it moves
  no pass budget.
- error / empty / loading states — a timeout or a refusal in either run is `refused` as today, and
  graded nothing is `none`.
- observability — a kept finding prints the figure the bar will print.
- risks — each run has the row's own ceiling, so the worst case is two ceilings and not one. A
  reader of the narrowed run's findings would bring the defect back, which AC2 would show.
- testing — the probes of §6 and the arm of §7.
- migration — none.
- user docs — `help/pass-legs.md`, which today says both scans run over the touched files alone.

## 6. Acceptance criteria

`F` is a fixture repository at a short path under `%TEMP%`. It holds the kit's `pass_shell.py` with
the siblings it imports, the scanner with its two siblings, a leg manifest whose one row is the
spawn-idiom row over `fx/spawn-sites.txt`, and the files §4 "The arm" names. `P` is
`python tools/run-gates/pass_shell.py --base HEAD~1`, run inside it after each commit.

- **AC1** — When `python tools/run-gates/pass_shell.py --base e0f261ed` runs at the repository root,
  no `FINDING shell` line of the spawn-idiom row names any of the three files §4 "What the code does
  today" lists: the kit's runner, the unattended driver and its checker. On the base's module it prints
  one for each and exits 1, observed first.
  Red when: the verdict is taken from the run over the touched paths.
- **AC2** — When a commit in `F` adds a line and no site to its use.sh, `P` prints no
  `FINDING shell` line and exits 0. The base's module prints `the scan no longer finds it` and exits
  1 there, observed first.
  Red when: the fixture's lib.sh, which the commit did not touch, is not loaded.
  fixture: `F` is built by the pass; the tree holds none.
- **AC3** — When the next commit in `F` adds a second `$(pure b)` to its use.sh, `P` prints one
  finding holding `declares 1 site(s)` and `the scan measures 2`, then the `ratchet.py widen` remedy,
  and exits 1.
  Red when: a finding on a touched file is lost with the narrowed run's.
  figure: PINNED by the fixture.
- **AC4** — When a commit in `F` adds only NOTES, a dotless file of plain words, `P` prints the
  NOTE `no shell source among the touched paths` and exits 0. When a commit adds only a `.test.sh`
  holding a forking `printf` substitution, `P` prints a finding on that suite and exits 1.
  Red when: a touched path the row does not grade reads clean, or a suite alone reads as no source.
- **AC5** — When the step 3 text of `pass_shell.py`, the header of `pass-legs.sh`, "The shell scans"
  of the kit's README and `help/pass-legs.md` are read with `git grep -n -i "spawn"`, each says the
  spawn-idiom row is measured over the bar's own population and its findings kept for touched files.
  None says that scan runs over only the touched files.
  Red when: one of the four still describes the narrowed scan as the verdict.
- **AC6** — When the kit's canary suite is read with `git diff 1142b3cb` after the unit's commit, the
  sub-case adds five `check_pl_value` calls, the skip's `n=$((n+22))` reads `n=$((n+27))`,
  and `FLOOR_ASSERTIONS` is five above its base value of 630 with a comment line naming this unit.
  Red when: the floor or the skip is left below the arm it guards.
  figure: PINNED at `1142b3cb`; where another build moved the floor first, five above what it left.
- **AC7** — When `python tools/run-gates/pass_shell.py --base HEAD~1` runs at the repository root
  after the unit's commit, it prints no `FINDING shell` line on the canary suite or on
  `tools/run-gates/pass-legs.sh`.
  Red when: the suite's `shell-role` row is left at its old count, or the arm adds a spawn idiom.

## 7. Gates

`shell hygiene (a fork spent on builtin work)` · `portability (shell lines only shrink)` · `run-gates canary` · `docs` · `recall floor` · `recall floor arms` · `govkit selftest`

New arm: tools/run-gates/run-gates.test.sh · covers AC2 AC3 AC4 · the 14h2 sub-case, its first two assertions seen red with the base's `pass_shell.py` in the fixture kit, and its NOTE seen red with the narrowed run taken out of `tries` · `FLOOR_ASSERTIONS` 630 to 635

The run-gates canary is a held slow suite. It runs only on the owner's typed `slow suites:` line, and is
reported owed. The arm is observed alone, by a probe built from the suite's own setup.

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-24 · initial draft.
- rev-2 · 2026-12-25 · S1 to S5 · built on its branch at 3382bab8 and not landed: TOOL-aLeashedReaper-2 reached main first with the same count, so the combined landing kept main's scan and dropped this unit's.

## 10. Reuse audit

This unit extends `tools/run-gates/pass_shell.py#run_scan`: its `tries` list already holds the run
over the bar's own population, and its filter already keeps the findings on touched files. For
resolving a file's sourced libraries inside this kit no existing seam fits: `git grep SOURCED -- tools`
finds two readers, one in the scanner and one in `tools/policy/check_policy.py`, and neither belongs
to a module this kit may import. No reuse scout has run for this unit.

The recall query returned TOOL-dEarlyRed-1, whose deviation 6 added the second run for a suite-only
pass, and TOOL-dEarlyRed-13, which chose the remedy by the finding's kind. Neither record mentions a
library the narrowed scan does not load. No open ask over the module concerns its population.

Recall terms used: `pass_shell spawn-idioms registry pathspec library sourced pure-fn-subst touched
narrowed population filter remedy`.
