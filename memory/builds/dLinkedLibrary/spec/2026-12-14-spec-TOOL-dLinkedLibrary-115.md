# TOOL-dLinkedLibrary-115 — every upgrade step's phases are run by the govkit selftest or exempted by name, starting with the retire-reuse-lookup step

**Status:** CLOSED · rev-1 · 2026-12-14 · node a · Tier-2 · base 3ebf5bc6 · streams tooling · order 1 · ratified 2026-12-14

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-14-build-TOOL-dLinkedLibrary-115-acceptance-ledger.md](../build/2026-12-14-build-TOOL-dLinkedLibrary-115-acceptance-ledger.md) | journal | — |
| [2026-12-14-build-TOOL-dLinkedLibrary-115-red-fix-26.md](../build/2026-12-14-build-TOOL-dLinkedLibrary-115-red-fix-26.md) | red-fix | — |
| [2026-12-14-build-TOOL-dLinkedLibrary-115-red-fix-27.md](../build/2026-12-14-build-TOOL-dLinkedLibrary-115-red-fix-27.md) | red-fix | — |
| [2026-12-14-build-TOOL-dLinkedLibrary-115-widen-26.md](../build/2026-12-14-build-TOOL-dLinkedLibrary-115-widen-26.md) | widen | — |
| [2026-12-16-build-TOOL-dLinkedLibrary-1-runlog-84129256.md](../build/2026-12-16-build-TOOL-dLinkedLibrary-1-runlog-84129256.md) | log | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-102 TOOL-dLinkedLibrary-105 TOOL-dLinkedLibrary-106 TOOL-dLinkedLibrary-107 TOOL-dLinkedLibrary-112 TOOL-dLinkedLibrary-113 TOOL-dLinkedLibrary-114 TOOL-dLinkedLibrary-116 TOOL-dLinkedLibrary-117 |
| [2026-12-14-prompt-TOOL-dLinkedLibrary-115-build-brief.md](../prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-115-build-brief.md) | journal | — |
| [2026-12-14-prompt-TOOL-dLinkedLibrary-115-spec-brief.md](../prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-115-spec-brief.md) | journal | — |

<!-- /gen:spec-records -->

## 1. Goal

The closing diff review's round 1
(`memory/builds/dLinkedLibrary/reviews/2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round1.md`)
confirmed finding id 4 at HIGH, report item H1. The upgrade step `codebase-map/retire-reuse-lookup`,
`tools/govkit/steps/retire_reuse_lookup.py`, deletes two adopter files and rewrites the adopter's
`.unattended.conf` in place, and no suite runs its `up`, `down` or `witness`. Even so, the
`TOOL-dLinkedLibrary-42`, `TOOL-dLinkedLibrary-69` and `TOOL-dLinkedLibrary-70` acceptance ledgers record
`OWED: govkit selftest` against it.

This unit closes the class, not only the instance. It adds a census arm to `tools/govkit/selftest.py`
that reds when the suite never spawns a phase of any `[[upgrade]]` row, unless that phase has a named
exemption. It also adds the arm that runs this step's phases, and the step gets no exemption.

## 2. Scope (IN)

