# TOOL-dIndexedDesign-34 — re-entry's `diff` and `inventory` kinds bind as typed kinds, and the diff record has one writer of the typed name

**Status:** CLOSED · rev-8 · 2026-12-27 · node d · Tier-2 · base 04fefcde · streams tooling · order 10 · advances TOOL-dIndexedDesign-17

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-28-build-TOOL-dIndexedDesign-1-agent-ledger.md](../build/2026-10-28-build-TOOL-dIndexedDesign-1-agent-ledger.md) | log | TOOL-dIndexedDesign-1 TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-3 TOOL-dIndexedDesign-4 TOOL-dIndexedDesign-5 TOOL-dIndexedDesign-6 TOOL-dIndexedDesign-7 TOOL-dIndexedDesign-8 TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-10 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-12 TOOL-dIndexedDesign-13 TOOL-dIndexedDesign-14 TOOL-dIndexedDesign-15 TOOL-dIndexedDesign-16 TOOL-dIndexedDesign-20 TOOL-dIndexedDesign-31 TOOL-dIndexedDesign-32 TOOL-dIndexedDesign-33 TOOL-dIndexedDesign-35 TOOL-dIndexedDesign-36 TOOL-dIndexedDesign-37 TOOL-dIndexedDesign-38 TOOL-dIndexedDesign-39 TOOL-dIndexedDesign-40 TOOL-dIndexedDesign-41 TOOL-dIndexedDesign-42 TOOL-dIndexedDesign-43 TOOL-dIndexedDesign-44 TOOL-dIndexedDesign-45 TOOL-dIndexedDesign-46 TOOL-dIndexedDesign-47 TOOL-dIndexedDesign-48 TOOL-dIndexedDesign-49 TOOL-dIndexedDesign-50 TOOL-dIndexedDesign-51 TOOL-dIndexedDesign-52 TOOL-dIndexedDesign-53 |
| [2026-10-28-build-TOOL-dIndexedDesign-34-deviation-341.md](../build/2026-10-28-build-TOOL-dIndexedDesign-34-deviation-341.md) | deviation | — |
| [2026-10-28-build-TOOL-dIndexedDesign-34-deviation-342.md](../build/2026-10-28-build-TOOL-dIndexedDesign-34-deviation-342.md) | deviation | — |
| [2026-11-05-build-TOOL-dIndexedDesign-1-parents-crosscheck.md](../build/2026-11-05-build-TOOL-dIndexedDesign-1-parents-crosscheck.md) | research | TOOL-dIndexedDesign-1 TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-5 TOOL-dIndexedDesign-8 TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-10 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-13 TOOL-dIndexedDesign-14 TOOL-dIndexedDesign-16 TOOL-dIndexedDesign-20 TOOL-dIndexedDesign-32 TOOL-dIndexedDesign-38 TOOL-dIndexedDesign-46 TOOL-dIndexedDesign-52 |
| [2026-11-05-build-TOOL-dIndexedDesign-1-reground-returns.md](../build/2026-11-05-build-TOOL-dIndexedDesign-1-reground-returns.md) | research | TOOL-dIndexedDesign-1 TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-5 TOOL-dIndexedDesign-8 TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-10 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-13 TOOL-dIndexedDesign-14 TOOL-dIndexedDesign-20 TOOL-dIndexedDesign-32 TOOL-dIndexedDesign-38 TOOL-dIndexedDesign-46 TOOL-dIndexedDesign-52 |
| [2026-11-05-build-TOOL-dIndexedDesign-34-deviation-343.md](../build/2026-11-05-build-TOOL-dIndexedDesign-34-deviation-343.md) | deviation | — |
| [2026-12-26-build-TOOL-dIndexedDesign-1-role-metrics.tsv](../build/2026-12-26-build-TOOL-dIndexedDesign-1-role-metrics.tsv) | log | TOOL-dIndexedDesign-1 TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-3 TOOL-dIndexedDesign-4 TOOL-dIndexedDesign-5 TOOL-dIndexedDesign-6 TOOL-dIndexedDesign-7 TOOL-dIndexedDesign-8 TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-10 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-12 TOOL-dIndexedDesign-13 TOOL-dIndexedDesign-14 TOOL-dIndexedDesign-15 TOOL-dIndexedDesign-16 TOOL-dIndexedDesign-20 TOOL-dIndexedDesign-31 TOOL-dIndexedDesign-32 TOOL-dIndexedDesign-33 TOOL-dIndexedDesign-35 TOOL-dIndexedDesign-36 TOOL-dIndexedDesign-37 TOOL-dIndexedDesign-38 TOOL-dIndexedDesign-39 TOOL-dIndexedDesign-40 TOOL-dIndexedDesign-41 TOOL-dIndexedDesign-42 TOOL-dIndexedDesign-43 TOOL-dIndexedDesign-44 TOOL-dIndexedDesign-45 TOOL-dIndexedDesign-46 TOOL-dIndexedDesign-47 TOOL-dIndexedDesign-48 TOOL-dIndexedDesign-49 TOOL-dIndexedDesign-50 TOOL-dIndexedDesign-51 TOOL-dIndexedDesign-52 TOOL-dIndexedDesign-53 |
| [2026-12-27-build-TOOL-dIndexedDesign-34-1-acceptance-ledger.md](../build/2026-12-27-build-TOOL-dIndexedDesign-34-1-acceptance-ledger.md) | log | — |
| [2026-12-27-build-TOOL-dIndexedDesign-34-deviation-620.md](../build/2026-12-27-build-TOOL-dIndexedDesign-34-deviation-620.md) | deviation | — |
| [2026-12-27-build-TOOL-dIndexedDesign-34-deviation-621.md](../build/2026-12-27-build-TOOL-dIndexedDesign-34-deviation-621.md) | deviation | — |
| [2026-12-27-build-TOOL-dIndexedDesign-34-deviation-622.md](../build/2026-12-27-build-TOOL-dIndexedDesign-34-deviation-622.md) | deviation | — |
| [2026-12-28-build-TOOL-dIndexedDesign-1-runlog-5d8f444b.md](../build/2026-12-28-build-TOOL-dIndexedDesign-1-runlog-5d8f444b.md) | log | TOOL-dIndexedDesign-1 TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-3 TOOL-dIndexedDesign-4 TOOL-dIndexedDesign-5 TOOL-dIndexedDesign-6 TOOL-dIndexedDesign-7 TOOL-dIndexedDesign-8 TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-10 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-12 TOOL-dIndexedDesign-13 TOOL-dIndexedDesign-14 TOOL-dIndexedDesign-15 TOOL-dIndexedDesign-16 TOOL-dIndexedDesign-20 TOOL-dIndexedDesign-31 TOOL-dIndexedDesign-32 TOOL-dIndexedDesign-33 TOOL-dIndexedDesign-36 TOOL-dIndexedDesign-37 TOOL-dIndexedDesign-38 TOOL-dIndexedDesign-40 TOOL-dIndexedDesign-41 TOOL-dIndexedDesign-42 TOOL-dIndexedDesign-43 TOOL-dIndexedDesign-45 TOOL-dIndexedDesign-46 TOOL-dIndexedDesign-47 TOOL-dIndexedDesign-48 TOOL-dIndexedDesign-49 TOOL-dIndexedDesign-51 TOOL-dIndexedDesign-52 TOOL-dIndexedDesign-53 |
| [2026-11-05-prompt-TOOL-dIndexedDesign-1-parents-crosscheck.md](../prompts/2026-11-05-prompt-TOOL-dIndexedDesign-1-parents-crosscheck.md) | research | TOOL-dIndexedDesign-1 TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-3 TOOL-dIndexedDesign-4 TOOL-dIndexedDesign-5 TOOL-dIndexedDesign-7 TOOL-dIndexedDesign-8 TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-10 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-12 TOOL-dIndexedDesign-13 TOOL-dIndexedDesign-14 TOOL-dIndexedDesign-15 TOOL-dIndexedDesign-16 TOOL-dIndexedDesign-20 TOOL-dIndexedDesign-31 TOOL-dIndexedDesign-32 TOOL-dIndexedDesign-33 TOOL-dIndexedDesign-38 TOOL-dIndexedDesign-46 |
| [2026-11-05-prompt-TOOL-dIndexedDesign-1-parents-reground.md](../prompts/2026-11-05-prompt-TOOL-dIndexedDesign-1-parents-reground.md) | research | TOOL-dIndexedDesign-1 TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-5 TOOL-dIndexedDesign-8 TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-10 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-13 TOOL-dIndexedDesign-14 TOOL-dIndexedDesign-20 TOOL-dIndexedDesign-32 TOOL-dIndexedDesign-38 TOOL-dIndexedDesign-46 TOOL-dIndexedDesign-52 |
| [2026-12-26-prompt-TOOL-dIndexedDesign-34-build-brief.md](../prompts/2026-12-26-prompt-TOOL-dIndexedDesign-34-build-brief.md) | research | — |
| [2026-12-26-prompt-TOOL-dIndexedDesign-34-fold.md](../prompts/2026-12-26-prompt-TOOL-dIndexedDesign-34-fold.md) | research | — |
| [2026-10-28-review-TOOL-dIndexedDesign-35-spec-audit-round1.md](../reviews/2026-10-28-review-TOOL-dIndexedDesign-35-spec-audit-round1.md) | spec-audit | TOOL-dIndexedDesign-35 TOOL-dIndexedDesign-36 TOOL-dIndexedDesign-32 TOOL-dIndexedDesign-33 TOOL-dIndexedDesign-31 TOOL-dIndexedDesign-37 TOOL-dIndexedDesign-38 |
| [2026-12-27-review-TOOL-dIndexedDesign-1-diff-review-round1.md](../reviews/2026-12-27-review-TOOL-dIndexedDesign-1-diff-review-round1.md) | diff-review | TOOL-dIndexedDesign-1 TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-3 TOOL-dIndexedDesign-4 TOOL-dIndexedDesign-5 TOOL-dIndexedDesign-6 TOOL-dIndexedDesign-7 TOOL-dIndexedDesign-8 TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-10 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-12 TOOL-dIndexedDesign-13 TOOL-dIndexedDesign-14 TOOL-dIndexedDesign-15 TOOL-dIndexedDesign-16 TOOL-dIndexedDesign-20 TOOL-dIndexedDesign-31 TOOL-dIndexedDesign-32 TOOL-dIndexedDesign-33 TOOL-dIndexedDesign-35 TOOL-dIndexedDesign-36 TOOL-dIndexedDesign-37 TOOL-dIndexedDesign-38 TOOL-dIndexedDesign-39 TOOL-dIndexedDesign-40 TOOL-dIndexedDesign-41 TOOL-dIndexedDesign-42 TOOL-dIndexedDesign-43 TOOL-dIndexedDesign-44 TOOL-dIndexedDesign-45 TOOL-dIndexedDesign-46 TOOL-dIndexedDesign-47 TOOL-dIndexedDesign-48 TOOL-dIndexedDesign-49 TOOL-dIndexedDesign-50 TOOL-dIndexedDesign-51 TOOL-dIndexedDesign-52 TOOL-dIndexedDesign-53 |
| [2026-12-27-review-TOOL-dIndexedDesign-1-diff-review-round2.md](../reviews/2026-12-27-review-TOOL-dIndexedDesign-1-diff-review-round2.md) | diff-review | TOOL-dIndexedDesign-1 TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-3 TOOL-dIndexedDesign-4 TOOL-dIndexedDesign-5 TOOL-dIndexedDesign-6 TOOL-dIndexedDesign-7 TOOL-dIndexedDesign-8 TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-10 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-12 TOOL-dIndexedDesign-13 TOOL-dIndexedDesign-14 TOOL-dIndexedDesign-15 TOOL-dIndexedDesign-16 TOOL-dIndexedDesign-20 TOOL-dIndexedDesign-31 TOOL-dIndexedDesign-32 TOOL-dIndexedDesign-33 TOOL-dIndexedDesign-35 TOOL-dIndexedDesign-36 TOOL-dIndexedDesign-37 TOOL-dIndexedDesign-38 TOOL-dIndexedDesign-39 TOOL-dIndexedDesign-40 TOOL-dIndexedDesign-41 TOOL-dIndexedDesign-42 TOOL-dIndexedDesign-43 TOOL-dIndexedDesign-44 TOOL-dIndexedDesign-45 TOOL-dIndexedDesign-46 TOOL-dIndexedDesign-47 TOOL-dIndexedDesign-48 TOOL-dIndexedDesign-49 TOOL-dIndexedDesign-50 TOOL-dIndexedDesign-51 TOOL-dIndexedDesign-52 TOOL-dIndexedDesign-53 |

