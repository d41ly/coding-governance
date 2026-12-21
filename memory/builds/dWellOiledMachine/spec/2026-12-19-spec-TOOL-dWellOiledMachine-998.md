# TOOL-dWellOiledMachine-998 — the `python reads` leg green over this build's own files: 74 unread parameters, two guards, and one closure per tree

**Status:** CLOSED · rev-1 · 2026-12-19 · node a · Tier-2 · base f65af94e3 · streams tooling · order 90 · advances TOOL-dWellOiledMachine-62
**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-06-build-TOOL-dWellOiledMachine-998-acceptance-ledger.md](../build/2026-12-06-build-TOOL-dWellOiledMachine-998-acceptance-ledger.md) | journal | — |
| [2026-12-19-build-TOOL-dWellOiledMachine-998-widen-85.md](../build/2026-12-19-build-TOOL-dWellOiledMachine-998-widen-85.md) | widen | — |
| [2026-12-19-build-TOOL-dWellOiledMachine-998-widen-86.md](../build/2026-12-19-build-TOOL-dWellOiledMachine-998-widen-86.md) | widen | — |
| [2026-12-20-build-TOOL-dWellOiledMachine-998-deviation-1635.md](../build/2026-12-20-build-TOOL-dWellOiledMachine-998-deviation-1635.md) | deviation | — |
| [2026-12-19-prompt-TOOL-dWellOiledMachine-998-1-prompt-writer.md](../prompts/2026-12-19-prompt-TOOL-dWellOiledMachine-998-1-prompt-writer.md) | log | — |
| [2026-12-19-prompt-TOOL-dWellOiledMachine-998-2-spec-writer.md](../prompts/2026-12-19-prompt-TOOL-dWellOiledMachine-998-2-spec-writer.md) | log | — |
| [2026-12-19-prompt-TOOL-dWellOiledMachine-998-adopt-brief.md](../prompts/2026-12-19-prompt-TOOL-dWellOiledMachine-998-adopt-brief.md) | journal | — |
| [2026-12-19-review-TOOL-dWellOiledMachine-994-closing-diff-round2.md](../reviews/2026-12-19-review-TOOL-dWellOiledMachine-994-closing-diff-round2.md) | diff-review | TOOL-dWellOiledMachine-994 TOOL-dWellOiledMachine-995 TOOL-dWellOiledMachine-996 TOOL-dWellOiledMachine-997 |

<!-- /gen:spec-records -->

## 1. Goal

The `python reads` leg exits 1 over this branch and 0 over main at 1cea4b4bf, so every red is this
build's own. Its params arm finds 74 parameters no body reads and one kept ledger row nothing
measures. Its guard arm finds 79 modules outside the guards of 'runtime selftest' and
'process-monitor census selftest'. This unit clears each of them, and makes the closure walk behind
the guard arm read its names in one order, so a guard is judged against the same closure on every run.

## 2. Scope (IN)

- **S1** — The 26 parameters whose call needs no such slot are dropped, with the argument each caller
  passes. §4 "The sites" names each one. Observed by AC1 and AC3.
- **S2** — The 48 parameters a shared call signature needs are renamed to open `_`, the spelling
  `tools/run-gates/py_reads.py#scan_unread_params` exempts. Every caller passes them by position, so no
  call changes. §4 "The sites" names each one. Observed by AC1, AC3 and AC4.
- **S3** — The one row of `memory/project/unread-params.txt` nothing measures is deleted:
  `tools/govkit/upgrade_steps.py`, `target_context`, `target`. No row is added and no other row moves.
  §8 F2 records why the deletion is an edit and not a verb. Observed by AC1 and AC2.
  **Readers:** by name: `tools/run-gates/py_reads.py` and
  `tools/lib/legacy_ledger.py`, which read the ledger by its registration and never this key
  · by value: NO VALUE READERS, because the row's count is compared only with a hit that no longer exists.