- **S1** — The step's arm. `tools/govkit/selftest.py` gains
  `check_retire_reuse_step(tmp, step_py=HERE / "steps" / "retire_reuse_lookup.py")`, modelled on
  `tools/govkit/selftest.py#check_house_step`. `main` calls it with `tmp / "drl"` on the line after
  `check_spawn_guard_step(tmp / "dsg")` (`tools/govkit/selftest.py@23cc9a5fe09b:8049`). Each target is
  built by `tools/govkit/fixture_target.py#build_target`, with no template, and its files are given as
  bytes. Each phase runs as `[sys.executable, "-I", str(step_py), verb, str(t)]`, which is how the runner
  runs it. Each case label opens `lookup-step-`. The cases:
  - **lookup**: `codebase-map/` holds `map_lib.py`, `house_index.py`, `reuse_lookup.py` and
    `reuse-lookup.agent.md`, and `.unattended.conf` holds `MAP_CLI="codebase-map/reuse_lookup.py"` and
    a LF line end. LIVENESS: `witness` exits 1 and names both lookup files and `.unattended.conf`.
    Then `up` exits 0, both lookup files are absent, and the conf's bytes equal its input with
    `house_index.py` in place of `reuse_lookup.py`. Then `witness` exits 0. Then `down` exits 0, every
    file outside `.git` is byte-identical to the tree before `up`, and `witness` exits 1 again.
  - **dangling**: `codebase-map/` holds `map_lib.py` and no lookup file, and the conf holds
    `MAP_CLI="codebase-map/house_index.py"` with no such file. `witness` exits 1 and prints
    `names no file under the target`. With `house_index.py` written, `witness` exits 0.
  - **bom-override**: no lookup file, with `map_lib.py` and `house_index.py` in `codebase-map/`. The conf
    is a UTF-8 BOM, then `MAP_CLI="codebase-map/house_index.py"`, then a later overriding
    `MAP_CLI="codebase-map/reuse_lookup.py"`, each line ending CRLF. `witness` exits 1 naming
    `.unattended.conf`. `up` exits 0 and rewrites the second line alone, keeping the BOM, the first
    line and both CRLFs, as a byte compare against the expected bytes shows. Then `witness` exits 0, and
    `down` restores the conf byte for byte.
  - **bom-blank**: both lookup files and `map_lib.py` are in `codebase-map/`. The conf is a BOM, then
    `MAP_CLI="codebase-map/reuse_lookup.py"`, then a later `MAP_CLI=""`. `up` exits 0, takes both
    lookup files out, and leaves the conf byte-identical, because bash's last assignment is blank. Then
    `witness` exits 0.

  The docstring names the finding, the four cases and the failing case, which is the step's blob at
  `74a38311b^`. Its `WHAT IT DOES NOT CHECK` line names a killed `up`, `down` over a conf edited since
  `up`, and an install-prefix kit directory other than `codebase-map/`.
  Observed by AC1 and AC2.
- **S2** — The census. `tools/govkit/selftest.py` gains these names:
  - `StepSpawnPopen`, a `subprocess.Popen` subclass. Its `__init__` reads the argv it was given, as a
    list, tuple, string or path. For each element whose path has a parent directory named `steps` and
    a `.py` suffix, it adds `(<file name>, <the next element>)` to the module set `STEP_SPAWNS`, and then
    it calls the parent `__init__` unchanged.
  - `arm_step_recorder()` sets `subprocess.Popen = StepSpawnPopen` once, and a second call changes
    nothing. `main` calls it as its first statement, before any arm runs, so every arm's
    spawn passes through it. A spawn made by `subprocess.run`, by
    `tools/govkit/upgrade_steps.py#run_step_isolated` or by `Popen` directly in this process is seen.
  - `derive_step_phases(rows)` reads `tools/govkit/upgrade_steps.py#StepRow` rows and returns the set of
    `(<program file name>, <verb>)` pairs. Each pair comes from a row's `up`, `down` or `witness` argv
    that holds an element ending `govkit/steps/<name>.py`. The verb is the element after it. A `down`
    that is `tools/govkit/upgrade_steps.py#DOWN_EXIT` or empty adds nothing, and `resume` is not read.
  - `STEP_RUN_EXEMPT`, a tuple of `(program, verb, why, date, unit)` rows in the shape of
    `tools/govkit/selftest.py#GIT_SPLIT_EXEMPT`, seeded with the rows of section 4's Inventory. No row
    names `retire_reuse_lookup.py`.
  - `derive_unrun_steps(phases, seen, exempt)` returns the sorted lines `unrun <program> <verb>` for
    each phase that is neither seen nor exempt. It returns `stale <program> <verb>` for each exempt pair
    that was seen, because the row is paid and has to come out. It returns
    `unknown <program> <verb>` for each exempt pair that no phase holds.
  - `check_step_census()`. `main` calls it after its last arm and before its `if FAILURES:` summary
    (`tools/govkit/selftest.py@23cc9a5fe09b:22360`). The population comes from
    `govkit_module().upgrade_steps.read_steps(GOV_ROOT, None, None)`. It prints one line naming the
    phase, seen and exempt counts. It checks four things. LIVENESS: the phases hold the three
    `retire_reuse_lookup.py` pairs. LIVENESS: `STEP_SPAWNS` is not empty. No `STEP_RUN_EXEMPT` row names
    `retire_reuse_lookup.py`. `derive_unrun_steps` returns no line, and a failure prints every line it
    returned.

  Observed by AC3, AC4 and AC5.