<!-- /gen:spec-records -->

## 1. Goal

The round-1 spec audit of this build
(`memory/builds/dIndexedDesign/reviews/2026-10-28-review-TOOL-dIndexedDesign-9-spec-audit-round1.md`)
confirmed finding **id 21 at HIGH**, one of three ids merged into report item **H1** with ids 19 and
20. `TOOL-dIndexedDesign-20` S4 and S7 bind `**Serves:** diff` and `**Serves:** inventory` and register
both only through `record_kinds.py new`. Neither token is in `RECORD_KIND_TOKENS`
(`tools/memory-tree/tree_lib.py`), so both read `malformed`, and unit 20 S8's
`check_inventory` finds no inventory record. Unit 20 S4 also names `design_lib.py --reentry --write`
as the writer of a `-diff-<n>.md` record with its own next-free `<n>`, a second writer of the typed
file-name grammar PLAY-dOrderedCharter-42 S1 and S2 give to `build_records.py`, so the two can
disagree on `<n>`.

Both homes fit the typed grammar, so this unit adds `diff` and `inventory` to `TYPED_RECORD_KINDS`
and the factory's per-kind table, and makes the re-entry writer take the record's name and `<n>` from
that factory. The same table rows are what unit 20 S10's versioned `returns` are pinned over, so their
`[[record-version]]` rows land here too. It repairs `TOOL-dIndexedDesign-20` and builds one step after
it, at order 10.

