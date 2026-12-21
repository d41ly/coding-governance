# TOOL-dWellOiledMachine-962 — the shape-run record kind's act form: the door's `--act` handler, the form's fields, and its grade in `check_shape_runs`

**Status:** CLOSED · rev-2 · 2026-12-13 · node d · Tier-2 · base 50572379 · streams tooling · order 32 · closes TOOL-dTotalRecall-105

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-27-build-TOOL-dWellOiledMachine-1-agent-ledger.md](../build/2026-10-27-build-TOOL-dWellOiledMachine-1-agent-ledger.md) | log | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-60 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-63 TOOL-dWellOiledMachine-64 TOOL-dWellOiledMachine-65 TOOL-dWellOiledMachine-66 TOOL-dWellOiledMachine-67 TOOL-dWellOiledMachine-68 TOOL-dWellOiledMachine-69 TOOL-dWellOiledMachine-70 TOOL-dWellOiledMachine-71 TOOL-dWellOiledMachine-72 TOOL-dWellOiledMachine-73 TOOL-dWellOiledMachine-74 TOOL-dWellOiledMachine-75 TOOL-dWellOiledMachine-76 TOOL-dWellOiledMachine-77 TOOL-dWellOiledMachine-78 TOOL-dWellOiledMachine-79 TOOL-dWellOiledMachine-80 TOOL-dWellOiledMachine-81 TOOL-dWellOiledMachine-82 TOOL-dWellOiledMachine-83 TOOL-dWellOiledMachine-84 TOOL-dWellOiledMachine-85 TOOL-dWellOiledMachine-86 TOOL-dWellOiledMachine-87 TOOL-dWellOiledMachine-88 TOOL-dWellOiledMachine-89 TOOL-dWellOiledMachine-90 TOOL-dWellOiledMachine-91 TOOL-dWellOiledMachine-92 TOOL-dWellOiledMachine-93 TOOL-dWellOiledMachine-94 TOOL-dWellOiledMachine-95 TOOL-dWellOiledMachine-96 TOOL-dWellOiledMachine-97 TOOL-dWellOiledMachine-98 TOOL-dWellOiledMachine-99 TOOL-dWellOiledMachine-100 TOOL-dWellOiledMachine-101 TOOL-dWellOiledMachine-102 TOOL-dWellOiledMachine-103 TOOL-dWellOiledMachine-104 TOOL-dWellOiledMachine-105 TOOL-dWellOiledMachine-106 TOOL-dWellOiledMachine-107 TOOL-dWellOiledMachine-108 TOOL-dWellOiledMachine-109 TOOL-dWellOiledMachine-110 TOOL-dWellOiledMachine-111 TOOL-dWellOiledMachine-112 TOOL-dWellOiledMachine-113 TOOL-dWellOiledMachine-114 TOOL-dWellOiledMachine-115 TOOL-dWellOiledMachine-116 TOOL-dWellOiledMachine-117 TOOL-dWellOiledMachine-118 TOOL-dWellOiledMachine-119 TOOL-dWellOiledMachine-120 TOOL-dWellOiledMachine-121 TOOL-dWellOiledMachine-122 TOOL-dWellOiledMachine-123 TOOL-dWellOiledMachine-124 TOOL-dWellOiledMachine-125 TOOL-dWellOiledMachine-126 TOOL-dWellOiledMachine-127 TOOL-dWellOiledMachine-964 TOOL-dWellOiledMachine-965 TOOL-dWellOiledMachine-966 TOOL-dWellOiledMachine-967 TOOL-dWellOiledMachine-968 TOOL-dWellOiledMachine-969 TOOL-dWellOiledMachine-970 TOOL-dWellOiledMachine-971 TOOL-dWellOiledMachine-972 TOOL-dWellOiledMachine-973 TOOL-dWellOiledMachine-974 |
| [2026-12-06-build-TOOL-dWellOiledMachine-962-acceptance-ledger.md](../build/2026-12-06-build-TOOL-dWellOiledMachine-962-acceptance-ledger.md) | journal | — |
| [2026-12-20-build-TOOL-dWellOiledMachine-962-deviation-1606.md](../build/2026-12-20-build-TOOL-dWellOiledMachine-962-deviation-1606.md) | deviation | — |
| [2026-12-04-prompt-TOOL-dWellOiledMachine-19-handoff-brief.md](../prompts/2026-12-04-prompt-TOOL-dWellOiledMachine-19-handoff-brief.md) | journal | TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-63 |
| [2026-12-04-prompt-TOOL-dWellOiledMachine-962-1-prompt-writer.md](../prompts/2026-12-04-prompt-TOOL-dWellOiledMachine-962-1-prompt-writer.md) | log | — |
| [2026-12-04-prompt-TOOL-dWellOiledMachine-962-2-spec-writer.md](../prompts/2026-12-04-prompt-TOOL-dWellOiledMachine-962-2-spec-writer.md) | log | — |
| [2026-12-04-prompt-TOOL-dWellOiledMachine-962-amend-brief.md](../prompts/2026-12-04-prompt-TOOL-dWellOiledMachine-962-amend-brief.md) | journal | TOOL-dWellOiledMachine-27 |
| [2026-12-19-review-TOOL-dWellOiledMachine-1-closing-diff-round1.md](../reviews/2026-12-19-review-TOOL-dWellOiledMachine-1-closing-diff-round1.md) | diff-review | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-60 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-63 TOOL-dWellOiledMachine-64 TOOL-dWellOiledMachine-65 TOOL-dWellOiledMachine-66 TOOL-dWellOiledMachine-67 TOOL-dWellOiledMachine-68 TOOL-dWellOiledMachine-69 TOOL-dWellOiledMachine-70 TOOL-dWellOiledMachine-71 TOOL-dWellOiledMachine-72 TOOL-dWellOiledMachine-73 TOOL-dWellOiledMachine-74 TOOL-dWellOiledMachine-75 TOOL-dWellOiledMachine-76 TOOL-dWellOiledMachine-77 TOOL-dWellOiledMachine-78 TOOL-dWellOiledMachine-79 TOOL-dWellOiledMachine-80 TOOL-dWellOiledMachine-81 TOOL-dWellOiledMachine-82 TOOL-dWellOiledMachine-83 TOOL-dWellOiledMachine-84 TOOL-dWellOiledMachine-85 TOOL-dWellOiledMachine-86 TOOL-dWellOiledMachine-87 TOOL-dWellOiledMachine-88 TOOL-dWellOiledMachine-89 TOOL-dWellOiledMachine-90 TOOL-dWellOiledMachine-91 TOOL-dWellOiledMachine-92 TOOL-dWellOiledMachine-93 TOOL-dWellOiledMachine-94 TOOL-dWellOiledMachine-95 TOOL-dWellOiledMachine-96 TOOL-dWellOiledMachine-97 TOOL-dWellOiledMachine-98 TOOL-dWellOiledMachine-99 TOOL-dWellOiledMachine-100 TOOL-dWellOiledMachine-101 TOOL-dWellOiledMachine-102 TOOL-dWellOiledMachine-103 TOOL-dWellOiledMachine-104 TOOL-dWellOiledMachine-105 TOOL-dWellOiledMachine-106 TOOL-dWellOiledMachine-107 TOOL-dWellOiledMachine-108 TOOL-dWellOiledMachine-109 TOOL-dWellOiledMachine-110 TOOL-dWellOiledMachine-111 TOOL-dWellOiledMachine-112 TOOL-dWellOiledMachine-113 TOOL-dWellOiledMachine-114 TOOL-dWellOiledMachine-115 TOOL-dWellOiledMachine-116 TOOL-dWellOiledMachine-117 TOOL-dWellOiledMachine-118 TOOL-dWellOiledMachine-119 TOOL-dWellOiledMachine-120 TOOL-dWellOiledMachine-121 TOOL-dWellOiledMachine-122 TOOL-dWellOiledMachine-123 TOOL-dWellOiledMachine-124 TOOL-dWellOiledMachine-125 TOOL-dWellOiledMachine-126 TOOL-dWellOiledMachine-127 TOOL-dWellOiledMachine-964 TOOL-dWellOiledMachine-965 TOOL-dWellOiledMachine-966 TOOL-dWellOiledMachine-967 TOOL-dWellOiledMachine-968 TOOL-dWellOiledMachine-969 TOOL-dWellOiledMachine-970 TOOL-dWellOiledMachine-971 TOOL-dWellOiledMachine-972 TOOL-dWellOiledMachine-973 TOOL-dWellOiledMachine-974 TOOL-dWellOiledMachine-975 TOOL-dWellOiledMachine-976 TOOL-dWellOiledMachine-977 TOOL-dWellOiledMachine-978 TOOL-dWellOiledMachine-979 TOOL-dWellOiledMachine-980 TOOL-dWellOiledMachine-981 TOOL-dWellOiledMachine-982 TOOL-dWellOiledMachine-984 TOOL-dWellOiledMachine-990 TOOL-dWellOiledMachine-991 TOOL-dWellOiledMachine-992 TOOL-dWellOiledMachine-993 |

