# TOOL-dFurnishedOrders-45 — the fourth spec audit's 8 upgrade-step minors: a copied kit.toml matched on its own `home`, a top level compared as a file, every git child stripped of the leaking variables, live fixtures, one tool-root search and a deploy descriptor refused by name

**Status:** CLOSED · rev-4 · 2026-12-23 · node d · Tier-2 · base 47d3a464 · streams tooling · order 26 · advances TOOL-dFurnishedOrders-21

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-27-build-TOOL-dFurnishedOrders-45-deviation-451.md](../build/2026-10-27-build-TOOL-dFurnishedOrders-45-deviation-451.md) | deviation | — |
| [2026-10-28-build-TOOL-dFurnishedOrders-1-agent-ledger.md](../build/2026-10-28-build-TOOL-dFurnishedOrders-1-agent-ledger.md) | log | TOOL-dFurnishedOrders-1 TOOL-dFurnishedOrders-2 TOOL-dFurnishedOrders-3 TOOL-dFurnishedOrders-4 TOOL-dFurnishedOrders-5 TOOL-dFurnishedOrders-6 TOOL-dFurnishedOrders-7 TOOL-dFurnishedOrders-8 TOOL-dFurnishedOrders-9 TOOL-dFurnishedOrders-10 TOOL-dFurnishedOrders-11 TOOL-dFurnishedOrders-12 TOOL-dFurnishedOrders-13 TOOL-dFurnishedOrders-14 TOOL-dFurnishedOrders-15 TOOL-dFurnishedOrders-16 TOOL-dFurnishedOrders-17 TOOL-dFurnishedOrders-18 TOOL-dFurnishedOrders-19 TOOL-dFurnishedOrders-20 TOOL-dFurnishedOrders-22 TOOL-dFurnishedOrders-23 TOOL-dFurnishedOrders-24 TOOL-dFurnishedOrders-25 TOOL-dFurnishedOrders-26 TOOL-dFurnishedOrders-27 TOOL-dFurnishedOrders-28 TOOL-dFurnishedOrders-29 TOOL-dFurnishedOrders-30 TOOL-dFurnishedOrders-31 TOOL-dFurnishedOrders-32 TOOL-dFurnishedOrders-33 TOOL-dFurnishedOrders-34 TOOL-dFurnishedOrders-35 TOOL-dFurnishedOrders-36 TOOL-dFurnishedOrders-37 TOOL-dFurnishedOrders-38 TOOL-dFurnishedOrders-39 TOOL-dFurnishedOrders-40 TOOL-dFurnishedOrders-41 TOOL-dFurnishedOrders-42 TOOL-dFurnishedOrders-43 TOOL-dFurnishedOrders-44 TOOL-dFurnishedOrders-46 TOOL-dFurnishedOrders-47 TOOL-dFurnishedOrders-48 TOOL-dFurnishedOrders-49 TOOL-dFurnishedOrders-50 TOOL-dFurnishedOrders-51 TOOL-dFurnishedOrders-52 TOOL-dFurnishedOrders-53 TOOL-dFurnishedOrders-54 TOOL-dFurnishedOrders-55 TOOL-dFurnishedOrders-56 TOOL-dFurnishedOrders-57 TOOL-dFurnishedOrders-58 TOOL-dFurnishedOrders-59 TOOL-dFurnishedOrders-60 TOOL-dFurnishedOrders-61 |
| [2026-12-23-build-TOOL-dFurnishedOrders-45-1-acceptance-ledger.md](../build/2026-12-23-build-TOOL-dFurnishedOrders-45-1-acceptance-ledger.md) | journal | — |
| [2026-12-23-build-TOOL-dFurnishedOrders-45-deviation-861.md](../build/2026-12-23-build-TOOL-dFurnishedOrders-45-deviation-861.md) | deviation | — |
| [2026-12-23-build-TOOL-dFurnishedOrders-45-red-fix-30.md](../build/2026-12-23-build-TOOL-dFurnishedOrders-45-red-fix-30.md) | red-fix | — |
| [2026-12-24-build-TOOL-dFurnishedOrders-1-runlog-f4d57a71.md](../build/2026-12-24-build-TOOL-dFurnishedOrders-1-runlog-f4d57a71.md) | log | TOOL-dFurnishedOrders-1 TOOL-dFurnishedOrders-2 TOOL-dFurnishedOrders-3 TOOL-dFurnishedOrders-4 TOOL-dFurnishedOrders-5 TOOL-dFurnishedOrders-6 TOOL-dFurnishedOrders-7 TOOL-dFurnishedOrders-8 TOOL-dFurnishedOrders-9 TOOL-dFurnishedOrders-10 TOOL-dFurnishedOrders-11 TOOL-dFurnishedOrders-12 TOOL-dFurnishedOrders-13 TOOL-dFurnishedOrders-14 TOOL-dFurnishedOrders-15 TOOL-dFurnishedOrders-16 TOOL-dFurnishedOrders-17 TOOL-dFurnishedOrders-18 TOOL-dFurnishedOrders-19 TOOL-dFurnishedOrders-20 TOOL-dFurnishedOrders-22 TOOL-dFurnishedOrders-23 TOOL-dFurnishedOrders-24 TOOL-dFurnishedOrders-25 TOOL-dFurnishedOrders-26 TOOL-dFurnishedOrders-27 TOOL-dFurnishedOrders-28 TOOL-dFurnishedOrders-29 TOOL-dFurnishedOrders-30 TOOL-dFurnishedOrders-31 TOOL-dFurnishedOrders-32 TOOL-dFurnishedOrders-33 TOOL-dFurnishedOrders-34 TOOL-dFurnishedOrders-35 TOOL-dFurnishedOrders-36 TOOL-dFurnishedOrders-37 TOOL-dFurnishedOrders-38 TOOL-dFurnishedOrders-39 TOOL-dFurnishedOrders-40 TOOL-dFurnishedOrders-41 TOOL-dFurnishedOrders-42 TOOL-dFurnishedOrders-43 TOOL-dFurnishedOrders-44 TOOL-dFurnishedOrders-46 TOOL-dFurnishedOrders-47 TOOL-dFurnishedOrders-48 TOOL-dFurnishedOrders-49 TOOL-dFurnishedOrders-50 TOOL-dFurnishedOrders-51 TOOL-dFurnishedOrders-52 TOOL-dFurnishedOrders-53 TOOL-dFurnishedOrders-54 TOOL-dFurnishedOrders-55 TOOL-dFurnishedOrders-56 TOOL-dFurnishedOrders-57 TOOL-dFurnishedOrders-58 TOOL-dFurnishedOrders-59 TOOL-dFurnishedOrders-60 TOOL-dFurnishedOrders-61 TOOL-dFurnishedOrders-63 TOOL-dFurnishedOrders-72 TOOL-dFurnishedOrders-73 |
| [2026-12-24-build-TOOL-dFurnishedOrders-45-deviation-925.md](../build/2026-12-24-build-TOOL-dFurnishedOrders-45-deviation-925.md) | deviation | — |
| [2026-10-28-prompt-TOOL-dFurnishedOrders-1-parents-crosscheck.md](../prompts/2026-10-28-prompt-TOOL-dFurnishedOrders-1-parents-crosscheck.md) | research | TOOL-dFurnishedOrders-1 TOOL-dFurnishedOrders-2 TOOL-dFurnishedOrders-3 TOOL-dFurnishedOrders-4 TOOL-dFurnishedOrders-5 TOOL-dFurnishedOrders-6 TOOL-dFurnishedOrders-7 TOOL-dFurnishedOrders-8 TOOL-dFurnishedOrders-9 TOOL-dFurnishedOrders-10 TOOL-dFurnishedOrders-11 TOOL-dFurnishedOrders-12 TOOL-dFurnishedOrders-13 TOOL-dFurnishedOrders-14 TOOL-dFurnishedOrders-15 TOOL-dFurnishedOrders-16 TOOL-dFurnishedOrders-17 TOOL-dFurnishedOrders-18 TOOL-dFurnishedOrders-19 TOOL-dFurnishedOrders-20 TOOL-dFurnishedOrders-22 TOOL-dFurnishedOrders-23 TOOL-dFurnishedOrders-24 TOOL-dFurnishedOrders-25 TOOL-dFurnishedOrders-26 TOOL-dFurnishedOrders-27 TOOL-dFurnishedOrders-28 TOOL-dFurnishedOrders-29 TOOL-dFurnishedOrders-30 TOOL-dFurnishedOrders-31 TOOL-dFurnishedOrders-32 TOOL-dFurnishedOrders-33 TOOL-dFurnishedOrders-34 TOOL-dFurnishedOrders-37 TOOL-dFurnishedOrders-39 TOOL-dFurnishedOrders-41 TOOL-dFurnishedOrders-42 TOOL-dFurnishedOrders-46 TOOL-dFurnishedOrders-48 TOOL-dFurnishedOrders-49 TOOL-dFurnishedOrders-50 TOOL-dFurnishedOrders-52 TOOL-dFurnishedOrders-53 TOOL-dFurnishedOrders-54 TOOL-dFurnishedOrders-55 TOOL-dFurnishedOrders-56 TOOL-dFurnishedOrders-58 TOOL-dFurnishedOrders-59 TOOL-dFurnishedOrders-60 TOOL-dFurnishedOrders-61 |
| [2026-12-23-prompt-TOOL-dFurnishedOrders-41-landed-step.md](../prompts/2026-12-23-prompt-TOOL-dFurnishedOrders-41-landed-step.md) | research | TOOL-dFurnishedOrders-41 |
| [2026-12-23-prompt-TOOL-dFurnishedOrders-45-1-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-dFurnishedOrders-45-1-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dFurnishedOrders-45-2-spec-writer.md](../prompts/2026-12-23-prompt-TOOL-dFurnishedOrders-45-2-spec-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dFurnishedOrders-45-fold.md](../prompts/2026-12-23-prompt-TOOL-dFurnishedOrders-45-fold.md) | research | — |
| [2026-10-27-review-TOOL-dFurnishedOrders-43-spec-audit-round1.md](../reviews/2026-10-27-review-TOOL-dFurnishedOrders-43-spec-audit-round1.md) | spec-audit | TOOL-dFurnishedOrders-43 TOOL-dFurnishedOrders-44 TOOL-dFurnishedOrders-46 |
| [2026-12-24-review-TOOL-dFurnishedOrders-1-closing-diff-review-round1.md](../reviews/2026-12-24-review-TOOL-dFurnishedOrders-1-closing-diff-review-round1.md) | diff-review | TOOL-dFurnishedOrders-1 TOOL-dFurnishedOrders-2 TOOL-dFurnishedOrders-3 TOOL-dFurnishedOrders-4 TOOL-dFurnishedOrders-5 TOOL-dFurnishedOrders-6 TOOL-dFurnishedOrders-7 TOOL-dFurnishedOrders-8 TOOL-dFurnishedOrders-9 TOOL-dFurnishedOrders-10 TOOL-dFurnishedOrders-11 TOOL-dFurnishedOrders-12 TOOL-dFurnishedOrders-13 TOOL-dFurnishedOrders-14 TOOL-dFurnishedOrders-15 TOOL-dFurnishedOrders-16 TOOL-dFurnishedOrders-17 TOOL-dFurnishedOrders-18 TOOL-dFurnishedOrders-19 TOOL-dFurnishedOrders-20 TOOL-dFurnishedOrders-22 TOOL-dFurnishedOrders-23 TOOL-dFurnishedOrders-24 TOOL-dFurnishedOrders-25 TOOL-dFurnishedOrders-26 TOOL-dFurnishedOrders-27 TOOL-dFurnishedOrders-28 TOOL-dFurnishedOrders-29 TOOL-dFurnishedOrders-30 TOOL-dFurnishedOrders-31 TOOL-dFurnishedOrders-32 TOOL-dFurnishedOrders-33 TOOL-dFurnishedOrders-34 TOOL-dFurnishedOrders-35 TOOL-dFurnishedOrders-36 TOOL-dFurnishedOrders-37 TOOL-dFurnishedOrders-38 TOOL-dFurnishedOrders-39 TOOL-dFurnishedOrders-40 TOOL-dFurnishedOrders-41 TOOL-dFurnishedOrders-42 TOOL-dFurnishedOrders-43 TOOL-dFurnishedOrders-44 TOOL-dFurnishedOrders-46 TOOL-dFurnishedOrders-47 TOOL-dFurnishedOrders-48 TOOL-dFurnishedOrders-49 TOOL-dFurnishedOrders-50 TOOL-dFurnishedOrders-51 TOOL-dFurnishedOrders-52 TOOL-dFurnishedOrders-53 TOOL-dFurnishedOrders-54 TOOL-dFurnishedOrders-55 TOOL-dFurnishedOrders-56 TOOL-dFurnishedOrders-57 TOOL-dFurnishedOrders-58 TOOL-dFurnishedOrders-59 TOOL-dFurnishedOrders-60 TOOL-dFurnishedOrders-61 TOOL-dFurnishedOrders-63 |