## 2. Scope (IN)

Landed, and called here, not built: `TYPED_RECORD_KINDS` and the file-name join in
`tools/memory-tree/tree_lib.py`; `tools/memory-tree/build_records.py`, its name grammar
`<date>-build-<unit id>-<kind>-<n>.md` (`#derive_record_name`), its one writer
`tools/memory-tree/build_records.py#write_record`, which takes the next `<n>` of the kind over the build's
folder on disk and creates the file exclusively, and its per-kind table `KINDS` checked
against `TYPED_RECORD_KINDS` at import; and the `[[record-version]]` table of `tools/loop/loop.toml`
with the hash `tools/loop/loop_items.py#check_record_versions` recomputes. From this build: the `diff`
and `inventory` registry rows unit 20 S4 and S7 write; unit 20's `--reentry --write` and
`check_inventory` (its S5, S8) and S10's `returns`; and the `repeatable` set of `TOOL-dIndexedDesign-43` S1 to
S3, which lands in this pass's commit (`TOOL-dIndexedDesign-53` S2).

- **S1** — Two typed kinds. `diff` and `inventory` join `TYPED_RECORD_KINDS` in
  `tools/memory-tree/tree_lib.py`, and `build_records.py`'s `KINDS` gains their entries: `diff`
  requires `Feature`, `Base`, `Head`, `Change`, `Affected`, `Triggers`, `Level` and `Route`, with
  `Level` closed over `unit` and `feature`; `inventory` requires `Input`, `Of` and `Verdict`. The
  homes `-diff-<n>.md` and `-inventory-<n>.md` in a build's `build/` folder are the typed grammar, so
  the file-name join polices both ways. In the same commit each kind's row of
  `tools/memory-tree/record-kinds.toml` gains the `schema.source`
  `{prefix}/memory-tree/build_records.py:KINDS.<kind>.required` and the typed id-rule
  `<date>-build-<unit id>-<kind>-<n>.md`, which the registry check requires of a typed kind's row, and keeps
  its `unarmed` key; the prose kind list of `tools/memory-tree/HYGIENE.template.md`, hand-written and closed,
  gains the two after `research`, and `memory/HYGIENE.md` re-renders. Observed by AC1, AC2 and AC4.
