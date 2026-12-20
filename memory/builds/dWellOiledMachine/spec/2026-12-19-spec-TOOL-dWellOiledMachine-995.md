# TOOL-dWellOiledMachine-995 — every tracked fixture under the tool root is run by a leg, and the leg conformance check reds one no leg names

**Status:** CLOSED · rev-2 · 2026-12-19 · node a · Tier-2 · base 710b9f0c0 · streams tooling · order 88 · advances TOOL-dWellOiledMachine-62
**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-06-build-TOOL-dWellOiledMachine-995-acceptance-ledger.md](../build/2026-12-06-build-TOOL-dWellOiledMachine-995-acceptance-ledger.md) | journal | — |
| [2026-12-19-build-TOOL-dWellOiledMachine-995-widen-82.md](../build/2026-12-19-build-TOOL-dWellOiledMachine-995-widen-82.md) | widen | — |
| [2026-12-19-build-TOOL-dWellOiledMachine-995-widen-83.md](../build/2026-12-19-build-TOOL-dWellOiledMachine-995-widen-83.md) | widen | — |
| [2026-12-19-build-TOOL-dWellOiledMachine-995-widen-84.md](../build/2026-12-19-build-TOOL-dWellOiledMachine-995-widen-84.md) | widen | — |
| [2026-12-20-build-TOOL-dWellOiledMachine-995-deviation-1632.md](../build/2026-12-20-build-TOOL-dWellOiledMachine-995-deviation-1632.md) | deviation | — |
| [2026-12-19-prompt-TOOL-dWellOiledMachine-995-1-prompt-writer.md](../prompts/2026-12-19-prompt-TOOL-dWellOiledMachine-995-1-prompt-writer.md) | log | — |
| [2026-12-19-prompt-TOOL-dWellOiledMachine-995-2-spec-writer.md](../prompts/2026-12-19-prompt-TOOL-dWellOiledMachine-995-2-spec-writer.md) | log | — |
| [2026-12-19-prompt-TOOL-dWellOiledMachine-995-3-prompt-writer.md](../prompts/2026-12-19-prompt-TOOL-dWellOiledMachine-995-3-prompt-writer.md) | log | — |
| [2026-12-19-prompt-TOOL-dWellOiledMachine-995-4-spec-writer.md](../prompts/2026-12-19-prompt-TOOL-dWellOiledMachine-995-4-spec-writer.md) | log | — |
| [2026-12-19-prompt-TOOL-dWellOiledMachine-995-adopt-brief.md](../prompts/2026-12-19-prompt-TOOL-dWellOiledMachine-995-adopt-brief.md) | journal | — |
| [2026-12-19-prompt-TOOL-dWellOiledMachine-995-fold.md](../prompts/2026-12-19-prompt-TOOL-dWellOiledMachine-995-fold.md) | research | — |
| [2026-12-19-review-TOOL-dWellOiledMachine-994-closing-diff-round2.md](../reviews/2026-12-19-review-TOOL-dWellOiledMachine-994-closing-diff-round2.md) | diff-review | TOOL-dWellOiledMachine-994 TOOL-dWellOiledMachine-996 TOOL-dWellOiledMachine-997 TOOL-dWellOiledMachine-998 |

<!-- /gen:spec-records -->

## 1. Goal

The closing diff review's round 1, item H2 (finding id 4), found seven fixture suites added in this
build that no gate leg runs: six under `tools/runtime/` and `tools/memory-tree/door_fixture.py`.
The `runtime selftest --modules` leg reads as full coverage while it selects none of them. This unit
gives each fixture a leg, and makes the leg conformance check red on any tracked `*_fixture.py` that
no leg's argv names, so the class closes rather than the seven instances. Disposition
`class:vacuous-selector-empty-population` (`memory/gotchas/vacuous-selector-empty-population.md`).

## 2. Scope (IN)