<!-- /gen:spec-records -->

## 1. Goal

The shape-run kind holds a review exit's line only: the door takes `--review <path>` alone
(`tools/memory-tree/gov_record.py#run_shape_run`), `Kind` is closed to `diff-review` and `spec-audit`
(`tools/memory-tree/build_records.py#SHAPE_KINDS`), and `check_shape_runs` joins every record to a
review (`tools/memory-tree/shape_run.py#check_shape_runs`). This unit adds the kind's act form, so a
non-review act's row has a record to land in: TOOL-dWellOiledMachine-19 S6 and
TOOL-dWellOiledMachine-30 S5 write it, to ask TOOL-dTotalRecall-105's accept line with
TOOL-dWellOiledMachine-19 §8 F5's `Act` field.

## 2. Scope (IN)

- **S1** — The form's fields, in `tools/memory-tree/build_records.py`. `SHAPE_KINDS` holds
  `diff-review`, `spec-audit` and `act`, and the new `SHAPE_LINE_KINDS` holds the first two, the
  words a `review-shape` line may carry. The kind's entry `KINDS["shape-run"]["required"]` holds the
  four fields both forms carry, `Kind`, `Agents`, `Out-tokens` and `Caused-by`. The new
  `SHAPE_FORM_FIELDS` maps each `Kind` to the rest its form requires: the review kinds to the eleven
  fields `Round` to `Low` that the entry requires at this base, and `act` to `Workflow`, `Shape`,
  `Shape-match` and `Act`. The new `SHAPE_ACT_FIELDS` lists every field an act form may carry, in
  record order: `Kind`, `Workflow`, `Shape`, `Shape-match`, `Variant`, `Effort`, `Rerun`, `Agents`,
  `Efforts`, `Out-tokens`, `Act` and `Caused-by`, so `Variant`, `Effort`, `Rerun` and `Efforts` are
  optional. Observed by AC4, AC5.
