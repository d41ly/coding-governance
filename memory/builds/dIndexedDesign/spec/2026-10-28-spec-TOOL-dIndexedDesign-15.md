# TOOL-dIndexedDesign-15 — the planner's `design.streams` item: the planning workflow, its run decision under `design.streams-when`, and the stream plan checked against order, write sets and the overlap record

**Status:** CLOSED · rev-8 · 2026-12-27 · node d · Tier-2 · base 04fefcde · streams tooling · order 15 · advances TOOL-dIndexedDesign-17

**Carries:** cl-dClosedLoop-0397@155d665e whole
**Carries:** node:item.design.streams
**Carries:** node:policy-key.design.streams-when

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-28-build-TOOL-dIndexedDesign-1-agent-ledger.md](../build/2026-10-28-build-TOOL-dIndexedDesign-1-agent-ledger.md) | log | TOOL-dIndexedDesign-1 TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-3 TOOL-dIndexedDesign-4 TOOL-dIndexedDesign-5 TOOL-dIndexedDesign-6 TOOL-dIndexedDesign-7 TOOL-dIndexedDesign-8 TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-10 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-12 TOOL-dIndexedDesign-13 TOOL-dIndexedDesign-14 TOOL-dIndexedDesign-16 TOOL-dIndexedDesign-20 TOOL-dIndexedDesign-31 TOOL-dIndexedDesign-32 TOOL-dIndexedDesign-33 TOOL-dIndexedDesign-34 TOOL-dIndexedDesign-35 TOOL-dIndexedDesign-36 TOOL-dIndexedDesign-37 TOOL-dIndexedDesign-38 TOOL-dIndexedDesign-39 TOOL-dIndexedDesign-40 TOOL-dIndexedDesign-41 TOOL-dIndexedDesign-42 TOOL-dIndexedDesign-43 TOOL-dIndexedDesign-44 TOOL-dIndexedDesign-45 TOOL-dIndexedDesign-46 TOOL-dIndexedDesign-47 TOOL-dIndexedDesign-48 TOOL-dIndexedDesign-49 TOOL-dIndexedDesign-50 TOOL-dIndexedDesign-51 TOOL-dIndexedDesign-52 TOOL-dIndexedDesign-53 |
| [2026-10-28-build-TOOL-dIndexedDesign-1-fix-return.md](../build/2026-10-28-build-TOOL-dIndexedDesign-1-fix-return.md) | research | TOOL-dIndexedDesign-1 TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-3 TOOL-dIndexedDesign-8 TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-12 TOOL-dIndexedDesign-13 TOOL-dIndexedDesign-16 TOOL-dIndexedDesign-20 |
| [2026-10-28-build-TOOL-dIndexedDesign-1-reuse-scout-d.md](../build/2026-10-28-build-TOOL-dIndexedDesign-1-reuse-scout-d.md) | research | TOOL-dIndexedDesign-10 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-1 |
| [2026-10-28-build-TOOL-dIndexedDesign-1-spec-stage-returns.md](../build/2026-10-28-build-TOOL-dIndexedDesign-1-spec-stage-returns.md) | research | TOOL-dIndexedDesign-1 TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-3 TOOL-dIndexedDesign-4 TOOL-dIndexedDesign-5 TOOL-dIndexedDesign-6 TOOL-dIndexedDesign-7 TOOL-dIndexedDesign-8 TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-10 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-12 TOOL-dIndexedDesign-13 TOOL-dIndexedDesign-14 TOOL-dIndexedDesign-16 |
| [2026-12-26-build-TOOL-dIndexedDesign-1-role-metrics.tsv](../build/2026-12-26-build-TOOL-dIndexedDesign-1-role-metrics.tsv) | log | TOOL-dIndexedDesign-1 TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-3 TOOL-dIndexedDesign-4 TOOL-dIndexedDesign-5 TOOL-dIndexedDesign-6 TOOL-dIndexedDesign-7 TOOL-dIndexedDesign-8 TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-10 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-12 TOOL-dIndexedDesign-13 TOOL-dIndexedDesign-14 TOOL-dIndexedDesign-16 TOOL-dIndexedDesign-20 TOOL-dIndexedDesign-31 TOOL-dIndexedDesign-32 TOOL-dIndexedDesign-33 TOOL-dIndexedDesign-34 TOOL-dIndexedDesign-35 TOOL-dIndexedDesign-36 TOOL-dIndexedDesign-37 TOOL-dIndexedDesign-38 TOOL-dIndexedDesign-39 TOOL-dIndexedDesign-40 TOOL-dIndexedDesign-41 TOOL-dIndexedDesign-42 TOOL-dIndexedDesign-43 TOOL-dIndexedDesign-44 TOOL-dIndexedDesign-45 TOOL-dIndexedDesign-46 TOOL-dIndexedDesign-47 TOOL-dIndexedDesign-48 TOOL-dIndexedDesign-49 TOOL-dIndexedDesign-50 TOOL-dIndexedDesign-51 TOOL-dIndexedDesign-52 TOOL-dIndexedDesign-53 |
| [2026-12-26-build-TOOL-dIndexedDesign-15-1-acceptance-ledger.md](../build/2026-12-26-build-TOOL-dIndexedDesign-15-1-acceptance-ledger.md) | log | — |
| [2026-12-26-build-TOOL-dIndexedDesign-15-deviation-594.md](../build/2026-12-26-build-TOOL-dIndexedDesign-15-deviation-594.md) | deviation | — |
| [2026-12-26-build-TOOL-dIndexedDesign-15-deviation-595.md](../build/2026-12-26-build-TOOL-dIndexedDesign-15-deviation-595.md) | deviation | — |
| [2026-12-26-build-TOOL-dIndexedDesign-15-deviation-596.md](../build/2026-12-26-build-TOOL-dIndexedDesign-15-deviation-596.md) | deviation | — |
| [2026-12-26-build-TOOL-dIndexedDesign-15-widen-27.md](../build/2026-12-26-build-TOOL-dIndexedDesign-15-widen-27.md) | widen | — |
| [2026-12-27-build-TOOL-dIndexedDesign-15-deviation-657.md](../build/2026-12-27-build-TOOL-dIndexedDesign-15-deviation-657.md) | deviation | — |
| [2026-12-27-build-TOOL-dIndexedDesign-15-deviation-661.md](../build/2026-12-27-build-TOOL-dIndexedDesign-15-deviation-661.md) | deviation | — |
| [2026-12-27-build-TOOL-dIndexedDesign-15-deviation-712.md](../build/2026-12-27-build-TOOL-dIndexedDesign-15-deviation-712.md) | deviation | — |
| [2026-12-27-build-TOOL-dIndexedDesign-46-reuse-scout.md](../build/2026-12-27-build-TOOL-dIndexedDesign-46-reuse-scout.md) | research | TOOL-dIndexedDesign-46 TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-13 TOOL-dIndexedDesign-16 TOOL-dIndexedDesign-37 |
| [2026-12-28-build-TOOL-dIndexedDesign-1-runlog-5d8f444b.md](../build/2026-12-28-build-TOOL-dIndexedDesign-1-runlog-5d8f444b.md) | log | TOOL-dIndexedDesign-1 TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-3 TOOL-dIndexedDesign-4 TOOL-dIndexedDesign-5 TOOL-dIndexedDesign-6 TOOL-dIndexedDesign-7 TOOL-dIndexedDesign-8 TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-10 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-12 TOOL-dIndexedDesign-13 TOOL-dIndexedDesign-14 TOOL-dIndexedDesign-16 TOOL-dIndexedDesign-20 TOOL-dIndexedDesign-31 TOOL-dIndexedDesign-32 TOOL-dIndexedDesign-33 TOOL-dIndexedDesign-34 TOOL-dIndexedDesign-36 TOOL-dIndexedDesign-37 TOOL-dIndexedDesign-38 TOOL-dIndexedDesign-40 TOOL-dIndexedDesign-41 TOOL-dIndexedDesign-42 TOOL-dIndexedDesign-43 TOOL-dIndexedDesign-45 TOOL-dIndexedDesign-46 TOOL-dIndexedDesign-47 TOOL-dIndexedDesign-48 TOOL-dIndexedDesign-49 TOOL-dIndexedDesign-51 TOOL-dIndexedDesign-52 TOOL-dIndexedDesign-53 |
| [2026-10-28-prompt-TOOL-dIndexedDesign-1-fix-brief.md](../prompts/2026-10-28-prompt-TOOL-dIndexedDesign-1-fix-brief.md) | research | TOOL-dIndexedDesign-1 TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-3 TOOL-dIndexedDesign-8 TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-12 TOOL-dIndexedDesign-13 TOOL-dIndexedDesign-16 TOOL-dIndexedDesign-20 |
| [2026-10-28-prompt-TOOL-dIndexedDesign-1-spec-brief.md](../prompts/2026-10-28-prompt-TOOL-dIndexedDesign-1-spec-brief.md) | research | TOOL-dIndexedDesign-1 TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-3 TOOL-dIndexedDesign-4 TOOL-dIndexedDesign-5 TOOL-dIndexedDesign-6 TOOL-dIndexedDesign-7 TOOL-dIndexedDesign-8 TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-10 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-12 TOOL-dIndexedDesign-13 TOOL-dIndexedDesign-14 TOOL-dIndexedDesign-16 |
| [2026-11-05-prompt-TOOL-dIndexedDesign-1-parents-crosscheck.md](../prompts/2026-11-05-prompt-TOOL-dIndexedDesign-1-parents-crosscheck.md) | research | TOOL-dIndexedDesign-1 TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-3 TOOL-dIndexedDesign-4 TOOL-dIndexedDesign-5 TOOL-dIndexedDesign-7 TOOL-dIndexedDesign-8 TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-10 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-12 TOOL-dIndexedDesign-13 TOOL-dIndexedDesign-14 TOOL-dIndexedDesign-16 TOOL-dIndexedDesign-20 TOOL-dIndexedDesign-31 TOOL-dIndexedDesign-32 TOOL-dIndexedDesign-33 TOOL-dIndexedDesign-34 TOOL-dIndexedDesign-38 TOOL-dIndexedDesign-46 |
| [2026-12-26-prompt-TOOL-dIndexedDesign-15-1-prompt-writer.md](../prompts/2026-12-26-prompt-TOOL-dIndexedDesign-15-1-prompt-writer.md) | log | — |
| [2026-12-26-prompt-TOOL-dIndexedDesign-15-2-spec-writer.md](../prompts/2026-12-26-prompt-TOOL-dIndexedDesign-15-2-spec-writer.md) | log | — |
| [2026-12-26-prompt-TOOL-dIndexedDesign-15-build-brief.md](../prompts/2026-12-26-prompt-TOOL-dIndexedDesign-15-build-brief.md) | research | — |
| [2026-12-26-prompt-TOOL-dIndexedDesign-15-fold.md](../prompts/2026-12-26-prompt-TOOL-dIndexedDesign-15-fold.md) | research | — |
| [2026-10-28-review-TOOL-dIndexedDesign-9-spec-audit-round1.md](../reviews/2026-10-28-review-TOOL-dIndexedDesign-9-spec-audit-round1.md) | spec-audit | TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-12 TOOL-dIndexedDesign-16 TOOL-dIndexedDesign-1 TOOL-dIndexedDesign-7 TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-6 TOOL-dIndexedDesign-8 TOOL-dIndexedDesign-13 TOOL-dIndexedDesign-20 TOOL-dIndexedDesign-5 TOOL-dIndexedDesign-4 TOOL-dIndexedDesign-14 TOOL-dIndexedDesign-10 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-3 |
| [2026-12-27-review-TOOL-dIndexedDesign-1-diff-review-round1.md](../reviews/2026-12-27-review-TOOL-dIndexedDesign-1-diff-review-round1.md) | diff-review | TOOL-dIndexedDesign-1 TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-3 TOOL-dIndexedDesign-4 TOOL-dIndexedDesign-5 TOOL-dIndexedDesign-6 TOOL-dIndexedDesign-7 TOOL-dIndexedDesign-8 TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-10 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-12 TOOL-dIndexedDesign-13 TOOL-dIndexedDesign-14 TOOL-dIndexedDesign-16 TOOL-dIndexedDesign-20 TOOL-dIndexedDesign-31 TOOL-dIndexedDesign-32 TOOL-dIndexedDesign-33 TOOL-dIndexedDesign-34 TOOL-dIndexedDesign-35 TOOL-dIndexedDesign-36 TOOL-dIndexedDesign-37 TOOL-dIndexedDesign-38 TOOL-dIndexedDesign-39 TOOL-dIndexedDesign-40 TOOL-dIndexedDesign-41 TOOL-dIndexedDesign-42 TOOL-dIndexedDesign-43 TOOL-dIndexedDesign-44 TOOL-dIndexedDesign-45 TOOL-dIndexedDesign-46 TOOL-dIndexedDesign-47 TOOL-dIndexedDesign-48 TOOL-dIndexedDesign-49 TOOL-dIndexedDesign-50 TOOL-dIndexedDesign-51 TOOL-dIndexedDesign-52 TOOL-dIndexedDesign-53 |
| [2026-12-27-review-TOOL-dIndexedDesign-1-diff-review-round2.md](../reviews/2026-12-27-review-TOOL-dIndexedDesign-1-diff-review-round2.md) | diff-review | TOOL-dIndexedDesign-1 TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-3 TOOL-dIndexedDesign-4 TOOL-dIndexedDesign-5 TOOL-dIndexedDesign-6 TOOL-dIndexedDesign-7 TOOL-dIndexedDesign-8 TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-10 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-12 TOOL-dIndexedDesign-13 TOOL-dIndexedDesign-14 TOOL-dIndexedDesign-16 TOOL-dIndexedDesign-20 TOOL-dIndexedDesign-31 TOOL-dIndexedDesign-32 TOOL-dIndexedDesign-33 TOOL-dIndexedDesign-34 TOOL-dIndexedDesign-35 TOOL-dIndexedDesign-36 TOOL-dIndexedDesign-37 TOOL-dIndexedDesign-38 TOOL-dIndexedDesign-39 TOOL-dIndexedDesign-40 TOOL-dIndexedDesign-41 TOOL-dIndexedDesign-42 TOOL-dIndexedDesign-43 TOOL-dIndexedDesign-44 TOOL-dIndexedDesign-45 TOOL-dIndexedDesign-46 TOOL-dIndexedDesign-47 TOOL-dIndexedDesign-48 TOOL-dIndexedDesign-49 TOOL-dIndexedDesign-50 TOOL-dIndexedDesign-51 TOOL-dIndexedDesign-52 TOOL-dIndexedDesign-53 |

