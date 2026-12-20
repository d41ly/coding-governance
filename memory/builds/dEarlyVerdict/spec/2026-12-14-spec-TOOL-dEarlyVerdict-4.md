# TOOL-dEarlyVerdict-4 — pre-commit grades each staged date-cutoffs row's value as a YYYYMMDD calendar date

**Status:** CLOSED · rev-2 · 2026-12-14 · node d · Tier-2 · base 527e0c25 · streams tooling · order 4

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-14-build-TOOL-dEarlyVerdict-1-spec-returns.md](../build/2026-12-14-build-TOOL-dEarlyVerdict-1-spec-returns.md) | log | TOOL-dEarlyVerdict-1 TOOL-dEarlyVerdict-2 TOOL-dEarlyVerdict-3 TOOL-dEarlyVerdict-5 TOOL-dEarlyVerdict-6 TOOL-dEarlyVerdict-7 TOOL-dEarlyVerdict-8 |
| [2026-12-14-build-TOOL-dEarlyVerdict-4-1-acceptance-ledger.md](../build/2026-12-14-build-TOOL-dEarlyVerdict-4-1-acceptance-ledger.md) | log | — |
| [2026-12-14-build-TOOL-dEarlyVerdict-4-deviation-6.md](../build/2026-12-14-build-TOOL-dEarlyVerdict-4-deviation-6.md) | deviation | — |
| [2026-12-14-build-TOOL-dEarlyVerdict-4-deviation-7.md](../build/2026-12-14-build-TOOL-dEarlyVerdict-4-deviation-7.md) | deviation | — |
| [2026-12-20-build-TOOL-dEarlyVerdict-1-runlog-306138f5.md](../build/2026-12-20-build-TOOL-dEarlyVerdict-1-runlog-306138f5.md) | log | TOOL-dEarlyVerdict-1 TOOL-dEarlyVerdict-2 TOOL-dEarlyVerdict-3 TOOL-dEarlyVerdict-5 TOOL-dEarlyVerdict-6 TOOL-dEarlyVerdict-7 TOOL-dEarlyVerdict-8 TOOL-dEarlyVerdict-10 |
| [2026-12-14-prompt-TOOL-dEarlyVerdict-1-brief.md](../prompts/2026-12-14-prompt-TOOL-dEarlyVerdict-1-brief.md) | research | TOOL-dEarlyVerdict-1 TOOL-dEarlyVerdict-2 TOOL-dEarlyVerdict-3 TOOL-dEarlyVerdict-5 TOOL-dEarlyVerdict-6 TOOL-dEarlyVerdict-7 TOOL-dEarlyVerdict-8 |
| [2026-12-14-prompt-TOOL-dEarlyVerdict-4-fold.md](../prompts/2026-12-14-prompt-TOOL-dEarlyVerdict-4-fold.md) | research | — |
| [2026-12-14-review-TOOL-dEarlyVerdict-1-diff-review-round1.md](../reviews/2026-12-14-review-TOOL-dEarlyVerdict-1-diff-review-round1.md) | diff-review | TOOL-dEarlyVerdict-1 TOOL-dEarlyVerdict-2 TOOL-dEarlyVerdict-3 TOOL-dEarlyVerdict-5 TOOL-dEarlyVerdict-6 TOOL-dEarlyVerdict-7 TOOL-dEarlyVerdict-8 |

<!-- /gen:spec-records -->

## 1. Goal

A commit that stages `memory/project/date-cutoffs.txt` with a row whose value is not an eight-digit
calendar date is refused at that commit, naming the key and the value. In dFreeFlow the value `1`
passed every commit-time check, was read only by `ratchet (both ways)` at the bar, and its one-cell
correction waited on an owner grant (`memory/builds/dFreeFlow/RUN.md`, its 2026-12-14T08:50:12Z
decision line; commit aff1e0cdc).

## 2. Scope (IN)

- **S1** — One shared day parser in `tools/memory-tree/ratchet.py`, `parse_cutoff_day(text, form)`:
  the `strptime` call `measure_cutoffs` makes today, lifted out with its format as an argument.
  `measure_cutoffs` calls it with the conf form `%Y-%m-%d` and keeps every output byte it prints
  today. Observed by AC5.