<!-- /gen:spec-records -->

## 1. Goal

The spec audit of the round-3 promotions
(`memory/builds/dFurnishedOrders/reviews/2026-10-27-review-TOOL-dFurnishedOrders-38-spec-audit-round1.md`)
confirmed 13 MEDIUM and 13 LOW findings. BUILD-METHOD M4 batches them, and they split into two
disjoint write sets by M6 (§4 "Why two units"): this unit takes the 8 that land on the govkit upgrade
step and its suite, and `TOOL-dFurnishedOrders-46` takes the other 18. Each report id is named once
below and closed by its own scope item; ids the report merged into one item still take one scope
item each.

| Report item | Report id | Severity | Lands on | Scope item |
|---|---|---|---|---|
| M1 | 25 | MEDIUM | unit 40 S1, §4; unit 41 S6 | S1 |
| M5 | 9 | MEDIUM | unit 41 S2, §4 | S2 |
| M5 | 31 | MEDIUM | unit 41 S2 | S3 |
| M12 | 32 | MEDIUM | unit 41 S2, §5 | S4 |
| L2 | 5 | LOW | unit 40 AC2, AC3; unit 41 AC3, AC5 | S5 |
| L5 | 13 | LOW | unit 40 §4 | S6 |
| L7 | 18 | LOW | unit 41 S5, §10 | S7 |
| L10 | 27 | LOW | unit 40 S1, S4, §5 | S8 |