<!-- /gen:spec-records -->

## 1. Goal

Design's roster orders units, and nothing groups them into streams several node units can take at
once (gap-design-12). The build-order region judges one step's units parallel or not
(`tools/memory-tree/gen_build_index.py#derive_parallel_step`), and TOOL-dTotalRecall-25
registers the stream-plan kind with no writer. This unit builds the planner's `design.streams` item,
which runs after `design.overlaps` as `design.streams-when` says (`opt-in` by default, `always`, `off`):
a planning workflow whose agent, at the planner's effort, groups the roster's units into streams by
their declared order, write sets and the overlap record, writes the plan as the stream-plan kind, and
needs no head (v2:1946-1948). A check reds a plan that pairs two units whose write sets overlap, and
each value of the key is seen on its planted case (the owner's CL-3 and FK-3-3).

## 2. Scope (IN)

- **S1** — The one write-meet helper. `derive_write_meet(a, b)` in `tools/memory-tree/design_lib.py`,
  beside `tools/memory-tree/design_lib.py#check_writes_intersect`: each of the write sets `a` and `b`
  filtered to words of two
  or more non-empty segments, the filter `derive_parallel_step` holds inline today as its nested
  `pathlike`, and the first pair `(p, q)` for which `check_writes_intersect([p],
  [q])` holds, else `None`. `derive_parallel_step` calls it, its verdicts unchanged, so the build-order
  region and the planner hold one overlap rule. Observed by AC8.
- **S2** — The planner module `tools/memory-tree/plan_streams.py`. Its units are the build's specs
  under `memory/builds/<slug>/spec/` read by `tools/memory-tree/gen_build_index.py#parse_spec`, handed
  the family alternation as its second argument, without which a header's backlog verbs refuse to
  parse, those whose status
  is not in `TERMINAL` of `tools/memory-tree/tree_lib.py` and, for `check`, the terminal ones too, each with
  its `id`, `status`, declared `order`,
  `writes`, which is the Files touched words and each `New arm:` line's suite path, None where the spec
  has no Files touched sub-head, and `consumes`. Its overlap rows are the overlap record's (`record.overlap`, shared
  interface I7), taken from the join that writes that record, TOOL-dIndexedDesign-2 S1's
  `derive_design_overlaps(root, files, subjects)` with this build's spec paths as `subjects`, so they
  are the record's rows as they stand and never a second parse of its file. By that join every row
  pairs a unit of this build with a unit of another build. Verbs:
  - `python plan_streams.py when <slug>` prints `run — <why>` and exits 0, or `skip — <why>` and
    exits 1, from `read_design_policy("design.streams-when", root)` (TOOL-dIndexedDesign-16, I3) and
    the build's opt-in signal (S4): `always` runs, `off` skips, `opt-in` runs only where the signal is
    present. A policy refusal or an unknown slug exits 2 naming it.
  - `python plan_streams.py context <slug>` prints the newest overlap record's path, or `overlap
    record: none yet`, then one line per unit, `unit <id> · order <n|none> · writes <word> …`, one
    line per pair of this build's units whose write sets meet, `meets <id> · <id> · <path>`, and one
    line per other build its overlap rows name, `foreign <build> · <n> overlap(s) · <m> unacknowledged`,
    the planning workflow's input.
  - `python plan_streams.py write <slug> --from <file>` reads a `[[stream]]` TOML file in
    TOOL-dTotalRecall-25 S2's schema, runs `check_stream_plan` (TOOL-dTotalRecall-25 S3) and S3's
    arms, and on no finding writes the record (S5) and prints its path; any finding exits 1 naming it,
    and nothing is written.
  - `python plan_streams.py check <slug>` re-derives the build's newest stream-plan record against every
    spec of the build, a terminal unit read as done, and the overlap rows as they stand, the item's witness:
    exit 0, or 1 naming each finding.
  Observed by AC1 to AC5 and AC7.
- **S3** — The plan's arms, `check_stream_pairing(plan, units, pairs)` in `plan_streams.py`, each a
  finding naming the units, their streams and the cause:
  - (a) coverage: every planned unit is a unit of the build exactly once, and every unit is planned. A unit
    `check` reads as done may be planned or not and runs at once with nothing, so its closing reds no plan and
    (b) to (d) pass it by, while a planned unit the build does not hold is still refused;
  - (b) order: within one stream, a unit declared earlier is planned earlier, so the plan keeps the
    declared order and may split one declared step into several;
  - (c) pairing: two units that can run at once, the same stream at the same planned `order` or any
    two streams, whose write sets meet by `derive_write_meet` (§8 F1);
  - the overlap rows, printed after the findings as `foreign overlap — <unit> (<stream>) · <other
    unit> · <path> · acknowledged|unacknowledged`, never a finding: this build's plan cannot sequence
    another build's unit, and `design.overlap` already disposed each row at `design.overlaps`;
  - (d) unknown: a unit with no `### Files touched` sub-head that can run at once with another unit.
  Observed by AC1 to AC4.