- **S2** — One predicate, `check_cutoff_count(text)`: true when `text` is exactly eight ASCII digits
  and `parse_cutoff_day(text, "%Y%m%d")` parses. `BLANK_CUTOFF`, `99991231`, passes as the calendar
  day 9999-12-31, so the blank value the seed writes needs no case of its own. Observed by AC1, AC2
  and AC3.
- **S3** — One verb, `ratchet.py cutoff-dates --staged`, run by `run_cutoff_dates(root)`: for every
  registration whose key kind is `cutoff`, it reads the home's blob from the index git hands it, reads
  its rows through the ledger factory's row parser, and prints one finding per row whose raw value
  field fails `check_cutoff_count`, naming the home, the key and the value. A row the parser refuses is
  a finding too. Exit 0 clean, 1 on a finding, 2 on a refusal. Observed by AC1, AC2 and AC3.
- **S4** — A block in `.githooks/pre-commit` that runs S3 only when the staged set holds a path whose
  last segment is `date-cutoffs.txt`, selected by a shell test on the hook's one staged read before
  any python starts. Observed by AC4.
- **S5** — A `cutoff-row` plant in `ratchet.py --fixture` and a selection arm in
  `.githooks/pre-commit.test.sh`, §7's `New arm:` lines. Observed by AC1 and AC4, and by the arms
  at the close.
- **S6** — The added wall time measured and recorded. Observed by AC6.
- **S7** — The docs: `tools/memory-tree/README.md` and the commit-checks help page state the refusal
  and what it does not check. Observed by AC7.

## 3. Non-goals (OUT)

- No bar leg and no change to what `ratchet (both ways)` or `ratchet (never gains)` accept. The verb
  grades at commit what `both ways` already reds at the bar, as `count rose` against the measured
  date.
- No grading of a conf's `*_CUTOFF` value. A malformed conf value already reads as `BLANK_CUTOFF` with
  one stderr line (`tools/memory-tree/ratchet.py#measure_cutoffs`), and the conf is not this unit's
  population.
- No change to `ratchet.py widen`, whose count for a new key wrote the `1`. Writing the measured date
  there is TOOL-dEarlyVerdict-7's.
- No edit under `tools/run-gates/`, so the check is not a `precommit` argv of the leg manifest: the
  derived commit-time list starts python on every commit (`tools/run-gates/run-gates.sh`, its
  `--precommit` case), and the cost rule forbids that.
- No kit version constant moves: the lander mints each kit's bump.

### Edges

none

## 4. Design

### What grades a cutoff row today

`date-cutoffs` is a `ceiling` population keyed `cutoff`, `conf,key`, homed at
`memory/project/date-cutoffs.txt` and seeded by `ratchet.py measure-cutoffs`
(`tools/memory-tree/kit.toml@9089ba0b:970`). Its value column is the cutoff date as eight digits.
`measure_cutoffs` parses each conf value with `strptime(value, "%Y-%m-%d")` and reads a blank or
malformed one as `BLANK_CUTOFF` (`tools/memory-tree/ratchet.py#measure_cutoffs`,
`tools/memory-tree/ratchet.py#BLANK_CUTOFF`). The ledger factory's row parser accepts any positive
integer as a count (`tools/memory-tree/legacy_ledger.py#_parse_rows`), so `1` is a well-formed row.
`ratchet.py widen` writes count `1` for a new key (`tools/memory-tree/ratchet.py#run_widen`), which is
how dFreeFlow's widen-3 wrote it. Only `ratchet (both ways)` reads the value against the date, at the
bar.

The hook reads the staged set once, into `st_list`, and sets one flag per leg from it
(`.githooks/pre-commit@2f5585c7:216-223`). It resolves a kit file through `resolve_kit_gate`, python
through `resolve_hook_python`, and runs a staged read under the index git handed it through
`with_hook_index` (`.githooks/pre-commit@2f5585c7:30-32`).

### The parser and the predicate

```python
CONF_DAY_FORM, ROW_DAY_FORM = "%Y-%m-%d", "%Y%m%d"

def parse_cutoff_day(text, form):
    """-> the day `text` names in `form`, as eight digits read as an int; ValueError otherwise."""
    return int(datetime.datetime.strptime(text, form).strftime("%Y%m%d"))

def check_cutoff_count(text):
    """True when a cutoff row's raw value field is a YYYYMMDD calendar day."""
    if not re.fullmatch(r"[0-9]{8}", text):
        return False
    try:
        parse_cutoff_day(text, ROW_DAY_FORM)
    except ValueError:
        return False
    return True
```