- **S1** — Seven legs, each an `[[exempt_leg]]` row of `tools/govkit/registry.toml`, written beside
  the `runtime selftest` row (`tools/govkit/registry.toml@535726d750dc:2985`) in its shape. Every
  row carries `chunk = "selftests"`, `subject = "kit"`, `ceiling = 1200`,
  `enforces = ["practice.verify"]`, `stage = ["step.test"]` and a `why` naming this unit and the
  reason the leg is gov's (§4, "Why registry rows"). The argv is the fixture with no argument, which
  runs every case:

  | name | argv file | tests | purpose |
  |---|---|---|---|
  | `runtime graph fixtures` | `{prefix}/runtime/graph_fixture.py` | `feature.runtime` | runs every wait-graph case over scratch clones |
  | `runtime lifecycle fixtures` | `{prefix}/runtime/lifecycle_fixture.py` | `feature.runtime` | runs every lifecycle case over scratch clones |
  | `runtime limits fixtures` | `{prefix}/runtime/limits_fixture.py` | `feature.runtime` | runs every limit-hold case over scratch clones |
  | `runtime owner fixtures` | `{prefix}/runtime/owner_fixture.py` | `feature.runtime` | runs every owner-item case over scratch clones |
  | `runtime progress fixtures` | `{prefix}/runtime/progress_fixture.py` | `feature.runtime` | runs every progress-ledger case over scratch clones |
  | `runtime waits fixtures` | `{prefix}/runtime/waits_fixture.py` | `feature.runtime` | runs every wait case over scratch clones |
  | `record door fixtures` | `{prefix}/memory-tree/door_fixture.py` | `feature.memory-tree-hygiene` | runs every record-door case over a bare remote and clones |

  Each argv is `["python", <argv file>]`. Each `tag` is `leg.gov.<name, hyphenated>`. Each row's
  `guard` lists, as directory guards, its fixture's kit and every sibling kit its import closure
  walks. The starting sets are in §4 "Guards"; the builder widens each to what
  `python tools/run-gates/py_reads.py --guards "<name>"` walks. `python tools/run-gates/regen.py --write`
  renders the rows into `tools/gate-legs.json` and `tools/govkit/subject-pins.tsv`.
  The kickoff manifest watches `tools/gate-legs.json`
  (`memory/guides/SESSION-KICKOFF.md@8cf19abedb69:7`), so the same commit re-stamps the `last-audit`
  line of `memory/guides/SESSION-KICKOFF.md`, and no other line of it. After these rows, S3's and S4's
  functions and S5's dossier claims, `python tools/codebase-map/gen_map.py --write` re-renders the map's
  four generated files: `memory/map/generated/MAP.md`, `memory/map/generated/CARDS.md`,
  `memory/map/generated/inventories.json` and `memory/map/generated/symbols.json`.
  Observed by AC1 and AC7.
- **S2** — `tools/memory-tree/door_fixture.py#main` runs every case when no `--case` is given, the
  convention the six runtime fixtures already keep (`tools/runtime/waits_fixture.py#run_fixture`).
  Today that call prints the case names and exits 2 (`tools/memory-tree/door_fixture.py@6741efad8a70:936`).
  The case loop is `[a.case] if a.case else CASES`. Each case prints its lines and its
  `door-fixture: <case> · held|MISSED · exit <n>` line as today, with `--verb` and `--closing` passed
  through as given. A run with no `--case` ends with one `door-fixture: <n> case(s) · <k> missed`
  line and exits 1 when any case missed. `--list` is unchanged. The module docstring's usage block
  gains the bare form. Observed by AC5.
- **S3** — The `fixture population` arm of `tools/run-gates/leg_factory.py --conform`, the `gate-leg
  conformance` leg, in one new function, `check_fixture_population(root, tool_rel, rows)`.
  - The population is `git -C <root> ls-files -z -- '<tool_rel>/*_fixture.py'`, or `'*_fixture.py'`
    where the tool root is the repository root. A git pathspec `*` crosses `/`, so this is every
    tracked fixture at any depth under the tool root. A non-zero git exit raises `Refusal` naming the
    command, so the verb exits 2 and never grades an unread population as clean.
  - A path is named when some rendered row's argv holds an element equal to it, with `{prefix}`
    resolved to the tool root, or to the empty prefix where the tool root is the repository root.
    Rows from `[[gate_leg]]` and `[[exempt_leg]]` declarations both count.
  - Each tracked path no row names is one finding:
    `fixture population · <path> is a tracked fixture no leg's argv names: declare a leg that runs it`.
  - `run_conform` calls it beside `check_enforces`. Its count goes on the end of the `legs:` line as
    `· <t> fixture(s) tracked · <n> named`, so the line count `rc` reads is unchanged.
  - `run_conform_adopter` does not call it and prints `fixture population: not graded here — no govkit`
    beside its two existing such lines, since the arm reads gov's rendered rows.
  - The module docstring's WHAT IT DOES NOT CHECK paragraph gains the arm's blind spots, §7's last
    paragraph.
  Observed by AC2 and AC3.