## 2. Scope (IN)

Each item is stated over `TOOL-dFurnishedOrders-41` as its rev-4 leaves the step, itself over commit
`cd55381a13`. Five of the eight are held there, and the pass owes their observation alone.

- **S1** — id 25. A copied `kit.toml` matched on the `home` it spells. Held by unit 41 S6: both homes go
  through `tools/govkit/govkit.py#resolve_descriptor_paths` before the compare, which joins each to gov's
  tool root and leaves a `home_root_relative` one as spelled, and no home of the target is built from
  `desc["home"]` and a prefix. The pass owes the observation alone. Observed by AC1.
- **S2** — id 9. A top level compared as a file, not as a string. Held by unit 41 S2, which compares by
  `os.path.samefile`; `main` has also resolved the target's path before that. The pass owes the
  observation alone. Observed by AC2.
- **S3** — id 31. The same compare accepts `.` and a backslash spelling of a top level, and refuses
  a subdirectory as unit 41 AC2 states. Held by unit 41 S2. The pass owes the observation alone.
  Observed by AC2.
- **S4** — id 32. Every git child of the step runs without the leaking variables. Held for the step's own
  two children, the population read and unit 41 S2's `rev-parse`, whose environment drops every `GIT_`
  variable, a superset of the twelve `GIT_ENV_LEAKS` names. Left: the children govkit starts for the
  step inherit its environment, the `git ls-files` of `derive_tool_root(target, tracked=True)` and the
  index read under `resolve_entry`. The pass makes the step's `main` delete every `GIT_` variable from
  `os.environ` before it reads the target, and drops the environment `derive_call_sites` builds, which
  that covers. **Readers:** by name: `tools/govkit/steps/retired_dispatch_args.py`, where
  `derive_call_sites` names it `env` · by value: its own two git children, which then inherit the cleaned
  environment of the step. The inline `git_env_leaks_py` block is not carried: it would name fewer variables than
  the step already drops. Observed by AC3.