- **S4** — The opt-in signal, the build README front-matter key `stream-plan: <date>`, an ISO date, read by
  `when` through `tools/memory-tree/gen_build_index.py#parse_front_matter` and added to that module's
  `FRONT_MATTER_KEYS` as an authored, optional key of type `date` (§8 F2). The `build-readme` row of
  `tools/memory-tree/record-kinds.toml` names that table as its `source`, and its `fields` list, compared
  with it both ways, gains the key in the same commit. Under `opt-in` its presence is "the
  brief or the owner asks"; under `always` and `off` it is not read. Observed by AC5.
- **S5** — The record. `write` writes it through `tools/memory-tree/build_records.py#write_record`, the
  one numbered writer of a typed record, `stream-plan` a member of its `KINDS`: at
  `memory/builds/<slug>/build/<date>-build-<unit id>-stream-plan-<n>.md`,
  `<unit id>` the build's unit with the lowest declared order, ids ordered as `gen_build_index` orders
  them, and `<n>` one past the highest `<n>` in that build's folder. That writer heads the record with an
  H1 and a Serves line naming the one unit, so `plan_streams.py` passes a `place` callback that puts every
  planned id on that line, `**Serves:** stream-plan <every planned id>`, no field, since the kind's row
  declares none and `record_causes.py` grades such a record on its Serves units, one `toml` fence of `[[stream]]`
  tables as its `lines` (TOOL-dTotalRecall-25 §4 "Data model"), and
  `tools/memory-tree/record_kinds.py#check_stream_plan` inside its `check` callback. The `stream-plan`
  row's `writer` cell in
  `tools/memory-tree/record-kinds.toml` moves by hand from `hand` to `plan_streams.py write <slug>
  --from <file>`, whose first word `check_writer_programs` resolves to the tracked module, and
  `record_kinds.py --write` re-renders the kind region; the row's `unarmed` key
  (TOOL-dTotalRecall-42 S3) stays until a build writes the first plan. Observed by AC7.
