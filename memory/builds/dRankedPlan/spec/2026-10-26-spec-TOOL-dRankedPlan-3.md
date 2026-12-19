# TOOL-dRankedPlan-3 — triage as `plan.triage` says: declared rules, the planner judging the rest

**Status:** DEFERRED · rev-6 · 2026-11-05 · node a · Tier-2 · base 0689e7fa · streams tooling · order 10 · advances TOOL-dRankedPlan-17

**Carries:** cl-dClosedLoop-0371@3ec4f25f whole
**Carries:** node:policy-key.plan.triage
**Carries:** node:item.plan.triage-rule
**Carries:** node:item.plan.triage-judge
**Carries:** node:record-kind.triage
**Carries:** node:record-kind.dupes

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-26-build-TOOL-dRankedPlan-1-reuse-scout-b.md](../build/2026-10-26-build-TOOL-dRankedPlan-1-reuse-scout-b.md) | research | TOOL-dRankedPlan-1 TOOL-dRankedPlan-2 TOOL-dRankedPlan-4 TOOL-dRankedPlan-5 TOOL-dRankedPlan-6 TOOL-dRankedPlan-9 TOOL-dRankedPlan-10 TOOL-dRankedPlan-15 |
| [2026-10-26-build-TOOL-dRankedPlan-1-spec-stage-returns.md](../build/2026-10-26-build-TOOL-dRankedPlan-1-spec-stage-returns.md) | research | TOOL-dRankedPlan-1 TOOL-dRankedPlan-2 TOOL-dRankedPlan-4 TOOL-dRankedPlan-5 TOOL-dRankedPlan-6 TOOL-dRankedPlan-7 TOOL-dRankedPlan-8 TOOL-dRankedPlan-9 TOOL-dRankedPlan-10 TOOL-dRankedPlan-11 TOOL-dRankedPlan-12 TOOL-dRankedPlan-13 TOOL-dRankedPlan-14 TOOL-dRankedPlan-15 TOOL-dRankedPlan-16 |
| [2026-10-28-build-TOOL-dRankedPlan-1-agent-ledger.md](../build/2026-10-28-build-TOOL-dRankedPlan-1-agent-ledger.md) | log | TOOL-dRankedPlan-1 TOOL-dRankedPlan-2 TOOL-dRankedPlan-4 TOOL-dRankedPlan-5 TOOL-dRankedPlan-6 TOOL-dRankedPlan-7 TOOL-dRankedPlan-8 TOOL-dRankedPlan-9 TOOL-dRankedPlan-10 TOOL-dRankedPlan-11 TOOL-dRankedPlan-12 TOOL-dRankedPlan-13 TOOL-dRankedPlan-14 TOOL-dRankedPlan-15 TOOL-dRankedPlan-16 TOOL-dRankedPlan-19 TOOL-dRankedPlan-20 TOOL-dRankedPlan-21 TOOL-dRankedPlan-22 TOOL-dRankedPlan-23 TOOL-dRankedPlan-24 TOOL-dRankedPlan-25 TOOL-dRankedPlan-26 TOOL-dRankedPlan-27 TOOL-dRankedPlan-28 TOOL-dRankedPlan-29 TOOL-dRankedPlan-30 TOOL-dRankedPlan-31 TOOL-dRankedPlan-32 TOOL-dRankedPlan-33 TOOL-dRankedPlan-34 TOOL-dRankedPlan-35 TOOL-dRankedPlan-36 TOOL-dRankedPlan-37 TOOL-dRankedPlan-38 TOOL-dRankedPlan-39 TOOL-dRankedPlan-40 TOOL-dRankedPlan-41 TOOL-dRankedPlan-42 TOOL-dRankedPlan-43 TOOL-dRankedPlan-44 TOOL-dRankedPlan-45 TOOL-dRankedPlan-46 TOOL-dRankedPlan-47 TOOL-dRankedPlan-48 TOOL-dRankedPlan-49 TOOL-dRankedPlan-50 TOOL-dRankedPlan-51 TOOL-dRankedPlan-52 TOOL-dRankedPlan-53 TOOL-dRankedPlan-54 TOOL-dRankedPlan-55 TOOL-dRankedPlan-56 TOOL-dRankedPlan-57 TOOL-dRankedPlan-58 TOOL-dRankedPlan-59 TOOL-dRankedPlan-60 TOOL-dRankedPlan-61 TOOL-dRankedPlan-62 TOOL-dRankedPlan-63 TOOL-dRankedPlan-64 TOOL-dRankedPlan-65 TOOL-dRankedPlan-66 TOOL-dRankedPlan-67 TOOL-dRankedPlan-68 TOOL-dRankedPlan-69 TOOL-dRankedPlan-70 TOOL-dRankedPlan-71 TOOL-dRankedPlan-72 TOOL-dRankedPlan-73 TOOL-dRankedPlan-74 TOOL-dRankedPlan-75 TOOL-dRankedPlan-76 TOOL-dRankedPlan-77 TOOL-dRankedPlan-78 TOOL-dRankedPlan-79 TOOL-dRankedPlan-80 TOOL-dRankedPlan-81 TOOL-dRankedPlan-82 TOOL-dRankedPlan-83 |
| [2026-10-28-build-TOOL-dRankedPlan-3-deviation-31.md](../build/2026-10-28-build-TOOL-dRankedPlan-3-deviation-31.md) | deviation | — |
| [2026-11-05-build-TOOL-dRankedPlan-1-crosscheck-returns.md](../build/2026-11-05-build-TOOL-dRankedPlan-1-crosscheck-returns.md) | research | TOOL-dRankedPlan-1 |
| [2026-11-05-build-TOOL-dRankedPlan-1-parents-crosscheck.md](../build/2026-11-05-build-TOOL-dRankedPlan-1-parents-crosscheck.md) | research | TOOL-dRankedPlan-1 |
| [2026-11-05-build-TOOL-dRankedPlan-1-reground-returns.md](../build/2026-11-05-build-TOOL-dRankedPlan-1-reground-returns.md) | research | TOOL-dRankedPlan-1 |
| [2026-11-05-build-TOOL-dRankedPlan-3-deviation-32.md](../build/2026-11-05-build-TOOL-dRankedPlan-3-deviation-32.md) | deviation | — |
| [2026-12-04-build-TOOL-dRankedPlan-3-deviation-833.md](../build/2026-12-04-build-TOOL-dRankedPlan-3-deviation-833.md) | deviation | — |
| [2026-10-26-prompt-TOOL-dRankedPlan-1-spec-brief.md](../prompts/2026-10-26-prompt-TOOL-dRankedPlan-1-spec-brief.md) | research | TOOL-dRankedPlan-1 TOOL-dRankedPlan-2 TOOL-dRankedPlan-4 TOOL-dRankedPlan-5 TOOL-dRankedPlan-6 TOOL-dRankedPlan-7 TOOL-dRankedPlan-8 TOOL-dRankedPlan-9 TOOL-dRankedPlan-10 TOOL-dRankedPlan-11 TOOL-dRankedPlan-12 TOOL-dRankedPlan-13 TOOL-dRankedPlan-14 TOOL-dRankedPlan-15 TOOL-dRankedPlan-16 |
| [2026-10-28-prompt-TOOL-dRankedPlan-1-parents-crosscheck.md](../prompts/2026-10-28-prompt-TOOL-dRankedPlan-1-parents-crosscheck.md) | research | TOOL-dRankedPlan-1 TOOL-dRankedPlan-2 TOOL-dRankedPlan-4 TOOL-dRankedPlan-5 TOOL-dRankedPlan-6 TOOL-dRankedPlan-7 TOOL-dRankedPlan-8 TOOL-dRankedPlan-9 TOOL-dRankedPlan-10 TOOL-dRankedPlan-11 TOOL-dRankedPlan-12 TOOL-dRankedPlan-13 TOOL-dRankedPlan-14 TOOL-dRankedPlan-15 TOOL-dRankedPlan-16 TOOL-dRankedPlan-19 TOOL-dRankedPlan-21 TOOL-dRankedPlan-22 TOOL-dRankedPlan-23 TOOL-dRankedPlan-24 TOOL-dRankedPlan-25 TOOL-dRankedPlan-26 TOOL-dRankedPlan-27 TOOL-dRankedPlan-28 TOOL-dRankedPlan-29 TOOL-dRankedPlan-30 TOOL-dRankedPlan-31 TOOL-dRankedPlan-32 TOOL-dRankedPlan-33 TOOL-dRankedPlan-37 TOOL-dRankedPlan-38 TOOL-dRankedPlan-42 TOOL-dRankedPlan-45 TOOL-dRankedPlan-48 TOOL-dRankedPlan-51 TOOL-dRankedPlan-52 TOOL-dRankedPlan-57 TOOL-dRankedPlan-60 TOOL-dRankedPlan-61 TOOL-dRankedPlan-62 TOOL-dRankedPlan-64 TOOL-dRankedPlan-67 TOOL-dRankedPlan-74 TOOL-dRankedPlan-77 TOOL-dRankedPlan-81 |
| [2026-10-28-prompt-TOOL-dRankedPlan-1-parents-reground.md](../prompts/2026-10-28-prompt-TOOL-dRankedPlan-1-parents-reground.md) | research | TOOL-dRankedPlan-1 TOOL-dRankedPlan-2 TOOL-dRankedPlan-4 TOOL-dRankedPlan-9 TOOL-dRankedPlan-13 TOOL-dRankedPlan-15 TOOL-dRankedPlan-16 TOOL-dRankedPlan-21 TOOL-dRankedPlan-22 TOOL-dRankedPlan-24 TOOL-dRankedPlan-29 TOOL-dRankedPlan-31 TOOL-dRankedPlan-37 TOOL-dRankedPlan-45 |
| [2026-11-05-prompt-TOOL-dRankedPlan-1-parents-crosscheck.md](../prompts/2026-11-05-prompt-TOOL-dRankedPlan-1-parents-crosscheck.md) | research | TOOL-dRankedPlan-1 TOOL-dRankedPlan-2 TOOL-dRankedPlan-6 TOOL-dRankedPlan-10 TOOL-dRankedPlan-16 TOOL-dRankedPlan-33 |
| [2026-11-05-prompt-TOOL-dRankedPlan-1-parents-reground.md](../prompts/2026-11-05-prompt-TOOL-dRankedPlan-1-parents-reground.md) | research | TOOL-dRankedPlan-1 |
| [2026-11-05-prompt-TOOL-dRankedPlan-3-1-spec-reviewer.md](../prompts/2026-11-05-prompt-TOOL-dRankedPlan-3-1-spec-reviewer.md) | journal | — |
| [2026-11-05-prompt-TOOL-dRankedPlan-3-2-spec-writer.md](../prompts/2026-11-05-prompt-TOOL-dRankedPlan-3-2-spec-writer.md) | journal | — |
| [2026-10-26-review-TOOL-dRankedPlan-1-spec-audit.md](../reviews/2026-10-26-review-TOOL-dRankedPlan-1-spec-audit.md) | spec-audit | TOOL-dRankedPlan-16 TOOL-dRankedPlan-1 TOOL-dRankedPlan-9 TOOL-dRankedPlan-10 TOOL-dRankedPlan-2 TOOL-dRankedPlan-14 TOOL-dRankedPlan-13 TOOL-dRankedPlan-11 TOOL-dRankedPlan-12 TOOL-dRankedPlan-4 TOOL-dRankedPlan-5 TOOL-dRankedPlan-15 TOOL-dRankedPlan-6 TOOL-dRankedPlan-8 TOOL-dRankedPlan-7 |

