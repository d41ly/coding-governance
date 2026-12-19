# DEPL-dBlankedReceipt-2 — `govkit selfcheck` refuses a descriptor key its table does not declare, and a `[[files]]` rule that names no source

**Status:** CLOSED · rev-3 · 2026-12-14 · node d · Tier-2 · base 2a194c4b · streams deployer · order 2 · advances TOOL-aScouredKit-18

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-14-build-DEPL-dBlankedReceipt-2-1-acceptance-ledger.md](../build/2026-12-14-build-DEPL-dBlankedReceipt-2-1-acceptance-ledger.md) | log | — |
| [2026-12-14-build-DEPL-dBlankedReceipt-2-deviation-2.md](../build/2026-12-14-build-DEPL-dBlankedReceipt-2-deviation-2.md) | deviation | — |
| [2026-12-14-build-DEPL-dBlankedReceipt-2-deviation-3.md](../build/2026-12-14-build-DEPL-dBlankedReceipt-2-deviation-3.md) | deviation | — |
| [2026-12-14-build-DEPL-dBlankedReceipt-2-deviation-4.md](../build/2026-12-14-build-DEPL-dBlankedReceipt-2-deviation-4.md) | deviation | — |
| [2026-12-14-build-DEPL-dBlankedReceipt-2-deviation-5.md](../build/2026-12-14-build-DEPL-dBlankedReceipt-2-deviation-5.md) | deviation | — |
| [2026-12-14-build-DEPL-dBlankedReceipt-2-deviation-6.md](../build/2026-12-14-build-DEPL-dBlankedReceipt-2-deviation-6.md) | deviation | — |
| [2026-12-14-build-DEPL-dBlankedReceipt-2-widen-2.md](../build/2026-12-14-build-DEPL-dBlankedReceipt-2-widen-2.md) | widen | — |
| [2026-12-19-build-DEPL-dBlankedReceipt-1-agent-ledger.md](../build/2026-12-19-build-DEPL-dBlankedReceipt-1-agent-ledger.md) | log | DEPL-dBlankedReceipt-1 DEPL-dBlankedReceipt-3 DEPL-dBlankedReceipt-4 DEPL-dBlankedReceipt-5 DEPL-dBlankedReceipt-6 |
| [2026-12-19-build-DEPL-dBlankedReceipt-1-runlog-ecf0239f.md](../build/2026-12-19-build-DEPL-dBlankedReceipt-1-runlog-ecf0239f.md) | log | DEPL-dBlankedReceipt-1 DEPL-dBlankedReceipt-3 DEPL-dBlankedReceipt-4 DEPL-dBlankedReceipt-5 DEPL-dBlankedReceipt-6 |
| [2026-12-19-build-DEPL-dBlankedReceipt-2-reuse-scout.md](../build/2026-12-19-build-DEPL-dBlankedReceipt-2-reuse-scout.md) | research | — |
| [2026-12-14-prompt-DEPL-dBlankedReceipt-1-brief.md](../prompts/2026-12-14-prompt-DEPL-dBlankedReceipt-1-brief.md) | research | DEPL-dBlankedReceipt-1 |
| [2026-12-14-prompt-DEPL-dBlankedReceipt-1-spec-brief.md](../prompts/2026-12-14-prompt-DEPL-dBlankedReceipt-1-spec-brief.md) | research | DEPL-dBlankedReceipt-1 |
| [2026-12-14-prompt-DEPL-dBlankedReceipt-2-1-prompt-writer.md](../prompts/2026-12-14-prompt-DEPL-dBlankedReceipt-2-1-prompt-writer.md) | log | — |
| [2026-12-14-prompt-DEPL-dBlankedReceipt-2-2-prompt-writer.md](../prompts/2026-12-14-prompt-DEPL-dBlankedReceipt-2-2-prompt-writer.md) | log | — |
| [2026-12-14-prompt-DEPL-dBlankedReceipt-2-3-spec-writer.md](../prompts/2026-12-14-prompt-DEPL-dBlankedReceipt-2-3-spec-writer.md) | log | — |
| [2026-12-14-prompt-DEPL-dBlankedReceipt-2-4-prompt-writer.md](../prompts/2026-12-14-prompt-DEPL-dBlankedReceipt-2-4-prompt-writer.md) | log | — |
| [2026-12-14-prompt-DEPL-dBlankedReceipt-2-5-spec-writer.md](../prompts/2026-12-14-prompt-DEPL-dBlankedReceipt-2-5-spec-writer.md) | log | — |
| [2026-12-14-prompt-DEPL-dBlankedReceipt-2-fold.md](../prompts/2026-12-14-prompt-DEPL-dBlankedReceipt-2-fold.md) | research | — |
| [2026-12-14-prompt-DEPL-dBlankedReceipt-2-revision-brief.md](../prompts/2026-12-14-prompt-DEPL-dBlankedReceipt-2-revision-brief.md) | research | — |
| [2026-12-19-prompt-DEPL-dBlankedReceipt-2-6-prompt-writer.md](../prompts/2026-12-19-prompt-DEPL-dBlankedReceipt-2-6-prompt-writer.md) | log | — |
| [2026-12-19-prompt-DEPL-dBlankedReceipt-2-7-reuse-scout.md](../prompts/2026-12-19-prompt-DEPL-dBlankedReceipt-2-7-reuse-scout.md) | log | — |
| [2026-12-14-review-DEPL-dBlankedReceipt-2-closing-diff-round1.md](../reviews/2026-12-14-review-DEPL-dBlankedReceipt-2-closing-diff-round1.md) | diff-review | DEPL-dBlankedReceipt-1 |

<!-- /gen:spec-records -->

## 1. Goal