- **S4** — The arm's self-test cases in `tools/run-gates/leg_factory.py#run_selftest`.
  `write_fixture` runs `git init -q` in the scratch tree, so every case reads a population of tracked
  files, empty unless a plant adds one. Three cases join the case table:
  - red: a plant writes `kits/alpha/alpha_fixture.py` and runs `git add` on it; `run_conform` returns 1
    with a line holding `fixture population ·` and `kits/alpha/alpha_fixture.py`;
  - control, untracked: the same file written and not added is silent, `rc` 0;
  - control, named by a registry row: the `gov only leg` row's argv becomes
    `["python3", "{prefix}/gov_fixture.py"]`, `kits/gov_fixture.py` is written and added, and the plant
    re-renders; `rc` 0, and no line holds `fixture population ·`.
  The control case `the fixture conforms` keeps its needle and gains `· 0 fixture(s) tracked · 0 named`.
  Observed by AC4.
- **S5** — What each new leg owes beside its row.
  - `tools/run-gates/selftest-budgets.txt` gains one row per leg, each `800` and marked ESTIMATE, as the
    `runtime selftest` row is marked (`tools/run-gates/selftest-budgets.txt@36506b6511f2:138`). Each
    reason says MEASUREMENT OWED: the main loop measures the leg once at the close, since a pass runs no
    suite, and that reading times 1.5, rounded up, replaces the 800.
  - `memory/map/features/runtime.md` claims the six runtime legs in its `gate-legs` list, and
    `memory/map/features/memory-tree-hygiene.md` claims `record door fixtures`.
  Observed by AC6.
- **S6** — `tools/run-gates/README.md`'s leg-factory paragraph
  (`tools/run-gates/README.md@3a75f58a27a0:1401`) gains one sentence. It says `--conform`'s
  `fixture population` arm reds a tracked `*_fixture.py` under the tool root that no leg's argv names,
  and that it is gov's arm and not graded in a tree with no govkit. Observed by AC8.

## 3. Non-goals (OUT)

- No `--fixture` flag on any runtime fixture, and no change to `tools/runtime/selftest.py` or its
  `FIXTURE_FLAG_RE`. §8 F1 records why.
- No fix to a fixture case found red the first time its leg runs. A red case is a defect this unit
  surfaces. It is filed as a discovery and is not mended here.
- No change to what ships: the fixture files keep their `engine` role, and no `[[gate_leg]]` row is
  added to `tools/runtime/kit.toml` or `tools/memory-tree/kit.toml`.
- No widening of the population past `*_fixture.py`. A module with an in-file `--fixture` flag stays in
  `runtime selftest --modules`'s population, and `*.test.sh` suites stay with `selftest-budgets.txt`.
- No change to the guards of the four legs H3 names. That is unit 996's.
- No edit to a CLOSED spec, and no finding of the review other than H2.

### Edges

none

## 4. Design

### Evidence

Probes run for this spec at base 710b9f0c0, 2026-12-19:

- `git ls-files -- 'tools/*_fixture.py'` prints seven paths: `tools/memory-tree/door_fixture.py` and
  the six `tools/runtime/{graph,lifecycle,limits,owner,progress,waits}_fixture.py`. A join of those
  paths against every argv element of `tools/gate-legs.json`, with `{prefix}` read as `tools`, finds
  0 of 7 named, over 243 rows (PINNED 2026-12-19). That is the candidate predicate, run over the real
  tree before it is gated.
