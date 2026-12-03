# TOOL-aLoweredFloor-3 — a guarded leg's verdict is keyed on its own row, its entry point and its declared paths, and lineage reuse no longer dies when another leg's row moves

**Status:** INPROGRESS · rev-3 · 2026-12-03 · node a · Tier-2 · base d6688718 · streams tooling · order 1

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-02-build-TOOL-aLoweredFloor-3-1-acceptance-ledger.md](../build/2026-12-02-build-TOOL-aLoweredFloor-3-1-acceptance-ledger.md) | journal | — |
| [2026-12-03-build-TOOL-aLoweredFloor-3-2-measurement.md](../build/2026-12-03-build-TOOL-aLoweredFloor-3-2-measurement.md) | journal | TOOL-aLoweredFloor-4 TOOL-aLoweredFloor-5 TOOL-aLoweredFloor-6 TOOL-aLoweredFloor-7 |
| [2026-12-02-prompt-TOOL-aLoweredFloor-3-brief.md](../prompts/2026-12-02-prompt-TOOL-aLoweredFloor-3-brief.md) | research | TOOL-aLoweredFloor-4 TOOL-aLoweredFloor-5 TOOL-aLoweredFloor-6 |
| [2026-12-02-prompt-TOOL-aLoweredFloor-3-revision.md](../prompts/2026-12-02-prompt-TOOL-aLoweredFloor-3-revision.md) | research | TOOL-aLoweredFloor-7 |
| [2026-12-03-prompt-TOOL-aLoweredFloor-3-revision.md](../prompts/2026-12-03-prompt-TOOL-aLoweredFloor-3-revision.md) | research | — |
| [2026-12-03-review-TOOL-aLoweredFloor-3-closing-diff-review-round1.md](../reviews/2026-12-03-review-TOOL-aLoweredFloor-3-closing-diff-review-round1.md) | diff-review | TOOL-aLoweredFloor-4 TOOL-aLoweredFloor-5 TOOL-aLoweredFloor-6 TOOL-aLoweredFloor-7 |

<!-- /gen:spec-records -->

## 1. Goal

A leg that declares the paths it reads keeps its recorded green until its own manifest row, its
entry point or one of those paths moves. Today the boundary's lineage mode drops every recorded
green whenever any row of the manifest moves, and a guarded leg's key does not see an entry point
that sits outside its guard.

## 2. Scope (IN)

- **S1** — A guarded leg's input key also takes every word of its argv that names a file in the
  working tree, by blob. The guard pass keeps reading the guard alone, so no scoped bar skips a leg
  it runs today. An unguarded leg keeps the whole-tree fingerprint. Observed by AC1.
- **S2** — The lineage mode stops comparing the ledger row's manifest blob with this run's. The
  row term is the row hash the key already carries, so a leg misses when its own row moves and
  never because another row moved. The ledger keeps its nine fields. Observed by AC2.
- **S3** — `REUSE_SCHEMA` moves from 4 to 5, so every key earned under the old composition misses
  once. Observed by AC3.
- **S4** — The evidence suite gains the equivalence arms and the planted violations of section 4's
  arm table, and its manifest arm is re-staged to the new rule. Observed by AC4 and AC8.
- **S5** — The evidence suite gains one lineage arm per read class, for a class that has none
  today. Observed by AC5 and AC8.
- **S6** — The reuse section of `tools/run-gates/README.md` and the runner's own comments state the
  key and the lineage terms as built, and `KIT_RUN_GATES_VERSION` moves. Observed by AC6.
- **S7** — The unit's acceptance record holds the before and after reading of each leg of the
  reuse population, and the reuse lines of the closing bar. Observed by AC7.

## 3. Non-goals (OUT)

- No path-set declaration for an unguarded leg. That is TOOL-aLoweredFloor-7, by F1.
- No soundness sample in the lineage mode. F2 rules it out of this build.
- No new guard, hold, skip, exemption or ceiling on any row, and no row of `tools/gate-legs.json`
  changes.
- No second store: the cache under the git common dir and the ledger stay the two stores, read by
  the modes that read them today.
- No change to which mode a run takes, to `.githooks/pre-push`, or to the stamps' preconditions.
- No in-run walk of a Python entry point's imports. The design section records why.
- No change to `tools/run-gates/py_reads.py` or to the leg that runs it.

