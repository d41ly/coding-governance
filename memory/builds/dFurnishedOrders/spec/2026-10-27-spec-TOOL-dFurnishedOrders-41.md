# TOOL-dFurnishedOrders-41 — the third spec audit's 12 upgrade-step minors: the walk run on the repository root, kit source narrowed to kit homes, kit homes matched to gov's descriptors, `project-owned` suites derived and mapped, and a scan that skips links and caps a read

**Status:** CLOSED · rev-5 · 2026-12-23 · node d · Tier-2 · base 08e30fef · streams tooling · order 25 · advances TOOL-dFurnishedOrders-21

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-27-build-TOOL-dFurnishedOrders-38-round3-fix-return.md](../build/2026-10-27-build-TOOL-dFurnishedOrders-38-round3-fix-return.md) | research | TOOL-dFurnishedOrders-38 TOOL-dFurnishedOrders-39 TOOL-dFurnishedOrders-40 TOOL-dFurnishedOrders-42 |
| [2026-10-27-build-TOOL-dFurnishedOrders-41-deviation-411.md](../build/2026-10-27-build-TOOL-dFurnishedOrders-41-deviation-411.md) | deviation | — |
| [2026-10-28-build-TOOL-dFurnishedOrders-1-agent-ledger.md](../build/2026-10-28-build-TOOL-dFurnishedOrders-1-agent-ledger.md) | log | TOOL-dFurnishedOrders-1 TOOL-dFurnishedOrders-2 TOOL-dFurnishedOrders-3 TOOL-dFurnishedOrders-4 TOOL-dFurnishedOrders-5 TOOL-dFurnishedOrders-6 TOOL-dFurnishedOrders-7 TOOL-dFurnishedOrders-8 TOOL-dFurnishedOrders-9 TOOL-dFurnishedOrders-10 TOOL-dFurnishedOrders-11 TOOL-dFurnishedOrders-12 TOOL-dFurnishedOrders-13 TOOL-dFurnishedOrders-14 TOOL-dFurnishedOrders-15 TOOL-dFurnishedOrders-16 TOOL-dFurnishedOrders-17 TOOL-dFurnishedOrders-18 TOOL-dFurnishedOrders-19 TOOL-dFurnishedOrders-20 TOOL-dFurnishedOrders-22 TOOL-dFurnishedOrders-23 TOOL-dFurnishedOrders-24 TOOL-dFurnishedOrders-25 TOOL-dFurnishedOrders-26 TOOL-dFurnishedOrders-27 TOOL-dFurnishedOrders-28 TOOL-dFurnishedOrders-29 TOOL-dFurnishedOrders-30 TOOL-dFurnishedOrders-31 TOOL-dFurnishedOrders-32 TOOL-dFurnishedOrders-33 TOOL-dFurnishedOrders-34 TOOL-dFurnishedOrders-35 TOOL-dFurnishedOrders-36 TOOL-dFurnishedOrders-37 TOOL-dFurnishedOrders-38 TOOL-dFurnishedOrders-39 TOOL-dFurnishedOrders-40 TOOL-dFurnishedOrders-42 TOOL-dFurnishedOrders-43 TOOL-dFurnishedOrders-44 TOOL-dFurnishedOrders-45 TOOL-dFurnishedOrders-46 TOOL-dFurnishedOrders-47 TOOL-dFurnishedOrders-48 TOOL-dFurnishedOrders-49 TOOL-dFurnishedOrders-50 TOOL-dFurnishedOrders-51 TOOL-dFurnishedOrders-52 TOOL-dFurnishedOrders-53 TOOL-dFurnishedOrders-54 TOOL-dFurnishedOrders-55 TOOL-dFurnishedOrders-56 TOOL-dFurnishedOrders-57 TOOL-dFurnishedOrders-58 TOOL-dFurnishedOrders-59 TOOL-dFurnishedOrders-60 TOOL-dFurnishedOrders-61 |
| [2026-12-23-build-TOOL-dFurnishedOrders-41-1-acceptance-ledger.md](../build/2026-12-23-build-TOOL-dFurnishedOrders-41-1-acceptance-ledger.md) | journal | — |
| [2026-12-23-build-TOOL-dFurnishedOrders-41-deviation-858.md](../build/2026-12-23-build-TOOL-dFurnishedOrders-41-deviation-858.md) | deviation | — |
| [2026-12-23-build-TOOL-dFurnishedOrders-41-deviation-859.md](../build/2026-12-23-build-TOOL-dFurnishedOrders-41-deviation-859.md) | deviation | — |
| [2026-12-24-build-TOOL-dFurnishedOrders-1-runlog-f4d57a71.md](../build/2026-12-24-build-TOOL-dFurnishedOrders-1-runlog-f4d57a71.md) | log | TOOL-dFurnishedOrders-1 TOOL-dFurnishedOrders-2 TOOL-dFurnishedOrders-3 TOOL-dFurnishedOrders-4 TOOL-dFurnishedOrders-5 TOOL-dFurnishedOrders-6 TOOL-dFurnishedOrders-7 TOOL-dFurnishedOrders-8 TOOL-dFurnishedOrders-9 TOOL-dFurnishedOrders-10 TOOL-dFurnishedOrders-11 TOOL-dFurnishedOrders-12 TOOL-dFurnishedOrders-13 TOOL-dFurnishedOrders-14 TOOL-dFurnishedOrders-15 TOOL-dFurnishedOrders-16 TOOL-dFurnishedOrders-17 TOOL-dFurnishedOrders-18 TOOL-dFurnishedOrders-19 TOOL-dFurnishedOrders-20 TOOL-dFurnishedOrders-22 TOOL-dFurnishedOrders-23 TOOL-dFurnishedOrders-24 TOOL-dFurnishedOrders-25 TOOL-dFurnishedOrders-26 TOOL-dFurnishedOrders-27 TOOL-dFurnishedOrders-28 TOOL-dFurnishedOrders-29 TOOL-dFurnishedOrders-30 TOOL-dFurnishedOrders-31 TOOL-dFurnishedOrders-32 TOOL-dFurnishedOrders-33 TOOL-dFurnishedOrders-34 TOOL-dFurnishedOrders-35 TOOL-dFurnishedOrders-36 TOOL-dFurnishedOrders-37 TOOL-dFurnishedOrders-38 TOOL-dFurnishedOrders-39 TOOL-dFurnishedOrders-40 TOOL-dFurnishedOrders-42 TOOL-dFurnishedOrders-43 TOOL-dFurnishedOrders-44 TOOL-dFurnishedOrders-45 TOOL-dFurnishedOrders-46 TOOL-dFurnishedOrders-47 TOOL-dFurnishedOrders-48 TOOL-dFurnishedOrders-49 TOOL-dFurnishedOrders-50 TOOL-dFurnishedOrders-51 TOOL-dFurnishedOrders-52 TOOL-dFurnishedOrders-53 TOOL-dFurnishedOrders-54 TOOL-dFurnishedOrders-55 TOOL-dFurnishedOrders-56 TOOL-dFurnishedOrders-57 TOOL-dFurnishedOrders-58 TOOL-dFurnishedOrders-59 TOOL-dFurnishedOrders-60 TOOL-dFurnishedOrders-61 TOOL-dFurnishedOrders-63 TOOL-dFurnishedOrders-72 TOOL-dFurnishedOrders-73 |
| [2026-12-24-build-TOOL-dFurnishedOrders-41-deviation-922.md](../build/2026-12-24-build-TOOL-dFurnishedOrders-41-deviation-922.md) | deviation | — |
| [2026-10-27-prompt-TOOL-dFurnishedOrders-38-round3-fix-brief.md](../prompts/2026-10-27-prompt-TOOL-dFurnishedOrders-38-round3-fix-brief.md) | research | TOOL-dFurnishedOrders-38 TOOL-dFurnishedOrders-39 TOOL-dFurnishedOrders-40 TOOL-dFurnishedOrders-42 |
| [2026-10-28-prompt-TOOL-dFurnishedOrders-1-parents-crosscheck.md](../prompts/2026-10-28-prompt-TOOL-dFurnishedOrders-1-parents-crosscheck.md) | research | TOOL-dFurnishedOrders-1 TOOL-dFurnishedOrders-2 TOOL-dFurnishedOrders-3 TOOL-dFurnishedOrders-4 TOOL-dFurnishedOrders-5 TOOL-dFurnishedOrders-6 TOOL-dFurnishedOrders-7 TOOL-dFurnishedOrders-8 TOOL-dFurnishedOrders-9 TOOL-dFurnishedOrders-10 TOOL-dFurnishedOrders-11 TOOL-dFurnishedOrders-12 TOOL-dFurnishedOrders-13 TOOL-dFurnishedOrders-14 TOOL-dFurnishedOrders-15 TOOL-dFurnishedOrders-16 TOOL-dFurnishedOrders-17 TOOL-dFurnishedOrders-18 TOOL-dFurnishedOrders-19 TOOL-dFurnishedOrders-20 TOOL-dFurnishedOrders-22 TOOL-dFurnishedOrders-23 TOOL-dFurnishedOrders-24 TOOL-dFurnishedOrders-25 TOOL-dFurnishedOrders-26 TOOL-dFurnishedOrders-27 TOOL-dFurnishedOrders-28 TOOL-dFurnishedOrders-29 TOOL-dFurnishedOrders-30 TOOL-dFurnishedOrders-31 TOOL-dFurnishedOrders-32 TOOL-dFurnishedOrders-33 TOOL-dFurnishedOrders-34 TOOL-dFurnishedOrders-37 TOOL-dFurnishedOrders-39 TOOL-dFurnishedOrders-42 TOOL-dFurnishedOrders-45 TOOL-dFurnishedOrders-46 TOOL-dFurnishedOrders-48 TOOL-dFurnishedOrders-49 TOOL-dFurnishedOrders-50 TOOL-dFurnishedOrders-52 TOOL-dFurnishedOrders-53 TOOL-dFurnishedOrders-54 TOOL-dFurnishedOrders-55 TOOL-dFurnishedOrders-56 TOOL-dFurnishedOrders-58 TOOL-dFurnishedOrders-59 TOOL-dFurnishedOrders-60 TOOL-dFurnishedOrders-61 |
| [2026-12-23-prompt-TOOL-dFurnishedOrders-41-1-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-dFurnishedOrders-41-1-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dFurnishedOrders-41-2-spec-writer.md](../prompts/2026-12-23-prompt-TOOL-dFurnishedOrders-41-2-spec-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dFurnishedOrders-41-3-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-dFurnishedOrders-41-3-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dFurnishedOrders-41-4-spec-writer.md](../prompts/2026-12-23-prompt-TOOL-dFurnishedOrders-41-4-spec-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dFurnishedOrders-41-fold.md](../prompts/2026-12-23-prompt-TOOL-dFurnishedOrders-41-fold.md) | research | — |
| [2026-12-23-prompt-TOOL-dFurnishedOrders-41-landed-step.md](../prompts/2026-12-23-prompt-TOOL-dFurnishedOrders-41-landed-step.md) | research | TOOL-dFurnishedOrders-45 |
| [2026-10-27-review-TOOL-dFurnishedOrders-38-spec-audit-round1.md](../reviews/2026-10-27-review-TOOL-dFurnishedOrders-38-spec-audit-round1.md) | spec-audit | TOOL-dFurnishedOrders-40 TOOL-dFurnishedOrders-38 TOOL-dFurnishedOrders-39 TOOL-dFurnishedOrders-42 |
| [2026-12-24-review-TOOL-dFurnishedOrders-1-closing-diff-review-round1.md](../reviews/2026-12-24-review-TOOL-dFurnishedOrders-1-closing-diff-review-round1.md) | diff-review | TOOL-dFurnishedOrders-1 TOOL-dFurnishedOrders-2 TOOL-dFurnishedOrders-3 TOOL-dFurnishedOrders-4 TOOL-dFurnishedOrders-5 TOOL-dFurnishedOrders-6 TOOL-dFurnishedOrders-7 TOOL-dFurnishedOrders-8 TOOL-dFurnishedOrders-9 TOOL-dFurnishedOrders-10 TOOL-dFurnishedOrders-11 TOOL-dFurnishedOrders-12 TOOL-dFurnishedOrders-13 TOOL-dFurnishedOrders-14 TOOL-dFurnishedOrders-15 TOOL-dFurnishedOrders-16 TOOL-dFurnishedOrders-17 TOOL-dFurnishedOrders-18 TOOL-dFurnishedOrders-19 TOOL-dFurnishedOrders-20 TOOL-dFurnishedOrders-22 TOOL-dFurnishedOrders-23 TOOL-dFurnishedOrders-24 TOOL-dFurnishedOrders-25 TOOL-dFurnishedOrders-26 TOOL-dFurnishedOrders-27 TOOL-dFurnishedOrders-28 TOOL-dFurnishedOrders-29 TOOL-dFurnishedOrders-30 TOOL-dFurnishedOrders-31 TOOL-dFurnishedOrders-32 TOOL-dFurnishedOrders-33 TOOL-dFurnishedOrders-34 TOOL-dFurnishedOrders-35 TOOL-dFurnishedOrders-36 TOOL-dFurnishedOrders-37 TOOL-dFurnishedOrders-38 TOOL-dFurnishedOrders-39 TOOL-dFurnishedOrders-40 TOOL-dFurnishedOrders-42 TOOL-dFurnishedOrders-43 TOOL-dFurnishedOrders-44 TOOL-dFurnishedOrders-45 TOOL-dFurnishedOrders-46 TOOL-dFurnishedOrders-47 TOOL-dFurnishedOrders-48 TOOL-dFurnishedOrders-49 TOOL-dFurnishedOrders-50 TOOL-dFurnishedOrders-51 TOOL-dFurnishedOrders-52 TOOL-dFurnishedOrders-53 TOOL-dFurnishedOrders-54 TOOL-dFurnishedOrders-55 TOOL-dFurnishedOrders-56 TOOL-dFurnishedOrders-57 TOOL-dFurnishedOrders-58 TOOL-dFurnishedOrders-59 TOOL-dFurnishedOrders-60 TOOL-dFurnishedOrders-61 TOOL-dFurnishedOrders-63 |