- **S5** — id 5. The fixtures select what they claim. Held: the plants of unit 40 AC2 and AC3 in
  `tools/govkit/selftest.py#check_retired_args_step` name `unattended-unit.js` and pass
  `checklist: 'x'`, and unit 41 AC3 and AC5 ask it of theirs. Left: the control copies. The
  first target of unit 40 AC2, and each arm of unit 40 AC3 and of unit 41 AC3's second and third cases
  and AC5, also runs a copy of its fixture whose plants lack only `unattended-unit.js`, and expects exit
  0. The refused-prefix case of unit 40 AC2 has no control copy: the prefix is refused before any scan, so
  its exit 1 does not depend on the plant and a copy lacking the name exits 1 too. The ledger lines of
  those criteria in units 40 and 41 gain a sentence naming this item, and keep their witness form.
  Observed by AC4.
- **S6** — id 13. The descriptor read unpacked. Held: `derive_receipt_homes` takes the
  `(descriptor, descriptor path)` pair apart, and no reader in `tools/govkit/` indexes the call's
  result as a descriptor. The pass owes the observation alone. Observed by AC5.
- **S7** — id 18. One tool-root search. Held by unit 41 S5: `derive_tool_root` has the keyword
  `tracked=False`, with `tracked=True` it reads its candidates from the target's index alone, answers
  `None` on none and refuses on more than one, and the step holds no search of its own. The pass owes
  the observation alone. Observed by AC6.