### Edges

- **consumes-from** external — the guard arm of `tools/run-gates/py_reads.py`, which reds a walked
  import a guard does not cover. Without it a guarded Python leg's imports are not all in its key.
- **consumes-from** external — the post-merge full bar, which runs with no reuse mode. It is the
  one execution that sees an undeclared read no key names.
- **hands-off** `TOOL-aLoweredFloor-7` — the `keyspecs` array and the lineage row term, which that
  unit reads for an unguarded leg that declares a proven path set.

## 4. Design

### Where the code was read

| Fact | Where |
|---|---|
| The key text is argv, the row's classes and row hash, the declared reads, the inputs and the toolchain digest | `tools/run-gates/run-gates.sh#build_key_text` |
| A guarded leg's inputs are the `ls-files -s` listing of its guards plus the dirt rows under them, an unguarded leg's the whole-tree fingerprint | `tools/run-gates/run-gates.sh#build_key_text`, `tools/run-gates/run-gates.sh#input_key` |
| The bulk path sends a leg whose guard is not plain to the per-leg path | `tools/run-gates/run-gates.sh#build_input_keys`, `tools/run-gates/run-gates.sh#check_plain_guard` |
| The row hash is the row less its declarative keys | `tools/run-gates/run-gates.sh@4d21462399e0:3142`, `tools/run-gates/held_halves.py@396b210f9165:211` |
| The four read classes and what each puts in the key | `tools/run-gates/run-gates.sh@4d21462399e0:3775-3779` |
| The lineage mode's manifest term | `tools/run-gates/run-gates.sh@4d21462399e0:4241` |
| The ledger row's nine fields | `tools/run-gates/run-gates.sh@4d21462399e0:5945-5946` |
| `REUSE_SCHEMA=4` | `tools/run-gates/run-gates.sh@4d21462399e0:3889` |
| The hook exports the lineage knob on its own FULL decision | `.githooks/pre-push@71e2aba90001:2671` |
| The profiler copies its caller's environment and sets the full flag | `tools/run-gates/profile_bar.py@738be99ff1c9:503-512` |
| The lineage fixture: `pa` runs a script outside its guard `ga/`, `pu` is unguarded | `tools/run-gates/run-gates.evidence.test.sh#build_lin_repo` |
| The arm that pins the manifest term today | `tools/run-gates/run-gates.evidence.test.sh@82ff6fbd11af:2042-2051` |
| The guard arm's plant, an import outside its guard | `tools/run-gates/py_reads.py#run_selftest` |
| A role agent may not launch the runner or a suite | `tools/hooks/scratch-guard.js#GATE_RUNNERS` |

### What exists and what is missing

The brief's rule has four terms. Three already hold in the cache modes. The manifest row enters
every key as the row hash. A leg declaring `history`, `base`, `clock` or `remote` is keyed on
HEAD, the base, the day or the observed remote, and a legacy `impure` is never reused. The
declared path set is the `guard`, whose blobs enter the key.

Two things are missing. The entry point enters the key only when the guard happens to cover it.
The lineage mode adds a fifth term, the whole manifest's blob, which voids every row when any row
moves. The retrospective names that term as what stopped lineage reuse.

### The key specs

The read loop that fills `guards` fills one more array, `keyspecs`. For a leg with a non-empty
guard it holds the guards followed by each argv word that names a regular file relative to the
directory the legs run from. For an unguarded leg it is empty.

`input_key`, `build_key_text` and `build_input_keys` read `keyspecs` wherever they read `guards`
today: the `ls-files -s` pathspecs, the dirt share, the union and the slices. The guard pass, the
docs mode and every other reader keep `guards`.

A file word is a pathspec, so it obeys `check_plain_guard`. A leg with a file word that is not
plain gets a dash for its key, which never matches. That is stricter than the per-leg path a
non-plain guard takes, because a file name carrying a glob byte would be read as a pattern there.

The cost is one builtin `-f` test per argv word of a guarded leg, and no spawn.

### The lineage row term

The comparison of `_blob` with `MANIFEST_BLOB` leaves the lineage block. The block keeps every
other term: not `impure`, an observed remote for a `remote` leg, an `ok` row carrying a key,
`full` reading `1`, the earning run's base, an ancestor head, and key equality.