- **S6** — The planning workflow, `tools/workflows/plan-streams.template.js`, rendered to
  `tools/workflows/plan-streams.js` by `check-protocol-parity.test.sh --render` with the token
  `MEMORY_TREE_DIR`, declared by a `[[files]]` row of `tools/workflows/kit.toml` and a row of the render
  table in `tools/workflows/README.md`. Its prompt is a `gov:harness-prompts` region, as every shipped
  harness holds its own: a section of `tools/playbook/templates/harness-prompt.template.md` over units of
  `tools/workflows/instructions.toml`, rendered into the template and never edited there. Its args are
  `repo`, `slug`, `when`, `roles` keyed `planner`, and optional
  `efforts` keyed `planner`. Before any spawn it refuses a missing `repo`, `slug` or `roles`, naming it (S10), and returns
  `{ skipped: <when> }` with no spawn unless `when` begins `run — `, the line `plan_streams.py when`
  printed. Its one stage, `planner`, spawns one agent labelled `<slug> · streams · planner`, as
  `roles.planner`, `gov-planner` by S10's row, and at `efforts.planner` when
  given, else at that agent type's own level, which `tools/roles/house/policy.toml` resolves to its
  `[effort] default`, `medium`, until the owner names the role
  (`tools/roles/roles_lib.py#resolve_effort`). The
  agent runs `context`, groups the units, writes its plan to a scratch file, runs `write`, and on a
  finding revises and runs `write` again, at most three times; it returns the role's `grouped` outcome
  with `record`, or the findings in its `reason`, and the harness returns `{ record: <path> }` or
  `{ findings: [<line>] }`. The spawn guard admits a declared harness only at its landed blob, so its
  first live run follows the landing that carries it. Observed by AC6.
- **S7** — The item. `item.design.streams` is the row TOOL-dDeclaredLoop-12 S2 transcribes into
  `tools/loop/loop.toml` from flow-steps.md:242: needs `item.design.overlaps`, actor the planner
  through the planning workflow, witness the stream plan re-derived, then `item.design.unit-spec`.
  This unit is that row's body: `when` is the predicate its route from `design.overlaps` reads
  ("where `policy.design.streams-when` holds for the build"), the workflow is its actor, `check` its
  witness, and its `returns` names `record-kind.stream-plan`. The landed row holds the actor
  `role:gov-planner`, the need, the outcomes `grouped` and `probe` and their routes, and no `returns`, so
  the pass adds that one key and names `plan_streams.py check` in the witness's `by`; its other cells
  stay. The kind's `Written by` cell in the registry view follows from the added key. Observed by AC10.
- **S8** — The key's catalogue row. `design.streams-when` in `tools/policy/catalogue.toml`
  gains `summary = "Whether Design's planner runs the planning workflow to group a build's units into
  streams: only where the build asks, on every build, or never."` and `usage = 'design.streams-when =
  "always"'`, its allowed values and default unchanged. The key's one row is deleted by hand from
  `tools/policy/unsummarised-keys.txt`, to the bytes `python tools/policy/policy.py lists --write` would
  leave, and the list is not rendered in this pass: that writer writes nothing while
  `memory/project/legacy-homes.txt` lacks the `TIER2_PATHS` site of `.memory-tree.conf`, as it did at the
  pass, a row an earlier unit left owed and no write adds. `help/reference/policy.md`, the
  catalogue's render, then documents the key, and its row leaves the shrink-only
  `memory/project/docs-undocumented.txt`. S2's `when` is its literal reader, the
  call `tools/policy/check_policy.py#scan_reader_keys` counts. Observed by AC9.
