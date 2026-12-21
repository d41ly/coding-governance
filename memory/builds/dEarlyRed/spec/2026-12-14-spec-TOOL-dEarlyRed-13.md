# TOOL-dEarlyRed-13 — every attribution-cache and pass-shell verdict armed, a scan crash reads refused, and a shrink is told to lower its row

**Status:** CLOSED · rev-2 · 2026-12-19 · node d · Tier-2 · base 79b244c0 · streams tooling

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-14-build-TOOL-dEarlyRed-13-1-acceptance-ledger.md](../build/2026-12-14-build-TOOL-dEarlyRed-13-1-acceptance-ledger.md) | log | — |
| [2026-12-14-build-TOOL-dEarlyRed-13-deviation-19.md](../build/2026-12-14-build-TOOL-dEarlyRed-13-deviation-19.md) | deviation | — |
| [2026-12-14-build-TOOL-dEarlyRed-13-deviation-20.md](../build/2026-12-14-build-TOOL-dEarlyRed-13-deviation-20.md) | deviation | — |
| [2026-12-14-build-TOOL-dEarlyRed-13-deviation-21.md](../build/2026-12-14-build-TOOL-dEarlyRed-13-deviation-21.md) | deviation | — |
| [2026-12-14-build-TOOL-dEarlyRed-13-widen-11.md](../build/2026-12-14-build-TOOL-dEarlyRed-13-widen-11.md) | widen | — |
| [2026-12-19-build-TOOL-dEarlyRed-1-agent-ledger.md](../build/2026-12-19-build-TOOL-dEarlyRed-1-agent-ledger.md) | log | TOOL-dEarlyRed-1 TOOL-dEarlyRed-2 TOOL-dEarlyRed-3 TOOL-dEarlyRed-4 TOOL-dEarlyRed-5 TOOL-dEarlyRed-6 TOOL-dEarlyRed-7 TOOL-dEarlyRed-8 TOOL-dEarlyRed-9 TOOL-dEarlyRed-10 TOOL-dEarlyRed-12 |
| [2026-12-20-build-TOOL-dEarlyRed-1-runlog-915d49c9.md](../build/2026-12-20-build-TOOL-dEarlyRed-1-runlog-915d49c9.md) | log | TOOL-dEarlyRed-1 TOOL-dEarlyRed-2 TOOL-dEarlyRed-3 TOOL-dEarlyRed-4 TOOL-dEarlyRed-5 TOOL-dEarlyRed-6 TOOL-dEarlyRed-7 TOOL-dEarlyRed-8 TOOL-dEarlyRed-9 TOOL-dEarlyRed-10 TOOL-dEarlyRed-12 |
| [2026-12-14-prompt-TOOL-dEarlyRed-12-spec-brief.md](../prompts/2026-12-14-prompt-TOOL-dEarlyRed-12-spec-brief.md) | research | TOOL-dEarlyRed-12 |
| [2026-12-19-prompt-TOOL-dEarlyRed-9-2-spec-writer.md](../prompts/2026-12-19-prompt-TOOL-dEarlyRed-9-2-spec-writer.md) | log | TOOL-dEarlyRed-9 TOOL-dEarlyRed-10 TOOL-dEarlyRed-12 |
| [2026-12-19-prompt-TOOL-dEarlyRed-9-fold.md](../prompts/2026-12-19-prompt-TOOL-dEarlyRed-9-fold.md) | research | TOOL-dEarlyRed-9 TOOL-dEarlyRed-10 TOOL-dEarlyRed-12 |

<!-- /gen:spec-records -->

## 1. Goal

The closing review converged with ten mediums and lows on the run-gates side, and every one is a
branch no committed arm can turn red or a verdict word that misreports. The attribution cache's
binding, staleness guards and cached branches were each seen only by a one-time probe; pass_shell.py
shares exit 1 between a red scan and a Python crash, tells a shrink to widen its row, and has no arm
for its spawn-idiom mode, its `none` verdict or any refusal; a layout-dependent skip of arm 14h2
counts toward the floor; and unit 5's AC6 anchor sits outside the function it grades. This unit arms
each, moves the verdict codes off 1, catches a crash into one refused finding, picks the remedy by
finding kind, and moves AC6's anchor. It closes round 1's M1, M4 to M8, L1 and L2, and round 2's M1
and M2.