- **S4** — In `tools/govkit/registry.toml`, the guard of the `[[exempt_leg]]` row 'runtime selftest'
  gains six directories: `{prefix}/loop/`, `{prefix}/memory-recall/`, `{prefix}/memory-tree/`,
  `{prefix}/playbook/`, `{prefix}/roles/` and `{prefix}/runlog/`. The guard of the `[[exempt_leg]]`
  row 'process-monitor census selftest' gains seven files: `{prefix}/process-monitor/leak_shapes.py`,
  `{prefix}/gate-lint/coverage_join.py`, `{prefix}/gate-lint/legacy_ledger.py`,
  `{prefix}/gate-lint/sh_hygiene.py`, `{prefix}/run-gates/held_halves.py`,
  `{prefix}/run-gates/measure_legs.py` and `{prefix}/run-gates/profile_bar.py`. Every entry there today
  stays. Observed by AC5.
- **S5** — `tools/gate-legs.json` is re-rendered by `python tools/run-gates/leg_factory.py --write`,
  never by hand (`tools/run-gates/README.md@365ed8596d6b:1399`). The manifest is a watched path of
  `memory/guides/SESSION-KICKOFF.md` (`memory/guides/SESSION-KICKOFF.md@7753ac0f513b:7`), so the same
  commit re-stamps its `last-audit` line. Observed by AC6.
- **S6** — `tools/run-gates/py_reads.py#derive_closure` walks `sorted(names)` where it walks the set
  `names` today, and its docstring says the walk reads names in sorted order, so one tree has one
  closure whatever the hash seed. Observed by AC7.
- **S7** — `tools/run-gates/py_reads.py#run_selftest` gains the arm §4 "The seed arm" states, and the
  comment there that calls the hook child the selftest's only spawn is corrected. Observed by AC8.

## 3. Non-goals (OUT)

- No change to what any of the three arms counts as a finding. `scan_unread_params`,
  `derive_guard_gaps`, `check_unread_params` and the name arm keep their predicates.
- No edit to any CLOSED spec (P19). Spec 54's S2 spells `read_unit_needs(row)`; this unit drops `row`
  and leaves that text as it landed.
- No drain of the other 128 kept rows, and no new verb for the ledger factory.
- No removal of a guard entry the fixed order makes surplus, such as `{prefix}/unattended/` on
  'runtime workspace fixtures'. Nothing reds a surplus entry, and it only runs the leg more often.
- No change to the closure walk's reach, and no change to any leg's argv, ceiling or chunk.
- No behaviour change at any site: a parameter no body reads changes no result when it goes.

### Edges

- **consumes-from** external — the guard gaps unit 996 handed off, 72 and 7, and the seed reading of its acceptance ledger `2026-12-06-build-TOOL-dWellOiledMachine-996-acceptance-ledger`
- **hands-off** external — the whole `python reads` leg and its exit status, which the close's bar observes, since no pass agent may run a leg's command

## 4. Design

### Evidence

Read on 2026-12-19 over the tree of f65af94e3 and the record commit after it, and the sites read
again at 513a2d408 after unit 997 landed, with the same result.

- The leg's own command was not run: the role guard refuses it to this role. The sites are the keys
  `python tools/run-gates/py_reads.py --list-params` prints, joined to the ledger by
  `python tools/lib/legacy_ledger.py compare unread-params --measured <that output>`. It printed 75
  findings, 74 `undeclared site` and one `unmeasured row`, and no moved count (PINNED 2026-12-19). That
  is the figure the run's rescope entry gives for the leg.
- `py_reads.py --guards` printed 72 gaps for 'runtime selftest' over a closure of 119 modules, and 7
  for 'process-monitor census selftest' over 14 (PINNED 2026-12-19). The 72 lie in six sibling kits.
- Both legs are `[[exempt_leg]]` rows of the govkit registry
  (`tools/govkit/registry.toml@30b02c22608d:1172`, `:2986`), not rows of a kit descriptor, because each
  suite is a file its kit withholds. The leg factory renders both tables, so the seam is the one unit
  996 used, in another file.
- The closure moved with the hash seed on three legs, over seeds 0 to 9: 'runtime workspace fixtures'
  118 or 119, 'runtime lifecycle fixtures' 121 or 122, 'runtime progress fixtures' 122 or 123 (PINNED
  2026-12-19). `derive_closure` queues files in the order it meets their names. The order files are
  queued in decides the order kit directories are found in, and the first directory holding a shared
  module name wins. The kit homes of one file are already sorted; the names are not.