<!-- /gen:spec-records -->

## 1. Goal

The spec audit of the round-2 promotions
(`memory/builds/dFurnishedOrders/reviews/2026-10-27-review-TOOL-dFurnishedOrders-31-spec-audit-round1.md`)
confirmed 28 MEDIUM and 3 LOW findings. BUILD-METHOD M4 batches them, and they split into two
disjoint write sets by M6 (§4 "Why two units"): this unit takes the 12 that land on the govkit
upgrade step, `tools/govkit/steps/retired_dispatch_args.py`, and `TOOL-dFurnishedOrders-42` takes the
other 19. Each report id is named once below and closed by its own scope item; ids the report merged
into one item still take one scope item each.

| Report item | Report id | Severity | Lands on | Scope item |
|---|---|---|---|---|
| M8 | 9 | MEDIUM | unit 35 AC2, S4 | S1 |
| M8 | 32 | MEDIUM | unit 35 AC2, S1; unit 36 AC2 | S2 |
| M8 | 10 | MEDIUM | unit 36 AC2 | S3 |
| M12 | 14 | MEDIUM | unit 35 S1, §4 | S4 |
| M15 | 19 | MEDIUM | unit 35 S1, §4 | S5 |
| M21 | 34 | MEDIUM | unit 35 S2, §4 | S6 |
| M13 | 15 | MEDIUM | unit 36 S1; unit 40 S3 | S7 |
| M14 | 17 | MEDIUM | unit 36 S1, §4, §10 | S8 |
| M14 | 24 | MEDIUM | unit 36 S1, §4 | S9 |
| M20 | 33 | MEDIUM | unit 36 S1, §5 | S10 |
| L1 | 8 | LOW | unit 36 S1, §5 | S11 |
| M19 | 31 | MEDIUM | unit 37 S23 | S12 |