- **S2** — One predicate for both ends. `check_shape_run_fields(fields)` returns the refusals of one
  record: a field its `Kind`'s form requires and lacks; on an act form, a field outside
  `SHAPE_ACT_FIELDS`, and a value outside the new `SHAPE_ACT_VALUES` grammar (§4 "The act form").
  `read_shape_run(path, text)` reads a record through `read_record` with that check, and
  `check_typed_record` lists it in its readers, so the door's write-time refusal and the gate are one
  predicate. Observed by AC2, AC3.
- **S3** — The door's act handler, in `tools/memory-tree/gov_record.py`. `run_shape_run` takes
  exactly one of `--review <path>` and `--act <act>`. `--act <act> --build <slug> --unit <anchor unit
  id> --field <Name>=<value>...` runs `write_act_shape_run`, which writes `Kind` `act`, `Act` the act
  id and `Caused-by` the `--unit` value (TOOL-dWellOiledMachine-19 §8 F5), refuses a `--field` naming
  any of those three, orders the fields as `SHAPE_ACT_FIELDS` lists them, and calls
  `build_records.write_new_record` with the act id as the title. A second call with the same
  arguments prints `exists`, the door's content key. The `--field` parse the generic path holds inline
  in `main` moves to `read_field_flags`, which both call. Observed by AC1, AC3.