- **S9** — The docs. `tools/memory-tree/README.md` gains a section naming `plan_streams.py`, its four
  verbs, the opt-in key and the record. No kit version line moves in this pass, neither
  `KIT_MEMORY_TREE_VERSION` nor `KIT_LOOP_VERSION`, and neither file that carries one is written: the
  version mint is the lander's, and a bump here would mint one version twice. NOT OBSERVED by a
  criterion: prose, graded by the `memory hygiene` and `kit/dogfood doc parity` legs at the close.
- **S10** — The `plan` entry runs the planning workflow. Today the `plan` entry of
  `tools/roles/workflows.toml` reads `driver = "agent"` and `harness = "none"`. It becomes `driver =
  "workflow"` and `harness = "{prefix}/workflows/plan-streams.js"`, with one `[[workflow.stages]]` row,
  `key = "planner"`, `role = "gov-planner"`, `effort = "medium"`, which R9 of
  `tools/roles/check_roles.py` requires of a row, `receives = []` and `returns = []`, its fan and cap its
  `single` kind's; its `roles`, `kind`, `checklist`, `orientation`, `enforced-by` and `trigger` stay.
  `render_agents.py --write` re-renders `.claude/roles.json`, `check_roles.py --write` the catalogue
  region of `tools/roles/README.md`, and S6's harness throws, naming `roles`,
  on a call without it. This is TOOL-dIndexedDesign-38 S18's change (report id 34), built here, at the
  order of the unit that lands `plan-streams.js`, so the harness is never declared before it exists.
  The build run closes ask TOOL-dIndexedDesign-27 in `memory/builds/dIndexedDesign/BACKLOG.md` when this
  unit lands. Observed by AC11.

## 3. Non-goals (OUT)

- The overlap record, its kind and `design.overlaps`: TOOL-dIndexedDesign-2. This unit reads them.
- The pick that takes a stream, and a head: dWellOiledMachine's, and the head's where one exists.
  Each reads the record; a cross-stream `consumes-from` edge is the pick's to wait on, since check 12
  already holds every edge to an earlier `order`.
- Running the planning workflow from a driver verb: the item's route reads `when`, and until the loop
  runs items the main loop that reaches `design.overlaps` runs `when` and launches the workflow on
  `run`.
- The `plan` entry's keys beside S10's three: `roles`, `kind`, `checklist`, `orientation` and
  `trigger` stay as `tools/roles/workflows.toml` holds them (§8 F3).
- A guard on who writes `stream-plan:`. Opting in costs one agent and writes one record; a guard like
  check 89's for `spec-audit:` is not this clause's.
- Choosing a minimal or balanced stream count: the agent groups, the check refuses only a plan that
  pairs what cannot run at once.

### Edges

- **consumes-from** `TOOL-dIndexedDesign-16` — `read_design_policy`, through which `when` reads `design.streams-when` by its literal key
- **consumes-from** `TOOL-dIndexedDesign-2` — `record.overlap`, the overlap record whose rows, taken from `derive_design_overlaps`, `context` hands the planner and `check` prints beside its findings
- **consumes-from** external — the `stream-plan` row, `tools/memory-tree/record_kinds.py#check_stream_plan` and `tools/memory-tree/build_records.py#write_record`, `FRONT_MATTER_KEYS` in `tools/memory-tree/gen_build_index.py`, the registry's `unarmed` key; the `gov-planner` slot and the `plan` entry of `tools/roles/workflows.toml`; `tools/loop/loop.toml`'s `item.design.streams` row; each landed
- **hands-off** external — dWellOiledMachine's pick and a head read the stream plan; dDeclaredLoop's route evaluator reads `plan_streams.py when` for the route out of `design.overlaps`
- **hands-off** `TOOL-dIndexedDesign-37` — S1's `derive_write_meet` and arm (c), whose filter that unit replaces with `check_meet_path` so root files meet (report id 39, HIGH)
- **hands-off** `TOOL-dIndexedDesign-38` — the round-1 spec audit's minors that land on this spec, report ids 4, 34 and 51, each a scope item of that batch unit

## 4. Design

### Evidence

- `derive_parallel_step` is the one place that judges two units
  parallel: one consuming from the other or a write meet over words of two or more segments, through
  `design_lib.check_writes_intersect`. It judges one step only, never two units at different orders on
  two nodes, which a stream plan makes concurrent.
- `check_stream_plan` (TOOL-dTotalRecall-25 S3) grades a plan's shape alone and has no write-set arm
  (scout D, disagreement 9), so the clause's red is this unit's to build, over the existing rule.
- `streams:` is already a front-matter key, the build's disciplines (this build's README, line 5;
  TOOL-dTotalRecall-4 derives it), so the scout's proposed `streams: plan` signal would overload it.
- The key's row exists, `design.streams-when`, allowed `opt-in`, `always`, `off`, default `opt-in`,
  owner dIndexedDesign (`tools/policy/catalogue.toml`), and is named on
  `tools/policy/unsummarised-keys.txt`.

### Concurrency, which arm (c) grades

| Two units | Can run at once | Why |
|---|---|---|
| one stream, different planned `order` | no | a stream's units run in order on one node unit |
| one stream, same planned `order` | yes | the stream's parallel group (TOOL-dTotalRecall-25 §4) |
| two streams, any orders | yes | streams are taken at once by different node units, and no head orders them (v2:1946-1948) |

### The run decision

| `design.streams-when` | `stream-plan:` absent | `stream-plan:` present |
|---|---|---|
| `off` | skip | skip |
| `opt-in` (default) | skip | run |
| `always` | run | run |

### A plan, and a refused one

```toml
[[stream]]
name = "unattended"
units = [{ id = "TOOL-dIndexedDesign-10", order = 1 }, { id = "TOOL-dIndexedDesign-11", order = 2 }]

[[stream]]
name = "planner"
units = [{ id = "TOOL-dIndexedDesign-15", order = 1 }]
```

Units 10 and 11 both estimate `tools/unattended/check-playbook.sh`, so the plan keeps them in one
stream in their declared order. Moving unit 11 into the second stream reds arm (c):
`pairing — TOOL-dIndexedDesign-10 (unattended) · TOOL-dIndexedDesign-11 (planner) · tools/unattended/check-playbook.sh`.
Units 10 and 11 each estimate `tools/memory-tree/record-kinds.toml`, as unit 15 does, so this plan
reds too, the finding the agent revises against.

### Inventory

