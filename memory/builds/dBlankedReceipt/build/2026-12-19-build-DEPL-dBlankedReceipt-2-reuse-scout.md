# Reuse scout — DEPL-dBlankedReceipt-2, its return

**Serves:** research DEPL-dBlankedReceipt-2
**Caused-by:** DEPL-dBlankedReceipt-2
**Answers:** memory/builds/dBlankedReceipt/prompts/2026-12-19-prompt-DEPL-dBlankedReceipt-2-7-reuse-scout.md task-sha=45ceeaba221e

The return of the gov-reuse-scout dispatched from
`memory/builds/dBlankedReceipt/prompts/2026-12-19-prompt-DEPL-dBlankedReceipt-2-7-reuse-scout.md`, run
direct/a2c3e41d2b0cce69c. It ran at the close, after the unit was built, so it reports duplicates and
informed no design. Its line citations are pinned and one sentence is reordered; nothing else is changed.

outcome: seam

Both behaviours have existing seams. DEPL-dBlankedReceipt-2 mostly extends them. It repeats key lists in five places and repeats two existing refusals. It adds no second rule resolver.

Paths are relative to the run worktree. "Base" is 09ecc844ee^, the parent of the unit's build commit. I read code and history only; I ran no selfcheck, selftest or gate.

## Rows

- `declaring a table's allowed keys and refusing an undeclared one` · index read whole, then searches for `*_KEYS`/`*_FIELDS` constants, set differences and unknown-key wording over tools/ and skills/; descriptor readers and git history read · `seam` · No general descriptor-wide key table existed at base, so the table and arm 3e are new and extend `selfcheck`. Per-table seams did exist: `upgrade`, `outcome.probe` and `files` are extended by reference. `gate_leg*`, `drive`, `ledger` and `observed_*` are retyped.
- `resolving a kit descriptor rule to its source` · searches for `include`, `root_relative`, `rule_sources`, `tomllib` and `[[files]]` over tools/ and skills/; resolver bodies read · `seam` · The seam is `rule_sources`, with `resolve_rule_pool` for globs. Arm 3e only tests that the `include` key is present and resolves nothing, so it extends the seam.

## Matches

Behaviour 1, allowed keys:

- `tools/govkit/govkit.py#selfcheck` (dossier seam in memory/map/features/govkit.md) — one home for every descriptor and registry assertion — EXTENDS: arm 3e calls `check_descriptor_keys` over `read_descriptors`' answer, beside arm 3b.
- `tools/govkit/upgrade_steps.py#STEP_KEYS` and its refusal in `read_steps` (:949) — allowed keys of `[[upgrade]]`, undeclared ones refused — EXTENDS on the key set, built from the tuple. An unknown `[[upgrade]]` key now has two refusals, but they share one source and cannot disagree on the set.
- `tools/govkit/govkit.py#OUTCOME_PROBE_KEYS` (:4037) — allowed keys of `[[outcome]] probe` — EXTENDS: moved above the table and built from, not retyped.
- `tools/govkit/matrix.py@bc230296:296` — already refuses a shipped `probe` key outside `OUTCOME_PROBE_KEYS`, present at base — REPEATS the check, not the key list: arm 3e now grades the same condition over the same descriptors. Low impact. The spec's section 10 reuse audit does not name it.
- `tools/govkit/govkit.py#FORK_RULE_KEYS` (:4031) — keys a `forked` rule must declare — EXTENDS: referenced in the `files` entry. It is a required-key list, not an allowlist.
- `tools/run-gates/leg_factory.py#read_leg_keys`, `LEG_KEYS` in tools/run-gates/run-gates.test.sh@f010fc0e:424, and the refusal at tools/run-gates/leg_factory.py@718872c3:430 — allowed keys of a gate-leg row — REPEATS. At base the factory already refused a `[gate_leg.gov]` key outside `LEG_KEYS`; DESCRIPTOR_KEYS types the set again.
  - As built by unit 2 the copy was too narrow: `gate_leg` lacked `chunk`, `impure`, `level`, `scope_of` and `signature`.
  - Unit 3 (731f34996c) widened it into `LEG_RENDERED_KEYS`, still a hand-typed copy, and added a selftest join.
  - One part is new: the factory silently drops an unknown key on the base `[[gate_leg]]` row (the `row = {...}` filter in `render_rows`), and arm 3e refuses it.