The eight-digit test is the predicate's, not the parser's: `strptime` reads `%Y%m%d` leniently, so
`2026121` would parse as a day. `measure_cutoffs` keeps its own lenience by calling the parser with
`CONF_DAY_FORM` and nothing more.

### The verb

`ratchet.py cutoff-dates --staged` is the only accepted form; `main`'s argument test and `USAGE`
gain it. `run_cutoff_dates(root)`:

1. Reads `LL.read_registrations(root)` and keeps each registration whose `key` is `cutoff`. None kept:
   one `unarmed · cutoff-dates · no cutoff registration` line, exit 0.
2. For each, runs `git show :<home>` through the factory's git call
   (`tools/memory-tree/legacy_ledger.py#_run_git`), which drops `GIT_DIR` and `GIT_WORK_TREE` and keeps
   `GIT_INDEX_FILE`, so the hook's `with_hook_index` reaches it. A home absent from the index prints
   `cutoff-dates · <home> · not in the index` and is graded no further.
3. Parses the blob through `LL._parse_rows` with the registration's arity, the tail `("sha",
   "disposition")` and its verbatim positions, as `read_base_rows` does
   (`tools/memory-tree/ratchet.py#read_base_rows`). Each malformed entry prints
   `cutoff-dates · <home> · <LL.render_malformed(entry)>`.
4. For each parsed row, takes the raw value field from the row text the parser keeps, split on TAB at
   the registration's arity, and prints
   `cutoff-dates · <home> · <conf> TAB <key> · <value> is not a YYYYMMDD calendar day` where
   `check_cutoff_count` fails.
5. Prints `cutoff-dates · <home> · <n> rows` per home and exits 1 on any finding, else 0. A
   `ValueError` from the registrations or git is exit 2 through `main`'s existing handler.

The raw field is graded, not the parsed `int`, so a value with a leading zero or nine digits is
refused even where its integer reads as a day.

### The hook block

The loop that reads `st_list` gains one case, setting `st_cutoffs=1` for an added or modified path
`date-cutoffs.txt` or `*/date-cutoffs.txt`. Below the red-fix join block and above the derived legs:

```bash
if [ -n "$st_cutoffs" ]; then
  if g=$(resolve_kit_gate memory-tree ratchet.py); then
    if ! resolve_hook_python; then
      echo "pre-commit: cutoff-dates leg SKIPPED — no tracked python resolver, or no usable launcher, to run $g."
    elif ! with_hook_index "$py" "$g" cutoff-dates --staged; then
      rc=1
    fi
  else
    print_kit_miss "cutoff-dates" memory-tree ratchet.py
  fi
fi
```

A commit staging no such path runs one shell `case` per staged name and no process. The selector reads
the hook's one staged read, so it adds no git spawn and no site to the gate-lint spawn-idiom or
substitution-fed-loop populations. A kit or launcher that does not resolve is an announced skip, as
for every leg of this hook.

### What it does not check

- A cutoff-keyed population homed at a path whose last segment is not `date-cutoffs.txt`: the selector
  does not see it, though the verb grades it when run. The bar's `ratchet (both ways)` still reds it.
- A path only a temporary index stages, under `git commit -a` or `git commit <path>`: the selector reads
  the real index, as the memory hygiene leg's does. The verb, once run, reads the hook's index.
- Whether the date is the conf's date. That is `both ways`, at the bar.
- A conf's `*_CUTOFF` value.

### Inventory

| Minted | Kind | Graded by |
|---|---|---|
| `parse_cutoff_day` | `py.function` | lexicon, answered OK on 2026-12-14 |
| `check_cutoff_count` | `py.function` | lexicon, answered OK on 2026-12-14 |
| `run_cutoff_dates` | `py.function` | lexicon, answered OK on 2026-12-14 |
| `CONF_DAY_FORM`, `ROW_DAY_FORM` | module constants | none declared |
| `cutoff-dates --staged` | ratchet CLI verb | `main`'s argument test |
| `cutoff-row` | `--fixture` plant | the plant table |
| `st_cutoffs` | hook variable | none declared |