- **S4** — The act form graded. `shape_run.read_shape_record` reads through
  `build_records.check_shape_run_fields`, and `check_shape_runs` reports a record's malformed fields as
  it does today, then joins only a review form to its review record: an act form has no review line to
  equal. `SHAPE_FIELDS` compiles its `kind` alternatives from `SHAPE_LINE_KINDS`, so a `review-shape`
  line carrying `kind=act` stays refused. Observed by AC1, AC2, AC4.
- **S5** — The fixture plants. `shape_run.PLANTS` gains `act-equal`, `act-shape-absent` and
  `act-door-refused` (§6), and the docstrings of `gov_record.py`, `build_records.py` and
  `shape_run.py` state the act form beside the review form. Observed by AC1, AC2, AC3.
- **S6** — The registry row. The `shape-run` row of `tools/memory-tree/record-kinds.toml` gives
  `schema.fields` the four fields of S1's `required`, the set its `source` names. Observed by AC5.

## 3. Non-goals (OUT)

- `Caused-by` resolution. The door already refuses a cause that is neither a family id nor a record
  key (`tools/memory-tree/record_causes.py#check_cause_target`), and `record_causes.py --check` grades
  causes; `check_shape_runs` does not re-check either.
- The `shape-run` row's owner-sourced `purpose` text and its `check` leg name, which name the review
  form. The purpose is the owner's and the leg name is a gate-manifest key, so neither moves here.
- A `Shape-match`, `Variant`, `Effort` or `Efforts` grammar: TOOL-dWellOiledMachine-19 S4 and S5 and
  TOOL-dWellOiledMachine-30 S4 own what those values say.

### Edges

- **hands-off** `TOOL-dWellOiledMachine-19` — `--act`, the act form's door handler, through which S6's `shape.py row` writes a non-review act's row; this unit builds no caller
- **hands-off** `TOOL-dWellOiledMachine-30` — `--act`, the act form's door handler, through which S5 writes an experiment act's rows, one per variant and level
- **consumes-from** `TOOL-dWellOiledMachine-35` — `ACT_RE`, the act id's one compiled form in `record_causes.py`, by which the act form grades `Act`
- **consumes-from** external — TOOL-dTotalRecall-2's record door `write_new_record` and its content key, and TOOL-dTotalRecall-11's shape-run kind and `check_shape_runs`, which this unit extends with the act form ask TOOL-dTotalRecall-105 names

## 4. Design

### Evidence

- The door's shape-run handler parses `--review` alone and writes the line's fields with `Caused-by`
  the review's stem (`tools/memory-tree/gov_record.py#write_shape_run`, `#run_shape_run`).
- One `required` tuple grades every shape-run record: `read_record` reds each field of
  `KINDS[kind]["required"]` a record lacks, and its `check_fields` argument is where a kind's own
  rules go (`tools/memory-tree/build_records.py#read_record`). The probe kind closes `Verdict` per
  `Kind` that way (`tools/memory-tree/build_records.py#check_probe_fields`).
- The door refuses a render its kind's check refuses, through `check_typed_record`, whose readers
  table names no `shape-run` reader at this base (`tools/memory-tree/build_records.py#check_typed_record`).