- `FIXTURE_FLAG_RE` matches only `["--fixture"]` or `== "--fixture"`
  (`tools/runtime/selftest.py@786270e26b6f:2206`). `read_fixture_modules` keeps only names with no
  `/` (`tools/runtime/selftest.py@786270e26b6f:2213`), so its population is the files directly in
  `tools/runtime/`, and `door_fixture.py` can never join it.
- Each runtime fixture's `main` takes `--case`, `--plant` and `--list` only, and calls
  `run_fixture(args.case, args.plant)`, which runs every case when no case is named
  (`tools/runtime/waits_fixture.py#run_fixture`). `help/runtime.md` already documents the bare run for
  three of them.
- `door_fixture.py`, given no `--case`, prints its 38 case names and exits 2
  (`tools/memory-tree/door_fixture.py@6741efad8a70:936`; `--list` prints 38 lines, PINNED
  2026-12-19). Its only reference in a suite is a comment
  (`tools/unattended/unattended.test.sh@658c8092888e:20055`).
- The runtime fixtures resolve the unattended kit's driver and tick
  (`tools/runtime/waits_fixture.py#WaitWorld`, through `launch.resolve_kit_dir`), and the
  runtime descriptor requires only `policy` (`tools/runtime/kit.toml@1bef317c46af:14`).
  `door_fixture.py` resolves the unattended, runtime, loop, lib and run-gates kits
  (`tools/memory-tree/door_fixture.py@6741efad8a70:697`).
- `run_conform` reds when it holds any line beyond the `legs:` summary, and appends that summary last
  (`tools/run-gates/leg_factory.py#run_conform`). `check_enforces` is the arm graded only where govkit
  renders the rows (`tools/run-gates/leg_factory.py#check_enforces`), and `run_conform_adopter` prints
  a `not graded here — no govkit` line for each such arm.
- The selftest's scratch tree is written by `write_fixture` with no `git init`
  (`tools/run-gates/leg_factory.py#write_fixture`), so an arm reading tracked files needs one.
- `MODULE_BOUND = 1200` is the seconds one module's fixture may take under `runtime selftest`
  (`tools/runtime/selftest.py@786270e26b6f:2207`). S1 takes it as each fixture leg's ceiling.

### Why registry rows

A `[[gate_leg]]` row in the runtime descriptor would reach every adopter. Each runtime fixture resolves
the unattended kit, which the runtime kit does not require. An adopter without that kit would then
receive a leg that fails on arrival. The door fixture resolves five sibling kits the memory-tree
descriptor does not require. Each of these suites has a job only where gov edits the kit, the ruling
the `runtime selftest` row's `why` records. So all seven are gov's legs, as that row is.

### Guards

The starting directory guards, before S1's `py_reads.py --guards` widening:

| leg | guard |
|---|---|
| the six runtime legs | `{prefix}/runtime/`, `{prefix}/policy/`, `{prefix}/memory-tree/`, `{prefix}/unattended/` |
| `record door fixtures` | `{prefix}/memory-tree/`, `{prefix}/runtime/`, `{prefix}/unattended/`, `{prefix}/loop/`, `{prefix}/lib/`, `{prefix}/run-gates/`, `{prefix}/push-main.sh` |

These are directory guards, the form the `runtime selftest` row uses, so a later import inside a
guarded kit stays covered.

### The arm

```python
def check_fixture_population(root, tool_rel, rows):
    """([(arm, path, message)], tracked, named): every tracked `*_fixture.py` under the tool root
    against every rendered row's argv, `{prefix}` resolved to the tool root."""
```

The join reads the rows `render_rows` returns, so it grades the manifest the bar runs, and not a
second list. It reads the population from the index, so a scratch `*_fixture.py` nobody tracks never
reds a session.

### Inventory

| Minted | Kind | Lexicon cell |
|---|---|---|
| `check_fixture_population` | Python function, `tools/run-gates/leg_factory.py` | `py.function`, OK |
| `leg.gov.runtime-graph-fixtures`, `leg.gov.runtime-lifecycle-fixtures`, `leg.gov.runtime-limits-fixtures`, `leg.gov.runtime-owner-fixtures`, `leg.gov.runtime-progress-fixtures`, `leg.gov.runtime-waits-fixtures`, `leg.gov.record-door-fixtures` | leg tags | `tag.leg`, 7 graded, 0 refused |