## 2. Scope (IN)

Each item is stated over commit `cd55381a13`, where units 25, 35, 36, 37, 40, 43 and 44 have landed.
An item that commit already holds says that the pass owes its observation alone.

- **S1** — id 9. Gov's own walk observed from the repository root. Held: the `witness` and `up` forms of
  both keys exit 0 from the root, and unit 35's ledger records its AC2 there and names this item, so
  that ledger is owed no line. The pass owes the observation alone, taken again over the scan S4
  narrows. Observed by AC1.
- **S2** — id 32. A target is a repository's top level. Left whole: `derive_call_sites` lists a
  subdirectory as if it were a repository. The pass adds, before the population read and in the
  environment that read already builds, `git rev-parse --show-toplevel` run in the target. A target
  that is not that directory by `os.path.samefile` exits 1 naming both, with no scan line; a git that
  fails exits 1 with its own words. `read_memory_root` runs earlier, so a refused memory root is named
  first. Observed by AC2.
- **S3** — id 10. Unit 36's suite count observed from the repository root. Held: unit 36's ledger records
  its AC2 there and names this item, so that ledger is owed no line. The pass owes the observation
  alone, with S1's. Observed by AC1.
- **S4** — id 14. Kit source is the kit homes under the tool root, not the tool root. Left whole: the
  kit-source rule subtracts every path under `<tr>`. The pass makes it subtract every directory under
  `<tr>` holding a tracked `kit.toml`, and `<tr>/govkit`, and leave every other path under `<tr>` in the
  population; the rule word `kit source <tr>/` stands. A suite at the tool root itself is under no kit
  home, so it is scanned: on an adopter's tree it is the adopter's own. Observed by AC1 and AC3.