- The door's render writes every `schema.fields` entry, an absent one as an empty `- **<Field>:** `
  line, then the caller's other fields in the caller's order
  (`tools/memory-tree/build_records.py#write_new_record`). With the fifteen review fields as the
  schema, an act record would carry eleven empty review lines, and `Intensity` empty is outside its
  closed set.
- `record_kinds.py --check` reds a row whose `fields` and its `source` differ as sets, and grades each
  tracked record for the row's fields in the row's order (`tools/memory-tree/record_kinds.py`,
  docstring "THE GATE").
- `SHAPE_FIELDS` compiles the line's `kind` from `"|".join(build_records.SHAPE_KINDS)`
  (`tools/memory-tree/shape_run.py#SHAPE_FIELDS`). Probed at this base,
  `shape_run.py --parse-line "review-shape kind=act round=1 …"` prints `shape-run: refused · kind`,
  exit 2.
- No shape-run record is tracked: `git ls-files 'memory/builds/*/build/*-shape-run-*.md'` printed
  nothing at this base (PINNED, 2026-12-04).

### The act form

| Field | Required | Value grammar (`SHAPE_ACT_VALUES`) | Written by |
|---|---|---|---|
| `Kind` | yes | `act` | the door |
| `Workflow` | yes | one line | the caller |
| `Shape` | yes | `[0-9a-f]{12}`, TOOL-dWellOiledMachine-19 S1's digest | the caller |
| `Shape-match` | yes | one line | the caller |
| `Variant` | no | one line | the caller |
| `Effort` | no | one line | the caller |
| `Rerun` | no | `\d+` | the caller |
| `Agents` | yes | `\d+`, as the line grammar | the caller |
| `Efforts` | no | one line | the caller |
| `Out-tokens` | yes | `\d+\|unknown`, as the line grammar | the caller |
| `Act` | yes | `record_causes.ACT_RE`, I15's act id (§8 F2) | the door, from `--act` |
| `Caused-by` | yes | the anchor unit id | the door, from `--unit` |

"One line" is the door's existing rule: `write_new_record` refuses a value holding a line break or
opening `**<Word>:**`. The review form keeps its rules: its eleven fields required, and every field
compared with its review's line.

### The call

```text
python tools/memory-tree/gov_record.py new shape-run --act act-0a1b2c3d4e5f \
  --build dWellOiledMachine --unit TOOL-dWellOiledMachine-19 \
  --field Workflow=closing-review --field Shape=3f2a9c01b4de --field Shape-match=yes \
  --field Agents=7 --field Out-tokens=48210
wrote memory/builds/dWellOiledMachine/build/2026-12-05-build-TOOL-dWellOiledMachine-19-shape-run-1.md key 5be0…
```

Illustrative values, not measured.

### Inventory

| Minted | Kind | Lexicon cell |
|---|---|---|
| `SHAPE_LINE_KINDS`, `SHAPE_FORM_FIELDS`, `SHAPE_ACT_FIELDS`, `SHAPE_ACT_VALUES` | constants, `build_records.py` | none |
| `check_shape_run_fields` | function, `build_records.py` | `check`, OK |
| `read_shape_run` | function, `build_records.py` | `read`, OK |
| `write_act_shape_run`, `read_field_flags` | functions, `gov_record.py` | `write`, `read`, OK |
| `--act`, `--build`, `--unit`, `--field` | flags of `gov_record.py new shape-run` | none |
| `act-equal`, `act-shape-absent`, `act-door-refused` | `shape_run.py` fixture plants | none |

### Migration

None. No shape-run record is tracked here (§4 Evidence). A record an adopter's door wrote before
this unit keeps passing: it carries the four core fields in the core's relative order, and its
content key is read back core-first then in file order, the same sequence the new render produces
for the same review line, so a repeat call still prints `exists`.

### Files touched (estimate)