- With `sorted(names)` in a scratch copy of the function, all 43 walked legs gave one closure over
  seeds 0 to 3, the three above at 118, 121 and 122. No leg gained a gap: only the two legs S4 names had
  any, still 72 and 7 (PINNED 2026-12-19).
- S4 tips no guard past the spec-token checker's breadth floor. Its six directories are each carried by
  23 to 30 legs already, and its seven files by none (PINNED 2026-12-19).

### The sites

The rule, by §8 F1: a parameter goes where every caller can stop passing it. It opens `_` where
something calls the function through a table, or in another function's place, and that call passes it.

**Dropped, 26 (S1).** Each row's callers are all its callers in the tree.

| File under `tools/` | Function | Parameter | Why no call needs it |
|---|---|---|---|
| `govkit/steps/node_salt.py` | `cmd_down` | `scan` | an optional slot; neither the verb table nor the fixture passes it |
| `runtime/beat.py` | `run_case_render`, `run_case_load`, `run_case_foreign_build` | `plant` | no case of the table reads it; `set_plant` applies the break. The runner calls `CASE_RUNS[case_name]()` |
| `runtime/ledgers.py` | `run_case_charge`, `run_case_one_plan`, `run_case_shares`, `run_case_forged`, `run_case_schema`, `run_case_estimate`, `run_case_unaccounted` | `plant` | as `beat.py` |
| `runtime/ratify.py` | `run_case_codex`, `run_case_crossing`, `run_case_intake`, `run_case_act_proposes`, `run_case_dispositions` | `plant` | as `beat.py` |
| `runtime/ratify.py` | `render_fixture_base` | `fx` | five direct callers; the text comes from `adapter` and `builds` |
| `runtime/discover.py` | `read_unit_needs` | `row` | one caller, in `runtime/pick.py`; the needs are the same for every unit of a project, as its docstring says |
| `runtime/lifecycle.py` | `read_build_lease` | `slug` | four callers, each picking its slug out of the map of every lease it returns |
| `runtime/lifecycle.py` | `run_step` | `tag` | five callers; the refusal line has no step in it by design (below) |
| `runtime/session_binding.py` | `check_plant_precompact` | `here` | an optional slot; the table calls every plant with no argument |
| `runtime/shape.py` | `run`, inside `run_plant_reconcile_shape` | `label` | three direct callers; the result is read by its own variable |
| `runtime/trace.py` | `derive_transcript_cell` | `repo` | one caller; a transcript is found by session id under the harness's projects root, not under a repository |
| `settings-merge.py` | `check_fragment_arms` | `here`, `resolve_shipped` | one direct caller |
| `settings-merge.py` | `check_render_arms` | `cap` | one direct caller; the arms use `capf` |

**Opened with `_`, 48 (S2).**

| File under `tools/` | Function | Parameters | The shared signature |
|---|---|---|---|
| `govkit/steps/gov_session.py` | `cmd_down` | `prefix` | the step's verb table, called `(target, prefix)` |
| `govkit/steps/node_salt.py` | `cmd_down` | `prefix`, `target` | the step's verb table |
| `govkit/steps/node_salt.py` | `write_secret_ref`, inside `build_standin` | `h` | stands in for `secret_scan.write_secret_ref(name, value, home)` |
| `govkit/steps/unattended_dissolve.py` | `cmd_u2_up` | `prefix`, `target` | the step's verb table |
| `govkit/steps/unattended_dissolve.py` | `cmd_u3_up`, `cmd_u3_witness`, `run_down` | `prefix` | the step's verb table |
| `playbook/tag_index.py` | `extract_hook` | `ctx` | the extractor contract, called `fn(ctx, path, text)` |
| `runtime/admission.py` | `add_executor_stub` | `here` | stands in for `supervise.add_session_executor(repo, sid, here)` |
| `runtime/admission.py` | `build_stub_act` | `payload`, `repo`, `size` | the `start` hook of `supervise.run_serve`, called with four arguments |
| `runtime/admission.py` | `run_case_clamp`, `run_case_outlives_hold`, `run_case_split`, `run_case_two_cap_four` | `pause`, `plant` | the case table; `run_case_seventh` reads both |
| `runtime/admission.py` | `run_case_driver` | `pause` | the case table; it reads `plant` |
| `runtime/commit_keys.py` | `read`, `write`, of `FixtureStore` | `home` | stand in for `secret_scan`'s reader and writer |
| `runtime/commit_keys.py` | `run_plant_digest`, `run_plant_first_use_race`, `run_plant_seeded_old_env`, `run_plant_seeded_old_salt`, `run_plant_unwritable_store` | `fx` | the plant table; six other plants read it |
| `runtime/intake.py` | `run_case_act`, `run_case_act_proposes`, `run_case_bad_json`, `run_case_borrowed_proof`, `run_case_drain`, `run_case_multiline`, `run_case_no_prompt_field`, `run_case_origins`, `run_case_oversize`, `run_case_owner`, `run_case_proof`, `run_case_secret`, `run_case_unbound`, `run_case_unwritable` | `plant` | the case table; `run_case_intake_keys` reads it |
| `runtime/ledgers.py` | `run_stub`, inside `build_record_stub` | `repo`, `timeout` | stands in for `run_record_cli(repo, args, timeout)` |
| `runtime/progress_fixture.py` | `run_case_replay` | `plant` | the case table; the other eight cases read it |
| `settings-merge.py` | `resolve_pack_table` | `settings_file` | the self-test swaps in a resolver keyed on it, so `run` passes it |