- **S3** — The seed is graded on the real tree. The builder derives the `STEP_RUN_EXEMPT` rows by
  reading the arms that spawn each program. Section 4's Inventory is this spec's reading at `3ebf5bc67`,
  and the builder re-reads it at the build's base.
  NOT OBSERVED by a pass criterion: whether the seed equals what the whole suite spawns is known only
  from a full `govkit selftest` run. The close runs it, and a wrong row reds there in either direction,
  as `unrun` or as `stale`.
- **S4** — The OWED rows are re-pointed. In each of these ledgers, `OWED: govkit selftest` gets the words
  `its lookup-step- cases, check_retire_reuse_step (TOOL-dLinkedLibrary-115)` added after the leg's
  token. The ledgers and rows are:
  `memory/builds/dLinkedLibrary/build/2026-12-13-build-TOOL-dLinkedLibrary-42-acceptance-ledger.md`,
  its AC2 row;
  `memory/builds/dLinkedLibrary/build/2026-12-13-build-TOOL-dLinkedLibrary-69-acceptance-ledger.md`,
  its AC2 row; and
  `memory/builds/dLinkedLibrary/build/2026-12-13-build-TOOL-dLinkedLibrary-70-acceptance-ledger.md`,
  its AC1 row. No other byte of those records moves.
  Observed by AC6.
- **S5** — The budget row. The `govkit selftest` row of `tools/run-gates/selftest-budgets.txt` gets a
  `Then PINNED proxy scaled 2026-12-14 by TOOL-dLinkedLibrary-115's cases, not a reading:` clause. It
  gives AC1's in-process wall time, times 1.5 and rounded up, and the row's figure rises by that amount.
  This follows the clauses that row already carries for added cases. The census adds no spawn.
  Observed by AC7.

## 3. Non-goals (OUT)

- Arms for the exempted phases. Each `STEP_RUN_EXEMPT` row is a debt that a later unit pays by adding an
  arm. When that arm runs, the census's `stale` line makes the paying unit delete the row.
- A phase run only in a grandchild process, such as a step that `govkit update`'s walker spawns or a
  step's own `--fixture` plants. The recorder sees only this process's spawns, which is the finding's
  predicate: a suite runs the phase over a scratch target.
- Another suite's runs. `tools/roles/adopt-roles.test.sh` names `house_overlays_to_instructions.py`, but
  the census reads the govkit selftest alone.
- A step program file that no row names, such as `tools/govkit/steps/conf_to_policy.py`. The population
  is the rows, which is what the walker runs.
- The static scan at `tools/govkit/selftest.py@23cc9a5fe09b:21951`. It still globs `steps/*.py` for
  direct writes, unchanged.
- Any change to `tools/govkit/steps/retire_reuse_lookup.py`.

### Edges

- **hands-off** external — the `STEP_RUN_EXEMPT` rows, each paid down by a later unit that adds the arm and deletes the row

## 4. Design

### Evidence

- `tools/codebase-map/kit.toml@3ebf5bc67:242` is the `[[upgrade]]` row `codebase-map/retire-reuse-lookup`.
  Its `up`, `down` and `witness` are `python {gov}/govkit/steps/retire_reuse_lookup.py <verb> {target}`.
- `tools/govkit/upgrade_steps.py#read_steps` reads every `[[upgrade]]` row: the steps file beside it,
  then each registry entry's descriptor. That covers `tools/govkit/steps.toml` and
  `tools/govkit/entries/playbook.kit.toml`, which a `tools/*/kit.toml` glob would miss. This pass ran it
  in process at `3ebf5bc67`, and it returned 34 rows naming 18 step programs (DERIVED by that call).
- `tools/govkit/upgrade_steps.py#run_step_isolated` spawns a row's phase from the calling process. The
  suite reads the floor row through it on gov's own tree (`tools/govkit/selftest.py@23cc9a5fe09b:6559`).
- `tools/govkit/selftest.py#check_memory_tree_steps` spawns its programs through
  `f"memory_{name}.py"`. A grep for `memory_front_matter` in the suite finds nothing, yet the arm runs
  its `up`. So a name census undercounts (DERIVED by `git grep -c memory_front_matter -- tools/govkit/selftest.py`).
- `tools/govkit/upgrade_steps.py#write_from_before_image` removes the image and its two empty parent
  directories. So a `down` leaves the tree byte-identical outside `.git`, which S1's lookup case compares.