## 2. Scope (IN)

- **S1** — Round 1's L1. `pass_shell.py --verdict-exit` spells clean 10, red 11, refused 12, unarmed
  13 and none 14, and its plain exits stay 0, 1 and 2. A failed import of its two siblings and any
  exception escaping `main` print one `pass-legs: FINDING shell refused: <exception>` line and exit as
  refused. Observed by AC1 and AC2.
- **S2** — Round 1's L1. `pass-legs.sh` maps 10, 11, 13 and 14 to their words and every other code, 1
  included, to `refused`. Observed by AC3.
- **S3** — Round 1's L2. `derive_remedy` picks the remedy line by finding kind: a shrink or a gone site
  gets the lower remedy, and only growth or an undeclared site gets the widen remedy, as §4 "The
  remedy" states. Observed by AC4.
- **S4** — Round 1's M6. A deviation record of TOOL-dEarlyRed-5 moves AC6's anchor to the
  `add_attr_worktree` call inside `derive_attribution`, bounded by that function's closing brace, and
  unit 5's ledger AC6 line is re-observed against it. Observed by AC5.
- **S5** — Round 1's M4 and round 2's M1. Arm 7d of `tools/run-gates/run-gates.test.sh` drives
  `attr_cache.py` directly, with no bar, over a fake common dir: one positive control, each refusal
  of `check_entry_bound` and `read_entry` staged alone and restored, the key's two inputs, a truncated
  entry and the 30-day prune, as §4 "Arm 7d" lists. Observed by AC6 and AC7.
- **S6** — Round 1's M1, M4 and M5 and round 2's M2. Arm 7c gains six cases built with
  `build_cache_fixture`, as §4 "The 7c cases" lists. Observed by AC8.
- **S7** — Round 1's M7, L1 and L2. Arm 14h2 gains a sub-case for each untested verdict of the pass's
  shell scan, as §4 "The 14h2 cases" lists. Observed by AC9.
- **S8** — Round 1's M8. Arm 14h2's skip fails the suite where the repository tracks the gate-lint
  kit's scanner and `resolve_kit_dir` still cannot find it. Observed by AC10.
- **S9** — Docs: `help/pass-legs.md` gives the shrink remedy beside the widen one and says a crash
  reads `refused`, and `tools/run-gates/README.md` gives the codes 10 to 14. Observed by AC11.
- **S10** — `memory/map/generated/symbols.json` is re-rendered for `derive_remedy`. Observed by AC11.
- **S11** — The shell-role row of `tools/run-gates/run-gates.test.sh`, and of
  `tools/run-gates/pass-legs.sh` where its count moves, and any spawn-idiom row the edit moves, are
  set to their measured counts through `ratchet.py widen` in the unit's pass. The growth is named
  here, so it owes widen records and no deviation record. Observed by AC12.
- **S12** — `FLOOR_ASSERTIONS` of `tools/run-gates/run-gates.test.sh` rises by the static count of
  the assertions S5 to S8 add, with its comment line. Observed by AC13.

## 3. Non-goals (OUT)

- No change to `tools/run-gates/attr_cache.py` or `tools/run-gates/run-gates.sh`. Every item here arms
  code that is correct at `79b244c0`, so the cache module and the runner keep their bytes, and the
  kickoff manifest's watched runner needs no re-stamp.
- No `--selftest` mode in `attr_cache.py`. Arm 7d drives the module's own two verbs from the canary,
  which needs no new surface in a copy-installed module.
- No extension of the `harness arms (fail branches armed or pinned)` reading, the left-shift rounds 1
  and 2 both name for later. It is another kit's leg, and each class it would read is already filed
  under `memory/gotchas/`.
- No edit to the gotcha classes `refusal-branch-with-no-arm`, `observed-by-claim-no-arm-discharges` or
  `a-helper-extraction-blinds-a-per-function-rule`; each exists at `79b244c0`.
- No change to which verdict exits 1 from `pass-legs.sh`: red and refused still do.
- No kit version constant moves: the lander mints each kit's bump.

### Edges

- **hands-off** external — the fold of S4's deviation record into TOOL-dEarlyRed-5's spec, which a
  `FOLD:` task rewrites; this unit authors only the record and the ledger line, and the commit hook
  re-renders that spec's record table.

## 4. Design

### What the code does today