<!-- /gen:spec-records -->

## 1. Goal

Triage is never drained: at base, 434 of the 623 live asks carry no severity and 297 of those sit
DEFERRED onto one owner-triage ask, `TOOL-aMendedFleet-106`, open since 2026-10-05, and no role owns
triage (gap-plan-02; gap-plan-06 adds that most OPEN asks are not ready to build). This unit makes
triage a command that runs as `plan.triage` says: under `rules`, by `plan.triage-rule`'s declared
rules, the planner judging what no rule decides; under `owner-batches`, the same drafts held for the
owner to ratify in batches at an owner breakpoint; under `archive-legacy`, the legacy backlog
archived and only new asks triaged. Every label names the rule that set it, so a wrong rule is found
by its labels (walkthrough:380-383).

## 2. Scope (IN)

- **S1** — The declared rules, I12. `.governance/triage-rules.toml` holds `[[triage-rule]]` rows,
  read by `read_triage_rules(root)` in `tools/memory-tree/triage.py`. Each row carries `id`, a
  bool `enabled`, a `when` table, a `verdict`, a `level` and a `why`, with an optional `accept`; §4
  "The rule grammar" states the closed key sets. A row with an unknown key, an unknown condition, a
  verdict outside the four flow-steps.md:182 names, or no `level` where its verdict keeps the ask
  live is refused, exit 2, naming the row's `id` and the key. An absent file declares no rule.
  Observed by AC1, AC6.
- **S2** — `plan.triage-rule`, the command item `item.plan.triage-rule`. `python
  tools/memory-tree/triage.py pass [--ask <id>…]` reads `plan.triage` once, through `python
  tools/policy/policy.py get plan.triage` (I14), a refused read taking the catalogue default `rules`
  with one `NOTE:` line. It reads every live ask the generator's fold reads (`OPEN`, `BLOCKED`,
  `DEFERRED`) that carries no `SEV` row, or only the asks `--ask` names. For each, the first enabled
  rule in file order whose every condition holds decides it, and the pass renders that ask's rows
  through `tools/memory-tree/backlog.py`'s renderers (§4 "Rows"). An ask no rule decides goes to S3.
  Inside a build, `triage.py pass --build <slug>` triages the build's one input: the ask it was
  selected from, by the rules, or, for an input that is an owner's request rather than an ask,
  `select` under the fixed rule `request`, since that request is the plan's ratification under
  `plan.ratification: request` (FR-1, flow-roles.md:189-199) and no declared rule may refuse it. It
  prints its outcome, one of the four verdicts of §4 "Rows" or `no-rule`. `--dry-run` prints the rows
  and a count per rule and writes nothing. Observed by AC1, AC5, AC8, AC11.