- `tools/govkit/upgrade_steps.py#resolve_kit_dir` probes `<target>/codebase-map/map_lib.py`, so each S1
  target carries `map_lib.py` there.

### Inventory

The identifiers minted are all in `tools/govkit/selftest.py`, each graded by the lexicon cell named
beside it (`python tools/lexicon/lexicon.py --suggest <name> --as <cell>`, OK at this pass):

| Identifier | Cell |
|---|---|
| `check_retire_reuse_step` | `py.function` |
| `arm_step_recorder` | `py.function` |
| `derive_step_phases` | `py.function` |
| `derive_unrun_steps` | `py.function` |
| `check_step_census` | `py.function` |
| `StepSpawnPopen` | `py.type` |
| `STEP_SPAWNS`, `STEP_RUN_EXEMPT` | none: the lexicon declares no constant cell |

The `STEP_RUN_EXEMPT` seed comes from reading each step arm's spawns at `3ebf5bc67`. Every row's `why`
says it was pre-existing and unrun at the census's landing, its `date` is the landing date, and its
`unit` is `TOOL-dLinkedLibrary-115`.

| Program | Verbs exempted | Read from |
|---|---|---|
| `adopter_rules_to_overlay.py` | `up`, `down` | no arm names it |
| `adopter_rules_witness.py` | `witness` | no arm names it |
| `conf_pins_to_ledger.py` | `up`, `down`, `witness` | no arm names it |
| `registry_to_ledger.py` | `up`, `down`, `witness` | no arm names it |
| `memory_journal_alias.py` | `down`, `witness` | `tools/govkit/selftest.py#check_memory_tree_steps` runs `up` alone |
| `memory_front_matter.py` | `down`, `witness` | `tools/govkit/selftest.py#check_memory_tree_steps` runs `up` alone |
| `kickoff_facts_to_overlay.py` | `up`, `down`, `witness` | `tools/govkit/selftest.py#check_kickoff_facts_step` runs its `--fixture` alone |
| `python_floor.py` | `down` | the floor row's `preflight` runs through `run_step_isolated`; no arm runs `down` |

The programs with every phase run, and so with no row, are `receipt_schema_4.py`, `inherited_red.py`,
`review_rounds.py`, `fanout_cap.py`, `spawn_guard_pack.py`, `reviewer_merge.py`,
`house_overlays_to_instructions.py`, `memory_retag.py`, and `retire_reuse_lookup.py` once S1 lands.

### Rollout