- **S8** — id 27. A deploy descriptor refused by name. Held: `load_toml` refuses bad TOML naming the file,
  and the step turns that `Refusal` into its own exit 1 before any scan. Left: a `kit` value, or a
  `kit.<eid>` of a receipt kit, that is not a table stops the step with a traceback inside
  `tools/govkit/upgrade_steps.py#target_context`. The pass makes `target_context` raise `Refusal` there,
  naming the target's `.governance/deploy.toml` and the key, and adds no check to the step, which
  already handles a `Refusal`. Observed by AC7.

## 3. Non-goals (OUT)

- The HIGH findings of the same report: `TOOL-dFurnishedOrders-43` and `-44`.
- The other 18 minors: `TOOL-dFurnishedOrders-46`.
- Rewording the spec text of units 40 and 41: each item states the built tree's end state, and where a
  landed criterion cannot hold as written, that unit's ledger line says so, naming the item. The line
  keeps its witness form, by `2026-12-22-build-TOOL-dFurnishedOrders-43-deviation-712`.
- The other shapes `target_context` reads without a test, a `prefix` that is no string or an `answers`
  that is no table: `TOOL-dFurnishedOrders-48`.
- The report's left-shift gates, the spec-lint and checklist entries: no clause of this build names
  them.

### Edges

- **consumes-from** `TOOL-dFurnishedOrders-40` — S1's home sketch, S4's prefix read, §5 and AC2 and AC3's fixtures, which S1, S5, S6 and S8 settle (ids 25, 5, 13, 27)
- **consumes-from** `TOOL-dFurnishedOrders-41` — S2's top-level refusal, S5's tool-root search, S6's `kit.toml` compare and AC3 and AC5's fixtures, which S1 to S3 and S7 observe and S4 and S5 settle (ids 25, 9, 31, 32, 5, 18)
- **consumes-from** `TOOL-dFurnishedOrders-43` — `derive_receipt_homes`, whose descriptor unpack S6 finds held and whose `target_context` call S8's guard answers (ids 13, 27)
- **hands-off** `TOOL-dFurnishedOrders-48` — S4's environment, S7's tracked search, S8's shape guard and AC3, AC5, AC6 and AC7, which unit 48 S4 to S9, S19, S20, S25 and S26 settle (ids 2, 31, 3, 19, 24, 30, 13, 22, 32, 18 of the fifth audit)
- **hands-off** `TOOL-dFurnishedOrders-49` — §4 clause 1's write-set record, which unit 49 S1 re-reads from the pass commits (id 6 of the fifth audit)

## 4. Design

### Why two units

M6 admits two batch units when their write sets are disjoint by all three of its clauses, and these
minors split that way:

- **Clause 1.** This unit writes the three files of "Files touched"; unit 46 writes the roles, run-gates,
  process-monitor, unattended and lexicon kits, `tools/lib/run_bounded.py`,
  `tools/govkit/registry.toml`, `tools/gate-legs.json`, `.lexicon.conf` and the kickoff manifest. No
  path but a generated one is in both, and this unit writes no path on
  `memory/guides/SESSION-KICKOFF.md`'s `watch:` line, so the one re-stamp is unit 46's.
- **Clause 2.** Neither reads a file the other writes as a contract or an acceptance input. The step
  reads the registry's entries, and unit 46 S8 writes only its gate-leg declaration. That item's guard
  rows name the sibling files the govkit arms read, and this unit's arms read none it does not name.