- `tools/run-gates/leg_factory.py#READ_CLASSES` (:225) and its refusal (:604) — allowed members of a leg's `reads` table, undeclared ones refused, present at base — REPEATS both list and refusal. Unit 2's copy omitted `paths` in both tables, `clock` on the row and `remote` under `gov`. Unit 3 fixed this with `LEG_READ_MEMBERS`, also typed by hand.
- `tools/playbook/render_playbook.py#DRIVE_FIELDS` (:541) — the four `[[drive]]` keys — REPEATS the list; I found no unknown-key refusal there. This is recorded in the unit's deviation 4: govkit does not import the renderer.
- `tools/lib/legacy_ledger.py#LEDGER_FIELDS` (:69) — required `[[ledger]]` keys — REPEATS the list plus optional `verbatim`, also under deviation 4. Its `_check_table` refuses missing fields but never unknown ones, so the refusal is new.
- `tools/govkit/govkit.py#OBSERVED_KEYS` (:6463), derived from `OBSERVED_STATES` — the five `observed_*` keys of `gate_runner_seed` — REPEATS: retyped in the same file, with no import barrier. `OBSERVED_KEYS` is defined below DESCRIPTOR_KEYS, so reuse needs the same move `OUTCOME_PROBE_KEYS` got. Deviation 4 does not cover it. The comment above DESCRIPTOR_KEYS says a table built from a declared tuple takes its keys from it.

Mitigation for the retyped lists: unit 3's `CATALOG_JOINS` in tools/govkit/selftest.py joins LEG_KEYS, KEY_ORDER, READ_CLASSES, DRIVE_FIELDS, LEDGER_FIELDS and OBSERVED_KEYS to DESCRIPTOR_KEYS. It checks one direction only (catalog key missing from the table); by its own docstring, a declared key no catalog holds passes.

Same idiom, different tables, so neither repeated nor extended:

- `tools/govkit/step_gate.py#CLASS_KEYS`, `tools/govkit/docs_leg.py#CLASS_KEYS` and `#USAGE_KEYS`, `tools/govkit/upgrade_steps.py#RETIRED_KEYS` — flat allowlists for non-descriptor files.
- `tools/playbook/overlay_rows.py#check_schema_keys(where, table, allowed)` — the nearest reusable helper: one finding per key outside `allowed`. It is flat, private to the playbook kit, and has wording specific to `class`. It has no nested walk and no reader per key.
- `tools/memory-tree/record_kinds.py#SCHEMA_KEYS`, `tools/memory-tree/gen_build_index.py#FRONT_MATTER_KEYS`, `tools/codebase-map/map_lib.py@7a00bd27:887`, `tools/roles/role-schema.toml` — each grades its own kind. The spec's section 4 considered and rejected the roles schema form.
- No shared "refuse keys outside this set" helper turned up in `tools/lib/`.

Behaviour 2, rule to source:

- `tools/govkit/govkit.py#rule_sources` (:581) — literal source paths of a `[[files]]` rule — EXTENDS: arm 3e refuses a row with no `include` key, which `rule_sources` silently turns into an empty list. It deliberately tests key presence, because `include = []` is legal.
- `tools/govkit/govkit.py#resolve_rule_pool` (:7240) — the same, with `**` expanded, shared by `plan` and `apply` — NOT REPEATED; untouched by the unit.
- `tools/govkit/govkit.py#rule_relpath`, `#destinations_for`, `#rule_destinations` — source to destination — NOT REPEATED.
- `tools/govkit/govkit.py#resolve_prefix_token` and `#derive_tool_root` — used to resolve each cited reader path — EXTENDS by calling them.
- `tools/playbook/check_layers.py#read_descriptors` (:193) — a separate include/`root_relative`/`home` resolver in another kit — a duplicate of `rule_sources`, but not this unit's.
- `tools/govkit/govkit.py#derive_withheld_names` and its copy in `tools/policy/check_policy.py@67d42e06:2053` — include names of `project-owned` rules only — not this unit's work.

**Index:** cb747cf6

seam: tools/govkit/govkit.py

## Evidence

- `house_index.py` was run from the worktree root and read whole; its steps were followed. It lists no reuse entries and no conf listings.
- Base comparison used `git show 09ecc844ee^:` for govkit.py, leg_factory.py, matrix.py, render_playbook.py and legacy_ledger.py. STEP_KEYS dates from 29ccb06524 and `rule_sources` from a4caea91c4, both before this unit.
- The bug-class CLI over tools/govkit/govkit.py returned `two-answers-to-one-question` (a universal class), which fits the retyped lists.
- `tools/codebase-map/reuse_lookup.py`, cited in the spec's section 10, is not in this tree, so I could not re-run that lookup.
- Not covered: the search was by name and wording, so a key check written without those words could be missed.