- **S2** — One writer of the typed name. `design_lib.py --reentry --write` (unit 20 S4, S5) writes each diff
  record through the factory's `write_record`, imported inside the function, since `build_records.py` imports
  `design_lib` at its top; `design_lib.py` derives no name and no `<n>` of its own. The factory writes a
  `**Serves:**` line of one unit, so the call's `place` hook widens it to every unit unit 20 S4 names. Unit 20
  S4's "the next number free for that unit" is the factory's number, free within the build. Observed by AC3.
- **S3** — The two kinds' versions. `tools/loop/loop.toml` gains two `[[record-version]]` rows,
  `kind = "record-kind.diff"` and `kind = "record-kind.inventory"`, each `version = 1` and `fields`
  the hash8 `tools/loop/loop_items.py#derive_record_hash` computes over S1's per-kind table entry, its
  `required` and `closed`, so
  the `returns` unit 20 S10 writes, `record-kind.diff@1` and `record-kind.inventory@1`, name a pinned
  version. They land in this pass, with the table entries they hash: once a kind is typed the check refuses an
  item's `returns` no row pins. The loop kit's version line stays as it is: the lander mints it once, over every
  unit that lands with it. Observed by AC5.

## 3. Non-goals (OUT)

- A `new diff` verb on the factory. The re-entry CLI stays the diff record's door, as unit 20 S4
  registers it; it now names its file through the factory.