Key equality is the row term. The key hashes the row hash, so a reworded argv, guard, ceiling or
read class misses. A row's `tag`, `purpose`, `tests`, `enforces`, `level`, `precommit` and `pack`
are outside the row hash by `DECLARATIVE_LEG_KEYS`, and the runner reads none of them when it runs
a leg.

An unguarded leg still misses on any manifest edit, because the manifest is a file of the tree its
fingerprint covers. That is the brief's "no declared read set", unchanged.

The ledger row still writes `manifest_blob` in field 8. The dispatch hint and the run record read
the same nine fields, and a field that stops being compared costs nothing to keep.

### The arms

All arms sit in the lineage section of the evidence suite and build on `build_lin_repo`. Each
lineage run pins nothing new: the mode has no sample.

| Arm | State staged after the earning full run | Asserted |
|---|---|---|
| K1 | a fourth row `pd` is added to the manifest and committed | `pa` and `pb` print `GATE reuse`, `pu` and `pd` execute, the stamp's `reused` is 2 |
| K2 | `pa`'s own row gains a ceiling | `pa` executes, `pb` prints `GATE reuse` |
| K3 | `pa`'s script gains a comment line and is committed | `pa` executes, `pb` prints `GATE reuse` |
| K4 | `pa`'s script is rewritten to exit 1 and committed | `GATE FAIL  pa`, and no `GATE reuse pa`, under lineage and under the env mode |
| K5 | `gb/f` is set back to `broken` and committed | `GATE FAIL  pb`, and no `GATE reuse pb`, under lineage and under the env mode |
| K6 | each of the four states above, and the unchanged tree | the sorted `GATE FAIL` rows and the exit code of a full run with no reuse equal those of the lineage run and of the env run |
| K7 | a row earned by a runner copy whose schema reads 4 | the lineage run reuses nothing |
| K8 | one leg per class: `history` after an unrelated commit, `clock` with `GATE_REUSE_DAY` moved, `base` with `GATE_BASE` moved, `remote` with no remote configured | each executes while `pb` prints `GATE reuse` |

K1 replaces the arm labelled AC4 at the cited lines, whose assertion is the rule S2 retires. K1
and K3 are red at the base: the base reuses nothing in K1 and reuses `pa` in K3. Every refusal arm
keeps the suite's control, `check_lin_control`, so a key that never matched cannot pass as a
refusal. K8 adds an arm only for a class the lineage section does not already pin, and the builder
names the existing arm in the acceptance record where it does.

### What this does not check

- A read no declaration names. A guarded leg that opens a data file outside its guard keeps a
  stale green under lineage until its key moves or a run with no reuse mode executes it. The
  post-merge full bar is that run, and it runs after the landing.
- What a shell entry point sources or executes. Only the entry file's own blob enters the key.
- A Python import outside the guard, inside this runner. The `python reads` leg reds it in the
  same bar, and its fix moves the guard or the importing file, either of which moves the key.
- A tool upgraded in place, and an environment variable outside the digest's set. Both are the
  README's stated limits and are unchanged.
- Whether a guard is complete. The key is as good as the declaration, as before.

### Inventory

| Identifier | Kind | Home |
|---|---|---|
| `keyspecs` | bash array, one entry per manifest row | `tools/run-gates/run-gates.sh` |
| K1 to K8 | arm labels | the evidence suite's lineage section |

### Migration

`REUSE_SCHEMA` 5 makes every cache entry and every keyed ledger row miss once. The first full run
on a clean tree after the change re-earns them. No file is rewritten and no upgrade step is owed.

### Rollout

On by default. The lineage mode is already what the hook asks for on a FULL decision, and the
cache modes are already keyed through the same composition. There is no switch to add.

This unit edits `tools/run-gates/run-gates.sh`. Any sibling unit that edits the runner has a write
set that intersects this one, so the two are sequenced and never dispatched together.

### Files touched (estimate)

`tools/run-gates/run-gates.sh` · `tools/run-gates/run-gates.evidence.test.sh` ·
`tools/run-gates/README.md` · `memory/guides/SESSION-KICKOFF.md`