A kit descriptor key that no reader reads is silently ignored: the memory-tree kit's two seed rules
spelled `path =`, govkit read only `include`, and both files shipped as `engine` with nothing to
object. This unit declares, once in govkit, the keys each descriptor table admits and the file that
reads each one, and adds a `selfcheck` arm that refuses an undeclared key and a `[[files]]` rule
with no `include`. It owns the brief's D3, D4 and D5 and its testing criterion T3.

## 2. Scope (IN)

- **S1** — `DESCRIPTOR_KEYS` in `tools/govkit/govkit.py`, beside `ROLE_KINDS`: for every descriptor
  table, every key it admits, each mapped to the file that reads it or to `DOC_ONLY` for a key a
  person reads. Observed by AC1, AC2 and AC8.
- **S2** — `check_descriptor_keys`, which walks every registry descriptor and returns one finding per
  undeclared key, naming the entry, the table and the key. Observed by AC2 and AC3.
- **S3** — The same function refuses a `[[files]]` rule that carries no `include` key, naming the
  entry and the rule's row. An `include = []` rule passes. Observed by AC2 and AC4.
- **S4** — The same function grades each declared reader: the cited file exists under the root and
  spells the key in quotes. A `DOC_ONLY` key is not graded this way. Observed by AC5.
- **S5** — Selfcheck arm 3e calls the function, fails once per finding and notes the counts it
  graded. Observed by AC6.
- **S6** — The dead `[adopt] requires_config_first` key is removed from `tools/unattended/kit.toml`.
  Nothing reads it, and its value is not prose for a person. Observed by AC7.
  **Readers:** by name: `tools/unattended/kit.toml`, the one tracked file that spells it.
  by value: NO VALUE READERS — no tracked tool quotes the key, measured at `2a194c4b`.
- **S7** — The dead `[[files]] delegate` key is removed from
  `tools/govkit/entries/settings-merge.kit.toml`. `apply` decides delegation from `marker_style`
  alone. Observed by AC7.
  **Readers:** by name: `tools/govkit/entries/settings-merge.kit.toml`, the one tracked file that
  spells it. by value: NO VALUE READERS — no tracked tool quotes the key, measured at `2a194c4b`.
- **S8** — The disposition of every other key the arm reds at the base. The top-level `why_two_ids`
  and `[[optional]] fallback` are declared `DOC_ONLY`. The `[[files]] placeholders` key is declared
  with its reader `tools/check-kit-placeholders.py`. Any further key the builder finds is disposed by
  the rule in §4 and recorded in the unit's acceptance ledger. Observed by AC2 and AC7.
- **S9** — The descriptor-authoring paragraph of `WIRE-INTO-PROJECT.md` states that the key sets are
  declared in `DESCRIPTOR_KEYS` and that selfcheck refuses an undeclared key and a rule with no
  `include`. Observed by AC9.
- **S10** — The govkit, settings-merge and unattended kit versions each move one minor step, with
  every carrier of each. Observed by AC10.
- **S11** — A new arm in `tools/govkit/selftest.py`, `check_descriptor_key_arms`, holding the staged
  breaks of AC3, AC4 and AC5 and one planted key named by `selfcheck` in a gov copy. NOT OBSERVED by
  a criterion of this pass: it is a suite arm, declared under §7 and observed RED then GREEN by the
  main loop at the close.

## 3. Non-goals (OUT)

- The memory-tree kit's two rules: unit 1 rewrites them to `include`. This unit's arm only names
  them at the base.
- TOOL-aScouredKit-18's second half, the `UNGUARDED` warning predicated on `dropped and not guards`.
  It is a different mechanism, and the header verb is `advances`, not `closes`, so the ask stays
  open for it.
- Value grading: a key's type, shape or required-ness. The arm grades key names and reader
  citations only. The `kit = "cross-os"` value the ask names is a value, not a key, and stays out.
- `drop_blocks`. It is a key of the target's `deploy.toml`, read at
  `tools/playbook/render_playbook.py@9493ab75:1844`, not a descriptor key, and its documentation in
  `WIRE-INTO-PROJECT.md` is accurate. The ask's complaint that `cmd_intake` offers no answer for it is
  an intake question, out of this build.
- The registry's `[[entry]]` and `[[exempt]]` rows, the target's `deploy.toml`, and the
  `tools/govkit/steps.toml` rows. `upgrade_steps.py` already refuses an unknown step key.
- `tools/govkit/matrix.py`'s own unknown-probe-key rule stays as it is.
- Moving the declaration into a `[kind]` and `[[field]]` schema file. See §4, Alternatives rejected.
- Any write into an adopter repository.

### Edges

- **consumes-from** `DEPL-dBlankedReceipt-1` — the memory-tree kit's two seed rules spelling
  `include`. Without it this arm reds gov's own tree on its first run, naming the two `path` keys.
- **hands-off** external — TOOL-aScouredKit-18's `UNGUARDED` half, and the `drop_blocks` intake
  answer, each left for a later build.
- **hands-off** external — DEPL-dShippedRelease-10, DEFERRED, plans a top-level `kit-schema.toml`.
  If it builds, it takes the top-level set this unit declares rather than spelling a second one.

## 4. Design

### The defect, measured at `2a194c4b`

`selfcheck` reads descriptors through `tools/govkit/govkit.py#read_descriptors`, which is
`load_toml` and path resolution only. Arm 3b grades a rule's `role` against `ROLE_KINDS`, and no arm
grades a key name. A walk over the 30 registry descriptors at the base finds 32 tables and 3520 key
occurrences. Five keys are read by nothing:

| Key | Where | Measured |
|---|---|---|
| top-level `why_two_ids` | `tools/workflows/kit.toml@9848e90e:18` | prose for a person; no tool quotes it |
| `[adopt] requires_config_first` | `tools/unattended/kit.toml@852e460c:197` | `true`; no tool quotes it |
| `[[files]] delegate` | `tools/govkit/entries/settings-merge.kit.toml@1bb2cc3c:25` | `true`; delegation is read from `marker_style == "json-pointer"` in `tools/govkit/govkit.py#_cmd_apply` |
| `[[optional]] fallback` | 13 descriptors | prose for a person; `tools/playbook/check_layers.py` names it only in its docstring and fixtures |
| `[config] owner` | nine descriptors | prose for a person, naming the kit that owns a shared conf file; govkit, `tools/govkit/step_gate.py` and `tools/check-kit-placeholders.py` read only the key lists, `defaults` and `file` |

The brief's crude probe missed `fallback` for the reason it missed `path`: the word is quoted
elsewhere for other tables. The builder found `owner` when it confirmed each reader, and it is
declared `DOC_ONLY` by the disposition rule's rule 2 and recorded in the unit's acceptance ledger.
The nine descriptors are `memory-tree`, `codebase-map`, `memory-recall`, `drift-audit`,
`process-monitor`, `runlog`, `roles`, `unattended` and `lexicon`, PINNED on 2026-12-14 at
`09ecc844e` by a `tomllib` walk over the registry's descriptor paths. The two `[[files]] path` keys at
`tools/memory-tree/kit.toml@9089ba0b:23-31` are unit 1's. Figures PINNED on 2026-12-14 at
`2a194c4b`, by a `tomllib` walk over the registry's descriptor paths.

### Data model

Beside `ROLE_KINDS` and `FORK_RULE_KEYS`, in this order:

```python
#: The reader of a key only a person reads: a reason, a note, a fallback described in prose.
DOC_ONLY = "doc"

#: Every key each descriptor table admits, mapped to the repo file that reads it, spelled through
#: the `{prefix}` token, or to DOC_ONLY. A table is named by its dotted path from the descriptor's
#: top: "" for the top level, "files" for every [[files]] row, "gate_leg.gov.reads" for the table
#: under each [[gate_leg]] row's `gov` table. A table whose keys are the kit's own names declares the
#: single key "*". A key that holds a table or an array of tables is declared in its parent too.
DESCRIPTOR_KEYS: dict[str, dict[str, str]] = {...}
```

One spelling of each key set. Three tables already have a declared tuple, and their entries are
built from it, never retyped:

| Table | Built from |
|---|---|
| `upgrade` | `tools/govkit/upgrade_steps.py#STEP_KEYS`, reader `upgrade_steps.py` |
| `outcome.probe` | `tools/govkit/govkit.py#OUTCOME_PROBE_KEYS`, reader `govkit.py` |
| `files` | its own keys plus `tools/govkit/govkit.py#FORK_RULE_KEYS`, reader `govkit.py` |

Two further tables have a declared tuple in their own reader, which govkit does not import:
`drive` in `tools/playbook/render_playbook.py#DRIVE_FIELDS` and `ledger` in
`tools/lib/legacy_ledger.py#LEDGER_FIELDS`. `DESCRIPTOR_KEYS` is built at import, and importing the
playbook renderer or the gov-internal lib into the deployer to read two tuples would couple its load
to two other kits. So those two tables' keys are spelled in `DESCRIPTOR_KEYS` with those files as
their readers. S4's reader check reds a declared `drive` or `ledger` key its reader stops spelling,
and arm 3e reds a key a descriptor adds that the declaration lacks.

`OUTCOME_PROBE_KEYS` moves up from beside `classify_outcome` to sit above `DESCRIPTOR_KEYS`, with its
comment. Its name does not change, so `classify_outcome` and `tools/govkit/matrix.py` read it as before.

### Inventory of the tables and their keys

The key sets at the base, PINNED 2026-12-14 at `2a194c4b` by the same walk. Unit 1 removes the
`files` key `path`, and S6 and S7 remove `requires_config_first` and `delegate`. A key FORK_RULE_KEYS
adds to `files`, `direction` and `record`, is in no descriptor today and is declared because
`govkit.py` reads it.