### Files touched (estimate)

- `tools/memory-tree/ratchet.py` — the parser, the predicate, the verb, `main`, `USAGE`, the
  docstring's verb list and its WHAT IT DOES NOT CHECK, and the `cutoff-row` plant.
- `.githooks/pre-commit` — the flag and the block.
- `.githooks/pre-commit.test.sh` — the selection arm.
- `tools/memory-tree/README.md` — one paragraph under "The pins and cutoffs it grades".
- `help/commit-checks.md` — created by this unit when absent at its pass, with its line in
  `help/README.md`; where an earlier unit of this build created it, this unit adds its section.
- `help/README.md`

### Rollout

The block adds code lines to `.githooks/pre-commit`, and the AC4 selection arm adds shell lines to
`.githooks/pre-commit.test.sh`. Each file holds its own shrink-only `shell-role` row in
`memory/project/shell-role.txt`, graded only by `portability (shell lines only shrink)` at the bar,
which is no pass leg. This pass writes no widen record for either row; the build's close admits both
grown rows once, through one `ratchet.py widen shell-role` naming both.

### Alternatives rejected

- A `precommit` argv on a leg manifest row: runs python on every commit, and the manifest's runner is
  a sibling session's file.
- Grading the parsed `int`: `020261214` and `2026121` read differently as text and as a number, and
  the row's spelling is what the ledger carries.

## 5. Production-readiness checklist

- security — reads the index and the registrations; writes nothing. No new write path.
- perf / scale — one python start, one registration read and one `git show` per cutoff home, only on a
  commit staging the home. A probe of the import and the registration read took 0.2 s (PINNED,
  2026-12-14, `ratchet.py --list` on this node).
- error / empty / loading states — no cutoff registration: one `unarmed` line, exit 0. The home not in
  the index: one line, graded no further. No kit or no launcher: an announced skip.
- observability — each finding names the home, the key and the value; a per-home row count.
- risks — the selector's basename match is a second spelling of the home's file name; a renamed home
  is no longer selected at commit and is still graded at the bar.
- testing — the `cutoff-row` plant and the hook selection arm, §7.
- migration — none. The tree's rows are all eight-digit days today (AC2).
- user docs — `tools/memory-tree/README.md` and `help/commit-checks.md`.

## 6. Acceptance criteria

The probes run from the repository root at the unit's commit unless a criterion names a fixture.

- **AC1** — When `python tools/memory-tree/ratchet.py --fixture --plant cutoff-row` runs, it prints
  `PASS` for each of its cases and exits 0: a staged row value `1` makes `cutoff-dates --staged` exit
  1 naming `FIX_CUTOFF` and `1`; `20260230` and `2026121` exit 1; `20260102` and `99991231` exit 0;
  and a worktree row `1` over a staged `20260102` exits 0, because the verb reads the index.
  Red when: the verb reads the worktree, or `check_cutoff_count` admits a non-day.
- **AC2** — When `python tools/memory-tree/ratchet.py cutoff-dates --staged` runs over the real
  index, it exits 0 and prints `cutoff-dates · memory/project/date-cutoffs.txt · 41 rows`.
  Red when: a row of the tree fails the predicate, or the verb grades no home.
  figure: 41 is DERIVED, the non-comment lines of the home at the base.
- **AC3** — When, in a scratch clone of the unit's commit, the `DEVIATION_BUILDS_CUTOFF` row of
  `memory/project/date-cutoffs.txt` is set to `1` and staged, `python tools/memory-tree/ratchet.py
  cutoff-dates --staged` exits 1 and its output names `.memory-tree.conf` and
  `DEVIATION_BUILDS_CUTOFF` with the value `1`.
  Red when: the verb passes the value dFreeFlow committed.
  fixture: a scratch clone; the tree holds no such row today.