- `inventory`'s writer, which unit 20 S7 registers as `hand`; S1 grades its fields and nothing writes
  it here.
- `fork`, `feature-design` and `seams`: `TOOL-dIndexedDesign-32` and `TOOL-dIndexedDesign-33`.
- The report's left-shift registry gate: TOOL-dTotalRecall-1 S3's, another build's gate.

### Edges

- **consumes-from** `TOOL-dIndexedDesign-20` — the `diff` and `inventory` kinds of its S4 and S7, `--reentry --write` and `check_inventory`, which read through `read_bindings` and see nothing until S1 binds, and whose own next-free `<n>` S2 replaces with the factory's (id 21); and S10's `@1` `returns`, which S3 pins
- **consumes-from** external — `TYPED_RECORD_KINDS` and the file-name join of `tools/memory-tree/tree_lib.py`, `tools/memory-tree/build_records.py`, and the `[[record-version]]` table of `tools/loop/loop.toml` graded by `tools/loop/loop_items.py#check_record_versions`, each landed
- **hands-off** `TOOL-dIndexedDesign-43` — S1's typed `inventory` row, whose `Of` and `Verdict` that unit's S1 and S2 declare repeatable, written in this pass's commit (id 13)
- **hands-off** `TOOL-dIndexedDesign-46` — S2's diff writer, whose number that unit scopes to the build and allocates over tracked and on-disk files, and AC3's fixture (ids 14, 35 and 34)
- **hands-off** `TOOL-dIndexedDesign-53` — this unit's pass commit also carries `TOOL-dIndexedDesign-43`'s S1 to S3 and that unit's S14 list shape, so `inventory` is typed and admits repeated `Of` and `Verdict` in one commit (ids 4 and 29)

## 4. Design

### Evidence

Read at `04fefcde5c`.