- **S5** — id 19. The tool root read from the target's index. Left whole: `derive_tool_root` answers from
  the step's own path or from a file glob, and `derive_call_sites` reads its refusal of two copies as no
  copy. The pass gives `derive_tool_root` (`tools/govkit/govkit.py#derive_tool_root`) a keyword
  `tracked=False`. With `tracked=True` the candidates are the paths `<dir>/govkit/registry.toml`, `<dir>`
  zero to two directories deep, that `git ls-files` lists in `root`, whether or not the step sits under
  it; the answer is `None` on none, and the landed refusal on more than one. The step calls it so,
  exits 1 on the refusal, and takes the receipt and `kit.toml` rules on `None`. It holds no search of its
  own and spells no `registry.toml` path. Observed by AC4.
- **S6** — id 34. A `kit.toml` home is a gov kit's copy. Held: a `kit.toml` at the target's root is no
  home. Left: `derive_call_sites` takes every other directory holding one, and finds the kit in gov by
  the directory's name. The pass takes such a directory as a home only when its `kit.toml` parses and
  its `id` and `home` are those of a descriptor `read_shipped_descriptors` returns that is not of `kind`
  `flat`, on a target with a receipt too. The two homes are compared after
  `tools/govkit/govkit.py#resolve_descriptor_paths` has joined each to gov's tool root, so a copy is
  matched on the `home` it spells and never on its directory's name. A `kit.toml` that does not parse,
  or names no gov kit, takes nothing from the scan. Observed by AC3.
- **S7** — id 15. A flat entry is no directory home at its prefix. Held: `derive_receipt_homes` answers a
  flat entry with no home, and leaves out a home equal to the target's root or the entry's own prefix.
  The entry's receipt rows stay kit files. The pass owes the observation alone; the entry's
  `project-owned` suites are S8's. Observed by AC5.
- **S8** — id 17. The `project-owned` rows derived as `govkit.py shipped` derives them. Left: the step
  reads them through `derive_withheld_names`, which opens the `kit.toml` of a gov directory, so an entry
  whose descriptor sits elsewhere, `push-main`, gives none. The pass takes them from the `survivors` of
  `resolve_entry(gov_root, desc, canonical_ctx(eid))`, as `tools/govkit/govkit.py#cmd_shipped` does, for
  each kit the receipt names and each kit S6 matched. That is the one reader left in the step: the call
  goes, and `derive_withheld_names` stays in govkit for the fixtures that copy a kit source. A `src`
  under gov's home of the entry maps to the same rest under each home the target has for it; any other
  `src`, such as `.githooks/pre-push.runlog.test.sh`, maps verbatim. The descriptors are read only
  where the target holds a receipt row or a `kit.toml` below its root, so AC4's copy of `govkit/` alone,
  whose registry names kits it does not hold, still runs. Observed by AC5.
- **S9** — id 24. Only suites leave the scan. Left whole: the step subtracts each withheld name whatever
  it is. Of the S8 rows the pass subtracts only those whose file name matches `*.test.sh`, `selftest.py`
  or `test_*.py`. Every other row falls to the kit-file rule, and so on a receipt target stays in the
  population: an adopter-filled `drift_signals.py` or `map_extractors.py`, an evidence or fixture file,
  `check-recall.py`, `reuse-bench.js`. In gov none of these files hits either key. The
  `*.test.sh` rule under a kit home is unit 36's and stands; what narrows is the second half of unit 36
  F1's pick, every `project-owned` include, which id 24 found hiding adopter code. Observed by AC5.
- **S10** — id 33. A kit gov has no descriptor for. Held: `derive_receipt_homes` answers it with an empty
  list and raises nothing, and no receipt kit is matched by a directory name. Left: the scan line does
  not say so. The pass adds `; no gov descriptor: <kit>` after the rule word `receipt`, once per such
  kit. Observed by AC6.