- **S3** — `plan.triage-judge`, the planner's item `item.plan.triage-judge`. `triage.py judge
  --request` prints one JSON object per undecided ask (`id`, `text`, `status`, `ready`, `missing`,
  `filed`); the planner, slot `gov-planner` (I10), returns one JSON object per ask with `id`,
  `verdict`, `level` and `why`. `triage.py judge --return <path>` schema-checks the return before
  anything is written: each `id` is one the request named, each `verdict` one of the four, each
  `level` one of `SEVERITIES` (`tools/memory-tree/backlog.py:84`) where the verdict keeps the ask live.
  A failing return exits 2 naming the object and the field, and writes nothing. A passing one renders
  rows as S2 does, the why naming `judge`. Observed by AC2.
- **S4** — The three values of `plan.triage`, read by S2 and S3 alike (§4 "The three values"). Under
  `rules` the rows are written into each ask's home `BACKLOG.md`. Under `owner-batches` nothing is
  written to a backlog; S5's record holds the batch. Under `archive-legacy` every live ask filed
  before `ASK_CUTOFF` (`.memory-tree.conf:742`) with no `SEV` row is archived by one `WONTDO` row
  whose why names `archive-legacy`, and only asks filed on or after it are triaged by S2 and S3.
  Observed by AC1, AC3, AC4.
- **S5** — The triage record, `record-kind.triage`, I12. Registered by `python
  tools/memory-tree/record_kinds.py new triage` (TOOL-dTotalRecall-1 S9) with the fields `Value`,
  `Rules`, `Asks`, `Rows`, `Judged`, `Batch` and `Ratified`. The command is spelled whole in §4
  "The registration", since `tools/memory-tree/record_kinds.py#add_record_kind` refuses, exit 2, a
  `new` lacking `--home`, `--layer`, `--lifecycle`, `--purpose` or a reader choice. Its `writer` cell
  is `gov_record.py new triage`, the only cell under which the door writes the kind:
  `tools/memory-tree/build_records.py#read_kind_row` refuses any other as another door, and the
  `deviation` row's cell is `gov_record.py new deviation` (TOOL-dTotalRecall-2 S2). No flag sets
  `id-rule` or `schema.source`: the factory writes both from the kind's membership of
  `TYPED_RECORD_KINDS` at the moment `new` runs, so whether `triage` is a member first is §8 F6.
  `triage.py` writes through the door `gov_record.py new triage` (TOOL-dTotalRecall-2 S1), one
  record per pass per home build that the pass decided an ask in. The door refuses a write that
  names no cause, since the `triage` row is no root
  (`tools/memory-tree/build_records.py#write_new_record`), so each call passes `--caused-by`, the
  cause §8 F7 picks; the door writes `Made-by` itself and refuses it as a `--field`. `Rows` is
  `<n> rows · <key>`, the key memory-tree's own
  `tools/memory-tree/build_records.py#derive_content_key`, called as
  `derive_content_key("triage", pairs)` with one `(<position>, <rendered row>)` pair per row, the
  position its 1-based place in render order: the function hashes the kind name and each pair as
  `Key: value`, and takes no list of bare rows. Per home, the record goes through the door before that home's rows
  are appended, by S2 and S3 alike, so a refused home gets neither. The door mints a `<n>` record only
  under the home build's lease or claim and refuses one another session holds, naming the holder
  (TOOL-dTotalRecall-2 §4 "Minting"). On that refusal, exit 2 with `refused triage: <why>` (its §4
  "The command"), the pass prints `triage — <home> held by <holder>`, the holder the one that line
  names, appends no row to that home, and leaves its asks undecided for the next pass. It goes on to
  the next home and exits 0. The pass reads no lease of its own. It tells this refusal from the door's
  others by the authority cause of `check_mint_authority` (TOOL-dTotalRecall-2 §4 "Inventory"), taken
  from `build_records.py` in `triage.py`'s own kit and never retyped. Any other refusal stops the
  pass, exit 2, naming the door's line. Observed by AC3, AC7, AC13.
- **S6** — The batch ratification, the owner breakpoint of `owner-batches`. `triage.py ratify
  <record>` asks `read_plan_ratification` (TOOL-dRankedPlan-9, I6) by running its CLI form `ratify.py
  <home>` as a subprocess argv list, the loop kit found through `backlog.resolve_kit_dir`, since a kit
  imports no sibling kit (PLAY-dOrderedCharter-7 §4; TOOL-dRankedPlan-22 S1), the home being the
  build whose folder holds the record. Exit 0 is a witness, its `ratified —` line read for the value
  and witness. On exit 1 it exits 1, `triage — <home> batch held: <why>`, the predicate's own
  `unratified —` reason, and writes nothing; on exit 2 it exits 2 naming the refusal. With one it
  re-derives the batch's rows at HEAD from the record's `Rules` blob and `Judged` field, refuses with
  exit 1 when their key differs from `Rows` (`triage — batch moved; run pass again`), and otherwise
  writes the rows and a second triage record of the same home with `Batch` `ratified` and `Ratified`
  the value and witness. Observed by AC3.
- **S7** — The dupes record, `record-kind.dupes`. Registered by `python
  tools/memory-tree/record_kinds.py new dupes` with the fields `Input`, `Matched`, `Finding` and
  `Overlap`, its `writer` cell `gov_record.py new dupes` and its other flags as S5's, by §4 "The
  registration", with its cause passed as S5's is. `python tools/loop/plan_items.py dedupe --build <slug> --record` writes one
  through the door, running `gov_record.py new dupes` as a subprocess with the memory-tree kit found
  through the loop kit's inline `resolve_kit_dir` block, since a kit imports no sibling kit
  (PLAY-dOrderedCharter-7 §4), from TOOL-dRankedPlan-2's `check_plan_dupes` finding: `Input` the
  claim's content key, `Matched` `none` or each `<build|ask> <id>` matched, `Finding` `none` or
  `duplicate`, and `Overlap` `unmeasured` until dIndexedDesign's design index lands. Observed by AC7,
  AC12.
- **S8** — The seed rules. This repository's `.governance/triage-rules.toml` ships the four rows of
  §4 "The seed", each conservative: none of them closes an ask. Observed by AC8.
- **S9** — `plan.triage`'s catalogue row in `tools/policy/catalogue.toml` gains its `summary` and
  `usage`, and `python tools/policy/policy.py lists --write` takes it off
  `tools/policy/unsummarised-keys.txt`. Observed by AC9.
- **S10** — The docs: `help/plan.md` (TOOL-dRankedPlan-16 S9) gains a section "Triage" on running the
  pass, the judge exchange, each value of `plan.triage` and the rule grammar; `tools/memory-tree/README.md`
  names `triage.py`. Observed by AC10.