| Minted | Kind | Lexicon cell |
|---|---|---|
| `derive_write_meet` | function, `design_lib.py` | `py.function`, asked at the pass |
| `plan_streams.py` | module | none |
| `check_stream_pairing` | function, `plan_streams.py` | `py.function`, asked at the pass |
| `when`, `context`, `write`, `check`, `--fixture` | verbs of `plan_streams.py` | none |
| `plan-streams.template.js`, `plan-streams.js` | workflow harness and its render | none |
| `stream-plan` | README front-matter key | none declared |
| `planner` | `[[workflow.stages]]` key of the `plan` entry, S10 | none |

### Fixture

`python plan_streams.py --fixture --plant <case>` builds a scratch repository under the system temp
directory: a build of four specs with orders and Files touched estimates, a second live build whose
spec meets one of them on a path, and a
committed `.governance/policy.toml` where the case sets the key. Cases: `pair-same-order`,
`pair-cross-stream`, `foreign-row`, `order-reversed`, `unit-missing`, `unit-twice`,
`unit-foreign`, `unknown-writes`, `when-off`, `when-always`, `when-opt-in-asked`, `when-opt-in-silent`,
`write`, `recheck`, `parallel-step`, `harness-skip` and `harness-run`; the two harness cases run
`node` over the rendered `plan-streams.js` with an `agent` stub that records each spawn's label, type,
effort and prompt. No plant is green. `gen_build_index.py --selftest` runs every case.

### Files touched (estimate)

- `tools/memory-tree/design_lib.py`: S1
- `tools/memory-tree/gen_build_index.py`: S1's call, S4's `FRONT_MATTER_KEYS` entry, the selftest arm
- `tools/memory-tree/plan_streams.py`: new, S2, S3, S5 and the fixture
- `tools/memory-tree/record-kinds.toml`: S4's `fields` entry of the `build-readme` row, S5's `writer` cell
- `tools/memory-tree/HYGIENE.template.md`: the kind region, rendered by `record_kinds.py --write`; `memory/HYGIENE.md` its render
- `tools/workflows/plan-streams.template.js`: new, S6
- `tools/workflows/instructions.toml`, `tools/playbook/templates/harness-prompt.template.md`: S6's prompt units and section
- `memory/map/features/unattended.md`: the `workflow-scripts` claim of S6's render
- `tools/workflows/plan-streams.js`: the render of S6, never the edit
- `tools/workflows/check-protocol-parity.test.sh`, `tools/workflows/kit.toml`, `tools/workflows/README.md`: S6's render row
- `tools/loop/loop.toml`: S7's `returns` and witness
- `tools/policy/catalogue.toml`: S8
- `help/reference/policy.md`, `memory/project/docs-undocumented.txt`: the renders of S8
- `tools/policy/unsummarised-keys.txt`: S8's one row, deleted by hand
- `tools/memory-tree/README.md`: S9
- `tools/roles/workflows.toml`: S10's `plan` entry; `.claude/roles.json` and the catalogue region of `tools/roles/README.md` its renders, never the edit
- `tools/runtime/points.toml`, `tools/runtime/shape.py`: the `point.role-harnesses` row a declared harness owes, without which `shape.py --check-rows` reds, and that check's own fixture
- `tools/memory-tree/check-verdict-epoch.sh`: `plan_streams.py` among its `DELEGATES`, whose closure refuses an import it does not list
- `tools/memory-tree/kit.toml`, `tools/govkit/registry.toml`, `tools/gate-legs.json`: the guards of the legs that run the harness cases and grade the template, so each trips on the harness
- `tools/govkit/selftest.py`, `tools/workflows/unattended-build.test.sh`: the template in each suite's planted layout, since the renderer refuses a layout missing one
- `.gitattributes`: the `linguist-generated` mark of S6's render
- `help/policy.md`, `help/roles.md`, `help/runtime.md`: the key, the planner's harness and its role-harness row
- `memory/guides/SESSION-KICKOFF.md`: the kickoff manifest's audit stamp, which `tools/gate-legs.json` moves

### Alternatives rejected

- **Derive streams with no agent**, the connected components of the write-meet graph each a stream.
  The clause names "a planning workflow, its agents at the planner's effort"; a deterministic grouping
  would carry the clause in part, and the check of S3 already makes any agent's plan safe.
- **Extend `check_stream_plan` with the pairing arm.** It is TOOL-dTotalRecall-25's shape check over
  one record and holds no spec reader; the pairing needs the build's specs and their write sets,
  which a kind's validator should not open.
- **Read the opt-in from the planning workflow's arguments alone.** An ask passed at launch leaves no
  trace a later `check`, the pick or an audit can re-read.

## 5. Production-readiness checklist

- security — `write` composes the record from a parsed TOML file and writes one path under the
  build's `build/` folder; `--from` reads one file; the harness spawns one agent with no write grant
  beyond the planner role's.
- perf / scale — one `parse_spec` per unit and one write-meet test per concurrent pair, at most
  n(n-1)/2 for a build of n units.
- error / empty / loading states — a build with no unit refuses `write`; a build no overlap record
  names yet makes `context` print `overlap record: none yet` beside the rows the join derives; a policy
  refusal is exit 2, never a `skip`.
- observability — `when` says why it runs or skips; every finding names both units, both streams and
  the meeting path or record row.
- risks — a stale plan once a spec's write set changes; `check` re-derives it, the item's witness.
- testing — the fixture cases, run by the pass and by `gen_build_index.py --selftest` at the close.
- migration — none: no stream plan exists, and the key's default is unchanged.
- user docs — the catalogue row's `summary` and `usage`, the pages `help/policy.md`, `help/roles.md` and
  `help/runtime.md`, and the memory-tree README (S9).

## 6. Acceptance criteria

- **AC1** — When `python plan_streams.py --fixture --plant pair-same-order` runs, `write` exits 1
  printing `pairing —` with both units, their one stream and the meeting path, and writes no record;
  with no plant `write` exits 0.
  Red when: two units whose write sets overlap pass as one stream's parallel group.
- **AC2** — When `python plan_streams.py --fixture --plant pair-cross-stream` runs, two units at
  different orders in two streams whose estimates name one file make `write` exit 1 printing
  `pairing —` and both stream names.
  Red when: a stream pairing two units whose write sets overlap passes because their orders differ.