- **Clause 3.** Neither touches `memory/DECISIONS.md`, a backlog shard, the run-state file or a
  generated index with its generator: unit 46 S15's ask rows are filed by the main loop.

### How an item closes

Each item states what is left over the step as unit 41 leaves it. The pass builds that, and records an
observation for the part a landed unit already holds, as `TOOL-dFurnishedOrders-41` §4 does.

### The step's reads, after this unit

```
main          := delete every GIT_ name from os.environ, before the target is read                  S4
top           := git rev-parse --show-toplevel in <target>; not samefile -> exit 1                  held, S2 S3
tool root     := derive_tool_root(target, tracked=True)                                             held, S7
kit.toml home := both homes through resolve_descriptor_paths, then compared                         held, S1
descriptor    := desc, _src = descs[eid], descs from read_shipped_descriptors(gov_root)             held, S6
deploy.toml   := load_deploy(target)       bad TOML                      -> Refusal -> exit 1       held, S8
ctx           := target_context(...)       kit or kit.<eid> not a table  -> Refusal -> exit 1       S8
```

`target_context` is the boundary every verb reads a deploy descriptor's per-kit answers through, so
`apply` and `plan` give the same refusal where they printed the same traceback.

### Inventory

Minted: none. No function, flag or file; one refusal branch in `target_context`, asserted by the arm of
§7 for the refusal join.

### Migration

None: the steps have never run, and a deploy descriptor whose `kit` tables are tables reads as it did.

### Rollout

Live at landing, at order 26, after every unit it lands on and beside unit 46. The pass moves no
version line: no kit ships the files it writes, and the lander mints what a landing owes.

### Files touched (estimate)

- `tools/govkit/steps/retired_dispatch_args.py`
- `tools/govkit/selftest.py`
- `tools/govkit/upgrade_steps.py`

The pass also writes its own ledger and records, and one sentence on each ledger line S5 names.

### Alternatives rejected

- **`pathlib.Path.resolve()` equality (S2).** It also expands 8.3 names, but it compares spellings
  after a normalisation, and `samefile` compares the file the two spellings open.
- **Strip only `GIT_DIR` and `GIT_WORK_TREE` (S4).** A leaked `GIT_INDEX_FILE` or
  `GIT_OBJECT_DIRECTORY` still points the population read at another index or store.

## 5. Production-readiness checklist

- security — S4 keeps a hook's leaked git variables out of every child, govkit's included; S8 refuses a
  malformed target descriptor by name before any of its values is read.
- perf / scale — no read is added.
- error / empty / loading states — S8 names the file and key; unit 41 S2's refusal names both paths.
- observability — every refusal names its cause on stderr, and the scan line is unchanged.
- risks — S4 changes the environment of the step's own process, which starts nothing but git and ends
  with the phase. S8 reaches every caller of `target_context`, and refuses only what raised there.
- testing — AC1 to AC7 by fixtures and probes; the arm of §7 at the close.
- migration — none.
- user docs — none: the step's printed lines are what the walk shows.

## 6. Acceptance criteria

- **AC1** — When `witness <target> checklist` runs over a scratch target with no receipt that tracks a
  copy of `tools/memory-recall/kit.toml` under `<target>/scripts/recall/` beside a suite named
  x.test.sh there naming `unattended-unit.js` and spelling `"checklist":`, it exits 0; with the copy's
  `home` changed to `elsewhere`, it exits 1 naming that suite.
  Red when: the copy's spelled `home` is compared with gov's joined value and never matches, or is not
  compared. It observes S1, held once unit 41 is built.
  fixture: scratch targets under `%TEMP%`, built by the pass.
- **AC2** — When the step, `tools/govkit/steps/retired_dispatch_args.py`, runs `witness . checklist`
  from the repository root, and again with the target spelled as the root's absolute path with
  backslashes, each exits 0 with a scan line; and where the volume holding `%TEMP%` gives a scratch
  target an 8.3 short name, `witness` over that spelling exits 0 too.
  Red when: a string compare refuses a valid top level. It observes S2 and S3, held once unit 41 is
  built.
  fixture: the 8.3 arm needs a volume with short names enabled, which node `a` has
  (`tools/run-gates/regen.py`); the `.` and backslash arms run on every node.