- **S11** — id 8. A home at another prefix. Held for `scripts/gov/workflows/`, whose directory keeps gov's
  name. S6 and S8 keep it, and give a renamed directory the same rows; nothing else is built for it, and
  the pass owes the observation. Observed by AC6.
- **S12** — id 31. The scan skips links and caps a read. Left whole: `derive_call_sites` leaves out mode
  `160000` alone, and `scan_retired_args` reads each file whole. The pass leaves out mode `120000` too,
  so a tracked link is never followed out of the target, and reads at most 4 MiB of a file. A longer
  file is counted in unit 37 S23's `<u> unreadable` and not scanned, unless the landed binary test skips
  it first. Observed by AC7.

## 3. Non-goals (OUT)

- The HIGH findings of the same report: `TOOL-dFurnishedOrders-38` to `-40`.
- The other 19 minors: `TOOL-dFurnishedOrders-42`.
- Rewording the spec text of units 35, 36 and 37: each item states the built tree's end state, and
  where a landed criterion cannot hold as written, that unit's ledger line says so, naming the item. The
  line keeps its witness form, by `2026-12-22-build-TOOL-dFurnishedOrders-43-deviation-712`.
- The report's left-shift gates, the spec-lint and checklist entries: no clause of this build names
  them.

### Edges

- **consumes-from** `TOOL-dFurnishedOrders-35` — S1's kit-source test, S2's `kit.toml` homes and AC2, which S1, S2, S4 to S6 settle (ids 9, 32, 14, 19, 34)
- **consumes-from** `TOOL-dFurnishedOrders-36` — S1's suite subtraction, its `derive_withheld_names` read and AC2, which S3 and S7 to S11 settle (ids 10, 15, 17, 24, 33, 8)
- **consumes-from** `TOOL-dFurnishedOrders-37` — S23's population read and its unreadable count, which S12 gives a link rule and a read cap, and whose environment S2 runs in (id 31)
- **consumes-from** `TOOL-dFurnishedOrders-40` — its S3, a flat entry left out at every prefix, which S7 finds held, and its S4, the refused prefix, which S8 runs behind (ids 15, 17)
- **consumes-from** `TOOL-dFurnishedOrders-43` — the homes `derive_receipt_homes` answers, which replaced unit 40's formula: S8 maps rows onto them, and S10 reads the empty list of a kit gov has no descriptor for (id 1 of the fourth audit)
- **hands-off** `TOOL-dFurnishedOrders-45` — S2's top-level refusal, S5's tool-root search, S6's `kit.toml` compare and AC3 and AC5's fixtures, which unit 45 S1 to S5 and S7 settle (ids 25, 9, 31, 32, 5, 18 of the fourth audit)
- **hands-off** `TOOL-dFurnishedOrders-46` — the govkit selftest arm whose sibling reads unit 46 S8 guards (id 22 of the fourth audit)

## 4. Design

### Why two units

M6 admits two batch units when their write sets are disjoint by all three of its clauses, and these
minors split that way:

- **Clause 1.** This unit writes the three files of "Files touched"; unit 42 writes the roles kit, the
  run-log suite and the unattended driver suite. No path but a generated one is in both, and neither
  writes a path on `memory/guides/SESSION-KICKOFF.md`'s `watch:` line.
- **Clause 2.** Neither reads a file the other writes as a contract or an acceptance input: this
  unit's criteria read the step and govkit, unit 42's the roles, run-log and unattended kits.
- **Clause 3.** Neither touches `memory/DECISIONS.md`, a backlog shard, the run-state file or a
  generated index with its generator; each writes its own unit's ledger.

### How an item closes

Each item states what is left over the landed step. The pass builds that, and records an observation
for the part a landed unit already holds, as `TOOL-dFurnishedOrders-37` §4 does.

### The kit files and suites, after this unit

```
read_memory_root(target)                                                      -> landed, runs first
git rev-parse --show-toplevel in <target>; not samefile(<target>)             -> exit 1          S2
tr := derive_tool_root(target, tracked=True)   more than one copy             -> exit 1          S5
tree homes := each <d> below the root whose kit.toml spells a gov kit's id and home, not flat    S6
receipt homes := derive_receipt_homes(...), only where tr is None and a receipt is held          landed
kit files, by the first that holds:
  tr is not None   every <d> under <tr> holding kit.toml, and <tr>/govkit     "kit source <tr>/"  S4
  receipt          the receipt's rows   "receipt", then "; no gov descriptor: <kit>" per kit      S10
  else             the tree homes                                             "kit.toml homes"    S6
suites: *.test.sh under each tree or receipt home (unit 36), and each project-owned row of those
  kits and of a flat receipt kit, mapped by S8, named *.test.sh | selftest.py | test_*.py         S9
population: skip 160000 and 120000; read <= 4 MiB, a longer file counted unreadable               S12
```

Under kit source a `kit.toml` directory gov does not know is still kit source: S4 asks for the file
alone, and S6 decides suites there and homes elsewhere.

### The population on this repository after S4

S4 puts `tools/lib/` and the files directly under `tools/` in the scan. Two of them name
`unattended-unit.js`, `tools/check-spec-tokens.test.sh` and `tools/gate-legs.json`. Neither spells a
retired key as a key, and no other names the harness or spells the per-pass command. So gov's own
walk still passes: a scratch copy of `cd55381a13` carrying this unit's end state exits 0 on all four
forms (DERIVED: AC1 observes it again at the pass).

### The landed arm cases this unit moves