**No site is a defect.** Three could have been a missing read, and each was checked:

- `run_step`'s `tag` is not missing from the refusal it prints. Spec 3's S3 fixes that line as
  `life — refused · <slug> · <its stderr line>`, and `help/runtime.md@3bdbf39806aa:2112` says the same.
- `resolve_pack_table` ignores the settings path on purpose: the table sits at the target root
  whatever the settings file is, and spec 94's S16 and spec 993 rest on it.
- `node_salt.py`'s `cmd_down` restores nothing on purpose, since the up keeps the old entry.

No edited definition lies inside an inlined byte-identical block. Docstrings that name a changed
signature move with it: `tools/runtime/discover.py@125f50147fc8:23` spells `read_unit_needs(row, repo)`.

### The kept row

`target_context` now reads its `target`: it calls `resolve_skill_home(target)`
(`tools/govkit/upgrade_steps.py@6e54f36a6216:837`). The seeded row of
`memory/project/unread-params.txt` therefore has no hit, and the arm reds it as an `unmeasured row`.
The registration's `drain = "key"` means a row goes whole. The file holds 129 rows and ends with 128.

### The guards

S4 applies unit 996's rule to 'runtime selftest': its own kit is already there as a directory, and each
sibling kit the closure reaches is named once, as its directory. That also covers the data files the
suite reads there. The census row names exact files today, so it gains exact files; §8 F3 says why.

### The seed arm

The arm runs inside the scratch tool root `run_selftest` already builds. The scratch gains a kit
`kit-s` and eight kits `kit-s0` to `kit-s7`. `kit-s/suite.py` imports `m0` to `m7` and `shared`. Each
`kit-s/m<i>.py` holds a literal `resolve_kit_dir("kit-s<i>", "shared.py", ".")`, and each `kit-s<i>`
holds its own `shared.py`. So the first module walked decides which `shared.py` the closure holds.

Four children run, under `PYTHONHASHSEED` 0, 1, 2 and 3. Each is `sys.executable -c` with a program
that imports `py_reads` from `HERE` and prints `derive_closure(<suite>, <scratch tool root>, {})`.
Their environment sets `PYTHONDONTWRITEBYTECODE`, and each has a 60-second bound. Two checks follow:

- `four hash seeds walk one closure`: the four outputs are one value.
- `each seeded walk exits 0 and reaches a shared.py`: so four equal failures are not a pass.

That fixture was built in scratch and walked by both forms of the function. Today's form found
`kit-s6`, `kit-s7`, `kit-s5` and `kit-s2` under the four seeds, and `sorted(names)` found `kit-s0` under
all four (PINNED 2026-12-19, Python 3.12.10).

### Inventory

No top-level identifier is minted. The arm's children and scratch kits are values inside
`run_selftest`, and a renamed parameter is no symbol.

### Files touched (estimate)

- S1, S2: `tools/govkit/steps/gov_session.py`, `tools/govkit/steps/node_salt.py`,
  `tools/govkit/steps/unattended_dissolve.py`, `tools/playbook/tag_index.py`, `tools/settings-merge.py`