- `diff` and `inventory` are not among `TYPED_RECORD_KINDS` in `tools/memory-tree/tree_lib.py`, nor in the
  untyped head of `RECORD_KIND_TOKENS`.
- The factory owns the number: `tools/memory-tree/build_records.py#write_record` takes one more than the
  highest on disk for the kind in the build, opens the file with exclusive create and steps past a clash, and
  `tools/memory-tree/build_records.py#read_records` marks two files of one build at one `<n>` malformed.
- `tools/memory-tree/build_records.py#check_field_keys` and `#read_record` each refuse a repeated key, so the
  several `Change` lines unit 20 S4 writes need `TOOL-dIndexedDesign-43` S2's declaration.
- `KINDS` is read for the two kinds' version hash by `required` and `closed` alone, so a `repeatable` key
  moves no pin.
- Unit 20 §4 "A diff record" spells the fields S1's table requires; its S7 spells the inventory
  fields.

### Inventory

Minted: two tuple members, two per-kind table rows and two `[[record-version]]` rows. The table rows also carry
the `repeatable` key, which `TOOL-dIndexedDesign-43` §4 mints, read and written as that unit's S1 to S3 and
`TOOL-dIndexedDesign-53` S14 state. The `typed-kinds` plant that reads it back adds these. No flag, no file.

| Minted | Kind | Lexicon cell |
|---|---|---|
| `REPEAT_FIELDS` | module constant, `build_records.py`: the plant's fields of each kind that declares a repeatable one | none, no `py.constant` cell is declared |
| `derive_field_pairs` | Python function, `build_records.py`: a reader's answer as the pairs a writer takes | `py.function` |
| `check_repeat_plant` | Python function, `build_records.py`: the plant's readings of the repeatable fields | `py.function` |

### Migration

None: no diff or inventory record exists at base.

### Rollout

Live at its pass, order 10, one above unit 20's 9, beside `TOOL-dIndexedDesign-5` and
`TOOL-dIndexedDesign-33`, which edits the same tuple, so `--dispatch` sequences the two. S3's rows
land in the commit of S1's table rows, so no pinned hash precedes the fields it hashes.

### Files touched (estimate)

- `tools/memory-tree/tree_lib.py`: S1
- `tools/memory-tree/build_records.py`: S1's table entries, with the `repeatable` key, its reading in `read_record`
  and `check_field_keys`, and the `typed-kinds` plant's `REPEAT_FIELDS`, `derive_field_pairs` and `check_repeat_plant`
- `tools/memory-tree/record-kinds.toml`: S1's two rows
- `tools/memory-tree/HYGIENE.template.md`, render `memory/HYGIENE.md`: S1
- `tools/memory-tree/design_lib.py`: S2
- `tools/loop/loop.toml`: S3's two `[[record-version]]` rows
- `tools/memory-tree/gen_build_index.py`: the arms of `test_reentry_joins` stop lending the `inventory` token to the
  bindings reader, which admits it once S1 types it
- `tools/memory-tree/README.md`, `tools/loop/README.md` and the docstring of
  `tools/loop/witness_readers.py#read_reentry_witness`: they stop saying the kinds are untyped

### Alternatives rejected

- **Keep `--reentry --write`'s own `<n>` and state in §8 why it is a second door.** Lost to the
  disagreement the finding names: two derivations of one number over one folder can collide, and the
  factory's collision rule is the one the file-name join was written beside.
- **Both kinds untyped.** Lost to the join read the other way: a `-diff-<n>.md` file bound to another
  kind would pass, and no table row would grade the closed `Level`.

## 5. Production-readiness checklist

- security — the write path is unit 20's; S2 narrows it to the factory's one name grammar.
- perf / scale — none.
- error / empty / loading states — a misnamed record reads `malformed` naming its kind; a field
  outside `Level`'s set is refused by the factory's reader.
- observability — the binding check names each malformed record.
- risks — PLAY-dOrderedCharter-42 S2 refuses `build_records.py` at import if the tuple and the table
  differ, and the registry check reds a typed kind with an untyped row, so S1's edits land in one commit.