`tools/govkit/selftest.py#check_retired_args_step` states three landed behaviours S6, S8 and S9 change.
Run alone over the same scratch copy, it fails on these and on nothing else:

- The two `[dFO-35 AC1]` cases copy a kit whose `kit.toml` is empty. The fixture takes a shipped kit's
  own `kit.toml`, so S6 matches it.
- The `[dFO-36 S1]` case of a broken gov descriptor plants no registry. The fixture gains one naming the
  broken descriptor, since S8 reads the registry's population.
- The `[dFO-36 S1]` case of a withheld name that is no suite now expects it named, by S9.

### What it does not check

- A gov flat entry's own file at gov's tool root, `tools/check-wiring.sh` say, is scanned on gov,
  since a flat entry has no directory home; one that names `unattended-unit.js` with a key would hit.
- A suite an adopter renamed away from the three suite names and that no `project-owned` row names,
  as unit 36 §4 already records.
- A tool root deeper than two directories: the tracked search answers `None`, also for the step's own
  checkout.
- A git variable leaked into the step. S2's child runs without them, but the `git ls-files` govkit
  starts for S5 inherits the step's environment until `TOOL-dFurnishedOrders-45` S4.
- An adopter's own copy of the step, run where its registry names a kit the adopter did not copy: with a
  `kit.toml` in the target it refuses, naming the missing descriptor. The walk runs gov's step.
- A tracked file the work tree replaced with a link: the mode is read from the index.

### Inventory

Minted: the keyword `tracked` of `derive_tool_root`, which shadows govkit's function of that name inside
it, so it calls `git` directly; the scan-line clause `no gov descriptor: <kit>` of S10; and the 4 MiB
read cap of S12, PINNED by this spec. In the step, three functions: `derive_tree_homes`, S6's match;
`derive_withheld_suites`, the one derivation of S8 and S9 that `derive_call_sites` calls; and `read_head`,
the bounded read S12's scan and S6's `kit.toml` read share. And three constants: `READ_CAP`, that cap;
`LINK_MODES`, the two index modes S12 leaves out; and `SUITE_NAMES`, S9's three suite names.
The step's module docstring restates its kit-file, suite and "does not check" paragraphs.

### Migration

None: the steps have never run, and `derive_tool_root` answers every other caller as it does today.

### Rollout

Live at landing, at order 25, after every unit it lands on. The pass moves no version line: no kit
ships the files it writes, and the lander mints what a landing owes.

### Files touched (estimate)

- `tools/govkit/steps/retired_dispatch_args.py`
- `tools/govkit/selftest.py`
- `tools/govkit/govkit.py`

The pass also writes its own ledger and records, and the generated symbol map.

### Alternatives rejected

- **Climb to the top level when a subdirectory is the target (S2).** It changes unit 4 and 25's
  `{target}` contract silently; a refusal names the mistake instead.
- **Keep the whole tool root as kit source and list the copied-`govkit/` adopter as unchecked (S4).**
  It leaves an adopter's own scripts unscanned on exactly the targets that deploy kits.
- **Subtract every `project-owned` row (S9).** It hides adopter-authored code such as
  `drift_signals.py`, whose header says it is filled for the adopter's repo.

## 5. Production-readiness checklist

- security — S12 never follows a tracked link out of the target and caps every read; S2 reads git
  with no `GIT_` variable of the caller, so a hook environment cannot name another top level.
- perf / scale — two more git children, and where S8 reads them one descriptor read and one
  `resolve_entry` per kit found; the read cap bounds memory per file.
- error / empty / loading states — S2's and S5's refusals, S10's named kit and S12's unreadable count
  each name their cause; none raises.
- observability — the scan line carries every rule word, count and named kit.
- risks — S4 scans gov's flat files at its tool root (§4 "What it does not check").
- testing — AC1 to AC7 by probes and fixtures; the arm of §7 at the close.
- migration — none.
- user docs — none: the step's printed line is what the walk shows.

## 6. Acceptance criteria

- **AC1** — When the step, `tools/govkit/steps/retired_dispatch_args.py`, runs from the repository root as
  `witness . checklist`, `witness . prebuild`, `up . checklist` and `up . prebuild`, each exits 0,
  its scan line names `kit source tools/`, and its kit-suite count is at least 1; and a `python -c`
  probe finds `tools/gate-legs.json`, and no path under `tools/workflows/`, among the call sites
  `derive_call_sites` answers for the root.
  Red when: gov's own walk stops on a file S4 lets in, or the suite subtraction finds nothing on gov.
  The four runs observe S1 and S3, which are held; the probe is red until S4 is built.
  figure: the counts are DERIVED at observation time.
- **AC2** — When the step runs from the repository root as `witness tools/govkit checklist`, it exits 1
  naming `tools/govkit` and the repository's top level, and prints no scan line.
  Red when: a subdirectory target is scanned as if it were a repository, as it is before S2.
- **AC3** — When `witness <target> checklist` runs over a scratch target with no receipt that tracks
  `<target>/scripts/govkit/registry.toml` beside a `<target>/scripts/run.js` naming
  `unattended-unit.js` and passing `checklist: 'x'`, it exits 1 naming that `run.js`; over one
  tracking a `kit.toml` at its root beside such a `run.js`, and over one tracking
  `<target>/vendor/x/kit.toml` whose `id` names no gov kit with such a `run.js` in that directory, each
  exits 1 naming that `run.js`; and over one tracking `<target>/scripts/recall/kit.toml` copied from
  `tools/memory-recall/kit.toml` beside a suite named x.test.sh in that directory naming
  `unattended-unit.js` and passing `checklist: 'x'`, it exits 0.
  Red when: a copied `govkit/` or a foreign `kit.toml` hides an adopter's script, as each does before S4
  and S6. The root case and the renamed copy observe what S6 keeps, and pass before it.
  fixture: scratch target repositories under `%TEMP%`, built by the pass.