| Table | Keys | Reader estimate |
|---|---|---|
| `<top>` | `adopt`, `block`, `check`, `command`, `config`, `contract`, `drive`, `files`, `gate_leg`, `gate_runner_seed`, `generated`, `hole`, `home`, `home_root_relative`, `id`, `kind`, `layer`, `ledger`, `lf_pin`, `marker_carriers`, `optional`, `outcome`, `placeholder`, `regenerate`, `requires`, `requires_if`, `scope`, `selectable`, `sentinel`, `test_runner`, `upgrade`, `verdict_backend`, `version_from`, `why_conditional`, `why_two_ids` | `govkit.py`; `layer` and `optional` in `check_layers.py`; `block`, `drive` and `placeholder` in `render_playbook.py`; `ledger` in `tools/lib/legacy_ledger.py`; `test_runner` in `tools/run-gates/product_tests.py`; `verdict_backend` in `tools/run-gates/verdict_backends.py`; `command` in `tools/loop/factories.py`; `why_two_ids` doc |
| `adopt` | `argv`, `mutates_index`, `requires_config_first`, `via`, `why_no_adopter`, `why_no_regenerate` | `govkit.py`; `why_no_adopter` in `tools/check-kit-placeholders.py` |
| `block` | `legacy`, `name`, `why` | `render_playbook.py` |
| `check` | `argv`, `none` | `govkit.py` |
| `command` | `run`, `verb` | `tools/loop/factories.py`, whose `check_commands` reads every `[[command]]` row |
| `config` | `conditional_keys`, `defaults`, `file`, `optional_keys`, `owner`, `required_keys_gate`, `required_keys_render` | `govkit.py`; `owner` doc |
| `config.defaults` | `*` | `govkit.py` |
| `contract` | `clause`, `id`, `source` | `govkit.py` |
| `contract.clause` | `consumer`, `expect`, `imports`, `probe` | `govkit.py` |
| `drive` | `command`, `role`, `stage`, `when` | `render_playbook.py` |
| `files` | `block_id`, `claims`, `delegate`, `include`, `insert`, `link`, `marker_style`, `note`, `opt_in`, `path`, `placeholders`, `role`, `root_relative`, `scope`, `side_effects`, `to`, `why` | `govkit.py`; `placeholders` in `tools/check-kit-placeholders.py`; `note` and `why` doc |
| `gate_leg` | `argv`, `ceiling`, `doc_reads`, `enforces`, `gov`, `guard`, `history_depth`, `name`, `pack`, `precommit`, `purpose`, `reads`, `red_after_land`, `stage`, `subject`, `tag`, `tests`, `unguarded_why` | `govkit.py` and `tools/run-gates/leg_factory.py` |
| `gate_leg.gov` | `argv`, `ceiling`, `chunk`, `guard`, `precommit`, `reads`, `signature` | `govkit.py` and `leg_factory.py` |
| `gate_leg.gov.reads` | `base`, `clock`, `history` | `govkit.py` and `leg_factory.py` |
| `gate_leg.reads` | `base`, `history`, `remote` | `govkit.py` and `leg_factory.py` |
| `gate_runner_seed` | `command`, `dedupe_key`, `file`, `grammar`, `kind`, `observed_failed`, `observed_held`, `observed_ran`, `observed_reused`, `observed_skipped`, `run_all_env` | `govkit.py` |
| `generated` | `check`, `generator`, `path`, `stage`, `when`, `why`, `write` | `govkit.py` |
| `hole` | `blocks_adopt`, `blocks_gate`, `discharge`, `id`, `kind`, `stands_down`, `why` | `govkit.py` |
| `hole.discharge` | `command` | `govkit.py` |
| `hole.stands_down` | `when_owned`, `why` | `govkit.py` |
| `ledger` | `direction`, `drain`, `fields`, `home`, `key`, `leg`, `population`, `seed`, `verbatim` | `tools/lib/legacy_ledger.py` |
| `lf_pin` | `pattern`, `why` | `govkit.py` |
| `optional` | `fallback`, `part`, `point` | `check_layers.py`; `fallback` doc |
| `outcome` | `code`, `means`, `ok`, `probe` | `govkit.py` |
| `outcome.probe` | `must_exist`, `must_not_exist`, `must_not_resolve` | `govkit.py`, from `OUTCOME_PROBE_KEYS` |
| `placeholder` | `class`, `default`, `key`, `kit`, `legacy`, `probe`, `why` | `render_playbook.py` |
| `regenerate` | `argv`, `check`, `stage`, `writes` | `govkit.py` |
| `requires_if` | `kit`, `when_any_key_set`, `why` | `govkit.py` |
| `test_runner` | `argv`, `detect`, `levels`, `runner` | `tools/run-gates/product_tests.py` |
| `upgrade` | `down`, `id`, `needs-target`, `resume`, `surfaces`, `up`, `witness`, and `reverted` from `STEP_KEYS` | `upgrade_steps.py`, from `STEP_KEYS` |
| `verdict_backend` | `job`, `name`, `off_node`, `owner`, `reader`, `step`, `workflow` | `verdict_backends.py`; `workflow`, `job` and `step` in `tools/run-gates/remote_verdict.py` |
| `version_from` | `file`, `none`, `pattern` | `govkit.py` |

The reader column is an ESTIMATE. The builder confirms each key's reader by reading it, and S4's
liveness check refuses a citation that does not spell the key. `govkit.py` reads no `[[command]]`
row: its command reads are the hole discharge and the gate-runner seed. So `tools/run-gates/regen.py`
is cited by no key, and the distinct readers stay eleven, with `tools/loop/factories.py` in and
`regen.py` out.

### The disposition rule for a key the arm reds

Applied in this order, first match wins, over every key the arm reds on the real tree once
`DESCRIPTOR_KEYS` is written:

1. A tracked tool reads the key from that table: declare it with that file as its reader.
2. Its value is prose a person reads, a reason, a note or a described fallback: declare it
   `DOC_ONLY`.
3. Otherwise remove it from its descriptor, and bump that kit's version (S10's rule).

`why_two_ids` and `fallback` take rule 2. `placeholders` takes rule 1. `requires_config_first` and
`delegate` take rule 3: each is a boolean that looks like an install input and orders nothing.
`apply` runs one phase order for every entry, `tools/govkit/govkit.py#STEPS`, and reads no key that
could change it for one entry. A key past these five is recorded in the unit's acceptance ledger with its
rule: the builder found one, `[config] owner`, which takes rule 2.

### `check_descriptor_keys(root, descs, ungraded=None) -> tuple[list[str], int]`

It returns the findings, in descriptor order, and the number of key occurrences it graded. The
optional `ungraded` list collects the readers it skips, below. It reads
`descs` as `read_descriptors` returns them and walks each descriptor from its top:

- Each key of a table instance is one occurrence, graded against `DESCRIPTOR_KEYS[<table>]`. A
  table declaring `*` admits every key.
- A declared key whose value is a table is walked as `<table>.<key>`. A declared key whose value is
  a non-empty list of tables walks each row as `<table>.<key>`, numbering rows from 0.