`pass_shell.py` imports `pass_legs` and `resolve_prefix_token` from `precommit` at module level
(`tools/run-gates/pass_shell.py@83a1c29b:48`) and catches only `OSError` and `TimeoutExpired`. Its
`VERDICT_CODES` spell clean 0, red 1, refused 2, unarmed 3 and none 4
(`tools/run-gates/pass_shell.py@83a1c29b:63`), so a traceback's exit 1 reads red, which
`pass-legs.sh` records as `shell red` (`tools/run-gates/pass-legs.sh@8ae614de:388`). `run_scan`
appends the one `REMEDY` line, the widen door, after every kept finding
(`tools/run-gates/pass_shell.py@83a1c29b:141`), though the scanner keeps a `count fell` finding that
says to lower the row (`tools/gate-lint/sh_hygiene.py@fadd0860:1525`).

Arm 7c builds three cases through `build_cache_fixture`
(`tools/run-gates/run-gates.test.sh#build_cache_fixture`): a cached INHERITED, a silent red at both
ends, and an entry whose run records were removed. None reaches the cached `ok` branch, the cached
MIXED counts, the L-side KF14 guard, a cache-answered age probe, a dirty tree at A, or two exits with
one output (`tools/run-gates/run-gates.sh#derive_attribution`). No suite names `check_entry_bound`'s
field comparisons, the key's inputs, `parse_entry` or `remove_aged`
(`tools/run-gates/attr_cache.py#check_entry_bound`). Arm 14h2 stages only the shell-role growth plant
and the module-absent control, and its else branch prints `canary: 14h2 SKIPPED` and adds eight to
the count without setting `fail` (`tools/run-gates/run-gates.test.sh@319cbaef:4884`).

`derive_attribution` opens at `tools/run-gates/run-gates.sh@af5c2183:5388` and closes at `:5549`.
Its one `attr_cache.py read` sits at `:5431` and its `add_attr_worktree` call at `:5483`. The only
`add_scratch_worktree` line sits inside `add_attr_worktree`, outside the function, so unit 5's AC6
bound measures nothing inside `derive_attribution`.

### The exits

`VERDICT_CODES` becomes clean 10, red 11, refused 12, unarmed 13 and none 14. The two sibling imports
sit in one `try` whose `except Exception` keeps the exception in a module constant. `main` prints
that exception as one `pass-legs: FINDING shell refused:` line and returns refused when it is set,
and wraps the rest of its body in one `try` whose `except Exception` does the same for an exception
escaping it. `pass-legs.sh` reads `10) clean`, `11) red`, `13) unarmed`, `14) none` and `*) refused`.

### The remedy

`derive_remedy(finding, population)` returns one `pass-legs: remedy:` line for one kept finding. It
returns the lower remedy, "lower or delete the row in this commit, as the finding says; a shrink owes
no raise and no deviation record", which carries no `widen`, when the finding holds `count fell`,
`the file is gone` or `no longer finds`, or reads `declares <W> site(s) at` and `the scan measures <H>` with H below W. Every
other finding, growth and an undeclared site, keeps today's widen text naming the population's widen
door. `run_scan` calls it in place of the one `REMEDY` line.

### Arm 7d

Arm 7d runs `attr_cache.py` from the suite with no bar, over a scratch git repository holding a
tracked the fixture's fx/x.sh and a fake common dir laid out as spec 9's §6 lays it out: a run record
`gate-run/r1/` with a `header`, a leg row `0.leg`, an output copy `0.out`, and a legs file naming
the fixture's fx/x.sh. It writes one entry with `write`, then asserts `read` with `--row` and `--argv` exits 0
as the positive control. Each case below is staged alone, asserts `read` exits 1 printing nothing,
and is restored, after which the control is asserted again:

| Case | Refusal it reaches |
|---|---|
| the entry's `run` set to `../gate-run/r1` | `RUN_ID_RE` |
| the entry's `index` set to `x` | `INDEX_RE` |
| the header's `head` set to forty `b`s | the header's head |
| the header's `tree_clean` set to `no` | the header's clean tree |
| the header's `worktree` set to another path | the header's root |
| the leg row's status set to `ok` | the leg row's status |
| the leg row's rc set to `2` | the leg row's rc |
| a byte appended to the record's `0.out` | the record copy's digest |
| a byte appended to the cached `.out` | the cached copy's digest |
| the `index` and `digest` lines stripped | the version-1 shape in `parse_entry` |
| the entry cut to its first line | a truncated entry in `parse_entry` |
| `--row` given another row hash | the key's row-hash input |
| the fixture's fx/x.sh given one more line | the key's entry-blob input |