- S1, S2: `tools/runtime/admission.py`, `tools/runtime/beat.py`, `tools/runtime/commit_keys.py`,
  `tools/runtime/discover.py`, `tools/runtime/intake.py`, `tools/runtime/ledgers.py`,
  `tools/runtime/lifecycle.py`, `tools/runtime/pick.py`, `tools/runtime/progress_fixture.py`,
  `tools/runtime/ratify.py`, `tools/runtime/session_binding.py`, `tools/runtime/shape.py`,
  `tools/runtime/trace.py`
- S3, the ledger: `memory/project/unread-params.txt`
- S4: `tools/govkit/registry.toml`
- S5: `tools/gate-legs.json`, rendered by `leg_factory.py --write`, and
  `memory/guides/SESSION-KICKOFF.md`, its `last-audit` line re-stamped in the same commit
- S6, S7: `tools/run-gates/py_reads.py`

**The map renders: none is written.** `memory/map/generated/symbols.json` holds a top-level
definition's name, kind and file, and no parameter. This unit adds, removes and renames no such
definition. It adds no leg, kit, hook or gotcha, so the other three renders do not move.

### Beside unit 997

The two write sets share no file. Unit 997 owns `tools/runtime/workspace.py`, the
`tools/memory-tree/` files, `tools/unattended/adopt-unattended.test.sh`, `help/runtime.md`, the gotcha
index, and all four renders under `memory/map/generated/`. This unit owns every file listed above. Unit
997 landed at 513a2d408 while this spec was written, and added no unread parameter.

### Alternatives rejected

- **Rename all 74.** It is one mechanical rule, but 26 callers would go on building a value nothing
  reads, such as a step name the refusal line looks as if it prints.
- **Widen the ledger by 74 rows.** The population is shrink-only and the brief refuses it.
- **Sort the names where `read[path]` caches them.** It works today, but the walk would then depend on
  every writer of that cache keeping the order. `sorted` at the loop is the one place the order matters.

## 5. Production-readiness checklist

- security — N/A — no write path, surface or grant changes. The two secret-store stand-ins change a
  parameter's name only.
- perf / scale — 'runtime selftest' and the census selftest run on more edits, under ceilings of 600
  and 180 s. The seed arm adds four Python starts to a selftest the `run-gates gov canary` leg runs.
- error / empty / loading states — a seeded child that fails is a failed check, never an equal one.
- observability — the leg's `RED params` and `RED guard` lines name what is left.
- risks — a caller passing a renamed parameter by keyword would raise at that call. Every caller was
  read and passes by position; AC3 and AC4 run them.
- testing — the criteria in §6 and the arm in §7.
- migration — N/A — one ledger row goes, and no data changes shape.
- user docs — N/A — no page under `help/` names a changed signature, a guard or the walk.

## 6. Acceptance criteria

- **AC1** — When `python tools/run-gates/py_reads.py --list-params > "$SCRATCH/params.tsv"` runs, and
  then `python tools/lib/legacy_ledger.py compare unread-params --measured "$SCRATCH/params.tsv"`, the
  second prints nothing and exits 0.
  Red when: a site is left, a new one is added, or the stale row is kept. Before this unit it prints 75
  lines and exits 1.
  figure: 75 is PINNED 2026-12-19, over the tree of f65af94e3.
- **AC2** — When `git diff --numstat f65af94e3 -- memory/project/unread-params.txt` runs, it prints `0`
  added and `1` removed.
  Red when: a site is kept by a new ledger row in place of being cleared.
- **AC3** — When each of these runs, it exits 0: `python tools/runtime/beat.py fixture`,
  `python tools/runtime/ledgers.py fixture`, `python tools/runtime/ratify.py fixture`,
  `python tools/runtime/intake.py fixture`, `python tools/runtime/pick.py fixture`,
  `python tools/runtime/shape.py --fixture --plant reconcile-shape`,
  `python tools/runtime/trace.py --fixture`,
  `python tools/runtime/session_binding.py --fixture --plant precompact`,
  `python tools/runtime/lifecycle_fixture.py --case withdraw`,
  `python tools/runtime/progress_fixture.py --case replay` and
  `python tools/settings-merge.py --selftest`. So does `python tools/runtime/admission.py fixture --case <c>`
  for `clamp`, `driver`, `outlives-hold`, `split` and `two-cap-four`, and
  `python tools/runtime/commit_keys.py --selftest --plant <p>` for `digest`, `first-use-race`,
  `seeded-old-env`, `seeded-old-salt` and `unwritable-store`.
  Red when: a caller still passes a dropped argument, or a renamed one by keyword. The runner then prints
  the `TypeError` as a failed case, or stops on it.
  cost: not measured here; the admission cases wait on real holds of seconds each.