The verdicts are `python tools/lexicon/lexicon.py --suggest check_fixture_population --as py.function`
and the seven tags piped to `python tools/lexicon/lexicon.py --tags`, at the base, 2026-12-19.

### Files touched (estimate)

- S1: `tools/govkit/registry.toml`, `tools/gate-legs.json`, `tools/govkit/subject-pins.tsv`, and
  `memory/guides/SESSION-KICKOFF.md`, the kickoff manifest that watches the leg manifest, its
  `last-audit` line only, re-stamped in the same commit
- S1, the map's renders: `memory/map/generated/MAP.md`, `memory/map/generated/CARDS.md` and
  `memory/map/generated/inventories.json`, which the new legs and S5's claims move, and
  `memory/map/generated/symbols.json`, which the new functions of S3 and S4 move
- S2: `tools/memory-tree/door_fixture.py`
- S3, S4: `tools/run-gates/leg_factory.py`
- S5: `tools/run-gates/selftest-budgets.txt`, `memory/map/features/runtime.md`,
  `memory/map/features/memory-tree-hygiene.md`
- S6: `tools/run-gates/README.md`

### Alternatives rejected

- **The arm in `tools/runtime/selftest.py`.** The finder's fix. It sees one kit's directory, so
  `door_fixture.py` and any later kit's fixture stay outside it. The skeptic judged it INSTANCE-ONLY.
- **A filesystem walk in place of `git ls-files`.** It would red on an untracked scratch fixture in a
  working tree and pass a tracked one a sparse checkout omits.
- **Counting a suite that calls a fixture as naming it.** Reading `*.test.sh` bodies for fixture paths
  needs a shell parse, and `unattended.test.sh`'s one mention is a comment. A leg's argv is the
  population the bar runs.

## 5. Production-readiness checklist

- security — N/A — the arm reads the index and the rendered rows and writes nothing; the new legs run
  fixtures that already exist, in scratch directories under the temp dir.
- perf / scale — `--conform` adds one `git ls-files` over a pathspec. The selftest adds one `git init`
  per case, about 60 cases (an estimate, not a reading). Each new leg is held, so a scoped bar runs it
  only when its guard trips or under `GATE_SELFTESTS=1`.
- error / empty / loading states — a git failure is a refusal, exit 2. An empty population prints
  `0 fixture(s) tracked` on the `legs:` line and is no finding, since no fixture is a fact rather than
  coverage. The count says which it is.
- observability — each finding names the path, and the `legs:` line prints tracked and named counts on
  every run.
- risks — a fixture that has never run in the bar may be red the first time its leg runs; §3 files
  that and does not mend it. The 800 budgets and 1200 ceilings are not readings; S5's MEASUREMENT OWED
  replaces the budgets, and `derive-ceilings.py` holds no evidence for the new legs until it runs.
- testing — the criteria in §6 and the arms in §7.
- migration — N/A — no data moves; the rows are additive and the arm reds only on an unnamed fixture.
- user docs — S6's sentence in `tools/run-gates/README.md`. No `help/` page covers the leg factory's
  arms, and `help/runtime.md`'s bare-run lines for the runtime fixtures stay true.

## 6. Acceptance criteria

- **AC1** — When `git grep -ohE '[{]prefix[}]/[a-z-]+/[a-z]+_fixture[.]py' -- tools/gate-legs.json`
  runs, sorted and de-duplicated, it prints the seven paths `git ls-files -- 'tools/*_fixture.py'`
  prints, with `tools/` read as `{prefix}/`, one line each. When
  `git diff -U0 710b9f0c0 -- memory/guides/SESSION-KICKOFF.md` runs, it prints one `-last-audit:` line
  and one `+last-audit:` line with a later datetime, and no other changed line.
  Red when: a fixture has no row, or its row's argv names another file; or the diff is empty, so the
  kickoff manifest was not re-stamped, or it changes a line other than `last-audit`.
  figure: seven is PINNED at base 710b9f0c0 by that `git ls-files`; a fixture added later moves both
  sides.