Two more assertions: the run record moved to `worktrees/w/gate-run/r1` still hits; and a sha
directory backdated 31 days, with the `pruned` stamp removed, is gone after a `write` for another
sha.

### The 7c cases

Each is a `build_cache_fixture` case with its own leg script, asserting the leg's `GATE attr` line
through `check_attr_line` and the presence or absence of an `R worktree` line:

| Case | Leg at A, the plain bar | Leg at B, attributed against A | Expected |
|---|---|---|---|
| two exits | prints `bad`, exits 2 | prints `bad`, exits 1 | `INHERITED`, no R worktree |
| cached ok | exits 0 | prints `bad`, exits 1 | `OWN · green at R, cached from run`, no R worktree |
| cached MIXED | prints `x` and `y`, exits 1 | prints `x` and `z`, exits 1 | `MIXED · inherited 1 · own 1` and `from R's cached run` |
| L silent | prints `bad`, exits 1 | exits 1 silently | `DEAD PROBE · L's output normalises to nothing`, no R worktree |
| dirty at A | as the first 7c case, with a tracked file edited and uncommitted before the bar | the same | no ` · 1 from the cache` suffix, an R worktree |
| cached age | the age fixture's red leg, the plain bar run at R | `GATE_INHERITED_RED_MAX_AGE=10` | `INHERITED` with an `age` field, exactly one R worktree |

A leg answers differently at A and at B through a tracked data file B's commit changes, never
through its script, so the key stays the same. The cached-age case copies `attr_cache.py` into the
age fixture and runs its plain bar at R before L's commit.

### The 14h2 cases

Inside 14h2's armed branch, each with `run_pl_legs` and `check_pl_value`:

| Case | Expected |
|---|---|
| a `--spawn-idioms` row and a fixture registry, and one commit touching only a `.test.sh` holding a forking `printf` substitution | a `FINDING shell:` line, `shell` reads `red` |
| one commit touching only a non-shell file | the `no shell file touched` NOTE, `shell` reads `none`, exit 0 |
| the shell-role row's ledger path names no file | one `FINDING shell refused:` line, `shell` reads `refused`, exit 1 |
| the manifest pass_shell.py reads made unparsable | the same three |
| the shell-role row's `ceiling` 1 over a scanner stub that sleeps 5 s (PINNED by the fixture) | the same three |
| `precommit.py` absent from the fixture kit | the same three, and no `shell red` |
| a touched shell file shrunk below its row | a `count fell` finding, and no `widen` text after it |

The unresolvable `--base` refusal is reached only past `pass-legs.sh`'s own base check, so it is
AC1's direct run of the module rather than a 14h2 case.

### The skip

14h2's else branch first asks `git -C "$ROOT" ls-files --error-unmatch --` the scanner's path, the
gate-lint kit beside this kit's directory. Where that succeeds, it prints
`canary: 14h2 FAILED — the gate-lint kit is tracked here and resolve_kit_dir did not find it` and
sets `fail=1`; only where it fails does the announced, counted skip stand.

### Inventory

| Identifier | Kind | Where |
|---|---|---|
| `derive_remedy` | function: the remedy line by finding kind | `tools/run-gates/pass_shell.py` |
| `IMPORT_FAILURE` | constant: the sibling import's exception, or None | `tools/run-gates/pass_shell.py` |

### Files touched (estimate)

- `tools/run-gates/pass_shell.py`
- `tools/run-gates/pass-legs.sh`
- `tools/run-gates/run-gates.test.sh`
- `tools/run-gates/README.md`
- `help/pass-legs.md`
- `memory/map/generated/symbols.json`
- `memory/project/shell-role.txt`, the suite's row and the adapter's where it moves, through the widen door
- `memory/project/spawn-idiom-sites.txt`, only where the edit moves a row, through the widen door
- `memory/builds/dEarlyRed/build/2026-12-14-build-TOOL-dEarlyRed-5-1-acceptance-ledger.md`, its AC6 line
- `memory/builds/dEarlyRed/build/` one TOOL-dEarlyRed-5 deviation record through `gov_record.py new deviation`, and widen records numbered build-wide from widen-11 (new)
- `memory/builds/dEarlyRed/build/2026-12-14-build-TOOL-dEarlyRed-13-1-acceptance-ledger.md` (new)
- `memory/builds/dEarlyRed/spec/2026-12-14-spec-TOOL-dEarlyRed-13.md`