- An undeclared key is a finding and its value is not walked, so one typo reports once.
- Each `[[files]]` row without an `include` key is a finding. `tools/govkit/govkit.py#rule_sources`
  reads `include` and `root_relative` only, so such a row names no source, claims nothing, and the
  kit's `**` rule decides its file's role.

The reader check runs once over `DESCRIPTOR_KEYS`, independent of the descriptors. Each reader other
than `DOC_ONLY` is resolved through `resolve_prefix_token` against `derive_tool_root(root)`, read
once, and must spell the key as `"<key>"` or `'<key>'`. The `*` key is not graded. A reader whose
kit is absent from the tree, meaning its first path segment below the tool root does not exist, is
skipped and not graded. When the caller passes `ungraded`, each skipped reader path is appended to it
once. govkit's selftest builds minimal scratch govs that hold govkit and one demo kit and asserts
selfcheck green over them. Grading every reader there would red each one, and copying the readers in
would red selfcheck's surface arm, which refuses a tracked path no entry claims. AC5's missing reader
sits in the govkit kit's directory, which is present, so it is still named. Over gov the list is
empty.

The finding texts, which the criteria grep:

```text
entry '<eid>' table <table>[ row <n>]: undeclared key '<key>' — DESCRIPTOR_KEYS names no reader for it, so nothing reads its value. Declare it with its reader, or remove it
entry '<eid>' table files row <n>: names no source — it carries no `include`, so it claims nothing and the kit's other rules decide its file's role. Spell `include`; an empty list declares a rule with no gov bytes
DESCRIPTOR_KEYS table <table> key '<key>': its reader <path> does not exist
DESCRIPTOR_KEYS table <table> key '<key>': its reader <path> never spells '<key>' in quotes
```

`<table>` prints `<top>` for the top level.

### Selfcheck arm 3e

After arm 3d, `selfcheck` calls `check_descriptor_keys(root, descs, ungraded)` with an empty list,
calls `r.fail` once per finding, and notes `descriptor keys: <n> occurrence(s) graded in <m>
descriptor(s) against <t> declared table(s); <u> reader(s) of a kit absent from this tree not
graded`, followed by `: ` and the skipped paths when `<u>` is not zero. The note is the arm's
liveness: an empty walk prints `0` and never reads as a pass, and a skipped reader is counted and
named, never silently passed. Arm 3b is unchanged.

### What the arm does not check

That a cited reader reads the key from THAT table: the liveness check is a floor, and `path` is
quoted in `govkit.py` for `[[generated]]`, so it could not catch a wrong citation for `[[files]]`
`path`. A value's type or shape, or a key a table requires. A declared key that no descriptor
spells, which is legal ahead of use, as `direction` and `record` are. A reader that reads a key
built at runtime, which must be cited at a file that spells it. A reader whose kit is absent from
the tree, which the note counts and names but does not grade. The registry, `steps.toml` and
`deploy.toml`.

### Writers of descriptor keys

The hook factory, `tools/loop/factories.py#write_hook`, writes `[[files]]` rows spelling `include`,
`role` and `to`, all declared, so it needs no change. UNVERIFIED that no other tool writes a
descriptor key: the builder greps `tools/` for writers of `kit.toml` before closing.

### Rollout

The arm reds gov's own tree until unit 1 lands, so this unit is ordered after it (`order 2`). It
lands red-free once S6, S7 and S8 are applied in the same commit as the arm.

### Inventory

| Minted | Kind | Cell |
|---|---|---|
| `DOC_ONLY`, `DESCRIPTOR_KEYS` | constants in `tools/govkit/govkit.py` | none declared for constants |
| `check_descriptor_keys` | function in `tools/govkit/govkit.py` | `py.function`, answered OK by `tools/lexicon/lexicon.py --suggest` |
| `check_descriptor_key_arms` | function in `tools/govkit/selftest.py` | `py.function`, answered OK by the same |
| arm 3e | a selfcheck arm label | none |

### Alternatives rejected

- **A `[kind]` and `[[field]]` schema file**, the grammar of `tools/roles/role-schema.toml`. Each
  such file has its own reader in its own kit, so govkit would read a roles or loop grammar to grade
  its own descriptors. Its rows are top-level fields with types, while this unit needs nested and
  array tables and a reader per key. DEPL-dShippedRelease-10 plans one for the top level only and is
  DEFERRED. govkit already declares key tuples as constants (`FORK_RULE_KEYS`, `OUTCOME_PROBE_KEYS`),
  and the brief places the declaration beside `ROLE_KINDS`.
- **A key set per reader file, each reader refusing what it does not read.** The keys of one table
  are read by up to three files, `govkit.py`, `leg_factory.py` and `remote_verdict.py` among them,
  so no single reader can say what its table admits.
- **Grading in `read_descriptors`, at every verb.** It would refuse an adopter's `apply` over a
  descriptor gov already shipped. The defect is authored in gov, so `selfcheck` is where it is fixed.
- **Converting `why_two_ids` to a TOML comment.** It edits the workflows kit and bumps its version
  for no reader's benefit, while the brief's rule declares a documenting key as such.

### Files touched (estimate)

- `tools/govkit/govkit.py`: S1 to S5, the move of `OUTCOME_PROBE_KEYS`, and `KIT_GOVKIT_VERSION`
- `tools/govkit/selftest.py`: S11
- `tools/unattended/kit.toml`: S6
- `tools/unattended/unattended.sh`, `tools/unattended/check-unattended.sh`,
  `tools/unattended/check-pass-order.sh`, `tools/unattended/check-brief-recorded.sh` and
  `.claude/skills/unattended/SKILL.md`: the unattended version and its markers
- every other tracked file under the unattended kit carrying its version marker, which
  `tools/check-kit-versions.sh` enumerates: its templates, fixtures and hook scripts