Order 3. `TOOL-dLinkedLibrary-116` re-measures the `adopt program selftest` row (round 1's id 5), so it
also writes `tools/run-gates/selftest-budgets.txt`. The two passes therefore run in sequence and never
as one parallel group (`doc.build-method#m6-passes-commits-parallelism`). If the roster gives both the
same order, the main loop sequences them.

### Files touched (estimate)

- `tools/govkit/selftest.py`: S1, S2, S3
- `memory/builds/dLinkedLibrary/build/2026-12-13-build-TOOL-dLinkedLibrary-42-acceptance-ledger.md`: S4
- `memory/builds/dLinkedLibrary/build/2026-12-13-build-TOOL-dLinkedLibrary-69-acceptance-ledger.md`: S4
- `memory/builds/dLinkedLibrary/build/2026-12-13-build-TOOL-dLinkedLibrary-70-acceptance-ledger.md`: S4
- `tools/run-gates/selftest-budgets.txt`: S5

### Alternatives rejected

- **A name census over suite sources.** It is decided at F2. It misses a program spawned through an
  f-string, and a name in the source does not show a run.
- **One shared recording `run_step` helper.** It is decided at F2. It rewrites the eight arms'
  `run_step` closures for no behaviour, and a spawn that bypasses the helper goes unseen.
- **Exempting whole programs.** It is decided at F3. It would stop grading the phases a partly armed
  program already runs.
- **Filing the census as an ask.** It is decided at F1.

## 5. Production-readiness checklist

- security — S1 runs the step over scratch targets under the suite's temp root, so nothing outside it
  is written. The recorder only reads argvs and never changes them.
- perf / scale — S1 builds four fixture targets and makes 13 step spawns (DERIVED from S1's
  cases). The census makes one set operation over 34 rows (DERIVED by `read_steps` at `3ebf5bc67`). S5
  prices it.
- error / empty / loading states — The census's two LIVENESS checks stop an empty population or an
  unarmed recorder from reading as coverage.
- observability — The census prints its phase, seen and exempt counts and, on a failure, every `unrun`,
  `stale` and `unknown` line.
- risks — An install whose rows differ from gov's would red the `unknown` half. The suite already
  assumes gov's rows at its floor-row read (`tools/govkit/selftest.py@23cc9a5fe09b:6559`). A seed row that
  the full run finds wrong reds at the close, and the fix is to delete or add that row.
- testing — AC1 to AC7 are in-process probes and greps. The two new arms are declared in section 7.
- migration — N/A: no data and no adopter file changes.
- user docs — N/A: the suite is gov's own and no `help/` page describes it.

## 6. Acceptance criteria

- **AC1** — When `python -c "import sys,pathlib; sys.path.insert(0,'tools/govkit'); import selftest as s; s.check_retire_reuse_step(pathlib.Path(sys.argv[1])); print('FAILURES', s.FAILURES)" "$TEMP/rr115a"`
  runs, it prints an `ok` line for every `lookup-step-` case and `FAILURES []`.
  Red when: `check_retire_reuse_step` is absent, or any phase of the step diverges from S1's cases.
  cost: four fixture repositories, tens of seconds (UNVERIFIED until the build pass times it for S5).
- **AC2** — When the same call runs with `step_py` set to a scratch copy, it prints a `FAIL` line naming
  the `dangling` case. The copy is made by copying `tools/govkit/` to `"$TEMP/rr115b/gk"`, then writing
  the step's blob at `74a38311b^`, read by `git show`, over the copy's `retire_reuse_lookup.py`.
  Red when: the arm reads green over the blob from before `TOOL-dLinkedLibrary-42`, so it cannot fail on
  the regression it exists for.
- **AC3** — When `python -c "import sys; sys.path.insert(0,'tools/govkit'); import selftest as s; print(s.derive_unrun_steps({('a.py','up'),('a.py','witness'),('b.py','up')}, {('a.py','up'),('b.py','up')}, (('b.py','up','w','2026-12-14','T'),('c.py','up','w','2026-12-14','T'))))"`
  runs, it prints exactly `['stale b.py up', 'unknown c.py up', 'unrun a.py witness']`.
  Red when: any of the three finding kinds is not derived.
- **AC4** — When `python -c "import sys; sys.path.insert(0,'tools/govkit'); import selftest as s; ph=s.derive_step_phases(s.govkit_module().upgrade_steps.read_steps(s.GOV_ROOT,None,None)); print(sorted(p for p in ph if p[0]=='retire_reuse_lookup.py'), [r[:2] for r in s.STEP_RUN_EXEMPT if r[:2] not in ph or r[0]=='retire_reuse_lookup.py'])"`
  runs over the tree, it prints the three `retire_reuse_lookup.py` pairs `down`, `up` and `witness`, then `[]`.
  Red when: the population misses the step, or a seed row names no row's phase or exempts the step.
- **AC5** — When `python -c "import sys,pathlib; sys.path.insert(0,'tools/govkit'); import selftest as s; s.arm_step_recorder(); ph=s.derive_step_phases(s.govkit_module().upgrade_steps.read_steps(s.GOV_ROOT,None,None)); f=lambda: [x for x in s.derive_unrun_steps(ph,set(s.STEP_SPAWNS),s.STEP_RUN_EXEMPT) if 'retire_reuse_lookup.py' in x]; b=f(); s.check_retire_reuse_step(pathlib.Path(sys.argv[1])); print(b, f())" "$TEMP/rr115c"`
  runs, it prints the three `unrun retire_reuse_lookup.py` lines and then `[]`. This is the census red
  over the finding's state and green once S1's arm has run.
  Red when: the recorder misses a spawn of `subprocess.run`, or the census exempts the step.
- **AC6** — When `grep -c "check_retire_reuse_step (TOOL-dLinkedLibrary-115)"` runs over each of the three
  ledgers S4 names, it prints `1`. `git diff --stat` over them shows one changed line each.
  Red when: an OWED row still names the bare leg alone.
- **AC7** — When `grep "^govkit selftest" tools/run-gates/selftest-budgets.txt` runs, the row carries the
  `by TOOL-dLinkedLibrary-115's cases` clause, and its figure is above its value at `3ebf5bc67`.
  Red when: the row is unchanged.
  figure: PINNED by the build pass's AC1 timing, stated in the clause.

## 7. Gates

`govkit selftest` · `govkit refusal join` · `govkit acceptance matrix` · `policy fixtures` · `recall floor` · `recall floor arms` · `memory hygiene` · `spec tokens (a spec's own names resolve)` · `every held leg is budgeted, every budget row resolves`

New arm: tools/govkit/selftest.py · covers AC1 AC2 · the `lookup-step-` cases, staged red by writing the step's blob at `74a38311b^` over `tools/govkit/steps/retire_reuse_lookup.py` · none
New arm: tools/govkit/selftest.py · covers AC3 AC4 AC5 · `check_step_census`, staged red by deleting the `check_retire_reuse_step` call from `main`, which leaves the three `retire_reuse_lookup.py` phases unrun · none

`govkit selftest` is a slow suite. AC2 and AC5 observe each new arm red and then green by direct
in-process checks during the build pass, and the suite runs once at the close.

## 8. Open questions

- **F1 — Does this unit build the census, or file it as an ask?** Options: (a) build it here, with S1's
  arm as the coverage it requires of the one program it does not exempt; (b) build S1 alone and file
  the census as an ask. Under (b) the finding is closed by the instance alone. The brief's acceptance
  refuses that, and `doc.build-method#m8-closing-the-build` owes every confirmed finding a left-shift
  gate. So veto 1 discards (b). Under (a) the census is the unit's one mechanism
  (`doc.build-method#m2-the-spec-set-decompose-detect-classify-act`), and S1 is what it demands to read
  green. It is also an arm in an existing suite, so it adds no public surface and changes no governance
  carrier, which veto 2 would catch. RESOLVED (agent, 2026-12-14, delegated): (a).
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18 · widens: none · relaxes: none
- **F2 — How does the census see that a phase ran?** Options: (a) a `subprocess.Popen` subclass armed
  at `main`'s start, which records every step spawn this process makes; (b) a name census over suite
  sources; (c) one shared recording `run_step` helper that the eight arm closures call. (b) misses
  `memory_front_matter.py`, which is spawned through an f-string (section 4 Evidence), and a name is not
  a run, the very gap the finding names. So veto 1 discards it. (c) sees only the spawns routed through
  it and rewrites eight arms. (a) sees every spawn in the process, `run_step_isolated`'s too, and
  changes no arm. RESOLVED (agent, 2026-12-14, delegated): (a).
  options: (a) > (c) · pick: (a) · admitted-by: principle.p18 · widens: none · relaxes: none
- **F3 — What does an exemption name?** Options: (a) a `(program, verb)` pair; (b) a program. Under
  (b), `memory_journal_alias.py`'s armed `up` would stop being graded once its unarmed `down` was
  exempted. RESOLVED (agent, 2026-12-14, delegated): (a).
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18 · widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-12-14 · initial draft from
  `memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-115-spec-brief.md`, for
  round 1's finding id 4 (HIGH, H1) of
  `2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round1`, written against `3ebf5bc67`.

## 10. Reuse audit

The seams extended are these. `tools/govkit/upgrade_steps.py#read_steps` is the census's population,
the reader the walker uses. `tools/govkit/selftest.py#GIT_SPLIT_EXEMPT` gives the exemption rows their
shape. `tools/govkit/selftest.py#check_house_step` is the model for S1's arm, and
`tools/govkit/fixture_target.py#build_target` builds its targets. No existing seam records a spawn:
`git grep -n "subprocess.Popen = " -- tools/govkit/` finds none, so the recorder is new.
`python tools/codebase-map/house_index.py --slot dLinkedLibrary TOOL-dLinkedLibrary-115 --role gov-spec-writer`
answered "not searched — no reuse scout record of dLinkedLibrary names TOOL-dLinkedLibrary-115". So the
seams were found by reading `selftest.py` and `upgrade_steps.py`, and that miss is recorded here as
`doc.build-method#m5-recall-and-reuse` asks. The finding's list of unnamed programs disagreed with the
source in two places. It named `memory_retag.py`, which `check_memory_tree_steps` runs in all three
phases. It missed `kickoff_facts_to_overlay.py` and `python_floor.py`'s `down`. Section 4's Inventory
follows the source. The recall query below printed no hit.

Recall terms used: `python tools/memory-recall/query.py "a census arm that reds any upgrade step program no suite runs up down and witness of" --terms "census upgrade step program up down witness selftest arm exemption unexercised read_steps spawn"`