- `tools/memory-tree/build_records.py` — S1, S2
- `tools/memory-tree/gov_record.py` — S3
- `tools/memory-tree/shape_run.py` — S4, S5
- `tools/memory-tree/record-kinds.toml` — S6
- `tools/memory-tree/check-memory-hygiene.test.sh` — the three plants in its shape-run plant table, §7

### Alternatives rejected

- **A second record kind for act rows.** TOOL-dWellOiledMachine-19 §8 F2 chose one kind for one
  metric.
- **`act` added to `SHAPE_KINDS` alone.** The line grammar compiles from that tuple, so a review
  exit's line could say `kind=act` and be joined as a review.
- **The door deriving the fields from the act's named call and reconcile.** That reads the runtime
  kit's state from the memory-tree kit, and a kit imports no sibling kit; the caller,
  TOOL-dWellOiledMachine-19's `shape.py row`, already holds every value.

## 5. Production-readiness checklist

- security — one more input to an existing door: the act form's field set is closed, every value is
  held at the write boundary by the same predicate the gate runs, and `Kind`, `Act` and `Caused-by`
  are the door's to write, never a `--field`.
- perf / scale — one record per call; `check_shape_runs` reads act forms with no review lookup.
- error / empty / loading states — a missing required field, an unknown field or a value outside its
  grammar exits 2 `refused shape-run: <field> …`, nothing written; `--act` and `--review` together, or
  neither, is a usage refusal.
- observability — the door's `wrote`, `exists` and `refused` lines; the check names each malformed
  field by record.
- risks — `Act`'s grammar is TOOL-dWellOiledMachine-35's `record_causes.ACT_RE`, the act id's one
  compiled form (§8 F2), so a change to the act id's shape moves it there and nowhere here.
- testing — the three plants of §6 in the shape-run plant table, and the two probes of AC4 and AC5.
- migration — none, §4 "Migration".
- user docs — N/A — no page under `help/` documents the shape-run kind; the door's usage line in
  `gov_record.py` is its operator reference, and TOOL-dWellOiledMachine-19 S7 documents the act row on
  `help/runtime.md`.

## 6. Acceptance criteria

Each plant runs `python tools/memory-tree/shape_run.py --fixture --plant <case>` in the scratch
repository `build_fixture` seeds, which each act plant seeds so `check_cause_target` resolves the
anchor unit `TOOL-bFix-1`, and drives the door as a subprocess, `gov_record.py new shape-run`, run
from that repository.

- **AC1** — When `--plant act-equal` runs the door with `--act act-0a1b2c3d4e5f --unit TOOL-bFix-1`
  and every required field, it prints `wrote` and a path ending `-shape-run-1.md`, the same call again
  prints `exists`, and the check prints `shape-run: green` with `exit 0`.
  Red when: the check joins the act form to a review and prints `Caused-by TOOL-bFix-1 names no
  tracked`, or the second call writes `-shape-run-2.md`.
- **AC2** — When `--plant act-shape-absent` plants an act form written by `write_record` with no
  `Shape`, the check prints `-shape-run-1.md · Shape is missing` and `exit 1`.
  Red when: the act form passes, as a check grading only the four core fields passes it.
- **AC3** — When `--plant act-door-refused` runs the door three times, with no `Shape`, with
  `--field Rerun=two` and with `--field Round=1`, each prints `refused shape-run:` naming `Shape`,
  `Rerun` and `Round` in turn, and the check then prints `shape-run: unarmed`.
  Red when: any of the three writes a record.
- **AC4** — When `python tools/memory-tree/shape_run.py --parse-line "review-shape kind=act round=1
  intensity=full at=synth raw=3 confirmed=2 refuted=1 unverified=0 blocker=0 high=1 medium=1 low=0
  agents=5 out-tokens=100"` runs, it prints `shape-run: refused · kind` and exits 2.
  Red when: `SHAPE_FIELDS` compiles from `SHAPE_KINDS` and the line parses.