- **AC4** — When a scratch target tracking `tools/govkit/registry.toml` holds, in an ignored
  `nested/` directory, a copy of this repository's `tools/govkit/` tree, and the copy's step runs as
  `witness <target> checklist`, its scan line names `kit source tools/`; and over a target tracking both
  `<target>/tools/govkit/registry.toml` and `<target>/scripts/govkit/registry.toml`, `witness` exits 1
  counting two such candidates in the refusal and prints no scan line.
  Red when: the step answers a tool root the target does not track, or scans past two of them, as it
  does each before S5.
  fixture: scratch targets under `%TEMP%`, the first with a `.gitignore` listing `nested/`, built by the
  pass.
- **AC5** — When the scratch receipt target carries `prefix` `scripts`, an `engine` row for
  check-wiring.sh at the prefix root of kit `check-wiring`, an `engine` row of kit `drift-audit`
  under `scripts/drift-audit/`, and a `push-main` row, and tracks four files, each naming
  `unattended-unit.js` and passing `checklist: 'x'`: an adopter suite mine.test.sh at the prefix root
  (A), an adopter `<target>/scripts/drift-audit/drift_signals.py` (B), the kit's suite selftest.py
  beside B, and a copy of gov's pre-push runlog suite under the target's `.githooks/`, then
  `witness <target> checklist` exits 1 naming A and B and nothing else.
  Red when: an adopter-authored `project-owned` file leaves the scan, or a suite whose descriptor sits
  outside its home is scanned, as each is before S8 and S9. A named observes S7, which is held.
  fixture: a scratch receipt target under `%TEMP%`, built by the pass.
- **AC6** — When the receipt target also carries a row of kit `no-such-kit`, its scan line names
  `no gov descriptor: no-such-kit` and the exit is unchanged; and when a no-receipt target tracks
  `<target>/scripts/gov/workflows/kit.toml` copied from `tools/workflows/kit.toml` with a suite beside it
  under the build-harness suite's name, naming `unattended-unit.js` and spelling `"checklist": "CK"`, its
  scan line counts at least `1 kit suite(s)` and it exits 0. The arm plants that suite; a probe over a
  real copy of the build-harness suite appends the line, which the suite itself does not hold.
  Red when: a kit gov no longer ships goes unsaid, as it does before S10, or a home at another prefix
  loses its suites. The second target observes S11, which is held.
- **AC7** — When a mode `120000` entry, written by `git update-index --add --cacheinfo` with a blob
  naming a path outside the target, is added to the unit 37 AC6 target, `witness` prints the same
  scanned and unreadable counts as without it; and when a 5 MiB text file naming `unattended-unit.js`
  and passing `checklist: 'x'` is added too, the unreadable count is one more, the file is not named,
  and no traceback is printed.
  Red when: a tracked link is opened, or a large file is read whole, as each is before S12.
  fixture: the unit 37 AC6 scratch target under `%TEMP%`, extended by the pass.

## 7. Gates

`govkit selftest` · `govkit refusal join` · `govkit acceptance matrix` · `govkit selfcheck` · `recall floor arms` · `policy fixtures` · `lexicon naming predicates` · `memory hygiene` · `spec tokens (a spec's own names resolve)`

New arm: tools/govkit/selftest.py · covers AC2 AC3 AC4 AC5 AC6 AC7 · subdirectory, copied-`govkit/`, foreign, nested-checkout, two-copy, `project-owned` beside a flat entry, unknown-kit, link and over-cap targets, staged by restoring the whole-tool-root subtraction and the `derive_withheld_names` read, with the landed cases §4 names moved; root, renamed and other-prefix targets are in it as cases that already pass, and a flat entry alone is unit 40's `40 S3` case · none

## 8. Open questions

- **F1 — How many units do the minors take?** Options: (a) one; (b) two, the govkit step's and the
  rest. (b) passes M6's three clauses (§4 "Why two units"), and the halves build concurrently.
  RESOLVED (agent, 2026-10-27, delegated): (b), rung 1, BUILD-METHOD M4's two-unit clause. widens:
  none · relaxes: none
- **F2 — What does a subdirectory target answer (S2)?** Options: (a) refuse, naming the top level;
  (b) climb to the top level. (b) changes the `{target}` contract of units 4 and 25 silently.
  RESOLVED (agent, 2026-10-27, delegated): (a), rung 3, the skeptic-judged alternative fix of ids 9,
  10 and 32. widens: none · relaxes: none
- **F3 — What does an over-cap file count as (S12)?** Options: (a) unit 37 S23's unreadable count;
  (b) a count of its own; (c) scanned on its first 4 MiB. (c) can miss a hit past the cap and report
  none; (b) mints a second "not scanned" word for one state. RESOLVED (agent, 2026-10-27,
  delegated): (a), rung 3, fewest new names. widens: none · relaxes: none
- **F4 — Which binding line does a unit the spec audit promoted carry?** RESOLVED (agent,
  2026-10-27, delegated): `**Derived:**` naming `PLAY-dClosedLoop-2`, rung 3, the precedent
  `TOOL-dBoundRoles-39` §8 F1 records. widens: none · relaxes: none