- **S11** — The three items armed, as TOOL-dDeclaredLoop-13 §4 "The stand-ins" says an owning build
  arms its items: `read_plan_item_witness` in `tools/loop/plan_items.py` (TOOL-dRankedPlan-2 S5)
  gains the witness readers of `item.plan.dedupe`, `item.plan.triage-rule` and
  `item.plan.triage-judge` by §4 "The witnesses", and the three `[[stand-in]]` rows naming those items
  are deleted from `tools/loop/loop.toml` in the same pass. The pass re-points the one needle that
  holds a deleted row's value, the `first-record-patch` plant of `tools/loop/claim.py`, which expects
  `item=item.plan.dedupe` with `stand-in=dRankedPlan` on the trailer. The three readers reach
  `derive_position` through the witness-reader contract TOOL-dIndexedDesign-1 S7 builds (§8 F8): the
  pass adds one `WITNESS_READERS` entry per tag, each a thin adapter over `read_plan_item_witness`
  answering the contract's `(held, inputs)`, in the landing that deletes the tag's stand-in row, as
  the contract's `check_witness_readers` requires. This unit edits no `position.py` line.
  **Readers:** by name: `read_stand_ins` in `tools/loop/loop_table.py`, read by
  `check_transition_tables`, by the `move` verb and by `write_transition` in
  `tools/loop/loop_transition.py`, each of which stops answering `stand-in dRankedPlan` for the
  three at this pass · by value: the `first-record-patch` plant of `tools/loop/claim.py`, whose
  needle `stand-in=dRankedPlan` this pass re-points, and the `witnesses` cell of `derive_position`,
  which reads the three through their `WITNESS_READERS` entries.
  Observed by AC12, AC14.

## 3. Non-goals (OUT)

- The planner role and the Plan workflow: TOOL-dRankedPlan-2's. The `item.plan.*` rows themselves:
  TOOL-dDeclaredLoop-12 S2 declares all eleven; this unit adds no row and arms three by S11.
- The dedupe check and what counts as a duplicate: `check_plan_dupes`, TOOL-dRankedPlan-2's. S7
  records its finding.
- Opening a build for a selected ask: `entry.claim` (dPlacedRequest) and `plan.record`. A `select`
  verdict labels the ask and prints it; it opens nothing.
- The ratification predicate and its intake stand-in: TOOL-dRankedPlan-9's, called by S6.
- The backlog grammar, the fold and the view: `tools/memory-tree/backlog.py` is read and its
  renderers called, never changed. No new status verb.
- Running the pass over this repository's real backlog. That is an operational act under the owner's
  value of `plan.triage`, and the shrink-only pin on drift's `backlog_asks_unlabelled` moves when it
  happens, not in this unit.
- Plan Review over a triage result (TOOL-dRankedPlan-6, dCalibratedLens) and the rule lenses of
  walkthrough:354.

### Edges

- **consumes-from** `TOOL-dRankedPlan-9` — `read_plan_ratification`, the witness S6 requires before a held `owner-batches` batch is written
- **consumes-from** `TOOL-dRankedPlan-2` — `gov-planner`, the slot whose return S3 schema-checks as `plan.triage-judge`
- **consumes-from** `TOOL-dRankedPlan-2` — `check_plan_dupes`, the dedupe finding S7 records as the dupes record, and `read_plan_item_witness` in `tools/loop/plan_items.py`, which S11 extends to arm `item.plan.dedupe`, `item.plan.triage-rule` and `item.plan.triage-judge`
- **consumes-from** external — TOOL-dIndexedDesign-1 S7, a parent build under edge E6: the witness-reader contract, `WITNESS_READERS`, `read_item_witness` and `check_witness_readers`, through which `derive_position_into` reads S11's three entries
- **consumes-from** external — dDeclaredLoop: the eleven Plan item rows (TOOL-dDeclaredLoop-12 S2) and the `[[stand-in]]` rule (TOOL-dDeclaredLoop-13 §4, S8) S11 follows
- **consumes-from** external — dTotalRecall, landed: `record_kinds.py new` with its required flags and the door's writer cell `gov_record.py new <kind>` (TOOL-dTotalRecall-1 S9, TOOL-dTotalRecall-2 S2), and `gov_record.py new` with `write_new_record` and `derive_content_key` (TOOL-dTotalRecall-2 S1, S2, S5), and its refusal of a mint under a build another session holds, naming the holder (TOOL-dTotalRecall-2 S6, §4 "Minting"), which S5 skips on
- **consumes-from** external — dGroundRules, landed: `policy.py get` and `policy.py lists --write`
- **hands-off** `TOOL-dRankedPlan-28` — the `triage` and `dupes` rows of `record-kinds.toml`, which that unit registers in the binding reader, the factory table and the HYGIENE kind list (round-1 spec audit, id 28)
- **hands-off** `TOOL-dRankedPlan-29` — `triage.py`'s policy read and its row writer, which that unit's S6 to S8 and S17 correct (round-1 spec audit, ids 9, 17, 20, 44)

## 4. Design

### Evidence

- The row grammar and its renderers are at base: `render_sev_row` (`tools/memory-tree/backlog.py:1538`),
  `render_status_row` (:1532), `render_scope_row` (:1528), `SEVERITIES` (:84). No production code
  writes a `SEV` row: every `render_sev_row` call at base sits in the module's own arms.
- The fold folds several `SEV` rows to the most severe (`derive_statuses`, :993-995), so a label is
  never softened by a later row, and a `WONTDO` row is undone by `REOPEN · <id> · of <slug>`
  (`derive_evidence`, :836-845), the slug being the folder of the file the `WONTDO` row sits in.
- The grade the rules read is the one `--asks` prints: `build_grade_row`
  (`tools/memory-tree/gen_build_index.py:3599`) over `derive_ready` (`backlog.py:1386`), whose six
  rules R1 to R6 are `READY_RULES` (:1311).
- The legacy boundary is declared: `ASK_CUTOFF="2026-10-01"` (`.memory-tree.conf:742`), read by
  `check_filed_before_cutoff` (`backlog.py:1463`), the grandfathering rule `legacy` grades by.
- A `BACKLOG.md` is capped by `INDEX_CAP_BYTES` (61440, `.memory-tree.conf:483`): 434 rows of about
  150 bytes in one file would breach it, so rows go into each ask's own home file.
- `policy.py get plan.triage` prints `rules` at base (catalogue row `tools/policy/catalogue.toml:907-911`).

### The rule grammar

```toml
# .governance/triage-rules.toml
[[triage-rule]]
id = "unlocated"                     # [a-z0-9-]+, unique
enabled = true                       # the owner's switch
when = { ready = ["no"], missing = ["R4"] }
verdict = "defer"                    # select | defer | retire | refuse
level = "LOW"                        # BLOCKER | HIGH | MED | LOW; required for select and defer
why = "cites no path the tree holds"
accept = ""                          # optional: written as an `accept` clause on an ask lacking one
```

| `when` key | Holds when the ask's |
|---|---|
| `status` | status is a member of the list |
| `home` | filing home slug is a member of the list |
| `ready` | grade (`yes`, `legacy`, `no`) is a member of the list |
| `missing` | failing READY rules include every listed rule id |
| `older-than-days` | `filed` date is more than N days before the pass's HEAD commit date |
| `text` | summary text matches the Python regex |
| `cites` | locators include a path under the listed prefix |