- **AC4** — When `python tools/govkit/steps/node_salt.py --fixture` runs, it prints `node-salt: PASS`.
  Over an empty git repository `$SCRATCH/t`, each of `gov_session.py down`, `node_salt.py down`,
  `unattended_dissolve.py U2 up`, `unattended_dissolve.py U2 down`, `unattended_dissolve.py U3 up` and
  `unattended_dissolve.py U3 witness`, run from `tools/govkit/steps/` with `"$SCRATCH/t" tools` after it,
  exits 0. And `python tools/playbook/gov_tag.py show hook.spawn-guard` prints a line naming
  `tools/roles/spawn-guard.fragment.json`.
  Red when: a verb's signature no longer takes the two arguments its table passes, or `extract_hook` no
  longer takes `(ctx, path, text)`.
- **AC5** — When `python tools/run-gates/py_reads.py --guards "<leg>"` runs for 'runtime selftest' and
  for 'process-monitor census selftest', each exits 0 and prints no `py-reads: RED guard` line.
  Red when: a guard still leaves out a walked module, or the manifest was not re-rendered. Before this
  unit the two runs exit 1 with 72 and 7 such lines.
  figure: PINNED 2026-12-19, over the tree of f65af94e3.
- **AC6** — When `python tools/run-gates/leg_factory.py --check` runs, it exits 0 and prints a `fresh`
  line.
  Red when: `tools/gate-legs.json` is edited by hand, or the registry changes and no render follows.
- **AC7** — When `PYTHONHASHSEED=<s> python tools/run-gates/py_reads.py --guards "runtime progress fixtures"`
  runs for `<s>` of 0, 1, 2 and 3, the four outputs are byte-equal and each exits 0.
  Red when: the walk reads a set again. Before this unit seeds 0 and 1 print closures of 123 and 122
  modules.
  figure: PINNED 2026-12-19 under Python 3.12.10. Another Python version can order a set another way.
- **AC8** — When `python tools/run-gates/py_reads.py --selftest` runs, it exits 0 and its last line counts
  every plant held. With `sorted(names)` set back to `names` in the working tree, the same run exits 1
  and prints a `selftest FAILED · four hash seeds walk one closure` line.
  Red when: the arm's scratch tree gives one closure in every order, so it could not see the defect.

## 7. Gates

`python reads (a name never bound, an import outside its guard)` · `gate-leg conformance` · `govkit selfcheck` · `govkit selftest` · `govkit refusal join` · `govkit acceptance matrix` · `runtime selftest` · `runtime session-binding fixtures` · `runtime workspace fixtures` · `commit-keys selftest` · `settings-merge selftest` · `process-monitor census selftest` · `manifest-check self-test` · `run-gates gov canary` · `run-gates canary` · `measure-legs selftest` · `policy fixtures` · `recall floor` · `recall floor arms` · `ratchet (both ways)` · `memory hygiene` · `spec tokens (a spec's own names resolve)`

New arm: tools/run-gates/py_reads.py · covers AC8 · eight sibling kits each holding a `shared.py`, walked under four hash seeds, red while `derive_closure` walks a set · none

What these gates do not check: the params arm cannot see a parameter read only through `locals()` or a
string, and it never asks whether a parameter opening `_` should have been read. §4 "The sites" answers
that by reading, once. The guard arm reds a missing entry and never a surplus one. A sorted walk is one
fixed order, not Python's own: where two kits hold a module of one name, the closure may name the copy
a real run would not load. The seed arm proves four seeds agree on one tree, not on every tree.

## 8. Open questions