- **AC3** — When `witness <target> checklist` runs over a scratch target tracking
  `tools/govkit/registry.toml` and one call site, with `GIT_INDEX_FILE` set to the index of a second
  scratch repository holding neither, it prints the same hit and the same scan line, `kit source tools/`
  in it, as without the variable.
  Red when: a leaked variable points a govkit child at another index, as it does before S4, when the
  scan line names `kit.toml homes`.
  fixture: two scratch repositories under `%TEMP%`, built by the pass.
- **AC4** — When each fixture of unit 40 AC2 and AC3 and of unit 41 AC3's second and third cases and
  AC5 runs as S5 states, the planted copy exits 1 naming its plant and the control copy lacking
  `unattended-unit.js` exits 0; and `git grep -n "dFO-45 AC4" -- tools/govkit/selftest.py` prints the
  arm's control check.
  Red when: a criterion expecting exit 1 passes or fails for a reason other than its plant. The grep
  prints nothing before S5 is built.
- **AC5** — When `git grep -n -E "read_shipped_descriptors\([^)]*\)\[" -- tools/govkit/` runs, it
  prints nothing.
  Red when: the step indexes the call's result as if it were a descriptor. It observes S6, which is
  held.
- **AC6** — When `python -c` imports `govkit` and calls `derive_tool_root(t, tracked=True)` on unit 41
  AC4's first scratch target, whose ignored `nested/` holds a copy of `tools/govkit/`, it prints `tools`,
  while `derive_tool_root(t)` refuses with `2 ... candidate(s) found`; and `git grep -n
  "registry.toml" -- tools/govkit/steps/retired_dispatch_args.py` prints nothing.
  Red when: an untracked copy counts as a candidate, or the step keeps a search of its own. It observes
  S7, held once unit 41 is built.
- **AC7** — When `witness <target> checklist` runs over a receipt target holding a `memory-recall` row
  whose `deploy.toml` under `.governance` is cut off mid-table, it exits 1 naming the file with no
  traceback; with `[kit]` `memory-recall = "x"`, it exits 1 naming the file and `kit.memory-recall`; and
  with `kit = "x"`, it exits 1 naming the file and `kit`, each with no traceback and no scan line.
  Red when: a malformed descriptor stops the walk with a traceback, as the last two do before S8. The
  first observes the half of S8 that is held.
  fixture: scratch receipt targets under `%TEMP%`, built by the pass.

## 7. Gates

`govkit selftest` · `govkit selfcheck` · `govkit refusal join` · `govkit acceptance matrix` · `recall floor arms` · `policy fixtures` · `lexicon naming predicates` · `memory hygiene` · `spec tokens (a spec's own names resolve)`

New arm: tools/govkit/selftest.py · covers AC1 AC2 AC3 AC4 AC6 AC7 · a foreign `GIT_INDEX_FILE`, the control copies S5 states and two `kit` values that are no table, staged by dropping the strip of `main`, the harness test of the hit and the guard of `target_context`; a `kit.toml` copy with another `home`, `.` and backslash targets, a nested untracked govkit copy and a cut-off deploy descriptor are cases that already pass, staged by restoring a string compare and the joined-home compare · none

## 8. Open questions

- **F1 — How many units do the minors take?** Options: (a) one; (b) two, the govkit step's and the
  rest. (b) passes M6's three clauses (§4 "Why two units"), and the halves build concurrently.
  RESOLVED (agent, 2026-10-27, delegated): (b), rung 1, BUILD-METHOD M4's two-unit clause. widens:
  none · relaxes: none
- **F2 — How is a top level compared (S2, S3)?** Options: (a) `os.path.samefile`; (b)
  `pathlib.Path.resolve()` on both sides. Both expand an 8.3 name; (a) compares the file itself.
  RESOLVED (agent, 2026-10-27, delegated): (a), rung 3, the skeptic-judged fix of ids 9 and 31.
  widens: none · relaxes: none
- **F3 — Which binding line does a unit the spec audit promoted carry?** RESOLVED (agent,
  2026-10-27, delegated): `**Derived:**` naming `PLAY-dClosedLoop-2`, rung 3, the precedent
  `TOOL-dBoundRoles-39` §8 F1 records. widens: none · relaxes: none