- the five renders of the unattended kit's templates under `memory/guides`: `PLAYBOOK-TEMPLATE.md`,
  `UNATTENDED-ASKS.md`, `UNATTENDED-PROTOCOL.md`, `UNATTENDED-STOPS.md` and `UNATTENDED-VERBS.md`.
  Each carries the `unattended@1.146` marker on its first line and moves to `1.147` with the
  templates, as the last unattended mint moved them, declared in a widened dispatch
- `tools/govkit/entries/settings-merge.kit.toml`: S7
- `tools/settings-merge.py`: `KIT_SETTINGS_MERGE_VERSION`
- `WIRE-INTO-PROJECT.md`: S9
- a descriptor holding any further key S8's rule 3 removes, with its kit's version line

## 5. Production-readiness checklist

- security — no new write path or surface. The arm reads gov's own descriptors and reader files and
  writes nothing.
- perf / scale — one walk over 3520 key occurrences in 30 descriptors and one read of each cited
  reader file:
  11 files, PINNED on 2026-12-14 at `2c8d04dc` as the distinct readers of §4's inventory.
  Milliseconds beside selfcheck's other arms.
- error / empty / loading states — a scalar or a mixed list is a value and is not walked. A reader
  path that does not resolve is a finding. An empty registry is refused earlier by selfcheck itself.
- observability — every finding names the entry, the table, the row where there is one, and the
  key. The note line carries the three counts.
- risks — an existing govkit self-test arm that stages a descriptor with a key or rule this arm
  refuses goes red; the builder adapts it in this pass. The unattended version bump touches every
  carrier `tools/check-kit-versions.sh` enumerates. Unit 1 not landed means the arm reds the tree.
- testing — S11's new arm, and the probes of §6 calling `check_descriptor_keys` directly.
- migration — none. A removed key was read by nothing, so an adopter's next `update` lands a
  descriptor that behaves identically.
- user docs — `WIRE-INTO-PROJECT.md`. No page under `help/` names a `[[files]]` key or a removed key,
  measured by `git grep` at `2a194c4b`, so none changes.

## 6. Acceptance criteria

The commands run from the worktree root at the unit's commit, with these names set. `FIX` is a
short directory under `%TEMP%`, outside the worktree. `K <root>` prints the findings of
`check_descriptor_keys` over `<root>`, then a `graded <n>` line. `W <root>` is an independent walk
printing the key-occurrence count.

```bash
. tools/lib/resolve-python.sh && PY=$(resolve_python)
FIX="$TEMP/dbr2"
git worktree add --detach "$FIX/base" 2a194c4b
K() { "$PY" - "$1" <<'EOF'
import pathlib, sys
sys.path.insert(0, "tools/govkit")
import govkit as g
root = pathlib.Path(sys.argv[1]).resolve()
descs = g.read_descriptors(root, g.load_registry(root), g.Report())
found, graded = g.check_descriptor_keys(root, descs)
print(*found, sep="\n")
print(f"graded {graded}")
EOF
}
W() { "$PY" - "$1" <<'EOF'
import pathlib, sys, tomllib
root = pathlib.Path(sys.argv[1])
reg = tomllib.loads((root / "tools/govkit/registry.toml").read_text(encoding="utf-8"))
def walk(t):
    n = 0
    for v in t.values():
        n += 1
        if isinstance(v, dict):
            n += walk(v)
        elif isinstance(v, list) and v and all(isinstance(x, dict) for x in v):
            n += sum(walk(x) for x in v)
    return n
print(sum(walk(tomllib.loads((root / e["descriptor"].replace("{prefix}", "tools"))
                             .read_text(encoding="utf-8"))) for e in reg["entry"]))
EOF
}
```

- **AC1** — When `K .` runs, it prints no finding, and its `graded` line equals what `W .` prints.
  Red when: a declared table misses a key a descriptor spells, so a finding prints; or the walk skips
  array rows, so `graded` falls short of `W`.
  figure: DERIVED, both counts re-derived at the run.
- **AC2** — When `K "$FIX/base"` runs, its findings include these six and its last line is
  `graded 3520`: undeclared key `path` at `table files row 0` and at `table files row 1` of
  `memory-tree`; `names no source` at the same two rows; undeclared key `requires_config_first` at
  `table adopt` of `unattended`; undeclared key `delegate` at `table files row 1` of
  `settings-merge`. Every other finding names a key this unit's diff removes from a descriptor.
  Red when: `path` is declared for `files` because `[[generated]]` uses it, so the memory-tree rows
  pass; or the arm grades the base silently and prints no finding.
  figure: 3520 PINNED on 2026-12-14 at `2a194c4b` by `W`, and `W "$FIX/base"` re-derives it.
  fixture: the base worktree the setup block adds; the tree holds none today.
- **AC3** — When the probe `P3` below runs, it prints one line per declared table that does not
  declare `*`, each reading `<table> ok`:
  31 lines in all, DERIVED from `DESCRIPTOR_KEYS` at the run, as the figure line below states.
  Red when: the walk stops at the top level, so a nested table such as `gate_leg.gov.reads` prints
  `MISS`; or a table's rows are read as one table, so `files` prints `MISS`.
  figure: 31 is DERIVED from `DESCRIPTOR_KEYS` at the run, and 31 at writing, from 32 tables less
  `config.defaults`.