The pass commit also carries what the pre-commit hook re-renders and stages, each a generated region
and no authored line: the `gen:build-units` and route regions of `memory/builds/dEarlyRed/README.md`,
and the `gen:spec-records` blocks of this spec and of
`memory/builds/dEarlyRed/spec/2026-12-14-spec-TOOL-dEarlyRed-5.md`.

### Alternatives rejected

- A `--selftest` in `attr_cache.py`. It adds a surface to a copy-installed module for what the canary
  can drive through the module's own verbs.
- Correcting unit 5's ledger line alone. Its criterion still names `add_scratch_worktree`, so the line
  would answer a criterion it does not quote; the deviation moves the criterion and the line follows.
- Dropping pass_shell.py's remedy line and relying on the scanner's own. The widen door's exact
  command is the one thing the scanner's finding does not name.

## 5. Production-readiness checklist

- security — N/A: no new write path or surface; the arms run in scratch fixtures.
- perf / scale — arm 7d is about twenty module spawns with no bar, seconds; the six 7c cases add six
  plain bars and six attributed bars over one-leg fixtures; the 14h2 cases add seven adapter runs.
- error / empty / loading states — a crash of the shell scan now reads `refused` with one finding
  line, where it read `red` with a traceback.
- observability — the remedy line now matches the finding it follows.
- risks — a caller reading `pass_shell.py --verdict-exit`'s old codes; `pass-legs.sh` is the only one
  at `79b244c0`, as `git grep -n verdict-exit` shows.
- testing — the probes of §6, and the canary arms of §7.
- migration — none.
- user docs — `help/pass-legs.md` and the run-gates README.

## 6. Acceptance criteria

`P` is `python tools/run-gates/pass_shell.py`, run from the repository root. `D` is a scratch
directory under `D:/tmp/claude/s/066523575844/scratchpad/dEarlyRed/wf/er13`, laid out as §4 "Arm 7d"
states, and `R` is `python tools/run-gates/attr_cache.py read` over it with `--row` and `--argv`.

- **AC1** — When `P --base HEAD --verdict-exit` runs, it prints the `no shell file touched` NOTE and
  exits 14; when `P --base no-such-rev --verdict-exit` runs, it prints one
  `pass-legs: FINDING shell refused:` line and exits 12.
  Red when: the codes still sit on 0 to 4, where a crash's 1 reads red.
- **AC2** — When `pass_shell.py` and `pass_legs.py` are copied without `precommit.py` into a scratch
  directory under `D` and the copy runs with `--base HEAD --verdict-exit`, it prints one
  `pass-legs: FINDING shell refused:` line naming the import and exits 12. At `79b244c0` the same
  step prints a traceback and exits 1, observed first.
  Red when: a failed import still reads as a red scan.
- **AC3** — When `git grep -n 'PL_SHELL=clean' -- tools/run-gates/pass-legs.sh` runs, its one line maps
  `10` to clean, `11` to red, `13` to unarmed, `14` to none and `*` to refused.
  Red when: exit 1 still maps to red, round 1's L1.
- **AC4** — When `python -c` imports `pass_shell` from `tools/run-gates` and calls `derive_remedy` with
  a `count fell` finding, a `the file is gone` finding, a `declares 3 site(s) at` finding measuring
  2, a `no longer finds` finding, an `above its row's` finding and a `declares 3 site(s) at` finding
  measuring 4, the first four lines carry `lower or delete` and no `widen`, and the last two carry
  `ratchet.py widen`.
  Red when: a shrink is still told to widen, round 1's L2.
- **AC5** — When `git grep -n 'add_attr_worktree' -- memory/builds/dEarlyRed/build/` runs, a
  TOOL-dEarlyRed-5 deviation record's `After` line and the unit-5 ledger's AC6 line each print, and an
  `awk` over the kit's runner, run-gates.sh, from `derive_attribution() {` to the next line that is `}` alone
  prints the `attr_cache.py read` line before the `add_attr_worktree ||` line.
  Red when: AC6's anchor still lies outside the function it grades, round 1's M6.