- **AC3** — When `--plant foreign-row` runs, where a second live build's spec meets one fixture unit
  on a path, `context` prints one `foreign` line for that build, with its overlaps and the unacknowledged
  ones counted, and `write` and `check` print `foreign overlap —` with that unit's stream and exit 0.
  Red when: the overlap rows are not read, or a row naming another build's unit reds a plan that
  cannot sequence it.
  fixture: `derive_design_overlaps` is TOOL-dIndexedDesign-2's, built earlier in this build run.
- **AC4** — When `--plant order-reversed`, `unit-missing`, `unit-twice`, `unit-foreign` and
  `unknown-writes` run in turn, `write` exits 1 for each, naming `order`, `coverage`, `coverage`,
  `coverage` and `unknown`.
  Red when: a plan reverses a declared order, misses or repeats a unit, or pairs a unit whose write
  set nobody declared.
- **AC5** — When `--plant when-off` (README carrying `stream-plan:`), `when-always` (README silent),
  `when-opt-in-asked` and `when-opt-in-silent` run, `plan_streams.py when` prints `skip —`, `run —`,
  `run —` and `skip —`, exiting 1, 0, 0 and 1; with no `.governance/policy.toml` it reads `opt-in`.
  Red when: `off` runs a planning workflow, `always` skips a build, or `opt-in` runs where nothing asks.
- **AC6** — When `--plant harness-skip` runs `plan-streams.js` under the `agent` stub with `when` set to
  a `skip —` line, it records no spawn and returns `skipped`; `--plant harness-run` with a `run —` line
  and `efforts.planner` `high` records one spawn labelled `streams · planner`, typed `gov-planner`, at
  `high`, its prompt naming `plan_streams.py context`.
  Red when: a skip still spawns the planner, or the stage spawns untyped or at another effort.
- **AC7** — When `--plant write` runs `write` twice over a valid plan, the fixture build gains
  `-stream-plan-1.md` and `-stream-plan-2.md`, each carrying under its H1 `**Serves:** stream-plan` with every
  planned id and holding one fence that `check_stream_plan` passes, and `check` exits 0; `--plant
  recheck` then plants a spec estimate meeting a unit of another stream and `check` exits 1 naming it.
  Red when: the record misses its Serves kind or a unit, a second plan overwrites the first, or a
  stale plan re-derives green.
- **AC8** — When `--plant parallel-step` calls `gen_build_index.derive_parallel_step` over a step whose
  units' estimates meet, one that is disjoint and one with an undeclared write set, it returns `no`,
  `yes` and `unknown`, and `design_lib.derive_write_meet` returns the meeting pair for the first.
  Red when: the extracted helper changes a build-order verdict.
- **AC9** — When `grep -c '^design.streams-when$' tools/policy/unsummarised-keys.txt` runs at the pass
  tip it prints 0, `python tools/policy/policy.py get design.streams-when` prints `opt-in`, and
  `grep -c 'read_design_policy("design.streams-when"' plan_streams.py` prints at least 1.
  Red when: the row keeps no summary, its default moves, or no literal call reads the key.
- **AC10** — When `grep -A12 'tag = "item.design.streams"' loop.toml` runs in the loop kit's
  directory, it prints `item.design.overlaps` among the needs and `record-kind.stream-plan` as the return.
  Red when: the item's row returns no record, its state today, or another than the plan this unit writes.
  fixture: `tools/loop/loop.toml`.
- **AC11** — When `python tools/roles/handoff.py stage-efforts plan` runs at the pass tip, it prints a
  `planner` key, where it exits 1 today naming the missing stage rows; `python tools/roles/check_roles.py` exits 0 over the `plan` entry with driver
  `workflow` and its harness S6's planning workflow; and a stub run of that harness with no `roles`
  throws naming `roles`.
  Red when: the `plan` entry still declares `harness none`, or the harness spawns with no roles.

## 7. Gates

`build-index selftest` · `memory hygiene` · `policy check` · `policy fixtures` · `review-join self-test` · `tier2-review self-test` · `unattended-build self-test` · `verifier fan-out self-test` · `workflow script syntax` · `review-protocol parity (kit vs dogfood)` · `kit/dogfood doc parity` · `lexicon naming predicates` · `spec tokens (a spec's own names resolve)` · `branch-guard self-test` · `spawn-guard self-test` · `roles catalogue` · `roles adopter self-test` · `check-wiring self-test` · `hook destinations self-test` · `govkit selftest` · `answered-calls self-test` · `record-kinds` · `instruction render (one renderer of record)` · `recall floor` · `recall floor arms` · `adopt instructions selftest` · `commit-keys selftest` · `runtime session-binding fixtures` · `runtime workspace fixtures` · `govkit refusal join` · `govkit acceptance matrix` · `measure-legs selftest` · `run-gates canary` · `run-gates gov canary`

New arm: tools/memory-tree/gen_build_index.py · covers AC1 AC2 AC3 AC4 AC5 AC6 AC7 AC8 · the `--selftest` arm running `plan_streams.py --fixture` per case, its failing case staged by arm (c) testing only same-order units · none

## 8. Open questions

- **F1 — What does "a stream pairing two units" mean?** Options: (a) two units of one stream at the
  same `order`, its parallel group; (b) two units in different streams; (c) both, every two units the
  plan lets run at once. RESOLVED (agent, 2026-10-28, delegated): (c), rung 1: the clause groups units
  "into streams that several node units can take at once" and the plan needs no head, so units of two
  streams run at once whatever their orders (v2:1946-1948), and TOOL-dTotalRecall-25 §4 makes one
  stream's same-order units its parallel group; (a) passes a cross-stream overlap and (b) a same-order
  one, each a plan two node units cannot both follow. widens: none · relaxes: none
- **F2 — What is the opt-in signal, "where the brief or the owner asks"?** Options: (a) a build README
  front-matter key `stream-plan: <date>`, the shape `spec-audit:` gives an owner's opt-in; (b)
  `streams: plan`, scout D's proposal; (c) an argument of the planning workflow alone; (d) a per-build
  policy value. RESOLVED (agent, 2026-10-28, delegated): (a), rung 3, the most feature-rich survivor:
  it is read from the tree, so `when`, the pick and an audit agree on it; (b) overloads `streams:`,
  the build's disciplines, which TOOL-dTotalRecall-4 derives; (c) leaves nothing to re-read; (d) has
  no grammar, since `.governance/policy.toml` is repo-wide. The key is the surface the clause itself
  names, so veto 2 does not discard it. widens: none · relaxes: none