```bash
"$PY" - <<'EOF'
import copy, pathlib, sys
sys.path.insert(0, "tools/govkit")
import govkit as g
root = pathlib.Path(".").resolve()
descs = g.read_descriptors(root, g.load_registry(root), g.Report())
def first(node, parts):
    if not parts:
        return node
    v = node.get(parts[0])
    for x in v if isinstance(v, list) else [v]:
        if isinstance(x, dict) and (hit := first(x, parts[1:])) is not None:
            return hit
    return None
for table, keys in sorted(g.DESCRIPTOR_KEYS.items()):
    if "*" in keys:
        continue
    parts = table.split(".") if table else []
    eid, d, p = next((e, d, p) for e, (d, p) in sorted(descs.items()) if first(d, parts) is not None)
    d2 = copy.deepcopy(d)
    first(d2, parts)["gaurd"] = 1
    found, _ = g.check_descriptor_keys(root, {eid: (d2, p)})
    want = (f"entry '{eid}'", f"table {table or '<top>'}", "undeclared key 'gaurd'")
    print(table or "<top>", "ok" if len(found) == 1 and all(w in found[0] for w in want) else f"MISS {found}")
EOF
```

- **AC4** — When `P4` runs, a `python -` probe like `P3` that appends `{"role": "seed", "to":
  "x.txt"}` to a deep copy of the `settings-merge` descriptor's `files` list and calls
  `check_descriptor_keys` on that copy alone, it prints exactly one finding, naming
  `entry 'settings-merge' table files row 2: names no source`. The unchanged copy prints none, though
  its row 1 carries `include = []`.
  Red when: the arm reads an empty `include` as no source and refuses the delegated merge rule; or it
  reads `rule_sources`, which is empty for both, instead of the key's presence.
- **AC5** — When `P5` runs, a `python -` probe that sets `g.DESCRIPTOR_KEYS[""]["zz_unread"]` to the
  `{prefix}` spelling of `govkit.py` and `g.DESCRIPTOR_KEYS["adopt"]["argv"]` to the same spelling of
  a file named no-such-reader.py beside it, then calls `check_descriptor_keys` over `.`, it prints two
  findings: one ending `never spells 'zz_unread' in quotes`, one naming `no-such-reader.py` and
  ending `does not exist`. With `zz_unread` set to `g.DOC_ONLY` instead, only the second prints.
  Red when: a reader citation is taken on trust, so neither prints; or a `DOC_ONLY` key is graded as
  a path.
- **AC6** — When `"$PY" -c` parses `tools/govkit/govkit.py` with `ast` and counts the calls to
  `check_descriptor_keys` inside the body of `selfcheck`, it prints `1`, and `grep -n "descriptor
  keys: " tools/govkit/govkit.py` prints the note line.
  Red when: the function exists and no arm calls it, so selfcheck stays green over a planted key.
- **AC7** — When `git grep -n -E "requires_config_first|^delegate" -- 'tools/*.toml' 'tools/**/*.toml'`
  runs, it prints nothing. A `python -` probe printing `DESCRIPTOR_KEYS[""]["why_two_ids"]`,
  `DESCRIPTOR_KEYS["optional"]["fallback"]` and `DESCRIPTOR_KEYS["files"]["placeholders"]` prints
  `doc`, `doc`, and the `{prefix}` spelling of `check-kit-placeholders.py`.
  Red when: a dead key is declared with a reader that does not read it, or one of the five is left
  undecided.
- **AC8** — When a `python -` probe importing `govkit` prints whether
  `set(g.DESCRIPTOR_KEYS["upgrade"]) == set(g.upgrade_steps.STEP_KEYS)`, whether
  `set(g.DESCRIPTOR_KEYS["outcome.probe"]) == set(g.OUTCOME_PROBE_KEYS)` and whether
  `set(g.FORK_RULE_KEYS) <= set(g.DESCRIPTOR_KEYS["files"])`, it prints `True` three times; and
  `git grep -n '"needs-target"' -- tools/govkit/govkit.py` prints nothing.
  Red when: a key set already declared elsewhere is retyped in `DESCRIPTOR_KEYS`, so the step
  grammar's keys gain a second spelling.
- **AC9** — When `grep -n "DESCRIPTOR_KEYS" WIRE-INTO-PROJECT.md` runs, it prints a line of the
  descriptor-authoring paragraph that also names `govkit selfcheck` and `include`; and
  `git grep -n -E "requires_config_first|delegate = " -- WIRE-INTO-PROJECT.md help` prints nothing.
  Red when: the runbook still documents only the `placeholders` rule, so a kit author learns of the
  key sets from a red selfcheck.
- **AC10** — When `git diff <pass base> HEAD` over `tools/govkit/govkit.py`, `tools/settings-merge.py`
  and `tools/unattended/unattended.sh` is grepped for added lines opening `KIT_GOVKIT_VERSION`,
  `KIT_SETTINGS_MERGE_VERSION` or `KIT_UNATTENDED_VERSION`, it prints three lines; and
  `git grep -n "gov:kit unattended@1.146" -- tools .claude` prints nothing.
  Red when: a kit's descriptor moves and its version does not, or one marker carrier keeps the old
  value.
  figure: 1.146 PINNED, the unattended version at `2a194c4b`. `<pass base>` is the commit the pass
  started from.

## 7. Gates

The close runs the plain bar once, after the last unit is terminal. No pass runs it, and no pass runs
a self-test suite: each criterion above is a probe of this unit's own code.

`memory hygiene` · `spec tokens (a spec's own names resolve)` · `lexicon naming predicates` · `govkit selfcheck` · `govkit selftest` · `kit epoch (shipped bytes move, the version moves)` · `kit version markers` · `govkit acceptance matrix` · `govkit refusal join` · `govkit runbook parity` · `policy fixtures` · `settings-merge selftest` · `recall floor arms` · `driver populations (verbs rowed, free-text verbs driven, conf keys defaulted)` · `scratch-guard self-test` · `tier2-review self-test` · `check-wiring self-test`