- **F5 — How does this unit meet the units it lands on?** Units 25, 35, 36, 37, 40, 43 and 44 are
  built. RESOLVED (agent, 2026-10-27, delegated): each item is re-grounded on them and records what a
  landed unit already closed, rung 1, the brief's rule, as §2 does over `cd55381a13`. widens: none ·
  relaxes: none
- **F6 — Does this unit build what `TOOL-dFurnishedOrders-45` S1 to S3 and S7 replace one order later (S2,
  S5, S6)?** Options: (a) the end state at once: `samefile`, `derive_tool_root(target, tracked=True)` and
  the compare on the spelled `home`; (b) a string compare, a search inside the step and a compare with
  gov's joined `home`, each replaced by unit 45. (b) fails AC3, since a copied `kit.toml` never spells
  the joined home, and writes two rules to delete them. RESOLVED (agent, 2026-12-23, delegated): (a),
  rung 3, the survivor, reuse of the seam both units name. options: (a) > (b) · pick: (a) · admitted-by:
  principle.p18. widens: none · relaxes: none
- **F7 — What does `derive_tool_root(tracked=True)` answer where the index lists no copy (S5)?**
  Options: (a) `None`; (b) the refusal it raises on two copies. Under (b) the step cannot refuse on two
  and fall through on none without parsing a message. RESOLVED (agent, 2026-12-23, delegated): (a),
  rung 3, the survivor that meets S5 whole. options: (a) > (b) · pick: (a) · admitted-by: principle.p18.
  widens: none · relaxes: none
- **F8 — Does S6's match also hold on a target with a receipt?** Options: (a) yes, one match for every
  target; (b) only with no receipt, and the directory's name elsewhere. (b) keeps the name match S10
  rules out, and lets a foreign `kit.toml` hide an adopter's suites beside a receipt. RESOLVED (agent,
  2026-12-23, delegated): (a), rung 3, the survivor. options: (a) > (b) · pick: (a) · admitted-by:
  principle.p18. widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-27 · initial draft, the spec audit of the round-2 promotions' govkit upgrade-step
  minors batched: 11 MEDIUM and 1 LOW.
- rev-2 · 2026-10-27 · §3 · the Edges block gains the **consumes-from** bullet mirroring TOOL-dFurnishedOrders-43 and the **hands-off** bullets mirroring TOOL-dFurnishedOrders-45, TOOL-dFurnishedOrders-46, promoted from the spec audit of the round-3 promotions (`memory/builds/dFurnishedOrders/reviews/2026-10-27-review-TOOL-dFurnishedOrders-38-spec-audit-round1.md`); nothing else moved.
- rev-3 · 2026-12-22 · §2 S7, §3 Edges, §4 The kit files and suites, §6 AC5, §7 · the flat-entry rule of id 15 is stated as built by `TOOL-dFurnishedOrders-40` S3, `2026-12-22-build-TOOL-dFurnishedOrders-40-deviation-687`, and what S7 still owes is the entry's `project-owned` suites; nothing else moved, by the brief 2026-12-22-prompt-TOOL-dFurnishedOrders-10-built-parents.
- rev-4 · 2026-12-23 · §2 to §8, §10 · re-grounded on the parents at `cd55381a13`: S1, S3, S7 and S11 read held, the other items say what is left; S2, S5 and S6 take the end state unit 45 asks for, so `tools/govkit/govkit.py` joins Files touched; AC1 and AC7, which passed before the build, gain a red half; F6 to F8 are new; by the brief 2026-12-23-prompt-TOOL-dFurnishedOrders-41-landed-step.
- rev-5 · 2026-12-23 · §4 Inventory, §6 AC6 · folds the deviation records of the built unit, read at `e886cf121e`: `2026-12-23-build-TOOL-dFurnishedOrders-41-deviation-858` (AC6's suite is planted or has the line appended, since the build-harness suite does not hold it) and `2026-12-23-build-TOOL-dFurnishedOrders-41-deviation-859` (the step's other two functions and three constants are named).

## 10. Reuse audit

The seams extended, each read at `cd55381a13`: `derive_call_sites` and `scan_retired_args` of the step,
units 25, 35, 36, 37, 40 and 43's; `tools/govkit/govkit.py#derive_tool_root`, which S5 gives a tracked
search; `read_shipped_descriptors` and `resolve_descriptor_paths` of the same file, S6's match; and
`resolve_entry` with `canonical_ctx`, the derivation `cmd_shipped` prints, for S8. `derive_receipt_homes`
is read as it stands. The one landed reader of a kit's `project-owned` rows the step used,
`derive_withheld_names`, opens a kit directory's own `kit.toml`, so it cannot answer an entry whose
descriptor sits elsewhere; the `cmd_shipped` derivation can. For S6's match of a copied `kit.toml` no
existing seam fits: the reuse search found `resolve_kit_dir`, `kit_rel` and `kit_dir`, which answer where a
kit sits and compare no descriptor, so `derive_tree_homes` is new. The recall probe
returned units 35 and 36 and the parent builds' reuse-scout records for TOOL-dBoundRoles-18 and
TOOL-dTotalRecall-20, none disagreeing with source.

Recall terms used: `python tools/memory-recall/query.py "which kit files and suites does the upgrade
step subtract on each target kind" --terms "upgrade step kit home kit.toml receipt project-owned
suite derive_tool_root toplevel symlink read cap"`