- **AC6** — When `R` runs over `D` after one `write`, it exits 0; and when each binding case of §4
  "Arm 7d", the first eleven rows, is staged alone and `R` runs, it exits 1 printing nothing, and 0
  again once the case is restored. With the record moved under `worktrees/w/gate-run/r1`, `R` exits 0.
  Red when: a probe staged for one refusal passes, so the arm built on it could not fail.
- **AC7** — When `R` runs with `--row` naming another hash, and again after the fixture's fx/x.sh in `D`'s
  repository gains a line, it exits 1 each time; and when `D`'s sha directory is backdated 31 days,
  its `pruned` stamp removed, and a `write` for another sha runs, the backdated directory is gone.
  Red when: the key ignores an input, or the prune keeps an aged directory.
- **AC8** — When each 7c case of §4 "The 7c cases" runs in a fixture repository built as
  `build_cache_fixture` builds its own, under `%TEMP%/er13c`, its `GATE attr` line carries the
  expected fragment, and an `R worktree` line prints exactly where the table says.
  Red when: a cached branch or the L-side guard regresses unseen, or a dirty tree at A yields an entry
  that hits, which takes both the writer's clean-tree test and the binding's to be gone.
  permission: the steps run the runner in a fixture, which only the main loop runs; the arm of §7 is
  the same set of cases.
  cost: twelve bars over one-leg fixtures, seconds each.
- **AC9** — When each 14h2 case of §4 "The 14h2 cases" runs through `pass-legs.sh` in the 14h2 fixture,
  under `%TEMP%/er13p`, the record's `shell` value, the exit and the printed lines are the table's.
  Red when: a scan verdict the suite never stages regresses unseen, round 1's M7.
  permission: the steps run the pass-leg runner, which scratch-guard's row G2 refuses a role agent;
  the main loop runs them, and the arm of §7 is the same set of cases.
- **AC10** — When `git grep -n -e '14h2 SKIPPED' -e '14h2 FAILED' -e 'ls-files --error-unmatch' --
  tools/run-gates/run-gates.test.sh` runs, the `ls-files` line and the `FAILED` line print before the
  `SKIPPED` line inside 14h2's else branch.
  Red when: a skip in the source repository still counts toward the floor, round 1's M8.
- **AC11** — When `git grep -n 'lower or delete' -- help/pass-legs.md`, `git grep -n -e '10' -e '14'
  -- tools/run-gates/README.md` restricted to the `--verdict-exit` paragraph, and `git grep -n
  derive_remedy -- memory/map/generated/symbols.json` run, each prints a line.
  Red when: the docs or the map still describe the old codes or the one remedy.
- **AC12** — When `python tools/gate-lint/sh_hygiene.py --shell-role --measure .
  tools/run-gates/run-gates.test.sh tools/run-gates/pass-legs.sh` runs at the unit's commit, each
  count it prints equals the second field of that file's row of `memory/project/shell-role.txt`, and
  each moved row names this unit's widen record in its last field.
  Red when: the growth lands with no raise, so the next bar reds on it.
  figure: the counts DERIVED by the measure mode at the unit's commit.
- **AC13** — When `git grep -n 'FLOOR_ASSERTIONS=' -- tools/run-gates/run-gates.test.sh` runs, its
  value is above the 545 of `79b244c0` by the static count of the assertions this unit adds, and a
  comment line naming `TOOL-dEarlyRed-13` sits above it.
  Red when: the arms land without their floor, so losing one reds nothing.
  figure: the value DERIVED by the grep at the unit's commit; 545 PINNED, read at `79b244c0`.

## 7. Gates

`memory hygiene` · `spec tokens (a spec's own names resolve)` · `lexicon naming predicates` · `portability (shell lines only shrink)` · `shell hygiene (a fork spent on builtin work)` · `docs` · `codebase-map coverage + freshness` · `govkit selftest` · `recall floor` · `recall floor arms`

`lexicon naming predicates` grades `derive_remedy`. `run-gates canary` is a slow suite, run only on
the owner's typed opt-in, so each new arm below is observed red by a direct check at the close.