`govkit selfcheck` runs arm 3e over the repository and is green only with unit 1 landed.
`kit epoch` and `kit version markers` grade S10. `govkit runbook parity` reads `WIRE-INTO-PROJECT.md`.
`govkit selftest` holds S11 and is a slow suite: its run is owed and warned at the close, and starts
only on the owner's typed opt-in. The last five legs on the line are owed because their guards
name `tools/govkit/govkit.py`, `tools/unattended/unattended.sh` or `.claude/skills/unattended/SKILL.md`,
which this unit edits for its version moves; each self-test among them runs outside any pass.

New arm: tools/govkit/selftest.py · covers AC3 AC4 AC5 · check_descriptor_key_arms stages a planted gaurd key in every declared table, a files row with no include, and a declared key whose reader never spells it, each named by check_descriptor_keys and absent once restored; then a gaurd key written into a gov copy's unattended adopt table is named by selfcheck itself, and the copy is green once restored; red with arm 3e's call removed from selfcheck · none

The main loop observes the arm RED by a direct check: the function's call removed from `selfcheck`
in a scratch copy, the staged key then passes, and GREEN with the call restored.

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-14 · initial draft from the shared spec brief
  `2026-12-14-prompt-DEPL-dBlankedReceipt-1-spec-brief`, unit 2, grounded at `2a194c4b`. The header
  verb is `advances`, not the brief's `closes`, because TOOL-aScouredKit-18's `UNGUARDED` half is out
  of this build and `closes` would resolve the whole ask. `[[optional]] fallback` is added to the
  brief's candidates: the per-table measurement found it read by nothing.
- rev-2 · 2026-12-14 · revision brief `2026-12-14-prompt-DEPL-dBlankedReceipt-2-revision-brief`: the
  `writing practice` leg's two unpinned facts pinned on their own lines after re-measuring at `2c8d04dc`. The
  §5 reader-file estimate is corrected from about 20 to 11, the distinct readers in §4's inventory. AC3's
  `<table> ok` count is unchanged at 31: the walk still finds 32 tables. No design text changed.
- rev-3 · 2026-12-14 · §4 The defect, measured · folds
  `2026-12-14-build-DEPL-dBlankedReceipt-2-deviation-2` (additive): a fifth key read by nothing,
  `[config] owner`, spelled by nine descriptors, is declared `DOC_ONLY` by rule 2 and recorded in the
  acceptance ledger; the inventory's `config` row and the disposition paragraph name it too.
- rev-3 · 2026-12-14 · §4 Inventory of the tables and their keys · folds
  `2026-12-14-build-DEPL-dBlankedReceipt-2-deviation-3` (editorial): `command`, `run` and `verb` cite
  `tools/loop/factories.py`; `generated` and `regenerate` cite `govkit.py` alone, so `regen.py`
  leaves the reader set and §5's distinct-reader count stays eleven.
- rev-3 · 2026-12-14 · §4 Data model · folds `2026-12-14-build-DEPL-dBlankedReceipt-2-deviation-4`
  (editorial): `drive` and `ledger`, whose keys `DRIVE_FIELDS` and `LEDGER_FIELDS` also declare, are
  spelled in `DESCRIPTOR_KEYS` and graded against those readers by S4, not imported.
- rev-3 · 2026-12-14 · §4 check_descriptor_keys · folds
  `2026-12-14-build-DEPL-dBlankedReceipt-2-deviation-5` (loosening): a reader whose kit is absent
  from the tree is skipped and collected in an optional `ungraded` list; arm 3e's note counts and
  names those readers, and "What the arm does not check" lists them.
- rev-3 · 2026-12-14 · §4 Files touched · folds `2026-12-14-build-DEPL-dBlankedReceipt-2-deviation-6`
  (editorial): the five unattended renders under `memory/guides` move their version marker with the
  kit's templates. No status, criterion label or criterion number moves in rev-3.

## 10. Reuse audit

The seams extended, each read at the base: `tools/govkit/govkit.py#selfcheck`, whose arm 3b grades a
rule's `role` against `ROLE_KINDS` and whose arms take this arm as 3e;
`tools/govkit/govkit.py#read_descriptors`, the one descriptor reader every verb shares;
`tools/govkit/govkit.py#FORK_RULE_KEYS` and `tools/govkit/govkit.py#OUTCOME_PROBE_KEYS`, the declared
key tuples the declaration builds on; `tools/govkit/upgrade_steps.py#STEP_KEYS`, whose reader already
refuses an unknown step key, now the source of the `upgrade` set;
`tools/govkit/govkit.py#resolve_prefix_token` and `tools/govkit/govkit.py#derive_tool_root` for the
reader paths; and `tools/govkit/selftest.py#check_halved_install_arms`, the staged-break pattern the
new arm follows. `python tools/codebase-map/reuse_lookup.py "refuse a descriptor key its table does
not declare"` ranked name-stem helpers (`key`, `parse_key`, `read_conf_key`) and
`read_descriptors`, which this unit reads and does not change; none declares descriptor keys. The
recall probe returned TOOL-aScouredKit-18, the ask this unit advances, and DEPL-dShippedRelease-10,
whose DEFERRED `kit-schema.toml` is the alternative rejected in §4. TOOL-dWellOiledMachine-36 had
asked a builder to confirm govkit's descriptor reader admits a new key: no such reader existed, which
is this unit's defect.

Recall terms used: `python tools/memory-recall/query.py "which earlier unit declared the keys a descriptor table admits, or refused an unknown key in a kit descriptor" --terms "descriptor key allowlist selfcheck ROLE_KINDS unknown key refused files rule include dead declaration"`