- testing — AC1 to AC4 by `python -c` and the CLI over a scratch repository, AC5 by the loop kit's
  check; the arm §7 declares.
- migration — none.
- user docs — none under `help/`; `memory/HYGIENE.md`'s kind list, S1, and the two kit readmes §4 Files touched names.

## 6. Acceptance criteria

- **AC1** — When a `python -c` calls `tree_lib.read_bindings` over a scratch repository holding
  `2026-10-28-build-TOOL-tFix-1-diff-1.md` bound `**Serves:** diff TOOL-tFix-1 TOOL-tFix-2` and
  `2026-10-28-build-TOOL-tFix-1-inventory-1.md` bound `**Serves:** inventory TOOL-tFix-1`, both read
  `bound` with kinds `diff` and `inventory`.
  Red when: either reads `malformed`.
  fixture: a scratch repository under `%TEMP%/<short-name>`.
- **AC2** — When the same call reads `2026-10-28-build-TOOL-tFix-1-diff-2.md` bound `research`, it
  reads `malformed` naming `diff`.
  Red when: the misnamed record binds.
- **AC3** — When `python design_lib.py --reentry tFix --base <rev> --write` runs over a scratch build
  whose unit already holds `-diff-1.md`, the record it writes is named `-diff-2.md`, and
  `grep -n "build_records" design_lib.py` prints its import.
  Red when: it writes `-diff-1.md` over the existing record, or `design_lib.py` derives the number
  without the factory.
- **AC4** — When `python -c "import build_records"` runs with both kinds in the tuple and the table, it
  imports; with the `inventory` row staged away, it refuses naming `inventory`.
  Red when: the module loads with the two lists apart.
- **AC5** — When `python tools/loop/loop_items.py check` runs at the pass tip, it exits 0 and prints a
  `loop: record-version record-kind.diff · 1 ·` and a `loop: record-version record-kind.inventory · 1 ·` line,
  and a `python -c` `tomllib` read of `tools/loop/loop.toml` lists both `[[record-version]]` rows; in a scratch
  clone where `diff`'s per-kind table entry gains a required field while its version stays 1, `check` exits 1
  naming `record-kind.diff`.
  Red when: either row is missing, or a moved hash passes at an unbumped version.
  fixture: a scratch clone under `%TEMP%/<short-name>`.

## 7. Gates

`policy fixtures` · `memory hygiene` · `memory-hygiene self-test` · `build-index selftest` · `spec tokens (a spec's own names resolve)` · `codebase-map gate coverage` · `codebase-map kit selftest` · `drift-audit selftest` · `scratch-guard self-test` · `record-kinds` · `kit/dogfood doc parity` · `branch-guard self-test` · `loop item kind` · `loop definition` · `kit version markers` · `recall floor` · `recall floor arms` · `govkit selftest` · `tier2-review self-test`

New arm: tools/memory-tree/build_records.py · covers AC1 AC2 AC4 · the `typed-kinds` plant, which writes both kinds by the tuple, gaining a `-diff-2.md` record bound `research` read back malformed, staged by dropping `diff` from `TYPED_RECORD_KINDS` · none

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-10-28 · initial draft, promoted from the round-1 spec audit of this build, id 21
  (HIGH, item H1, shared with ids 19 and 20), on its sound fix, repairing TOOL-dIndexedDesign-20 S4
  and S7.
- rev-2 · 2026-10-28 · §3 · the Edges block gains the hands-off bullets mirroring the consumes-from
  edges of TOOL-dIndexedDesign-43 and TOOL-dIndexedDesign-46, promoted by the round-1 spec audit of
  units 31 to 38; nothing else moved.
- rev-3 · 2026-10-28 · §3 · the Edges block gains the hands-off bullet mirroring the consumes-from
  edge of TOOL-dIndexedDesign-53, promoted by the round-1 spec audit of units 39 to 46; nothing else
  moved.