Conditions are joined by AND. A rule with an empty `when` matches every ask, which is legal and
the author's to choose. The pass reads HEAD's commit date, never the clock, so a re-run at the same
commit renders the same rows.

### Rows

| Verdict | Rows written for ask `<id>` |
|---|---|
| `select` | `SEV · <id> · <level> · triage rule <rule id>: <why>`, and `select — <id>` printed for the planner |
| `defer` | the same `SEV` row; the ask stays OPEN, filed with its acceptance |
| `retire` | `WONTDO · <id> · retired by triage rule <rule id>: <why>` |
| `refuse` | `WONTDO · <id> · refused by triage rule <rule id>: out of scope, <why>` |

A rule's `accept`, where the ask's merged clauses carry none, adds `SCOPE · <id> · accept <text>`.
A judged ask's why reads `triage judge gov-planner: <why>`. Each row is appended under
`## Dispositions` of the ask's home `BACKLOG.md` by `append_disposition_rows(path, rows)`, which
creates the section when the file lacks it, and the pass then runs `gen_build_index.py --write` so the
views those rows feed are not left stale. The `select` and `defer` verdicts differ in what Plan does
next, not in the rows.

### The three values

| `plan.triage` | Population triaged | Rows | Record `Batch` |
|---|---|---|---|
| `rules` | every live unlabelled ask | written at once | `applied` |
| `owner-batches` | every live unlabelled ask | held; written by `ratify` | `held`, then `ratified` |
| `archive-legacy` | live unlabelled asks filed on or after `ASK_CUTOFF` | written at once | `applied` |

Under `archive-legacy` the asks filed before `ASK_CUTOFF` take `WONTDO · <id> · archived: plan.triage
archive-legacy, filed before ASK_CUTOFF <date>` and no rule is applied to them. A legacy ask that
already carries a `SEV` row was triaged once and is left as it is. An archived ask is restored by one
`REOPEN` row of its home slug, which the help page states.

### The triage record

```markdown
**Serves:** triage TOOL-aFoo-3
- **Value:** owner-batches
- **Rules:** 3f9c2a71
- **Asks:** TOOL-aFoo-3 TOOL-aFoo-7
- **Rows:** 3 rows · 9b1e04c2d7aa
- **Judged:** TOOL-aFoo-7 defer MED
- **Batch:** held
- **Ratified:** pending
```

`Rules` is the first eight hex digits of the rules file's blob at the pass's HEAD, or `none`.
`Asks` lists the ids the record decided, or `intake <key>` for an owner's request triaged inside its
build. `Judged` lists `<id> <verdict> <level>` for each ask the planner decided, joined by `; `,
`pending <ids>` for asks awaiting the judge, or `none`; the judge's why is carried by its row.
`Ratified` is `not-owed` under `rules` and `archive-legacy`, `pending` on a held batch, and `<value>
<witness>` on the record `ratify` writes. The record's `--unit` is the home's lowest decided ask id,
so hygiene check 21's filename join holds; inside a build it is the build's anchor id, the lowest unit
id a spec H1 under it defines (TOOL-dDeclaredLoop-3 S2), and the record sits in that build's folder.

### The registration

```
python tools/memory-tree/record_kinds.py new triage --tag record.triage \
  --writer "gov_record.py new triage" --check "memory hygiene" \
  --home "memory/builds/*/build/*-build-*-triage-*.md" --layer layer.memory \
  --lifecycle append-only --purpose "one triage pass over one home build: its value, rules, asks, rows and batch state" \
  --readers-none "read by triage.py ratify and the Plan witness reader, never filled into a work order" \
  --field Value --field Rules --field Asks --field Rows --field Judged --field Batch --field Ratified
```

`dupes` takes the same flags with its own tag, home, purpose and S7's four fields. The `--check`
value names a landed leg, as the factory requires. `LIFECYCLES` holds `append-only`: a ratified
batch is a second record, never an edit of the held one. Where §8 F6 takes (a), the kind is a
member of `TYPED_RECORD_KINDS` when `new` runs, so the factory writes `id-rule`
`<date>-build-<unit id>-triage-<n>.md` and the source `KINDS.triage.required`, and the field list
gains `Caused-by` last, as every landed typed row the door writes carries it.

### The witnesses

| Item | Witness `read_plan_item_witness` reads | Outcome |
|---|---|---|
| `item.plan.dedupe` | the build's dupes record | `none` when `Finding` is `none`; a finding routes to `entry.place` |
| `item.plan.triage-rule` | a triage record whose `Asks` names the build's input, `Batch` `applied` or `ratified` | the input's verdict, or `no-rule` when `Judged` reads `pending` for it |
| `item.plan.triage-judge` | a triage record whose `Judged` names the input with a verdict | that verdict |

A held `owner-batches` record witnesses nothing until `ratify` writes its `ratified` successor, so a
build in Plan waits at the owner breakpoint exactly as a backlog batch does.

### The seed

| `id` | `when` | `verdict` | `level` |
|---|---|---|---|
| `ready` | `ready = ["yes"]` | `select` | `MED` |
| `legacy-graded` | `ready = ["legacy"]` | `defer` | `LOW` |
| `unlocated` | `ready = ["no"]`, `missing = ["R4"]` | `defer` | `LOW` |
| `unacceptable` | `ready = ["no"]`, `missing = ["R5"]` | `defer` | `LOW` |

None is `retire` or `refuse`: a rule that ends an ask is the owner's to add.

### Inventory

| Minted | Kind | Lexicon cell |
|---|---|---|
| `tools/memory-tree/triage.py` | module and CLI | none |
| `read_triage_rules`, `match_triage_rule`, `render_triage_rows`, `append_disposition_rows`, `check_judge_return`, `read_batch_rows` | functions, `triage.py` | `py.function`, asked at the pass |
| `pass`, `judge --request`, `judge --return`, `ratify`, `--fixture --plant` | verbs of `triage.py` | none |
| `.governance/triage-rules.toml`, `[[triage-rule]]` | declared-rules file and table | none |
| `triage`, `dupes` | `[[record-kind]]` rows | none |
| `--record` | flag of `plan_items.py dedupe` | none |
| the plants `rules`, `judge`, `owner-batches`, `archive-legacy`, `default`, `bad-rule`, `kinds`, `intake`, `held-home` | fixture cases of `triage.py` | none |
| the plant `triage-witness` | fixture case of `plan_items.py` | none |

### Rollout

`plan.triage` is read at every pass and defaults to `rules`. Nothing runs the pass on its own: the
`item.plan.triage-rule` row runs it inside a build, and an owner or a cadence run runs it over the
backlog. Its fixture arms run inside the `build-index selftest` leg: `gen_build_index.py`'s
`cmd_selftest` imports `triage` beside `backlog` and runs its arms.

### Files touched (estimate)