- **F1 — Which parameters are dropped, and which open `_` (S1, S2)?** (a) Drop where every caller can
  stop passing it; open `_` where a table or a stand-in's caller passes it. (b) Open `_` on all 74.
  (c) Drop all 74. (c) breaks every table whose other functions read the argument, so AC3 fails and
  veto 1 discards it. (b) passes every criterion, and leaves 26 callers building values nothing reads.
  Recommendation: (a), which leaves no follow-up.
  RESOLVED (agent, 2026-12-19, delegated): (a), under the run's M3 mandate. widens: none · relaxes: none
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18
- **FACT-QUESTION · F2 — Which verb of the ledger drains the kept row (S3)?** The brief says the
  ledger's own verb. The probe is the factory's verb list, `tools/lib/legacy_ledger.py#main` and
  `tools/lib/legacy_ledger.py#seed_population`. It can answer yes: a verb that rewrites the home without
  an unmeasured key would be one. The verbs are `read`, `compare`, `carry` and `seed`. `carry` re-keys
  renamed paths and keeps every row. `seed` over an armed home writes nothing, and with `--widen` it only
  appends. So no verb removes a row.
  (a) Delete the line by hand and let `compare` observe it, as 5d359fbcf did for two stale rows of
  `memory/project/spec-token-waivers.txt`.
  RESOLVED (agent, 2026-12-19, delegated): (a), by the probe above. A removing verb is a new mechanism,
  which §3 leaves out.
  options: (a) · pick: (a) · admitted-by: principle.p18
- **F3 — Does the census guard gain files or directories (S4)?** (a) The seven files the walk prints.
  (b) Unit 996's rule: `{prefix}/gate-lint/` and `{prefix}/run-gates/`, and `leak_shapes.py` exact. Both
  close the seven gaps. The class record `memory/gotchas/held-suite-guard-misses-a-sibling-kit.md`
  prefers exact files unless a directory is already broad, and one leg alone carries
  `{prefix}/gate-lint/`. (b) would also run a 180 s suite on every edit to the runner kit. A later import
  in those kits is a new gap under (a), and the guard arm reds it. Recommendation: (a), the form that
  row already uses.
  RESOLVED (agent, 2026-12-19, delegated): (a), under the run's M3 mandate. widens: none · relaxes: none
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18
- **F4 — How does the arm make two seeds disagree (S7)?** (a) Four child processes under four
  `PYTHONHASHSEED` values. (b) No child: pass `derive_closure` a pre-filled `read` cache whose names are
  a list in two orders. (b) is faster, but it grades the order of a list, not a hash seed, which the
  brief names, and it would red a walk that sorts when it fills the cache. Recommendation: (a).
  RESOLVED (agent, 2026-12-19, delegated): (a), the arm the brief asks for. widens: none · relaxes: none
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18

## 9. Revision log

- rev-1 · 2026-12-19 · initial draft, by the brief 2026-12-19-prompt-TOOL-dWellOiledMachine-998-adopt-brief:
  the params arm as S1 to S3, the guard arm as S4 and S5, and the closure walk's order as S6 and S7.

## 10. Reuse audit

The seams extended: the `_` exemption of `tools/run-gates/py_reads.py#scan_unread_params`, the
`unread-params` ledger and its `compare`, the two `[[exempt_leg]]` rows of `tools/govkit/registry.toml`
rendered by `tools/run-gates/leg_factory.py --write`, `derive_closure` itself, and the scratch tool root
and `check` helper of `run_selftest`. The guard rule is unit 996's, and the class record
`memory/gotchas/held-suite-guard-misses-a-sibling-kit.md` decides F3. The precedent for clearing sites
is `TOOL-dTotalRecall-114`, whose S11 dropped its own unread parameters or renamed them to open `_`, and
added no ledger row. The probes
`python tools/codebase-map/reuse_lookup.py "clear parameters no body reads, deterministic import closure order"`
and `python tools/codebase-map/reuse_lookup.py "drop a ledger row nothing measures"` ranked name-stem hits
only, among them `read_rows` and `read_ledger`, and no function that removes a row. No seam beyond those
above fits.

Recall terms used: `python tools/memory-recall/query.py "unread parameter cleared by renaming to underscore or dropping it, and an import closure that moves with the hash seed" --terms "unread-params py_reads underscore drain key unmeasured row shrink-only derive_closure PYTHONHASHSEED closure guard gap exempt_leg leg_factory"`