- rev-4 · 2026-11-05 · §1 · §2 preconditions, S3 · §3 Edges · §4 Inventory, Rollout, Files touched ·
  §5 testing · §6 AC5 · S3 adds the `[[record-version]]` rows of `record-kind.diff@1` and
  `record-kind.inventory@1`, which TOOL-dIndexedDesign-20 S10's revised `returns` name
  (TOOL-dDeclaredLoop-24 §4), in this pass beside the table rows they hash; AC5 observes them, by the
  brief prompts/2026-11-05-prompt-TOOL-dIndexedDesign-1-parents-reground.md
- rev-5 · 2026-12-03 · §7 · the leg line gains `codebase-map gate coverage`, `codebase-map kit selftest`, `drift-audit selftest`, `scratch-guard self-test`, each tripped by a path Files touched already names, as the spec-token checker named it at 7c685cecc, by the brief 2026-12-03-prompt-TOOL-dIndexedDesign-1-spec-tokens-brief; nothing else moved.
- rev-6 · 2026-12-04 · §2 preamble · §3 Edges · the landed preconditions re-cite `tools/memory-tree/build_records.py`, `tools/memory-tree/tree_lib.py` and `tools/loop/loop_items.py#check_record_versions`, the version table read in `tools/loop/loop.toml`, and drop the wait, by the brief 2026-12-04-prompt-TOOL-dIndexedDesign-1-askfold-brief and the record 2026-12-04-build-TOOL-dIndexedDesign-1-askfold, rows 35.
- rev-7 · 2026-12-26 · §1 · §2 preamble, S1, S2, S3 · §3, its Edges · §4 Evidence, Files touched · §5 · AC5 · §7 · §10 · the `[[record-version]]` rows live in `tools/loop/loop.toml` and never in `item-schema.toml`; the factory's `write_record` already numbers over the build's folder and creates exclusively, so S2 calls it, lazily, with its `place` hook for the Serves line; the registry check asks each typed kind's row for its factory source and id-rule; the hygiene guide's kind list is hand-written; the leg line gains `record-kinds`, `kit/dogfood doc parity`, `branch-guard self-test`, `loop item kind`, `loop definition`, `kit version markers`, `recall floor` and `recall floor arms`, by the brief 2026-12-26-prompt-TOOL-dIndexedDesign-1-reground-brief.
- rev-8 · 2026-12-27 · §2 S3 · §3 Edges · §4 Inventory, Files touched · §5 user docs · §7 · folds `2026-12-27-build-TOOL-dIndexedDesign-34-deviation-620`, `2026-12-27-build-TOOL-dIndexedDesign-34-deviation-621`, `2026-12-27-build-TOOL-dIndexedDesign-34-deviation-622` against the pass commit dc66952ac3: the loop kit's version line is left to the lander; the arms, the readmes and the witness docstring that waited on the typed kinds move with them; the `repeatable` key and the plant that reads it back are written here; §7's leg line gains the legs `tools/memory-tree/gen_build_index.py` trips, as the spec-token checker names them, by `2026-12-26-prompt-TOOL-dIndexedDesign-42-fold`.

## 10. Reuse audit

The seams are PLAY-dOrderedCharter-42 S1's `TYPED_RECORD_KINDS` in `tools/memory-tree/tree_lib.py`
and PLAY-dOrderedCharter-7 S7's factory, whose `tools/memory-tree/build_records.py#write_record` S2 calls
instead of re-deriving a name or a number; both verified at `04fefcde5c`. The probe
`python tools/codebase-map/reuse_lookup.py "register a new record kind token so a Serves line binds"`
(retired since by TOOL-dLinkedLibrary-3) ranked `records`, `resolve_prefix_token`, `check_line` and
`render_line`, none a kind registry or a record namer, so no other seam fits.

Recall terms used: `python tools/memory-recall/query.py "who names a typed build record file and its number" --terms "typed record factory build_records TYPED_RECORD_KINDS diff inventory next-free number collision file-name join"`