- `tools/memory-tree/triage.py`: S1 to S6, the arms
- `tools/memory-tree/gen_build_index.py`: `cmd_selftest` runs the triage arms
- `tools/memory-tree/record-kinds.toml`: the `triage` and `dupes` rows, through `record_kinds.py new`
- `tools/loop/plan_items.py`: S7's `--record`, S11's three witness readers, the `triage-witness` plant
- `tools/loop/witness_readers.py` (TOOL-dIndexedDesign-1 S7's): S11's three `WITNESS_READERS` entries
- `tools/loop/loop.toml`: three `[[stand-in]]` rows deleted (S11)
- `tools/loop/claim.py`: the `first-record-patch` plant's `stand-in=dRankedPlan` needle re-pointed (S11)
- `.governance/triage-rules.toml`: S8's seed
- `tools/policy/catalogue.toml`: `plan.triage`'s `summary` and `usage`
- `tools/policy/unsummarised-keys.txt`: re-rendered by `lists --write`
- `tools/memory-tree/README.md`: names `triage.py`
- `help/plan.md`: S10's section

### Alternatives rejected

- **A new `ARCHIVED` status verb.** It would separate an archive from a decline, and every fold
  reader (`derive_statuses`, the family view, `migrate_backlog.py`) would have to learn it; a
  `WONTDO` row whose why names `archive-legacy`, undone by `REOPEN`, carries the same fact in the
  grammar every reader already holds.
- **Rows into one file.** Writing every row into one build's `BACKLOG.md`, as TOOL-aMendedFleet-14
  did for its 297 rows, breaches `INDEX_CAP_BYTES` at this population.
- **Writing draft rows into the backlog under a hold.** The fold reads every `SEV` row at once and
  keeps the most severe, so a draft label would bind before the owner ratified it.

## 5. Production-readiness checklist

- security — the rules file is read with `tomllib` and never executed; `text` is compiled as a
  regex with a refusal on error; the judge's return is untrusted input, schema-checked before any
  write (S3). A rule can only render the four row shapes, each undone by a later row.
- perf / scale — one fold per pass, about 620 asks at base; rows are appended once per home file.
- error / empty / loading states — an absent rules file sends every ask to the judge; an empty
  population prints `triage — nothing to triage` and writes no record; a home another session holds
  is skipped with its asks left undecided (S5).
- observability — the pass prints one `triage — <id> · <verdict> · <rule|judge>` line per ask, a
  count per rule, and one `triage — <home> held by <holder>` line per skipped home.
- risks — a loose rule labels many asks at once. Under `rules` the owner reads the result by its
  labels (`--asks` with the rule named in each why), and every row is reversible. A rule that ends
  asks is never seeded. The ratification predicate answers for a build's plan, so a backlog batch is
  ratified as its home build would be: under `hook-keyword` by the owner typing `ratify <home>`, under
  `terminal-command` by the owner's terminal disposition record in that folder, and under `request`
  only in a session that typed the home's own request; a home with no claim stays held under
  `request`, which the help section states.
- testing — the nine `triage.py` plants and the `plan_items.py` plant, red and green.
- migration — none: no row is rewritten, and an ask labelled before this unit is not re-triaged.
- user docs — `help/plan.md`, S10.

## 6. Acceptance criteria

- **AC1** — When `python triage.py --fixture --plant rules` runs over a fixture whose policy file
  sets `plan.triage = "rules"`, one ask matching the rule `unlocated` gains `SEV · <id> · LOW ·
  triage rule unlocated: …` in its own home `BACKLOG.md`, an ask matching no rule gains no row and is
  printed by `judge --request`, and the written record reads `Batch: applied`.
  Red when: an ask no rule matches is labelled, or a label's why does not name its rule.
- **AC2** — When the plant `judge` feeds `triage.py judge --return` a return choosing `retire` for
  the undecided ask, its home file gains `WONTDO · <id> · retired by …` naming `judge`; a return
  naming an id the request did not, or a verdict `close`, exits 2 naming the object and the field,
  and no file changes.
  Red when: an out-of-request id or an unknown verdict reaches a backlog file.
- **AC3** — When the plant `owner-batches` sets `plan.triage = "owner-batches"`, `pass` changes no
  `BACKLOG.md` and writes a record reading `Batch: held`; `ratify` against a stub predicate giving no
  witness exits 1 naming the home and writes nothing; against one giving `request k1` it writes the
  drafted rows and a record reading `Ratified: request k1`; and after a planted extra ask moves the
  population, `ratify` exits 1 with `batch moved`.
  Red when: a held batch's row reaches a backlog before ratification, or a moved batch is written.
- **AC4** — When the plant `archive-legacy` sets `plan.triage = "archive-legacy"` with `ASK_CUTOFF`
  at 2026-10-01, an unlabelled ask filed 2026-09-20 gains `WONTDO · <id> · archived: …`, an
  unlabelled ask filed 2026-10-05 is triaged by its rule, and a labelled ask filed 2026-09-20 gains
  no row; a planted `REOPEN` row returns the archived ask to `OPEN` in `gen_build_index.py --asks`.
  Red when: a new ask is archived, a legacy ask is triaged, or the archive is irreversible.
- **AC5** — When the plant `default` runs with no policy file, `pass` prints one `NOTE:` naming
  `plan.triage` and its default and triages as AC1 does.
  Red when: a refused read stops the pass or takes another value.
- **AC6** — When the plant `bad-rule` gives a row `verdict = "close"`, and another a `select` with no
  `level`, `pass` exits 2 naming `id` and key for each, before any file is written.
  Red when: a malformed rule is skipped silently or applied.
- **AC7** — When `python record_kinds.py --template triage` and `--template dupes` run in the
  fixture's kit, they print the `**Serves:**` line and one `- **<Key>:**` line for each field of S5
  and S7, in that order.
  Red when: a field is missing or the kind is not registered.
- **AC8** — When `python triage.py pass --dry-run` runs at the build run's tip, it prints a count per
  seed rule and exits 0, and `grep -c 'verdict = "retire"' triage-rules.toml` over the seed prints 0.
  Red when: the seed fails to parse or carries a rule that ends an ask.
  figure: the per-rule counts are DERIVED at the run and not pinned here.
- **AC9** — When `python policy.py get plan.triage --explain` runs at the tip, it prints `rules`, and
  `grep -c '^plan.triage$' unsummarised-keys.txt` prints 0.
  Red when: the row is still unsummarised.
- **AC10** — When `grep -n "archive-legacy" plan.md` runs over the help page, it finds the Triage
  section's paragraph on that value naming the `REOPEN` row that restores an ask.
  Red when: the section is absent or omits how an archived ask is restored.
- **AC11** — When the plant `intake` runs `triage.py pass --build tFix` on a build whose input is an
  owner's request, it prints `select` under rule `request` and writes a record whose `Asks` reads
  `intake <key>`, though the planted rules carry an empty-`when` `refuse` rule; on a build selected
  from an ask matching no rule it prints `no-rule` and the record's `Judged` reads `pending <id>`.
  Red when: a declared rule refuses an owner's request, or an undecided input reads as decided.
- **AC12** — When `python plan_items.py --fixture --plant triage-witness` runs, `dedupe --build tFix
  --record` writes a dupes record reading `Finding: none` and `Overlap: unmeasured`, and
  `read_plan_item_witness` answers `item.plan.dedupe` with `none`, `item.plan.triage-rule` with the
  input's verdict, and `item.plan.triage-judge` with the judged verdict; with the triage record
  reading `Batch: held` the triage-rule witness does not hold; and `grep -c "item.plan.triage-rule"`
  over the fixture's `[[stand-in]]` rows prints 0.
  Red when: a held batch witnesses the item, or a stand-in row survives beside its armed reader.
- **AC13** — When `python triage.py --fixture --plant held-home` runs `pass` over two home builds,
  `hA` and `hB`, each holding one ask a rule decides, with the fixture's bare remote holding the lease
  `refs/gov/leases/hA/build` for another session as TOOL-dTotalRecall-2 AC5 plants it, `pass` exits
  0 and prints `triage — hA held by <holder>`, the holder the door's refusal line names;
  `git status --porcelain -- <hA's folder>` prints nothing, and `hB` gains its row and its triage
  record. With the lease released, a second `pass` labels `hA`'s ask.
  Red when: the pass writes a row or a record into a home another session holds, or exits non-zero.
- **AC14** — When `python -c "import sys; sys.path.insert(0, 'tools/loop'); import witness_readers as w;
  print(sorted(t for t in w.WITNESS_READERS if t.startswith('item.plan.')))"` runs at the pass tip,
  the list it prints holds `item.plan.dedupe`, `item.plan.triage-judge` and `item.plan.triage-rule`.
  Red when: an armed item has no entry, so the position engine reads it `unread` once its stand-in
  row is gone.

## 7. Gates

`build-index selftest` · `memory hygiene` · `policy fixtures` · `policy check` · `tier2-review self-test` · `lexicon naming predicates` · `spec tokens (a spec's own names resolve)`

New arm: tools/memory-tree/triage.py · covers AC1 AC2 AC3 AC4 AC5 AC6 AC7 AC11 AC13 · the nine plants, run inside the build-index selftest leg through gen_build_index.py's cmd_selftest, the failing cases a label written without its rule and a row written into a home another session holds · none

New arm: tools/loop/plan_items.py · covers AC12 · the `triage-witness` plant beside TOOL-dRankedPlan-2's plants, the failing case a held batch read as a witness · none

## 8. Open questions

- **F1 — Where do the declared rules live?** Options: (a) `.governance/triage-rules.toml`, the
  repository's own governance directory beside its policy file; (b) a data file in the memory-tree
  kit; (c) a table in `.governance/policy.toml` read through the policy reader; (d) (a) with the path
  added to `tools/policy/guarded-paths.txt`. (b) is copy-installed and overwritten at an adopter's
  kit update, so an adopter's own rules would not survive one. (c) needs a table type the policy
  reader does not hold, a dGroundRules surface. (d) refuses every agent commit to the file, so the
  build run could not land S8's seed and AC8 fails. RESOLVED (agent, 2026-10-26, delegated): (a),
  rung 3, the most feature-rich survivor: per repository, owner-switchable by each row's `enabled`,
  and reviewed like any commit. grants: PLAY-dClosedLoop-3 the declared-rules file
  `.governance/triage-rules.toml`, the surface clause 0371 names as `plan.triage-rule`'s declared
  rules. widens: none · relaxes: none
- **FACT-QUESTION · F2 — What is the legacy backlog `archive-legacy` archives?** Probe: join
  `gen_build_index.py --asks --all --tsv` at `0689e7fa1` with each ask row's `filed` date, counting
  live unlabelled asks by `filed` against `ASK_CUTOFF` and by `decided_by`. Observation: 434 live
  unlabelled asks, every one filed before 2026-10-01, 297 of them decided by
  `TOOL-aMendedFleet-106`, and 185 live asks filed after the cutoff, every one labelled. Liveness: the
  same join prints a nonzero `after unlabelled` count on any ask filed after the cutoff with no `SEV`
  row, which verdict V12 (`tools/memory-tree/backlog.py:1174-1186`) refuses today. RESOLVED (agent, 2026-10-26,
  delegated): the legacy backlog is the live asks filed before `ASK_CUTOFF` with no `SEV` row, rung 2,
  the declared boundary the `legacy` grade already uses, so no second cutoff is typed. widens: none ·
  relaxes: none
- **F3 — How is an ask archived?** Options: (a) a `WONTDO` row naming `archive-legacy`; (b) a
  `DEFERRED` row onto one archive ask, as TOOL-aMendedFleet-14 did; (c) a new `ARCHIVED` verb. (b)
  keeps the asks live and in every count, which is the defect gap-plan-02 measures. RESOLVED (agent,
  2026-10-26, delegated): (a), rung 3, by the tie-break of reusing the grammar every reader holds;
  `REOPEN` restores one, so nothing is lost. widens: none · relaxes: none
- **F4 — What is the owner breakpoint of `owner-batches`, when the pass runs outside any build?**
  Options: (a) a held batch per home, released by `read_plan_ratification`'s witness (S6); (b)
  TOOL-dDeclaredLoop-19's owner gate, which holds a build at a step exit, and the pass has no build
  phase to hold (flow-steps.md:164-167); (c) a disposition record, whose value
  `check_disposition_record` grades against the disposed item's outcomes, which hold no
  `ratified`. RESOLVED (agent, 2026-10-26, delegated): (a), rung 3, the one survivor, and it reads
  the predicate every ratification in this build reads. widens: none · relaxes: none
- **F5 — Where do the rows go?** Options: (a) each ask's home `BACKLOG.md`; (b) one file. RESOLVED
  (agent, 2026-10-26, delegated): (a), rung 3: (b) breaches `INDEX_CAP_BYTES` at the measured
  population, and (a) keeps each `REOPEN` naming the ask's own slug. widens: none · relaxes: none
- **F6 — Are `triage` and `dupes` members of `TYPED_RECORD_KINDS` before `new` registers them?**
  `tools/memory-tree/record_kinds.py#add_record_kind` reads the tuple when `new` runs: a member gets
  the typed `id-rule` and the factory's `KINDS.<name>.required` as its source, any other kind an
  empty rule and its own `--field` list. TOOL-dRankedPlan-28 S1 and S2 join both kinds to the tuple
  and the factory table at order 11, after this unit's order 10. Options: (a) this unit joins both
  kinds to `TYPED_RECORD_KINDS` and `KINDS` before its `new`, taking TOOL-dRankedPlan-28's S1 and S2
  into this pass and leaving that unit its HYGIENE list and plants; (b) this unit registers both
  untyped, each record named by `--name`, and TOOL-dRankedPlan-28 rewrites each row's `id-rule` and
  source when it joins the tuple; (c) TOOL-dRankedPlan-28 is ordered before this unit, which leaves
  a typed member with no row at its tip, a `record_kinds.py --check` red. Recommendation: (a), the
  one order in which each row is written once and no tip is red. Open for the owner.
- **F7 — What cause does each triage and dupes record name?** S5 wrote through the door with
  `--build`, `--unit`, `--title` and `--field` alone. As built the door refuses a non-root kind's
  write that names no cause, and a cause `tools/memory-tree/record_causes.py#check_cause_target`
  does not resolve. Options: (a) the id the record's `--unit` already names, the home's lowest
  decided ask id or, inside a build, the build's anchor id, with the `ratified` successor naming
  the held record's key; (b) each decided ask's id, which is one cause per ask where a record
  names one; (c) the unit id of the pass's own build, which a backlog pass outside any build does
  not have. Recommendation: (a). Open for the owner.
- **F8 — How do the three witness readers reach `derive_position`?** The same choice as
  TOOL-dRankedPlan-2 §8 F9, whose reader S11 extends: `tools/loop/position.py#derive_position_into`
  calls no per-item reader as built. Options: (a) the seam that fork's pick lands, extended here by
  three tags and no second edit of the engine; (b) a recorded move naming each item, which
  `item.plan.dedupe`, `item.plan.triage-rule` and `item.plan.triage-judge` each have a transition
  row for. RESOLVED (owner, 2026-12-04, decision PLAY-dClosedLoop-1005, edge E6, the deviation
  2026-12-04-build-TOOL-dRankedPlan-3-deviation-833): (a), the seam being TOOL-dIndexedDesign-1 S7's
  witness-reader contract, which TOOL-dRankedPlan-2 §8 F9 also takes; S11 adds three
  `WITNESS_READERS` entries and no route of its own. widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-26 · initial draft, from the packet's Items 3, walkthrough P3 and its revision
  (:350-353, :380-383), flow-steps.md:164-190, TOOL-dDeclaredLoop-15 T4 to T6, scout B's row -3, and
  TOOL-dRankedPlan-2's hand-off of `check_plan_dupes` and the three items to arm (its §8 F7).
- rev-2 · 2026-10-27 · §3 · gains the hands-off edge to `TOOL-dRankedPlan-28`, the hands-off edge to `TOOL-dRankedPlan-29`, each the reciprocal of that promoted unit's own edge (round-1 spec audit, `reviews/2026-10-26-review-TOOL-dRankedPlan-1-spec-audit.md`); no other section moves.
- rev-3 · 2026-10-28 · S5 · S6 · S7 · §3 · §10 · re-grounded on the parents at `d1721ef20` by the cross-check
  record `build/2026-10-28-build-TOOL-dRankedPlan-1-parents-crosscheck.md`, rows 12 and 15: the
  `triage` and `dupes` rows' writer is the factory and its flags, `gov_record.py new <kind>` staying
  the door's adapter call, and the loop kit runs that door by subprocess; the `Rows` key is
  memory-tree's `derive_content_key`, not the roles kit's `derive_section_sha`. S6 asks the predicate
  by running `ratify.py <home>` as a subprocess, matching TOOL-dRankedPlan-22 S1 (writer-found, not a
  record row). S5 and S7 spell the writer cell in the `deviation` row's form, with no `new`, since no
  parent claims a generic `new` verb on the factory (TOOL-dTotalRecall-1 §4).
- rev-4 · 2026-11-05 · S5 · §3 · §4 · §5 · AC13 · §7 · S5 skips a home build another session leases
  or claims, printing `triage — <home> held by <holder>` from the door's own refusal line, minting a
  home's record before its rows so a refused home gets neither, and leaving its asks undecided for the
  next pass; AC13 and the `held-home` plant observe it, re-grounded on TOOL-dTotalRecall-2 §4
  "Minting" by row 6 of `build/2026-11-05-build-TOOL-dRankedPlan-1-parents-crosscheck.md`, by the
  brief prompts/2026-11-05-prompt-TOOL-dRankedPlan-1-parents-reground.md
- rev-5 · 2026-12-03 · S5 S7 S11 · §3 · §4 · §8 · §10 · the `triage` and `dupes` rows' writer cell is `gov_record.py new <kind>`, superseding rev-3's factory-and-flags form; §4 "The registration" spells `new` with its required flags, typed-first opening as F6; each door call passes `--caused-by`, its cause F7; `Rows` passes `derive_content_key` one pair per row; S11 names the landed stand-in readers, re-points the `claim.py` needle, and opens the engine seam as F8, by the brief 2026-12-03-prompt-TOOL-dRankedPlan-1-reground-brief and the record 2026-12-03-build-TOOL-dRankedPlan-1-asbuilt-crosscheck, rows 12, 13, 14, 15, 16.
- rev-6 · 2026-12-04 · S11 · AC14 · §3 · §4 · §8 F8 · S11's three readers reach the position engine through TOOL-dIndexedDesign-1 S7's witness-reader contract, one `WITNESS_READERS` entry each landed with its stand-in row's deletion, observed by AC14, with a consumes-from external edge on that unit; F8 resolves to that contract, by the record 2026-12-04-prompt-PLAY-dClosedLoop-1-owner-edges and the deviation `2026-12-04-build-TOOL-dRankedPlan-3-deviation-833`, rows none.

## 10. Reuse audit

The seams extended are the backlog grammar's renderers and fold (`render_sev_row`,
`render_status_row` and `render_scope_row` at `tools/memory-tree/backlog.py:1528-1540`,
`derive_statuses` and `derive_evidence`), the grade `--asks` prints (`build_grade_row` at
`tools/memory-tree/gen_build_index.py:3599`), the declared `ASK_CUTOFF`, the record-kind factory and
door (`tools/memory-tree/record_kinds.py#add_record_kind`,
`tools/memory-tree/build_records.py#write_new_record`), and memory-tree's own
`tools/memory-tree/build_records.py#derive_content_key`, the formula of the roles kit's
`derive_section_sha`, for the batch key, since a kit imports no sibling kit. `python tools/codebase-map/reuse_lookup.py "apply
declared rules to label backlog asks with a severity and record the rule"` ranked name stems
(`records`, `declares`, `render_ask_row`, `derive_ask_locators`); none applies a rule to an ask, so no
existing seam fits the rule engine and S1 adds it beside the renderers. The driver's
`write_backlog_rows` (`tools/unattended/unattended.sh:9791`) writes an ask row with its `SEV` and
`KEEP` rows in one bash call, so it does not fit a disposition-only append from Python; S2 adds
`append_disposition_rows`. S11 extends TOOL-dRankedPlan-2's `read_plan_item_witness` rather than adding a
second witness reader. Scout B cited `migrate_backlog.py --triage-ask` as the archive seam: it is
the switch-over's one-shot filer of a triage ask, not an archive, and F3 takes the `WONTDO` row
instead. The recall query returned `TOOL-aMendedFleet-106`, TOOL-aMendedFleet-14's bulk deferral and
the dDerivedDocket design line making `ASK_CUTOFF` forward-only for `SEV`; source agrees, as verdict
V12 at `tools/memory-tree/backlog.py:1186`, and F2's probe confirms it on the tree.

Recall terms used: `python tools/memory-recall/query.py "how are backlog asks triaged and labelled with a severity by declared rules" --terms "triage severity SEV row unlabelled asks owner-triage aMendedFleet-106 ASK_CUTOFF legacy declared rules archive"`