- **AC5** — When `python -c "import sys; sys.path.insert(0, 'tools/memory-tree'); import build_records
  as b; print(b.KINDS['shape-run']['required'], b.SHAPE_KINDS)"` runs, it prints the four core fields
  and the three kinds, and `grep -n 'KINDS.shape-run.required' tools/memory-tree/record-kinds.toml`
  prints a row whose `fields` are those four.
  Red when: the row keeps the fifteen review fields, which `record_kinds.py --check` reds against the
  narrowed source.

## 7. Gates

`memory hygiene` · `lexicon naming predicates` · `tier2-review self-test` · `policy fixtures`

New arm: tools/memory-tree/check-memory-hygiene.test.sh · covers AC1 AC2 AC3 · each act plant staged against a check that joins an act form to a review, a form check that grades no `Shape`, and a door that admits a field outside the act form · its no-git skip count, 24 to 33

## 8. Open questions

- **F1 — How does the one kind's `required` hold two forms?** Options: (a) `required` holds the four
  fields both forms carry, and `SHAPE_FORM_FIELDS` the rest per `Kind`, graded by
  `check_shape_run_fields`, which the door's `check_typed_record` and `check_shape_runs` both call;
  (b) `required` stays the review form's, and `read_record` skips it for a record whose `Kind` is
  `act`. (b) puts one kind's exception in the reader every typed kind shares, and the door's render
  still writes the fifteen schema fields, eleven of them empty on an act form. RESOLVED (agent,
  2026-12-04, delegated): (a), rung 3. Both meet AC1 to AC4; only (a) meets AC5, and it reuses the
  per-`Kind` precedent of `check_probe_fields` that §10 names.
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18 · widens: none · relaxes: none
- **F2 — Is `Act` held to I15's act id shape at the write boundary?** Options: (a) yes,
  `SHAPE_ACT_VALUES` grading `Act` by TOOL-dWellOiledMachine-35's `record_causes.ACT_RE`, by the door
  and the check alike; (b) any one-line value. (b) admits a value no reader can join to an act.
  RESOLVED (agent, 2026-12-04, delegated): (a), rung 3. Neither fails a criterion, gate or non-goal;
  (a) validates once at the write boundary, as the charter's security rule asks, and reads the act id's
  one compiled form, which TOOL-dWellOiledMachine-35 rev-5 moves into the memory-tree kit (its §8 F3).
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18 · widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-12-04 · initial draft, by the brief 2026-12-04-prompt-TOOL-dWellOiledMachine-962-amend-brief.
- rev-2 · 2026-12-04 · §3 Edges · §4 The act form · §5 · §8 F2 · the callers' prose becomes the `hands-off`
  edges to TOOL-dWellOiledMachine-19 and -30, and `Act` is graded by TOOL-dWellOiledMachine-35's
  `record_causes.ACT_RE`, now in the memory-tree kit, with its `consumes-from` edge, in place of a second
  copy of the act id's shape, by the brief 2026-12-04-prompt-TOOL-dWellOiledMachine-19-handoff-brief.

## 10. Reuse audit

The seams extended: the record door's `write_new_record` and its content key; `read_record`'s
`check_fields` argument and `check_typed_record`'s readers table, the per-`Kind` route
`check_probe_fields` already takes; the shape-run handler `run_shape_run`; and
`check_shape_runs` with its fixture plants. The probe `python tools/codebase-map/reuse_lookup.py "a
record kind holding two forms with required fields per form"` ranked `records`, `field`,
`build_records`, `write_record`, `read_records` and `read_record`; `read_record` is the seam S2
extends, and no ranked name grades a form per `Kind` beyond the probe kind's precedent.

Recall terms used: `python tools/memory-recall/query.py "how does the shape-run kind admit a
non-review act's row" --terms "shape-run act form review-shape SHAPE_KINDS required fields
check_shape_runs gov_record door Caused-by Act record-kinds"`