- **F4 — How does this unit meet the units it lands on?** Units 40 and 43 are built, and unit 41 is
  built one order before this one. RESOLVED (agent, 2026-10-27, delegated): each item is re-grounded on
  them and records what a landed unit already closed, rung 1, the brief's rule, as §2 does; the pass
  reads the built unit 41 again before it starts. widens: none · relaxes: none
- **F5 — How do the git children govkit starts lose the leaking variables (S4)?** Options: (a) `main`
  deletes every `GIT_` variable from the step's own environment; (b) the inline `git_env_leaks_py` block
  under a parity row, and an environment per child; (c) an environment argument on
  `derive_tool_root` and `resolve_entry`. (b) names fewer variables than the landed read drops and does
  not reach a child govkit starts, so it fails AC3; (c) widens two functions many callers share for one
  of them. RESOLVED (agent, 2026-12-23, delegated): (a), rung 3, the survivor with the fewest new names.
  options: (a) > (c) > (b) · pick: (a) · admitted-by: principle.p18. widens: none · relaxes: none
- **F6 — Where does the shape guard of a deploy descriptor sit (S8)?** Options: (a) in `target_context`,
  the boundary that reads the value; (b) in the step, before it calls govkit. (b) is a second copy of
  the boundary's rule, leaves `apply` and `plan` their traceback, and unit 48 S26 takes it out again.
  RESOLVED (agent, 2026-12-23, delegated): (a), rung 3, the fewest follow-ups left open. options: (a) >
  (b) · pick: (a) · admitted-by: principle.p18. widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-27 · initial draft, the spec audit of the round-3 promotions' govkit upgrade-step
  minors batched: 4 MEDIUM and 4 LOW.
- rev-2 · 2026-10-27 · §3 · the Edges block gains the **hands-off** bullets mirroring TOOL-dFurnishedOrders-48, TOOL-dFurnishedOrders-49, promoted from the spec audit of the round-4 promotions (`memory/builds/dFurnishedOrders/reviews/2026-10-27-review-TOOL-dFurnishedOrders-43-spec-audit-round1.md`); nothing else moved.
- rev-3 · 2026-12-23 · §2 to §8, §10 · re-grounded on `TOOL-dFurnishedOrders-41` rev-4 and the parents at `cd55381a13`: S1 to S3, S6 and S7 read held; S4 strips the step's own environment and carries no inline block, S5 owes the control copies, S8's guard sits in `target_context`, so `tools/govkit/upgrade_steps.py` replaces `tools/govkit/govkit.py` in Files touched and the resolver and kit-epoch legs leave the leg line; F5 and F6 are new; by the brief 2026-12-23-prompt-TOOL-dFurnishedOrders-41-landed-step.
- rev-4 · 2026-12-23 · §2 S5, §7 · folds the deviation record of the built unit, read at `d438359aa1`: `2026-12-23-build-TOOL-dFurnishedOrders-45-deviation-861` (the refused-prefix case of unit 40 AC2 has no control copy, since its exit does not depend on the plant); nothing else moved.

## 10. Reuse audit

The seams extended, each read at `cd55381a13`: `main` and `derive_call_sites` of the step for S4;
`tools/govkit/upgrade_steps.py#target_context` for S8, which already refuses a per-kit value by its key;
and `tools/govkit/selftest.py#check_retired_args_step` for S5. `load_deploy` and `load_toml` of
`tools/govkit/govkit.py` hold the bad-TOML half of S8 as they stand. The `git_env_leaks_py` canonical
(`tools/lib/git_env_leaks.py`) was read for S4 and is not carried: every name it lists opens with `GIT_`,
and the landed population read drops that prefix whole. Every other item observes a seam unit 41 or 43
holds. For S5's control copies no existing seam fits: the arm holds no case that drops one line of a plant,
and the reuse search found `resolve_kit_dir`, `kit_rel`, `kit_dir` and `ask_home_of`, none a compare of a
copied descriptor's home. The recall probe returned units 36 and 41 and the parent builds'
reuse-scout records for TOOL-dTotalRecall-20 and TOOL-dBoundRoles-18, none disagreeing with source.

Recall terms used: `python tools/memory-recall/query.py "which minor findings of the fourth
dFurnishedOrders spec audit land on the govkit upgrade step" --terms "upgrade step toplevel samefile
GIT_ENV_LEAKS derive_tool_root tracked deploy.toml kit.toml home fixture control"`