- **F3 — The `plan` workflow entry gives the planner `harness none` and driver `agent`
  (TOOL-dBoundRoles-1 S4, its §8 F1), where the clause needs a planning workflow.** Options: (a) an
  ask in dBoundRoles' `BACKLOG.md`; (b) edit that spec; (c) leave the entry stale. RESOLVED (agent,
  2026-10-28, delegated): (a), rung 3: a parent's spec is never edited here. That ask,
  TOOL-dIndexedDesign-27, is withdrawn: dBoundRoles is CLOSED, and this unit changes the entry in
  `tools/roles/workflows.toml` itself as S10, the change TOOL-dIndexedDesign-38 S18 specced, moved to
  the unit that lands its harness. The build run closes that row when this unit lands.
  grants: PLAY-dClosedLoop-3 the `plan` entry's `driver`, `harness` and stages. widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-28 · initial draft, from the packet's Items 15, v2:1289 and :1946-1948, flow-steps.md
  :241-242, scout D's row 15, shared interfaces 8 to 13 and disagreements 3, 6 and 9, and the sources
  read at `4bf0f400d`.
- rev-2 · 2026-10-28 · §3 · the Edges block gains the hands-off bullets mirroring the consumes-from edges of TOOL-dIndexedDesign-37, TOOL-dIndexedDesign-38,
  promoted by the round-1 spec audit of this build; nothing else moved.
- rev-3 · 2026-12-03 · §7 · the leg line gains `branch-guard self-test`, `spawn-guard self-test`, each tripped by a path Files touched already names, as the spec-token checker named it at 7c685cecc, by the brief 2026-12-03-prompt-TOOL-dIndexedDesign-1-spec-tokens-brief; nothing else moved.
- rev-4 · 2026-12-04 · §2 S4, S5, S7, S10 · §3 non-goal, Edges · §4 Inventory, Files touched · §6 AC10, AC11 · §7 · §8 F3 · the landed preconditions re-cite `tools/memory-tree/gen_build_index.py`, `tools/memory-tree/record_kinds.py#check_stream_plan` and `tools/loop/loop.toml` and drop the wait, and F3's ask is withdrawn as S10 changes the `plan` entry of `tools/roles/workflows.toml`, moved from TOOL-dIndexedDesign-38 S18, by the brief 2026-12-04-prompt-TOOL-dIndexedDesign-1-askfold-brief and the record 2026-12-04-build-TOOL-dIndexedDesign-1-askfold, rows 26, 27.
- rev-5 · 2026-12-26 · §1 · §2 S1, S2, S4 to S8, S10 · §3 Edges · §4 Evidence, Files touched · §5 perf · §6 AC7, AC10, AC11 · §7 · §10 · code re-cited by symbol; the record goes through `tools/memory-tree/build_records.py#write_record`, H1 first; the `build-readme` row's `fields` follow `FRONT_MATTER_KEYS`; the harness prompt is rendered from instruction units, and S6 now requires `roles`, as S10 and AC11 already said; the landed item row has no `returns`, so the pass adds it; a stage row owes an `effort`; the leg line gains `hook destinations self-test`, `govkit selftest`, `answered-calls self-test`, `record-kinds`, `instruction render (one renderer of record)`, `recall floor` and `recall floor arms`, by `2026-12-26-prompt-TOOL-dIndexedDesign-1-reground-brief`.
- rev-6 · 2026-12-26 · §2 S8, S9 · §4 Files touched · §5 user docs · §7 · folds `2026-12-26-build-TOOL-dIndexedDesign-15-deviation-594`, `2026-12-26-build-TOOL-dIndexedDesign-15-deviation-595`, `2026-12-26-build-TOOL-dIndexedDesign-15-deviation-596` against the pass commit 6e6bdf3e31: Files touched gains the files that register the harness and the module; no kit version line moves; the unsummarised row is deleted by hand; §7's leg line gains the legs the added files trip, as the spec-token checker names them, by `2026-12-26-prompt-TOOL-dIndexedDesign-15-fold`
- rev-7 · 2026-12-27 · §2 S2, S3 · folds `2026-12-27-build-TOOL-dIndexedDesign-15-deviation-657` against the pass commit 10dfe6bade: `check` reads every unit and takes a terminal one as done, and `context` counts the overlaps of each other build, by `2026-12-27-prompt-TOOL-dIndexedDesign-46-fold`.
- rev-8 · 2026-12-27 · §6 AC3 · folds `2026-12-27-build-TOOL-dIndexedDesign-15-deviation-661` against the pass commit 10dfe6bade: the criterion reads the counted line S2 states, by the main loop's follow-up to the fold `2026-12-27-prompt-TOOL-dIndexedDesign-46-fold`.

## 10. Reuse audit

The seams extended are `tools/memory-tree/gen_build_index.py#derive_parallel_step`, whose
inline segment filter and write test become `design_lib.derive_write_meet` over the one rule
`tools/memory-tree/design_lib.py#check_writes_intersect`, at their second instance; the unit records
`parse_spec` builds, `tools/memory-tree/design_lib.py#read_spec_writes` and
`tools/memory-tree/design_lib.py#read_spec_edges`
included; `parse_front_matter` for the signal; TOOL-dTotalRecall-25's kind and validator, and
`tools/memory-tree/build_records.py#write_record`, for the
record; and the `roles` and `efforts` arguments of `tools/workflows/unattended-build.template.js`
as the shape of the planner stage's typing.
`python tools/codebase-map/reuse_lookup.py "group roster units into streams by order and write sets"`
ranked name stems (`write` in `gotchas.py`, `units` and `roster` in `unattended.test.sh`) and named
`check_writes_intersect` and `read_spec_writes`, both reused; no harness, role or workflow entry plans
streams, so no existing seam fits the planning workflow, and S6 adds it. Scout D's shared interface 12
proposed `streams: plan`,
rejected by §8 F2; its product list named `tools/roles/workflows.toml`, which S10 writes, and
`tools/roles/house/policy.toml`, not written here, since it already resolves `medium` through
`[effort] default`.

Recall terms used: `python tools/memory-recall/query.py "how does a planner group a build's units into parallel streams" --terms "stream-plan planner design.streams design.streams-when derive_parallel_step check_writes_intersect overlap gov-planner order write sets"`