- **AC4** — When, in a scratch repository holding `.githooks/pre-commit`, a tracked resolver
  `tools/lib/resolve-python.sh`, a stub `tools/memory-tree/ratchet.py` that prints its argv, and
  `.githooks/gate-env.sh` declaring `GOV_KITROOT=tools`, as the frozen-spec arm does, so the stub
  under `tools/` resolves, a commit staging `memory/project/date-cutoffs.txt` runs `git commit`, the
  output names `cutoff-dates --staged`; a commit staging only another path prints no stub line.
  Red when: the block is absent, as at the base, or it starts the stub on an unrelated commit.
  fixture: the scratch repository the branch-guard suite's new arm builds; the tree holds none.
- **AC5** — When `python tools/memory-tree/ratchet.py --fixture --plant cutoff-none` and
  `--plant cutoff-blank` run, each exits 0, and `python tools/memory-tree/ratchet.py
  measure-cutoffs` prints the same bytes at the unit's commit as at the base.
  Red when: the lifted parser changes what the seed measures.
- **AC6** — When `time python tools/memory-tree/ratchet.py cutoff-dates --staged` runs over the real
  index, its real time is under one second, and the unit's acceptance ledger records the measured
  value on this criterion's line.
  Red when: the verb's wall time reaches one second.
  figure: the bound is the brief's, PINNED; the measured time is DERIVED at observation.
- **AC7** — When `git grep -n 'cutoff-dates' -- tools/memory-tree/README.md help/` runs, it prints
  at least one line of the README and one of the commit-checks page under `help/`, and
  `git grep -n 'commit-checks' -- help/README.md` prints the page's index line.
  Red when: a page does not state the refusal, or the help index does not link the page.

## 7. Gates

`memory hygiene` · `spec tokens (a spec's own names resolve)` · `lexicon naming predicates` · `ratchet selftest` · `branch-guard self-test` · `docs`

`ratchet selftest` and `branch-guard self-test` hold the two new arms and run directly at the close.
`docs` grades the new help page; it names the verb without a `python` head, so the docs leg reads no
page command for a verb with no usage row.

New arm: tools/memory-tree/ratchet.py --fixture · covers AC1 · plant `cutoff-row` stages a value `1`, a non-day and a seven-digit value; red on the base, where the plant and the verb do not exist · none
New arm: .githooks/pre-commit.test.sh · covers AC4 · a stub ratchet.py printing its argv, one commit staging `date-cutoffs.txt` and one staging another path; red on the base, where the hook has no such block · none

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-14 · initial draft from the work order
  `2026-12-14-prompt-TOOL-dEarlyVerdict-1-6-spec-writer`, grounded at `527e0c25`.
- rev-2 · 2026-12-14 · §4 Rollout · S5 · folds `2026-12-14-build-TOOL-dEarlyVerdict-4-deviation-6`
  (additive): the AC4 selection arm also grows the `shell-role` row of `.githooks/pre-commit.test.sh`,
  so the close's one widen names both rows; this pass writes no widen record for either.
- rev-2 · 2026-12-14 · §6 AC4 · folds `2026-12-14-build-TOOL-dEarlyVerdict-4-deviation-7`
  (editorial): the AC4 scratch repository also holds `.githooks/gate-env.sh` declaring
  `GOV_KITROOT=tools`, so its stub under `tools/` resolves instead of the block printing its skip.

## 10. Reuse audit

The seams are `tools/memory-tree/ratchet.py#measure_cutoffs`, whose `strptime` call becomes the shared
parser, `tools/memory-tree/legacy_ledger.py#_parse_rows`, the row parser `read_base_rows` already
calls on a blob, and the hook's one staged read with `resolve_kit_gate`, `resolve_hook_python` and
`with_hook_index`, which the red-fix join block uses for the same shape of call.
`python tools/codebase-map/reuse_lookup.py "grade a ledger row's date value at commit time"` ranked
`read_rows` and `read_ledger` of the ledger factory and no date grader; no other module parses a
cutoff row's value. The recall query found TOOL-dWitnessedBar-17, which registered the cutoffs as a
population and owns the seed's parse, and dFreeFlow's run record of the `1` correction.

Recall terms used, through `python tools/memory-recall/query.py "how is a date-cutoffs ledger row seeded and graded" --terms "date-cutoffs measure-cutoffs BLANK_CUTOFF ledger ceiling widen pre-commit staged cutoff row YYYYMMDD"`:
date-cutoffs measure-cutoffs BLANK_CUTOFF ledger ceiling widen pre-commit staged cutoff row YYYYMMDD