The runner is on the kickoff manifest's `watch:` line, so the manifest's `last-audit` stamp moves
in the commit that stages the runner.

### Alternatives rejected

- **Walk each guarded Python leg's imports at run start and key on the closure.** The existing
  walker printed one leg's closure in 7.35 s [PINNED, `py_reads.py --guards "recall floor"`,
  measured 2026-12-02 on node a]. The manifest holds 30 guarded rows the walker reads [DERIVED,
  counted 2026-12-02 by the walker's own row predicate], and the whole saving is bounded at 38.8 s
  of wall. The guard arm already reds an import outside its guard, so the closure is in the key
  wherever that leg is green.
- **A second cache keyed per row.** The brief rules it out, and the cache is already per key.
- **Dropping field 8 from the ledger.** Every reader of the nine-field row would move for no gain.

## 5. Production-readiness checklist

- security: no new input crosses a trust boundary. A file word that is not plain yields a dash key,
  so no argv text reaches git as a pattern.
- perf / scale: one `-f` test per argv word of a guarded leg at run start. The saving is in
  section 6, AC7.
- error / empty / loading states: an unmeasurable key stays a dash and executes the leg. A ledger
  row with no key, an empty `full` or a non-ancestor head still executes it.
- observability: unchanged lines. A reused leg prints `GATE reuse`, the summary counts it, and the
  stamp records `reused`.
- risks: S2 reverses a criterion a landed unit pinned, TOOL-aFrugalTurnstile-4's AC4, on the mode
  whose reuses may stamp a full green. The brief orders that rule. The build's README makes the
  landing of a runner change the owner's.
- testing: the probes of section 6 in a scratch repository, and arms K1 to K8, observed by the
  main loop.
- migration: N/A — a one-time miss, no stored data rewritten.
- user docs: no page under `help/` states the reuse terms. The kit README's reuse section is the
  operator's reference and S6 keeps it current.

## 6. Acceptance criteria

Each probe builds the suite's lineage fixture in a scratch repository under the system temp
directory, outside the worktree, with this tree's runner files copied in, and runs fixture bars there. "The base copy" is
the same fixture holding the runner at `d6688718`.

- **AC1** — When a probe earns a full run, appends a comment line to `pa`'s script, commits, and runs
  the lineage mode, the output holds `GATE ok    pa` and `GATE reuse pb`. The base copy prints
  `GATE reuse pa` for the same steps. With `fx/` added to `pa`'s guard in both copies, `pa`'s
  ledger key, field 4, is the same before and after the unit's key change apart from the schema.
  Red when: an edited entry point outside the guard still reuses, or a leg whose guard already
  covers its entry point gains a second listing of it.
- **AC2** — When a probe earns a full run, adds a fourth row `pd` to the manifest, commits, and
  runs the lineage mode, the output holds `GATE reuse pa`, `GATE reuse pb`, `GATE ok    pd` and
  `GATE ok    pu`, and `gate-full-green` reads `reused` 2. When `pa`'s own row gains a ceiling
  in place of the fourth row, the output holds `GATE ok    pa` and `GATE reuse pb`. The base copy
  prints no `GATE reuse` line for the first case.
  Red when: another row's edit voids a guarded leg, or a leg's own row edit does not.
- **AC3** — When `grep -n '^REUSE_SCHEMA=' tools/run-gates/run-gates.sh` runs, it prints one line
  reading 5. When a probe earns a full run with the base copy and runs the lineage mode with this
  tree's runner over the same ledger, no `GATE reuse` line prints.
  Red when: a key earned under the old composition is reused.
- **AC4** — When a probe stages each state of arms K4 and K5, the lineage run and the
  `GATE_REUSE` run with `GATE_REUSE_SAMPLE` at 0 each print the `GATE FAIL` row and no
  `GATE reuse` row for the violated leg. Over the five states of K6, the sorted `GATE FAIL` rows
  and the exit code are the same in the run with no reuse, the lineage run and the env run.
  Red when: a planted violation is carried green through a cache hit or a ledger hit, or a reusing
  run's failing rows differ from the executing run's.
- **AC5** — When a probe stages each class of arm K8, the leg declaring it prints `GATE ok` and
  `pb` prints `GATE reuse` in the same run.
  Red when: a `history`, `clock`, `base` or `remote` leg is reused after what it declares moved.
  fixture: `GATE_REUSE_DAY` and `GATE_BASE` are the seams; the scratch repository has no remote.
- **AC6** — When `grep -n 'manifest_blob' tools/run-gates/README.md` runs, no hit sits in the
  lineage paragraph's list of terms. `grep -n 'argv' tools/run-gates/README.md` holds a line in
  the key paragraph saying a guarded leg's key takes the files its argv names. The line
  `grep -n '^KIT_RUN_GATES_VERSION=' tools/run-gates/run-gates.sh` prints no longer reads 1.64.
  Red when: the README still states the manifest term, or the shipped bytes moved under an
  unmoved version.
- **AC7** — When the main loop runs each of the eight legs below alone by its own argv before the
  unit and after it, each pair has the same verdict and the same failing rows, and both outputs
  are in the acceptance record. When the closing bar is run through
  `tools/run-gates/profile_bar.py` with `GATE_REUSE_LINEAGE` exported, its output holds one
  `GATE reuse` line for each of those legs whose ledger key equals the key that run computed, and
  the record states the reused count and their summed seconds beside the before-figure.
  Red when: the bar prints no `GATE reuse` line while at least one of the eight keys matched.
  permission: a role pass runs no leg and no bar. Both readings are the main loop's.
  fixture: the worktree's ledger must hold a row with `full` reading `1` for a leg, earned on a
  clean tree at an ancestor of the closing tip under schema 5. An earlier full bar on this
  worktree gives one. Whether a one-row manifest named by `GATE_LEGS` earns one for a real leg is
  UNVERIFIED.
  figure: before, 0 legs reused on the push run [PINNED, aDietedBar's measurement record, "The
  speed features, in these two runs", 2026-12-02]. After, at most 310.5 leg-seconds and 38.8 s of
  work-bound wall at width 8 [DERIVED, the `push_s` of the eight rows in aDietedBar's leg table
  summed, over 8]. The realised figure is whichever of the eight guards did not move.
- **AC8** — When the main loop runs the suite on section 7's `New arm:` lines, arms K1 to K8 print
  their pass marks, every base line but the retired manifest arm prints as before, and
  `FLOOR_ASSERTIONS` is met at its raised value. K1 and K3 are red against the base runner.
  Red when: a new line cannot fail, or a base line other than the retired one moves.
  permission: a role pass runs no suite. The pass's proxies are AC1 to AC5.
  cost: one run of the evidence suite, a slow suite on the owner's typed opt-in.

The eight legs of AC7 are the default-tier rows with a non-empty guard that were green on the push
run and are not unit 1's or unit 4's: `transition-audit arms` at 138.9, `straggler-guard arms` at
100.9, `recall floor` at 45.3, `lexicon naming predicates` at 11.5, `code record` at 11.4,
`kit/dogfood doc parity` at 1.4, `govkit refusal join` at 0.9 and `codebase-map gate coverage` at
0.2 [PINNED, `push_s`, aDietedBar's leg table, 2026-12-02]. The plan's bound of 179.9 s presumed a
path set for 100 unguarded legs, which no row declares and F1 asks about.

## 7. Gates

`run-gates evidence` · `run-gates canary` · `run-gates gov canary` · `recall floor` · `recall floor arms`

New arm: tools/run-gates/run-gates.evidence.test.sh · covers AC1 AC2 AC3 AC8 · K1, K2, K3 and K7; K1 and K3 are red against the base runner, K2 by cutting the row hash from the key text in a scratch copy of the runner, K7 by leaving the schema at 4 · FLOOR_ASSERTIONS 320 raised by the count of new pass lines
New arm: tools/run-gates/run-gates.evidence.test.sh · covers AC4 AC5 AC8 · K4, K5, K6 and K8; each is staged by dropping the term it names from a scratch copy of the runner, the entry word from keyspecs for K4 and the class line from build_key_text for K8 · the same floor

The bar runs once at the close. The arms' RED and GREEN observation is the main loop's, and the
evidence suite is a slow suite that runs only on the owner's typed opt-in.

## 8. Open questions

- **F1 — Does this build declare a path set for unguarded legs, so that they can be keyed
  narrower than the whole tree?** The evidence: 117 of 128 default-tier legs carry no guard
  [DERIVED, counted over `tools/gate-legs.json` 2026-12-02], and each is keyed on the whole-tree
  fingerprint, so it misses on any commit. This unit's saving is therefore bounded at 38.8 s of
  wall, against the plan's 179.9 s. The build's README asks the owner for any guard, skip or
  exemption, and an authored path set is an exemption from re-running on every path it omits.
  - (a) Not in this build. The reuse population stays the legs that declare a `guard`.
  - (b) A new unit adds a key-only path member under the descriptors' `reads` key, which the guard
    pass never reads, and declares it for a first population. It changes the manifest's schema,
    `tools/run-gates/leg_factory.py`'s conformance arm and the adopter row govkit writes. Each
    declared set is a claim nothing proves, so that unit also owes a proof per leg.
  - Recommendation: (a). The brief's item names the `reads` key, so (a) leaves that phrase
    unbuilt, which is why this is asked. (b) is the larger saving and the lever's largest risk.
  - RESOLVED (owner, 2026-12-02): (b). The owner's answer, asked under `/build`: "Add path sets
    too". The new unit is TOOL-aLoweredFloor-7; this unit's own scope is unchanged.
- **F2 — Does the lineage mode take the soundness sample the cache modes have?** The brief asks
  for a test that an undeclared input a leg reads is detected or impossible. Under lineage today
  nothing detects one before the landing. The post-merge full bar does, after it.
  - (a) A new unit makes lineage honour the draw. A drawn leg executes, which costs a quarter of
    the saving at the default rate. The hook clears `GATE_REUSE_SAMPLE`, so the pre-push suite's
    lineage arm that expects `GATE reuse pa` and `reused 1`
    (`.githooks/pre-push.test.sh@8524dcae640f:1559-1561`) would turn on one draw in four unless
    the boundary gains a deterministic seam.
  - (b) Not in this build. Detection stays the `python reads` leg for an import, and the
    post-merge full bar for every other read.
  - Recommendation: (b), with the brief's acceptance bullet read as met for imports before the
    landing and for other reads after it. That reading narrows the bullet, so it is the owner's.
  - RESOLVED (owner, 2026-12-02): (b). The owner's answer, asked under `/build`: "No sample
    (Recommended)".

## 9. Revision log

- rev-1 · 2026-12-02 · initial draft.
- rev-2 · 2026-12-02 · §8 F1 and F2 resolved by the owner, both (b), and §3 Non-goals and Edges reworded to match, per
  `2026-12-02-prompt-TOOL-aLoweredFloor-3-revision`; the hands-off edge to TOOL-aLoweredFloor-7
  declared. No scope, design or criterion moved.
- rev-3 · 2026-12-03 · §6 · the criteria preamble places each probe's scratch repository under the
  system temp directory, as specs 6 and 7 do, in place of the cmd.exe spelling a bash fixture
  would create as a literal directory, per `2026-12-03-prompt-TOOL-aLoweredFloor-3-revision`,
  closing item L5 of `2026-12-03-review-TOOL-aLoweredFloor-3-closing-diff-review-round1`. No
  criterion's meaning moved.

## 10. Reuse audit

The seam extended is the runner's one key composition, `build_key_text` with `input_key` and
`build_input_keys` in `tools/run-gates/run-gates.sh`, and its lineage block. The arms extend
`build_lin_repo` and `check_lin_control` in the evidence suite. No helper is added.
`python tools/codebase-map/reuse_lookup.py "reuse a leg's recorded green verdict when its input
key is unchanged"` ranked `key`, `keys`, `legs` and `leg`, each a name stem the lookup matched and
none a seam: the lookup does not read the runner's shell functions, so the seam was found by
reading the runner. The walker `derive_guard_gaps` in `tools/run-gates/py_reads.py` was the
candidate for an in-run import closure and was rejected on the measurement the design section records.

The recall probe returned TOOL-aFrugalTurnstile-4, which built the lineage mode and its manifest
term, TOOL-aSparedSpawn-32, which composed the three modes, and TOOL-dQuietDisk-18. The records
and the code agree on every term cited here.

Recall terms used: GATE_REUSE lineage reuse reads doc_reads scope_of guard gate-legs leg_factory
verdict cache fingerprint