- **AC2** — When `python tools/run-gates/leg_factory.py --conform` runs over the tree, it prints no line
  holding `fixture population ·`, and its `legs:` line ends `· 7 fixture(s) tracked · 7 named`.
  Red when: the arm is not called, or a fixture is unnamed.
  figure: PINNED as AC1's is.
- **AC3** — When the `runtime waits fixtures` row is deleted from `tools/govkit/registry.toml` in the
  working tree and `python tools/run-gates/leg_factory.py --write` re-renders, the same `--conform` run
  exits 1 with a line holding `fixture population ·` and `tools/runtime/waits_fixture.py`, and its
  `legs:` line ends `· 7 fixture(s) tracked · 6 named`. After
  `git checkout -- tools/govkit/registry.toml tools/gate-legs.json`, AC2's output returns.
  Red when: the arm reads the population but never the argv, so a removed leg stays silent.
- **AC4** — When `python tools/run-gates/leg_factory.py --selftest` runs, it prints `arm ok` for the
  three cases S4 adds and for `control: the fixture conforms`. With the `check_fixture_population` call
  removed from `run_conform` in the working tree, the red case prints `arm FAIL`, and
  `git checkout -- tools/run-gates/leg_factory.py` restores it.
  Red when: the red case passes over an arm that never runs.
- **AC5** — When `python tools/memory-tree/door_fixture.py` runs with no argument, it prints one
  `door-fixture: <case> · held` or `· MISSED` line per name `--list` prints, then one
  `door-fixture: <n> case(s) · <k> missed` line, and exits 0 only when `<k>` is 0.
  `python tools/memory-tree/door_fixture.py --list` still prints the names and exits 0.
  Red when: the bare run prints the names and exits 2, as at base.
  cost: 38 scratch worlds, each a bare remote and two clones; minutes, not seconds.
- **AC6** — When `grep -cE '^(runtime (graph|lifecycle|limits|owner|progress|waits)|record door) fixtures'`
  runs over `tools/run-gates/selftest-budgets.txt` it prints 7, and each matched row holds
  `MEASUREMENT OWED`. The same names, grepped as quoted strings in `memory/map/features/runtime.md`,
  print 6, and `"record door fixtures"` in `memory/map/features/memory-tree-hygiene.md` prints 1.
  Red when: a held leg lands with no budget row or no dossier claim.
- **AC7** — When `python tools/run-gates/py_reads.py --guards "<name>"` runs for each of the seven leg
  names, it prints no gap.
  Red when: a row's guard misses a module its fixture's import closure walks.
- **AC8** — When `grep -c 'fixture population' tools/run-gates/README.md` runs, it prints 1 or more, and
  the sentence holding it names `*_fixture.py`.
  Red when: the README describes `--conform` without the arm.

## 7. Gates

`gate-leg conformance` · `leg-factory selftest` · `python reads (a name never bound, an import outside its guard)` · `every held leg is budgeted, every budget row resolves` · `leg ceilings clear their evidenced maximum` · `run-gates gov canary` · `run-gates canary` · `measure-legs selftest` · `govkit selftest` · `govkit refusal join` · `govkit acceptance matrix` · `policy fixtures` · `recall floor` · `recall floor arms` · `memory hygiene` · `spec tokens (a spec's own names resolve)`

New arm: tools/run-gates/leg_factory.py · covers AC2 AC3 · the `fixture population` arm of `--conform` over the live tree, red with the `runtime waits fixtures` row removed and re-rendered · none
New arm: tools/run-gates/leg_factory.py · covers AC4 · selftest red case: a tracked `kits/alpha/alpha_fixture.py` that no row's argv names · none
New arm: tools/run-gates/leg_factory.py · covers AC4 · selftest control: the same file untracked is silent · none
New arm: tools/run-gates/leg_factory.py · covers AC4 · selftest control: a tracked fixture named by a registry row's `{prefix}` argv is silent · none