New arm: tools/run-gates/run-gates.test.sh · covers AC6 AC7 · arm 7d, `attr_cache.py` driven over a fake common dir with each refusal staged alone; red with each clause of `check_entry_bound`, `parse_entry` or `remove_aged` removed in turn in a scratch copy · FLOOR_ASSERTIONS raised by its assertions
New arm: tools/run-gates/run-gates.test.sh · covers AC8 · the six 7c cases of §4; red with the cached L guard removed, with `tail -n +2` restored to the set counts, with the header kept in the cached comparison, with the cached `ok` branch stubbed, with, for the dirty-at-A case, both the writer's clean-tree test in `tools/run-gates/run-gates.sh` and `check_entry_bound`'s `tree_clean` comparison in `tools/run-gates/attr_cache.py` removed, since either one alone keeps the miss, and with `derive_age`'s `add_attr_worktree` call removed · FLOOR_ASSERTIONS raised by their assertions
New arm: tools/run-gates/run-gates.test.sh · covers AC1 AC2 AC3 AC4 AC9 · the seven 14h2 cases of §4; red with pass_shell.py's second try removed, with exit 12 mapped to clean in pass-legs.sh, and with `derive_remedy` returning the widen line always · FLOOR_ASSERTIONS raised by their assertions
New arm: tools/run-gates/run-gates.test.sh · covers AC10 · 14h2's else branch fails where the gate-lint scanner is tracked; red with the kit's directory renamed in a scratch copy of the source tree · FLOOR_ASSERTIONS unchanged, the branch adds a failure and no count

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-14 · initial draft from the spec brief
  `2026-12-14-prompt-TOOL-dEarlyRed-12-spec-brief`, unit 13, closing M1, M4 to M8, L1 and L2 of
  `2026-12-14-review-TOOL-dEarlyRed-1-landing-diff-review-round1` and M1 and M2 of
  `2026-12-14-review-TOOL-dEarlyRed-8-landing-diff-review-round2`, grounded at `79b244c0`.
- rev-2 · 2026-12-19 · §3 Edges · §4 The remedy, Files touched · §6 AC8 · §7 · folded
  `2026-12-14-build-TOOL-dEarlyRed-13-deviation-19` (the lower remedy says no raise),
  `2026-12-14-build-TOOL-dEarlyRed-13-deviation-20` (the dirty-at-A case's break removes both
  clean-tree tests) and `2026-12-14-build-TOOL-dEarlyRed-13-deviation-21` (the regions the commit hook
  re-renders). §7 also names `govkit selftest`, whose guard reads the suite.

## 10. Reuse audit

The seams this unit extends: `tools/run-gates/run-gates.test.sh#build_cache_fixture`, the factory
TOOL-dEarlyRed-9 extracted for 7c, which takes each new case's leg name and script;
`check_attr_line`, `run_pl_legs` and `check_pl_value`, the suite's assertion helpers for 7c and 14h2;
`build_age_fixture` for the cached-age case; `attr_cache.py`'s own `write` and `read` verbs, which arm
7d drives instead of a new module mode; and `run_scan` in `tools/run-gates/pass_shell.py`, where the
remedy call replaces one constant. `python tools/codebase-map/reuse_lookup.py "mutation arm that
removes one refusal clause of a cache reader"` ranked generic readers (`read_text`, `read`, the
`Refusal` classes) and `arm` helpers in other suites, none over the attribution cache, and `"classify
a scanner finding as growth or shrink to pick its remedy"` ranked `remedy` in
`tools/memory-tree/check-verdict-epoch.sh` and `check_shrink_row` in
`tools/drift-audit/drift_report.py`, neither reading `sh_hygiene.py`'s finding text, so
`derive_remedy` is minted. The brief's estimate named `tools/run-gates/attr_cache.py`,
`tools/run-gates/run-gates.sh` and the kickoff manifest's re-stamp; the source disagrees, since every
item arms correct code, and §3 leaves all three untouched. The three gotcha classes the reviews name
exist already. Every line cited in §4 was read at `79b244c0`, where the four code files are the
blobs the round-2 review pinned at `013532a0`.
The recall query was not re-run over the terms below in this pass: its run over unit 12's terms
printed nothing within a 90-second bound, so no decision record is cited, and M7's regrounding runs
it from that line.
Recall terms used: attr_cache check_entry_bound refusal arm 7c 14h2 pass_shell verdict-exit remedy
count fell canary floor.