What these gates do not check. The arm proves a leg's argv names each fixture. It does not prove that
the leg runs every case, since an argv of `--case <one>` names the file too, or that the leg passes,
which only the bar's run of it shows. A fixture not spelled `*_fixture.py` is outside the population,
and so is a fixture outside the tool root. A suite that runs a fixture from its body does not count as
naming it. In a tree with no govkit the arm does not run, and says so. The seven legs' first run is the
close's bar: no pass runs them, so AC5's door run and the six runtime fixtures' readings are owed
there.

## 8. Open questions

- **F1 — How does each fixture reach a leg: a bare `--fixture` flag that `runtime selftest --modules`
  picks up, or a leg row per fixture?**
  (a) A leg row per fixture, seven `[[exempt_leg]]` rows, with the population arm in
  `leg_factory.py --conform` joining tracked fixtures to rendered argv. One predicate covers every kit,
  the door fixture included. The arm reads only the manifest the bar runs, so it carries no copy of a
  kit's selector. Each fixture gets its own ceiling and guard, so a scoped bar can skip it.
  (b) A `--fixture` flag on each runtime fixture, picked up by `FIXTURE_FLAG_RE`. The door fixture sits
  outside that population, which reads only `tools/runtime/` directly, so it still needs a row. The arm
  in run-gates would then have to read runtime's module population, through a second copy of
  `FIXTURE_FLAG_RE` or a call into `selftest.py --modules --list`, coupling run-gates to the one selector
  this finding found vacuous. It also loads 62 more cases into one leg whose ceiling is 600 s.
  Recommendation: (a).
  RESOLVED (agent, 2026-12-19, delegated): (a), under the run's M3 mandate.
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18

## 9. Revision log

- rev-1 · 2026-12-19 · initial draft, by the brief 2026-12-19-prompt-TOOL-dWellOiledMachine-995-adopt-brief:
  review item H2 (finding id 4) of 2026-12-19-review-TOOL-dWellOiledMachine-1-closing-diff-round1, at
  the class the skeptic named. The seven legs are S1, the door fixture's bare run S2, the population
  arm S3 and its self-test S4, the budget and dossier rows S5, and the README S6, each read at base
  710b9f0c0.
- rev-2 · 2026-12-19 · S1, §4 Files touched, AC1 · folds
  2026-12-19-prompt-TOOL-dWellOiledMachine-995-fold: the unit's first pass (run wf_39959a6e-9f6) was
  handed back with its commit refused by the kickoff manifest's check 5, because S1 moves
  `tools/gate-legs.json` and the manifest that watches it was not re-stamped. S1 gains the `last-audit`
  re-stamp and the map re-render, Files touched gains their five paths, and AC1 gains the observation of
  the re-stamp. No mechanism changes.

## 10. Reuse audit

The seams extended: `tools/run-gates/leg_factory.py#run_conform`, the conformance check that already
grades every rendered row, gains S3's arm in the shape of `check_enforces`, a gov-only arm that
`run_conform_adopter` names as not graded. The `runtime selftest` `[[exempt_leg]]` row in
`tools/govkit/registry.toml` is the shape of S1's seven rows. The runtime fixtures' `run_fixture`
bare-run convention is what S2 gives the door fixture. The ESTIMATE and MEASUREMENT OWED form of
`selftest-budgets.txt`'s `runtime selftest` row is what S5 follows. The probe
`python tools/codebase-map/reuse_lookup.py "assert every tracked fixture script is named by some gate leg argv"`
ranked name-stem hits only: `tracked`, `legs`, `leg`, `fixture`, `run_fixture_git`,
`write_fixture_files` and `build_fixture`. None joins tracked fixtures to leg argv, so no existing
seam beyond those above fits. The build's four reuse-scout records,
`2026-10-26-build-TOOL-dWellOiledMachine-1-reuse-scout-a` to `-d`, name no seam that joins suites to
legs, read 2026-12-19.

Recall terms used: `python tools/memory-recall/query.py "every tracked fixture suite runs in some gate leg, a population check over the leg manifest" --terms "fixture population leg argv gate-legs.json exempt_leg conform leg_factory FIXTURE_FLAG_RE modules selftest vacuous selector empty population"`
