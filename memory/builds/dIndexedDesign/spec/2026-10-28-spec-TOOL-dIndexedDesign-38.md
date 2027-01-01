# TOOL-dIndexedDesign-38 — the round-1 spec audit's 42 minors batched: shared budgets priced, one resolver and one path rule, readers that refuse what they cannot read, and every unbuildable criterion restated

**Status:** CLOSED · rev-12 · 2026-12-27 · node d · Tier-2 · base 04fefcde · streams tooling · order 17 · advances TOOL-dIndexedDesign-17 · ratified 2026-10-28

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-28-build-TOOL-dIndexedDesign-1-agent-ledger.md](../build/2026-10-28-build-TOOL-dIndexedDesign-1-agent-ledger.md) | log | TOOL-dIndexedDesign-1 TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-3 TOOL-dIndexedDesign-4 TOOL-dIndexedDesign-5 TOOL-dIndexedDesign-6 TOOL-dIndexedDesign-7 TOOL-dIndexedDesign-8 TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-10 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-12 TOOL-dIndexedDesign-13 TOOL-dIndexedDesign-14 TOOL-dIndexedDesign-15 TOOL-dIndexedDesign-16 TOOL-dIndexedDesign-20 TOOL-dIndexedDesign-31 TOOL-dIndexedDesign-32 TOOL-dIndexedDesign-33 TOOL-dIndexedDesign-34 TOOL-dIndexedDesign-35 TOOL-dIndexedDesign-36 TOOL-dIndexedDesign-37 TOOL-dIndexedDesign-39 TOOL-dIndexedDesign-40 TOOL-dIndexedDesign-41 TOOL-dIndexedDesign-42 TOOL-dIndexedDesign-43 TOOL-dIndexedDesign-44 TOOL-dIndexedDesign-45 TOOL-dIndexedDesign-46 TOOL-dIndexedDesign-47 TOOL-dIndexedDesign-48 TOOL-dIndexedDesign-49 TOOL-dIndexedDesign-50 TOOL-dIndexedDesign-51 TOOL-dIndexedDesign-52 TOOL-dIndexedDesign-53 |
| [2026-10-28-build-TOOL-dIndexedDesign-31-promoted-fix-return.md](../build/2026-10-28-build-TOOL-dIndexedDesign-31-promoted-fix-return.md) | research | TOOL-dIndexedDesign-31 TOOL-dIndexedDesign-37 |
| [2026-10-28-build-TOOL-dIndexedDesign-38-deviation-381.md](../build/2026-10-28-build-TOOL-dIndexedDesign-38-deviation-381.md) | deviation | — |
| [2026-10-28-build-TOOL-dIndexedDesign-38-deviation-382.md](../build/2026-10-28-build-TOOL-dIndexedDesign-38-deviation-382.md) | deviation | — |
| [2026-10-28-build-TOOL-dIndexedDesign-38-deviation-383.md](../build/2026-10-28-build-TOOL-dIndexedDesign-38-deviation-383.md) | deviation | — |
| [2026-11-05-build-TOOL-dIndexedDesign-1-crosscheck-returns.md](../build/2026-11-05-build-TOOL-dIndexedDesign-1-crosscheck-returns.md) | research | TOOL-dIndexedDesign-1 TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-5 TOOL-dIndexedDesign-8 TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-10 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-13 TOOL-dIndexedDesign-14 TOOL-dIndexedDesign-16 TOOL-dIndexedDesign-20 TOOL-dIndexedDesign-32 TOOL-dIndexedDesign-46 |
| [2026-11-05-build-TOOL-dIndexedDesign-1-parents-crosscheck.md](../build/2026-11-05-build-TOOL-dIndexedDesign-1-parents-crosscheck.md) | research | TOOL-dIndexedDesign-1 TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-5 TOOL-dIndexedDesign-8 TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-10 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-13 TOOL-dIndexedDesign-14 TOOL-dIndexedDesign-16 TOOL-dIndexedDesign-20 TOOL-dIndexedDesign-32 TOOL-dIndexedDesign-34 TOOL-dIndexedDesign-46 TOOL-dIndexedDesign-52 |
| [2026-11-05-build-TOOL-dIndexedDesign-1-reground-returns.md](../build/2026-11-05-build-TOOL-dIndexedDesign-1-reground-returns.md) | research | TOOL-dIndexedDesign-1 TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-5 TOOL-dIndexedDesign-8 TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-10 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-13 TOOL-dIndexedDesign-14 TOOL-dIndexedDesign-20 TOOL-dIndexedDesign-32 TOOL-dIndexedDesign-34 TOOL-dIndexedDesign-46 TOOL-dIndexedDesign-52 |
| [2026-11-05-build-TOOL-dIndexedDesign-38-deviation-384.md](../build/2026-11-05-build-TOOL-dIndexedDesign-38-deviation-384.md) | deviation | — |
| [2026-11-05-build-TOOL-dIndexedDesign-38-deviation-385.md](../build/2026-11-05-build-TOOL-dIndexedDesign-38-deviation-385.md) | deviation | — |
| [2026-12-26-build-TOOL-dIndexedDesign-1-role-metrics.tsv](../build/2026-12-26-build-TOOL-dIndexedDesign-1-role-metrics.tsv) | log | TOOL-dIndexedDesign-1 TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-3 TOOL-dIndexedDesign-4 TOOL-dIndexedDesign-5 TOOL-dIndexedDesign-6 TOOL-dIndexedDesign-7 TOOL-dIndexedDesign-8 TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-10 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-12 TOOL-dIndexedDesign-13 TOOL-dIndexedDesign-14 TOOL-dIndexedDesign-15 TOOL-dIndexedDesign-16 TOOL-dIndexedDesign-20 TOOL-dIndexedDesign-31 TOOL-dIndexedDesign-32 TOOL-dIndexedDesign-33 TOOL-dIndexedDesign-34 TOOL-dIndexedDesign-35 TOOL-dIndexedDesign-36 TOOL-dIndexedDesign-37 TOOL-dIndexedDesign-39 TOOL-dIndexedDesign-40 TOOL-dIndexedDesign-41 TOOL-dIndexedDesign-42 TOOL-dIndexedDesign-43 TOOL-dIndexedDesign-44 TOOL-dIndexedDesign-45 TOOL-dIndexedDesign-46 TOOL-dIndexedDesign-47 TOOL-dIndexedDesign-48 TOOL-dIndexedDesign-49 TOOL-dIndexedDesign-50 TOOL-dIndexedDesign-51 TOOL-dIndexedDesign-52 TOOL-dIndexedDesign-53 |
| [2026-12-26-build-TOOL-dIndexedDesign-38-change-1.md](../build/2026-12-26-build-TOOL-dIndexedDesign-38-change-1.md) | change | — |
| [2026-12-27-build-TOOL-dIndexedDesign-38-1-acceptance-ledger.md](../build/2026-12-27-build-TOOL-dIndexedDesign-38-1-acceptance-ledger.md) | log | — |
| [2026-12-27-build-TOOL-dIndexedDesign-38-deviation-627.md](../build/2026-12-27-build-TOOL-dIndexedDesign-38-deviation-627.md) | deviation | — |
| [2026-12-27-build-TOOL-dIndexedDesign-38-deviation-628.md](../build/2026-12-27-build-TOOL-dIndexedDesign-38-deviation-628.md) | deviation | — |
| [2026-12-27-build-TOOL-dIndexedDesign-38-deviation-629.md](../build/2026-12-27-build-TOOL-dIndexedDesign-38-deviation-629.md) | deviation | — |
| [2026-12-27-build-TOOL-dIndexedDesign-38-deviation-630.md](../build/2026-12-27-build-TOOL-dIndexedDesign-38-deviation-630.md) | deviation | — |
| [2026-12-27-build-TOOL-dIndexedDesign-38-deviation-631.md](../build/2026-12-27-build-TOOL-dIndexedDesign-38-deviation-631.md) | deviation | — |
| [2026-12-27-build-TOOL-dIndexedDesign-38-deviation-632.md](../build/2026-12-27-build-TOOL-dIndexedDesign-38-deviation-632.md) | deviation | — |
| [2026-12-27-build-TOOL-dIndexedDesign-38-deviation-633.md](../build/2026-12-27-build-TOOL-dIndexedDesign-38-deviation-633.md) | deviation | — |
| [2026-12-27-build-TOOL-dIndexedDesign-38-deviation-658.md](../build/2026-12-27-build-TOOL-dIndexedDesign-38-deviation-658.md) | deviation | — |
| [2026-12-27-build-TOOL-dIndexedDesign-38-deviation-700.md](../build/2026-12-27-build-TOOL-dIndexedDesign-38-deviation-700.md) | deviation | — |
| [2026-12-27-build-TOOL-dIndexedDesign-38-deviation-703.md](../build/2026-12-27-build-TOOL-dIndexedDesign-38-deviation-703.md) | deviation | — |
| [2026-12-27-build-TOOL-dIndexedDesign-38-widen-35.md](../build/2026-12-27-build-TOOL-dIndexedDesign-38-widen-35.md) | widen | — |
| [2026-12-27-build-TOOL-dIndexedDesign-38-widen-42.md](../build/2026-12-27-build-TOOL-dIndexedDesign-38-widen-42.md) | widen | — |
| [2026-12-28-build-TOOL-dIndexedDesign-1-runlog-5d8f444b.md](../build/2026-12-28-build-TOOL-dIndexedDesign-1-runlog-5d8f444b.md) | log | TOOL-dIndexedDesign-1 TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-3 TOOL-dIndexedDesign-4 TOOL-dIndexedDesign-5 TOOL-dIndexedDesign-6 TOOL-dIndexedDesign-7 TOOL-dIndexedDesign-8 TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-10 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-12 TOOL-dIndexedDesign-13 TOOL-dIndexedDesign-14 TOOL-dIndexedDesign-15 TOOL-dIndexedDesign-16 TOOL-dIndexedDesign-20 TOOL-dIndexedDesign-31 TOOL-dIndexedDesign-32 TOOL-dIndexedDesign-33 TOOL-dIndexedDesign-34 TOOL-dIndexedDesign-36 TOOL-dIndexedDesign-37 TOOL-dIndexedDesign-40 TOOL-dIndexedDesign-41 TOOL-dIndexedDesign-42 TOOL-dIndexedDesign-43 TOOL-dIndexedDesign-45 TOOL-dIndexedDesign-46 TOOL-dIndexedDesign-47 TOOL-dIndexedDesign-48 TOOL-dIndexedDesign-49 TOOL-dIndexedDesign-51 TOOL-dIndexedDesign-52 TOOL-dIndexedDesign-53 |
| [2026-10-28-prompt-TOOL-dIndexedDesign-31-promoted-fix-brief.md](../prompts/2026-10-28-prompt-TOOL-dIndexedDesign-31-promoted-fix-brief.md) | research | TOOL-dIndexedDesign-31 TOOL-dIndexedDesign-37 |
| [2026-10-28-prompt-TOOL-dIndexedDesign-38-1-spec-writer.md](../prompts/2026-10-28-prompt-TOOL-dIndexedDesign-38-1-spec-writer.md) | journal | — |
| [2026-11-05-prompt-TOOL-dIndexedDesign-1-parents-crosscheck.md](../prompts/2026-11-05-prompt-TOOL-dIndexedDesign-1-parents-crosscheck.md) | research | TOOL-dIndexedDesign-1 TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-3 TOOL-dIndexedDesign-4 TOOL-dIndexedDesign-5 TOOL-dIndexedDesign-7 TOOL-dIndexedDesign-8 TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-10 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-12 TOOL-dIndexedDesign-13 TOOL-dIndexedDesign-14 TOOL-dIndexedDesign-15 TOOL-dIndexedDesign-16 TOOL-dIndexedDesign-20 TOOL-dIndexedDesign-31 TOOL-dIndexedDesign-32 TOOL-dIndexedDesign-33 TOOL-dIndexedDesign-34 TOOL-dIndexedDesign-46 |
| [2026-11-05-prompt-TOOL-dIndexedDesign-1-parents-reground.md](../prompts/2026-11-05-prompt-TOOL-dIndexedDesign-1-parents-reground.md) | research | TOOL-dIndexedDesign-1 TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-5 TOOL-dIndexedDesign-8 TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-10 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-13 TOOL-dIndexedDesign-14 TOOL-dIndexedDesign-20 TOOL-dIndexedDesign-32 TOOL-dIndexedDesign-34 TOOL-dIndexedDesign-46 TOOL-dIndexedDesign-52 |
| [2026-11-05-prompt-TOOL-dIndexedDesign-38-1-spec-writer.md](../prompts/2026-11-05-prompt-TOOL-dIndexedDesign-38-1-spec-writer.md) | journal | — |
| [2026-11-05-prompt-TOOL-dIndexedDesign-38-owner-forks.md](../prompts/2026-11-05-prompt-TOOL-dIndexedDesign-38-owner-forks.md) | research | — |
| [2026-12-26-prompt-TOOL-dIndexedDesign-38-1-spec-writer.md](../prompts/2026-12-26-prompt-TOOL-dIndexedDesign-38-1-spec-writer.md) | log | — |
| [2026-12-26-prompt-TOOL-dIndexedDesign-38-build-brief.md](../prompts/2026-12-26-prompt-TOOL-dIndexedDesign-38-build-brief.md) | research | — |
| [2026-12-26-prompt-TOOL-dIndexedDesign-38-fold.md](../prompts/2026-12-26-prompt-TOOL-dIndexedDesign-38-fold.md) | research | — |
| [2026-10-28-review-TOOL-dIndexedDesign-35-spec-audit-round1.md](../reviews/2026-10-28-review-TOOL-dIndexedDesign-35-spec-audit-round1.md) | spec-audit | TOOL-dIndexedDesign-35 TOOL-dIndexedDesign-36 TOOL-dIndexedDesign-32 TOOL-dIndexedDesign-33 TOOL-dIndexedDesign-34 TOOL-dIndexedDesign-31 TOOL-dIndexedDesign-37 |
| [2026-12-27-review-TOOL-dIndexedDesign-1-diff-review-round1.md](../reviews/2026-12-27-review-TOOL-dIndexedDesign-1-diff-review-round1.md) | diff-review | TOOL-dIndexedDesign-1 TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-3 TOOL-dIndexedDesign-4 TOOL-dIndexedDesign-5 TOOL-dIndexedDesign-6 TOOL-dIndexedDesign-7 TOOL-dIndexedDesign-8 TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-10 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-12 TOOL-dIndexedDesign-13 TOOL-dIndexedDesign-14 TOOL-dIndexedDesign-15 TOOL-dIndexedDesign-16 TOOL-dIndexedDesign-20 TOOL-dIndexedDesign-31 TOOL-dIndexedDesign-32 TOOL-dIndexedDesign-33 TOOL-dIndexedDesign-34 TOOL-dIndexedDesign-35 TOOL-dIndexedDesign-36 TOOL-dIndexedDesign-37 TOOL-dIndexedDesign-39 TOOL-dIndexedDesign-40 TOOL-dIndexedDesign-41 TOOL-dIndexedDesign-42 TOOL-dIndexedDesign-43 TOOL-dIndexedDesign-44 TOOL-dIndexedDesign-45 TOOL-dIndexedDesign-46 TOOL-dIndexedDesign-47 TOOL-dIndexedDesign-48 TOOL-dIndexedDesign-49 TOOL-dIndexedDesign-50 TOOL-dIndexedDesign-51 TOOL-dIndexedDesign-52 TOOL-dIndexedDesign-53 |
| [2026-12-27-review-TOOL-dIndexedDesign-1-diff-review-round2.md](../reviews/2026-12-27-review-TOOL-dIndexedDesign-1-diff-review-round2.md) | diff-review | TOOL-dIndexedDesign-1 TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-3 TOOL-dIndexedDesign-4 TOOL-dIndexedDesign-5 TOOL-dIndexedDesign-6 TOOL-dIndexedDesign-7 TOOL-dIndexedDesign-8 TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-10 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-12 TOOL-dIndexedDesign-13 TOOL-dIndexedDesign-14 TOOL-dIndexedDesign-15 TOOL-dIndexedDesign-16 TOOL-dIndexedDesign-20 TOOL-dIndexedDesign-31 TOOL-dIndexedDesign-32 TOOL-dIndexedDesign-33 TOOL-dIndexedDesign-34 TOOL-dIndexedDesign-35 TOOL-dIndexedDesign-36 TOOL-dIndexedDesign-37 TOOL-dIndexedDesign-39 TOOL-dIndexedDesign-40 TOOL-dIndexedDesign-41 TOOL-dIndexedDesign-42 TOOL-dIndexedDesign-43 TOOL-dIndexedDesign-44 TOOL-dIndexedDesign-45 TOOL-dIndexedDesign-46 TOOL-dIndexedDesign-47 TOOL-dIndexedDesign-48 TOOL-dIndexedDesign-49 TOOL-dIndexedDesign-50 TOOL-dIndexedDesign-51 TOOL-dIndexedDesign-52 TOOL-dIndexedDesign-53 |

<!-- /gen:spec-records -->

## 1. Goal

The round-1 spec audit of this build
(`memory/builds/dIndexedDesign/reviews/2026-10-28-review-TOOL-dIndexedDesign-9-spec-audit-round1.md`)
exited BOUNDED with 49 confirmed findings. BUILD-METHOD M4 promotes every MEDIUM and LOW into one
batch unit, or two only where they split into disjoint write sets by M6. They do not split: most items
write `tools/memory-tree/design_lib.py` or `tools/unattended/unattended.sh`, and S5 to S7 and S15 to S17
share `.memory-tree.conf`. This is that one unit. Each finding is named by report id and is its own
scope item, including where the report merged ids into one item. The minors land on 15 units, so this
unit repairs no one unit and takes order 17, above every unit of the build.

| Item | Sev | Id | Lands on | S |
|---|---|---|---|---|
| M1 | MED | 1 | unit 16 S6, AC6 | S1 |
| M2 | MED | 2 | unit 16 Rollout | S2 |
| M3 | MED | 3 | units 3 S1, 16 S9 | S3 |
| M4 | MED | 4 | units 2, 7, 15 S7, 1 | S4 |
| M5 | MED | 13 | unit 16 S7 | S5 |
| M5 | MED | 14 | unit 1 S2 | S6 |
| M5 | MED | 15 | unit 3 S2 | S7 |
| M6 | MED | 16 | unit 10 S4 | S8 |
| M7 | MED | 18 | unit 16 S9, S12 | S9 |
| M8 | MED | 22 | unit 2 S6, S7 | S10 |
| M9 | MED | 23 | unit 2 S1, F4 | S11 |
| M10 | MED | 24 | units 1, 2, 3, 16 | S12 |
| M11 | MED | 25 | unit 6 S6 | S13 |
| M12 | MED | 29 | unit 16 S8 | S14 |
| M13 | MED | 30 | unit 6 S9 | S15 |
| M13 | MED | 31 | unit 8 S12 | S16 |
| M13 | MED | 32 | unit 4 S5 | S17 |
| M14 | MED | 34 | unit 15 S6, F3 | S18 |
| M15 | MED | 35 | unit 9 S7 | S19 |
| M16 | MED | 36 | unit 9 S10 | S20 |
| M17 | MED | 38 | unit 2 S2 | S21 |
| M18 | MED | 40 | unit 16 S6, S7 | S22 |
| M19 | MED | 41 | unit 14 S4 | S23 |
| M20 | MED | 42 | unit 9 S5, S6, S11 | S24 |
| M21 | MED | 43 | unit 12 S5 | S25 |
| M22 | MED | 44 | unit 1 S3 | S26 |
| M23 | MED | 45 | unit 13 §4 | S27 |
| M24 | MED | 46 | unit 4 S3 | S28 |
| M25 | MED | 47 | unit 8 S8 | S29 |
| M26 | MED | 48 | unit 20 S1 | S30 |
| M27 | MED | 50 | unit 7 M2 | S31 |
| L1 | LOW | 6 | unit 8 §2 | S32 |
| L2 | LOW | 7 | unit 9 §3, F1 | S33 |
| L3 | LOW | 8 | unit 9 AC7 | S34 |
| L4 | LOW | 9 | unit 1 §4 | S35 |
| L5 | LOW | 10 | units 13, 20 order | S36 |
| L6 | LOW | 11 | units 12, 9, 6 | S37 |
| L7 | LOW | 12 | units 16, 9 §3 | S38 |
| L8 | LOW | 17 | unit 7 §4 | S39 |
| L9 | LOW | 26 | unit 9 AC10 | S40 |
| L10 | LOW | 27 | unit 7 M1 | S41 |
| L11 | LOW | 51 | units 2 S6, 15 S5 | S42 |

That is 31 MEDIUM and 11 LOW findings by raw id. Ids 13, 14 and 15 share item M5; ids 30, 31 and 32
share M13. Id 23 is the medium-graded side of id 39, whose predicate `TOOL-dIndexedDesign-37` lands;
ids 18 and 22 are the class of H1, whose kinds `TOOL-dIndexedDesign-32` to `-34` bind; id 29 documents
the stage `TOOL-dIndexedDesign-35` lands.

## 2. Scope (IN)

Every item builds at this unit's pass on the code its unit built, unless it says "at the close". S1, S5 to
S8, S18, S30, S32 to S34 and S36 needed no code there: the passes of the units they land on had landed them,
with the acts units 40, 41 and 53 place in those passes. A "ledger note" is §4's rule.

- **S1** — id 1. Unit 16 AC6's base clause is superseded: the `plan_state` slice is compared across
  unit 16's own pass commit, its first parent against the commit itself, never against the base, because unit 9
  S5 changes the slice's section literals at order 1. `derive_ready_state` adds nothing to the slice.
  Ledger note under unit 16 AC6. Observed by AC1.
- **S2** — id 2. The lens reading this build owes itself. The roles kit's spawn guard admits a declared
  harness only at its landed blob (`tools/roles/spawn-guard.js#checkHarnessLanded`), so no `Workflow` call in
  this run can run the harness unit 16's pass edits. Once the build's landing is on the default branch, the
  main loop runs `tier2-review.js` with `coverage: 'only'` over the build's roster specs and commits the
  `coverage-lens` record (§8 F5). Until it exists every dispatch after unit 16's pass meets unit 16's coverage
  refusal, and the owner passes that window as §8 F1 rules: at unit 16's pass the owner commits
  `design.coverage = "warn"` to `.governance/policy.toml` on the run branch, and restores `refuse` once S2's
  record lands. Observed by AC2.
- **S3** — id 3. One predicate for "the build declares a spec audit": `check_spec_audit_declared(root, slug)`
  in `gen_build_index.py`, derived from TOOL-dDeclaredLoop-19 S8's table (its §4 "The opt-in") in that
  table's order. `review.design` is read first, by `breakpoints.py stage --stage=design`, the loop kit's
  reader the driver's `read_design_review` calls: `owed` declares the audit, `not-owed` declares none,
  whatever the README carries, and only under `opt-in`, the default, does the README `spec-audit:` key
  decide, as `check_authorization` reads it. `--design-exit`'s `with-spec-audit` test calls it. Ledger note under unit 3's S1 criterion. Observed by AC3.
- **S4** — id 4. The four stand-ins. `tools/loop/loop.toml` holds no `[[stand-in]]` row for
  `item.design.overlaps`, `item.design.unit-spec` or `item.design.streams`, only one for
  `item.design.ready`, which unit 46 S12 keeps. Each `[[item]]` row's `witness` `by` names its reader: unit 2 S10
  writes `design_lib.py --overlaps` and unit 15 S7 `plan_streams.py check`, so what is left is
  `item.design.unit-spec`'s, check 12's spec-token grade, and `item.design.ready`'s, `derive_ready_state`,
  the readers units 7 and 16 land. Observed by AC4.
- **S5** — id 13. Unit 16's refusal sites fold into one: `check_design_exit` holds exactly one
  `fail 49 "` call site, and its coverage refusals compose their message and reach it. Observed by AC5.
- **S6** — id 14. Unit 1's `_hov` policy-read refusal and its per-unit hand-off refusal compose their
  messages into that same site instead of calling `fail 49` themselves. Observed by AC5.
- **S7** — id 15. Unit 3's refusal of an unreadable `review.design` joins an existing refusal site of
  `check_authorization`, the one its fail 52, 54 and 55 family uses, its message naming `review.design`
  and `check`'s line, so it mints no new code. Landed code serves it: `read_design_review`, which
  `check_authorization` calls, holds the refusal at one armed `fail 55`. The census of
  `tools/unattended/unattended.sh` stays at or under its `REFUSAL_CEILINGS` figure, 352 (PINNED at
  `04fefcde5c`), which no edit here moves (§8 F2). Observed by AC5.
- **S8** — id 16. `tools/loop/placement.py` runs `check-playbook.sh --resolve` through a resolved bash and
  refuses when none resolves. Served by `tools/loop/placement.py#run_unattended_verb`, which unit 10 S4 calls
  and which takes its bash from the loop kit's one `resolve_bash_py` copy, in `loop_witness.py`; no second
  copy is written. Observed by AC6.
- **S9** — id 18. `coverage-lens` registered through the factory:
  `python record_kinds.py new coverage-lens --tag record.coverage-lens --field Serves --writer "tier2-review.js coverage=only" --check "memory hygiene" --purpose "a coverage-only review's reading of each spec's clauses against the design view, pinned by revision"`,
  with the flags `new` also requires: `--layer layer.memory`, `--home "memory/builds/*/reviews/*.md"`,
  `--lifecycle append-only`, and `--readers-none "no work-order read key hands a lens reading;
  --design-exit's coverage join reads it through read_bindings"`. The home it shares with `spec-audit` grades each record once, by the row its
  Serves kind names (TOOL-dTotalRecall-42 S5). It sits in the untyped head of `RECORD_KIND_TOKENS`, never `TYPED_RECORD_KINDS`, because
  tier2-review writes it into `reviews/`. The registry's generated region of
  `tools/memory-tree/HYGIENE.template.md` gains the kind; the closed `<kind>` list above it is hand-written,
  so unit 16 S12's word there stays. Observed by AC7.
- **S10** — id 22. Unit 2's record is bound `**Serves:** overlap <ids>`; `overlap` joins
  `TYPED_RECORD_KINDS` and `KINDS`, `build_records.py`'s per-kind table, so its `-overlap-<n>.md` home is
  policed both ways. Unit 2 §4's grammar spells no keyed field and a typed kind needs one, so the table's row
  requires, by the names TOOL-dIndexedDesign-46 S3 gives, `Policy`, the value of `design.overlap`, and
  `Read at`, the commit read. The writer prints both as keyed lines in place of its one prose line, and the
  pair rows stay unkeyed. The registry check wants a typed kind's row to
  read its fields from the factory, so unit 2 S7's `rows` row takes `form = "fields"`, the `source`
  `{prefix}/memory-tree/build_records.py:KINDS.overlap.required` and the typed id-rule, and the hand-written
  `<kind>` list gains the word. Observed by AC7.
- **S11** — id 23. Unit 2's `--overlaps` reads a write-set token through `check_meet_path`, the
  predicate `TOOL-dIndexedDesign-37` lands, so its join, `derive_parallel_step` and
  `plan_streams.py check` hold one rule; a root file joins. Ledger note under unit 2's F4 criterion.
  Observed by AC8.
- **S12** — id 24. `resolve_policy_kit` in `tools/unattended/lib-unattended.sh`, beside
  `resolve_index_generator` and built on `resolve_kit_dir`: the policy kit's path, or
  status 1 with nothing printed. The reads of units 1, 2 and 16 call it in place of a resolution of their
  own, and keep the literal `policy.py" get <key>` text the reader-coverage arm counts. Unit 3's read of
  `review.design` goes through the loop kit's `breakpoints.py` verb, which finds the policy kit itself, so the
  driver resolves none for it. Each caller turns status 1 into its named miss. Observed by AC9.
- **S13** — id 25. Unit 6's ref reader takes the tree through
  `tree_lib.read_git_output(root, ("ls-tree", "-r", "--name-only", sha, "--", <spec dir>))` and the
  bodies through one `tree_lib.read_blobs_at` call, and spawns no `git show`. The reader already took its
  bodies in one call, so this pass moves the tree listing alone. Observed by AC10.
- **S14** — id 29. `tools/workflows/README.md` names, where it lists the spec audit's five lenses, the
  coverage stage and the `coverage` argument, and in its `shape` bullet the field
  `coverage=<with|only|skip>`. The line's one grammar, `SHAPE_FIELDS` of `tools/memory-tree/shape_run.py`,
  which the suite's shape arm parses through, gains the field in unit 16 S8. Observed by AC11.
- **S15** — id 30. `SPEC_AGREEMENT_CUTOFF` ships blank in `.memory-tree.conf`, so armed `_CUTOFF` keys
  stay at the `cutoff_keys_armed` pin, the armed rows of `memory/project/date-cutoffs.txt`; arming it is an
  owner-attended landing's (§8 F3). Ledger note under unit 6's S9 criterion. Observed by AC12.
- **S16** — id 31. `SPEC_FORK_RECORD_CUTOFF` ships blank, as S15. Ledger note under unit 8's S12
  criterion. Observed by AC12.
- **S17** — id 32. `SPEC10_PROBE_CUTOFF` ships blank, as S15. Ledger note under unit 4's S5 criterion.
  Observed by AC12.
- **S18** — id 34. The `plan` entry of `tools/roles/workflows.toml` runs `plan-streams.js` as a
  `workflow` driver with a `planner` stage, and the harness throws naming `roles` on a call without it:
  TOOL-dIndexedDesign-15 S10 builds that at order 15, beside the harness, and this unit's pass writes
  none of it (§8 F4). Observed by AC13.
- **S19** — id 35. review_replay's tag-keyed sections, every reader. The scoring core is
  `tools/workflows/replay_scorer.py`, whose `measure_recall` already compares by equality at window 0, which
  a spec audit forces. The pass of TOOL-dIndexedDesign-9 landed the rest, and this pass keeps it:
  `tools/workflows/review_replay.py#print_score` prints a tag as an address, in square brackets after the `:`
  and with no section sign, the form the scorer reads back; and the section-ref and window-0 selftest
  expectations of both files, their docstrings and the **Spec mode** paragraph of `tools/workflows/README.md`
  read tags. Observed by AC14.
- **S20** — id 36. The two tier-dependent prompt sites unit 9 S10 missed name tags:
  `unit.harness.tier2-review.probe-policy.p1` of `tools/workflows/instructions.toml` reads "each
  `[section.acceptance]` criterion's own command", its template re-rendered by
  `render_playbook.py --render-scope messages`, and the fold order in the `nextAction` of
  `tools/workflows/unattended-build.template.js` reads "their `[section.revision-log]` lines". Observed by AC15.
- **S21** — id 38. An `**overlaps**` payload holding `/` or `.` is a path, admitted only when
  `check_meet_path` holds, so a root, `.`, a glob or `..` acknowledges nothing; the consumer of
  `read_spec_edges(text, "overlaps")` and check 12's `**overlaps**` arm refuse it by name. Observed by
  AC8.
- **S22** — id 40. A `--design-exit` exit other than 0 or 1 is a refusal: `check_design_exit` refuses at
  `--phase BUILDING` and `--dispatch` through S5's site naming the exit, and `derive_ready_state` prints
  no token and returns non-zero, which every caller refuses. With no loop kit beside the driver both verbs
  refuse naming the exit. With one, the move crosses a step exit whose owner-gate read takes the same policy
  file, so check 82, which cannot read `autonomy`, refuses it before the Design exit is read, and `--dispatch`
  names the exit as written. Either way the phase stands. Observed by AC16.
- **S23** — id 41. Unit 14's verdict adds a fourth test: an arm passes only when every dispatched case
  parsed, else `verdict <arm>: unarmed — parsed <n> of <d>`. An answer refused past the cap or for an
  unknown name counts as unparsed for its case and never refuses the run. Observed by AC17.
- **S24** — id 42. Unit 9's twins, the awk at `unattended.sh`'s `plan_state`, `lib-unattended.sh`'s
  reader, `tools/runlog/model.py` and `check-recall.py`'s `S10_RE`, each skip fenced lines and strip a
  trailing CR before matching. They already did, so this pass changes no twin; the codebase-map twin left the
  tree with its harness. It adds rows to the contract alone: unit 9 S11's, the fourth of
  `marker-contract.test.sh`, gains its CRLF rows, and its fenced row expects "not a heading" of every reader.
  Observed by AC18.
- **S25** — id 43. Unit 12's `gov_tag.py bundle` wrapper treats any non-zero exit as a
  `DesignRefusal` naming the tag, the exit code and the stderr line, and bounds the call at
  `PROBE_TIMEOUT_SECONDS`, 30, a kill being a refusal. Observed by AC19.
- **S26** — id 44. `--audit-pins` gains the verdict `blocked`, when the highest pin at or above the header
  revision belongs to a record whose `## Verdict:` is `BLOCKED` and whose blockers name the unit, or name units
  that cannot be told apart, an audit with no review-shape line that reads included. The one function the Design
  exit asks, `tools/memory-tree/gen_build_index.py#read_blocked_units`, answers it, so both readers agree; unit 1's
  hand-off refuses it under `ready-plus-audit` with the remedy "revise and re-audit". Observed by AC20.
- **S27** — id 45. Unit 13's MUST test matches `<symbol>` as a whole token,
  `(?<![\w.-])<symbol>(?![\w-])`, on unfenced lines at the `**Index:**` sha; for a `.py`, `.sh` or `.js`
  path it also requires a definition shape on a non-comment line, and for any other file a key or
  heading. Observed by AC21.
- **S28** — id 46. Unit 4's evidence forms are a tracked path, optionally suffixed `:<line>` or
  `:<a>-<b>` and stripped before `ls-files`, or a backticked command; prose is refused with its own
  finding text naming the form. Observed by AC21.
- **S29** — id 47. Unit 8's fork join reds a `Class`, `Level` or `Resolver` value outside its closed set,
  a `Pick` not among `Options`, and either mismatch of the fact mark: an F-item carrying `FACT-QUESTION`
  whose record's `Class` is not `fact`, and a record of `Class` `fact` whose F-item carries no such prefix. The
  decompose fixture writes the prefix on each fact it plants. The join's population line adds "a goal class is
  self-declared". Observed by AC22.
- **S30** — id 48. Unit 20's revision binding reads every `*.md` of the build's `build/` folder at `rev`
  through `read_blobs_at` and selects by the first `**Serves:**` binding, so a misnamed
  `feature-design` record is refused at both bindings. Observed by AC23.
- **S31** — id 50. Unit 7's M2 matches a unit id as a whole token, `(?<![\w-])<id>(?![\w-])`, in the
  `Pass:` trailer first and, falling back to the subject, only in the head position
  `build(<slug>): <id> —`. Observed by AC24.
- **S32** — id 6. Unit 8 owes no `sections` column: its arm (e) reads `### Interfaces` through
  `read_spec_section(text, "section.design")`. Ledger note under unit 8's S5 criterion. Observed by AC25.
- **S33** — id 7. Unit 7 trials the format and files the arming ask (its S7), and `SPEC_TAGS_CUTOFF`
  stays blank past this build until that ask is answered. Ledger note under unit 9's F1 criterion.
  Observed by AC25.
- **S34** — id 8. Unit 9 AC7 is observed by a direct probe, AC26, not by `--selftest`. Ledger note under
  unit 9 AC7. Observed by AC26.
- **S35** — id 9. Unit 1's per-unit call passes the exit lines `check_design_exit` holds:
  `derive_ready_state "$spec" "$_exit_lines"`, the variable S5's function names, so
  `--design-exit` runs once per call. Observed by AC16.
- **S36** — id 10. In step 9, unit 13 lands before unit 20, which rebases over its `loop.toml` and
  `record-kinds.toml` rows. Observed by AC27.
- **S37** — id 11. The ledger answers of unit 12 AC6, unit 9 AC12 and unit 6 AC3 each quote a
  backticked token that sits whole on its criterion's first line. Observed by AC25.
- **S38** — id 12. The coverage lens's read of sections through unit 9's `design_lib.py --section` is
  named in `COVERAGE_BRIEF` and in this unit's §3, and unit 16's ledger records the edge. Observed by
  AC15.
- **S39** — id 17. Unit 7's "254 past audits" is superseded by its AC4's derived population, whose
  count and command its research record states. Ledger note under unit 7 AC4. Observed by AC25.
- **S40** — id 26. Unit 9 AC10's command is scoped to the lens literal, the coverage brief, the probe policy
  and the address line: `sed -n '/^const SPEC_LENSES/,/^]/p'` piped to `grep -nE "section[- ][0-9]"`
  prints nothing, and so does the same grep over the other three, each a unit of
  `tools/workflows/instructions.toml`. Observed by AC15.
- **S41** — id 27. Unit 7's M1 maps an ordinal to its tag through unit 9 S7's `extract_section_ref`,
  imported by its instrument, never a third reader. Observed by AC24.
- **S42** — id 51. `design_lib.py --overlaps --record <slug>` and `plan_streams.py write <slug>` validate
  the slug by `backlog.SLUG_RE`, matched whole, the slug grammar that holds the lower-case initial, and
  refuse a slug whose README is absent, exit 2 and nothing written. Observed by AC8.

## 3. Non-goals (OUT)

- Any HIGH or BLOCKER of the audit: `TOOL-dIndexedDesign-31` to `-37`.
- Raising `LENS_SLOTS`, `REFUSAL_CEILINGS` or `cutoff_keys_armed` (§8 F2, F3).
- Rewriting a CLOSED spec's text: each repaired unit is answered in its ledger (§4), never re-specced.
- The report's left-shift gates and checklist entries; no clause of this build names them.

### Edges

- **consumes-from** `TOOL-dIndexedDesign-1` — S4, S6, S12, S26, S35: its hand-off arms, `_hopy`, `--audit-pins`, its per-unit call and `item.design.ready`
- **consumes-from** `TOOL-dIndexedDesign-2` — S4, S10, S11, S12, S21, S42: `--overlaps`, its record, `**overlaps**` payloads, `_ovpy` and `item.design.overlaps`
- **consumes-from** `TOOL-dIndexedDesign-3` — S3, S7, S12: the `review.design` read, which goes through the loop kit, and its refusal
- **consumes-from** `TOOL-dIndexedDesign-4` — S17, S28: its cutoff key and evidence grammar
- **consumes-from** `TOOL-dIndexedDesign-6` — S13, S15, S37: its ref reader, cutoff key and AC3
- **consumes-from** `TOOL-dIndexedDesign-7` — S4, S31, S39, S41: its instrument and `item.design.unit-spec`
- **consumes-from** `TOOL-dIndexedDesign-8` — S16, S29, S32: its cutoff key, fork join and preconditions
- **consumes-from** `TOOL-dIndexedDesign-9` — S19, S20, S24, S33, S34, S37, S38, S40: `design_lib.py --section`, its twins, review_replay and AC7, AC10, AC12
- **consumes-from** `TOOL-dIndexedDesign-10` — S8: `placement.py`'s subprocess
- **consumes-from** `TOOL-dIndexedDesign-12` — S25, S37: the bundle wrapper and AC6
- **consumes-from** `TOOL-dIndexedDesign-13` — S27, S36: the MUST test and step 9
- **consumes-from** `TOOL-dIndexedDesign-14` — S23: the `bug-class-intent` verdict
- **consumes-from** `TOOL-dIndexedDesign-15` — S4, S18, S42: `plan-streams.js`, S10's `plan` entry, `plan_streams.py write` and `item.design.streams`
- **consumes-from** `TOOL-dIndexedDesign-16` — S1, S2, S3, S5, S9, S12, S14, S22, S38: `check_design_exit`, `derive_ready_state`, `--design-exit` and `coverage-lens`
- **consumes-from** `TOOL-dIndexedDesign-20` — S30, S36: the revision binding and step 9
- **consumes-from** `TOOL-dIndexedDesign-35` — S14, S38: the coverage stage and `COVERAGE_BRIEF`
- **consumes-from** `TOOL-dIndexedDesign-37` — S11, S21: `check_meet_path`, which `--overlaps` and its payload rule call
- **consumes-from** external — `tools/memory-tree/record_kinds.py#add_record_kind` and its generated kind region, with `--purpose` and the column flags (S9); the opt-in table of `tools/loop/breakpoints.py#read_stage_review`, whose order S3 reads; `TYPED_RECORD_KINDS` in `tools/memory-tree/tree_lib.py` and `tools/memory-tree/build_records.py`; the `gov-planner` role; `tools/roles/spawn-guard.js#checkHarnessLanded`, which S2 waits on; each landed
- **consumes-from** `TOOL-dIndexedDesign-39` — §8 F1's premise: from unit 16's pass tip the harness holds the lens bound, so the window is only the lack of a reading (id 1)
- **consumes-from** `TOOL-dIndexedDesign-44` — S2's `coverage: 'only'` reading, whose record that unit's counts let the run write (id 26)
- **hands-off** `TOOL-dIndexedDesign-40` — S15 to S17, which that unit lands in the passes of units 6, 8 and 4, so this unit's pass writes none of them and AC12 finds them true (id 2)
- **hands-off** `TOOL-dIndexedDesign-41` — S5 to S7, which that unit lands in the passes of units 16, 1 and 3 with no net `fail` site, so AC5 finds them true (id 3)
- **hands-off** `TOOL-dIndexedDesign-46` — the items and criteria the audit's minors land on; that unit's S12 keeps S4's one stand-in row, so this unit's pass deletes none (ids 4, 5, 6, 8, 9, 10, 15, 16, 18, 19, 22, 23, 24, 25, 28, 30 and 38)
- **consumes-from** `TOOL-dIndexedDesign-50` — S2's `coverage: 'only'` reading, whose record the harness can write from unit 16's pass tip once that unit lands unit 44's counts there (id 3)
- **hands-off** `TOOL-dIndexedDesign-51` — S22 and S35, which that unit restates at this unit's pass: S22's exit-2 refusal sets `_dx_msg` and refuses through unit 41 S1's composed sites, adding no `fail` site (id 20)
- **hands-off** `TOOL-dIndexedDesign-52` — S3's `check_spec_audit_declared`, which that unit has refuse a present undated value and a cut-short conf, resting on S22's reading of exit 2 as a refusal (id 26)
- **hands-off** `TOOL-dIndexedDesign-53` — S5's one-site sentence and AC5's third clause, which that unit's S1 supersedes at this unit's pass: `check_design_exit` holds no `fail <n> "` (id 2)

## 4. Design

### Evidence

Read at `04fefcde5c`.

- `REFUSAL_CEILINGS` in `.memory-tree.conf` holds `tools/unattended/unattended.sh` at 352 and
  `check-arms.py --emit-floors` prints 352 (both PINNED there); `tools/memory-tree/check-arms.py#cmd_check`
  reds growth and wants a DECISIONS.md id for a raise.
- `tools/drift-audit/drift_report.py#build_cutoff_keys_armed` holds `cutoff_keys_armed` to the armed rows of
  the `date-cutoffs` ledger, which `ratchet.py widen` alone adds to.
- `tools/roles/spawn-guard.js#checkHarnessCall` admits a Workflow call only by a `harnesses` entry of
  `.claude/roles.json`, and only where the script's blob is its blob at the landed revision.
- `tools/workflows/replay_scorer.py` keys sections by integer or `[tag]`, and
  `tools/workflows/review_replay.py#print_score` joins with `":§"`.
- `tools/memory-tree/gen_build_index.py` sets `PROBE_TIMEOUT_SECONDS = 30` beside `run_probe`, the bound S25
  reuses, and `tools/memory-tree/backlog.py` holds `SLUG_RE`, the slug guard S42 calls.

### Ledger notes

Where an item supersedes a criterion or a sentence of a CLOSED unit, that unit's acceptance ledger
carries, at the close, a continuation line under the named criterion's answer, two spaces in: the label
`TOOL-dIndexedDesign-38 S<n>` and, on that one physical line, a backticked token of the item. A note is
never its own `- AC` line.

### Inventory

| Minted | Kind | Lexicon cell |
|---|---|---|
| `check_spec_audit_declared` | Python function, `gen_build_index.py` | `py.function`, answered OK by `lexicon.py --suggest` |
| `resolve_policy_kit` | shell function, `lib-unattended.sh` | `sh.function`, answered OK by `lexicon.py --suggest` |
| `blocked` | `--audit-pins` verdict | none |
| `coverage-lens`, `overlap` | registry rows, tuple members | none |
| `Policy`, `Read at` | `overlap` record fields | none |

### Migration

None: the three cutoff keys ship blank in the passes that add them (unit 40), and no record is rewritten.

### Rollout

The pass lands every item but S2 at order 17, those §2 names as needing no code already standing there. S2 is one act after the landing (§8 F5); the window before it
passes under the owner's `warn` of §8 F1. The close reads the ledgers.

### Files touched (estimate)

- `tools/memory-tree/design_lib.py`: S10, S11, S13, S21, S25, S28, S29, S42
- `tools/memory-tree/tree_lib.py`, `tools/memory-tree/build_records.py`, `tools/memory-tree/record-kinds.toml`: S9, S10, S27
- `tools/memory-tree/gen_build_index.py`: S3, S26, S27
- `tools/memory-tree/plan_streams.py`: S42
- `tools/memory-tree/check-memory-hygiene.sh`, `tools/memory-tree/check-memory-hygiene.test.sh`: S21
- `tools/memory-tree/marker-contract.test.sh`: S24
- `tools/memory-tree/HYGIENE.template.md`, render `memory/HYGIENE.md`: S9
- `tools/unattended/unattended.sh`, `tools/unattended/lib-unattended.sh`, `tools/unattended/unattended.test.sh`: S12, S22, S26, S35
- `tools/check-spec-tokens.test.sh`: S10 and S42, its overlap arms, whose build slugs the slug grammar refuses
  and which read the old value line
- `tools/memory-tree/README.md`, and `tools/memory-tree/SPEC-TEMPLATE.template.md` with its render
  `memory/TEMPLATE-SPEC.md`: the documents an author reads, which state the rules S21, S23, S27 and S28 change
- `help/reuse.md`, `help/experiments.md`, `help/policy.md`: the same rules, and S26's
- `tools/workflows/README.md`: S14, which writes this file alone, the review suite's shape arm being written by
  TOOL-dIndexedDesign-16's pass
- `tools/workflows/tier2-review.template.js`, `tools/workflows/unattended-build.template.js`, renders `tools/workflows/tier2-review.js` and `tools/workflows/unattended-build.js`: S20, S38
- `tools/workflows/instructions.toml`: S20
- `tools/workflows/replay_scorer.py`: S23
- `tools/loop/loop.toml`: S4
- `memory/builds/dIndexedDesign/build/`: the ledger notes, unit 7's instrument (S31, S41) and its measurement
  record, read again since S31 changes what the instrument counts
- `memory/project/shell-role.txt`, the shell ledger, with its widen record in the build's `build/` folder
- `memory/builds/dIndexedDesign/reviews/`: S2's record

### Alternatives rejected

- **Two batches.** Lost to M6 clause 1: `design_lib.py` and `unattended.sh` sit in every candidate
  split, and S5 to S7 and S15 to S17 share `.memory-tree.conf`.
- **Fold each fix into its unit's spec.** Lost to the owner's 2026-10-05 ruling M4 records: none is
  folded.

## 5. Production-readiness checklist

- security — S42 validates a slug at two write boundaries; S2 loosens no spawn guard; S25 bounds a
  subprocess; S18 reads the harness admission TOOL-dIndexedDesign-15 S10 widens by one named script.
- perf / scale — S35 runs `--design-exit` once per call instead of once per unit.
- error / empty / loading states — S22, S25 and S42 turn silent passes into named refusals.
- observability — every refusal names its cause; S23 prints the parsed count it ruled on.
- risks — S2's act follows the landing, so coverage is read as `warn`, by the owner's act at unit 16's pass
  (§8 F1), for the rest of the run; AC2 shows whether the reading came.
- testing — AC1 to AC27, by probe, fixture or ledger; the arms §7 declares.
- migration — none (§4).
- user docs — `help/reuse.md`, `help/experiments.md` and `help/policy.md`; `tools/workflows/README.md` is S14's.

## 6. Acceptance criteria

- **AC1** — When `git show <p>^:tools/unattended/unattended.sh` and `git show <p>:tools/unattended/unattended.sh`
  are each piped to `sed -n '/^plan_state()/,/^}/p'`, `<p>` being unit 16's pass commit, the two
  slices are identical, and unit 16's ledger holds the S1 note. Red when: unit 16 changed the slice.
  permission: at the close.
- **AC2** — When `python gen_build_index.py --design-exit dIndexedDesign` runs once S2's record is committed,
  it prints no `· none` lens line, and `git log --diff-filter=A` over `memory/builds/dIndexedDesign/reviews/`
  shows a `coverage-lens` record committed after the landing that carries unit 35's stage.
  Red when: a roster unit has no reading. permission: after the landing (§8 F5); the close files the run as an
  ask of this build.
- **AC3** — When `--design-exit` runs under `with-spec-audit` over a fixture whose `.governance/policy.toml`
  sets `review.design = "owed"` and whose README has no `spec-audit:`, it prints a lens line; over one
  that sets `review.design = "off"` and whose README carries `spec-audit: 2026-10-01`, it prints none.
  Red when: the policy opt-in owes no reading, or the README key declares an audit under `off`.
- **AC4** — When a `python -c` `tomllib` read of `loop.toml` lists `[[stand-in]]` rows, none names
  `item.design.overlaps`, `item.design.unit-spec` or `item.design.streams`, `item.design.ready`'s stands as
  unit 46 S12 keeps it, and each item's `witness` names its reader. Red when: a witness names no reader.
- **AC5** — When `python check-arms.py --emit-floors` runs in the memory-tree kit, it prints
  `tools/unattended/unattended.sh` at or under its `REFUSAL_CEILINGS` figure, which this pass leaves, and `check_design_exit`'s
  body holds one `fail 49 "`. Red when: the census grows or a design refusal calls `fail` itself.
- **AC6** — When `grep -c ">>> resolve_bash_py" placement.py` runs in the loop kit it prints 0,
  `grep -n "resolve_bash(" placement.py` prints `run_unattended_verb`'s call, and a `repeat` fixture whose
  `--resolve` names the real fixture playbook passes through it.
  Red when: a bare `bash` runs the script, or a second copy lands.
- **AC7** — When `python record_kinds.py --check` runs at the pass tip, it lists `coverage-lens` with
  tag `record.coverage-lens`, its purpose, layer, home, lifecycle and readers, and exits 0; a
  `python -c` `tomllib` read of `record-kinds.toml` finds the `overlap` row; and `tree_lib.read_bindings`
  reads a scratch `coverage-lens` record and the record `--overlaps --record` writes as `bound`, kinds
  `coverage-lens` and `overlap`. Red when: either reads `malformed` or has no row, or the
  `coverage-lens` row lacks a column TOOL-dTotalRecall-16 or -18 requires.
- **AC8** — When `design_lib.py --overlaps` runs over two builds' specs sharing only `.memory-tree.conf`,
  it reports the pair, as `derive_parallel_step` reads `no` and `plan_streams.py check` reds arm (c);
  an `**overlaps**` bullet with payload `tools/` is refused and acknowledges nothing; and `--record ../x`
  and `--record tNope` each exit 2 writing nothing, as does `plan_streams.py write tNope`. Red when: the
  three joins disagree, a root payload acknowledges, or a bad slug writes.
- **AC9** — When `grep -c "resolve_policy_kit" lib-unattended.sh unattended.sh` runs in the unattended kit,
  it counts the definition and one call site for each of units 1, 2 and 16, no `_hopy`, `_ovpy` or `_pk` assignment resolves
  the kit itself, and an absent policy kit makes the hand-off read refuse naming the miss. Red when: a
  caller resolves on its own.
- **AC10** — When a `python -c` reads one fixture spec holding a multi-byte character at HEAD and at a
  ref through unit 6's reader, the two texts are equal, and `grep -n "git show"` over `design_lib.py`
  prints no line of that reader. Red when: the ref read differs or spawns `git show`.
- **AC11** — When `grep -n "coverage=" README.md` runs in the workflows kit, it prints the `shape` bullet's
  field, and `python shape_run.py --parse-line "<line>"` in the memory-tree kit prints `coverage` for a shape
  line carrying `coverage=only`. Red when: either lags the line unit 16 writes.
- **AC12** — When `grep -E '^(SPEC_AGREEMENT|SPEC_FORK_RECORD|SPEC10_PROBE)_CUTOFF=""$' .memory-tree.conf`
  runs, it prints three lines, and a `python -c` count of non-blank `_CUTOFF` keys over the tracked root
  confs equals the count of `memory/project/date-cutoffs.txt` rows not at `99991231`. Red when: a key is
  armed past the pin. figure: both counts are DERIVED at the pass tip.
- **AC13** — When a Workflow payload naming `plan-streams.js` with `roles` is piped to `node spawn-guard.js` in a
  scratch clone whose default branch holds the pass tip, it is admitted, and a stub run of `plan-streams.js` without `roles` throws naming it. Red when: the hook
  denies the harness or a roleless call spawns.
- **AC14** — When a `python -c` calls replay_scorer's `measure_recall` at window 0 on two spec-audit items in
  one tagged section, it matches without a `TypeError`, and `print_score` prints `x.md:[section.scope]`.
  Red when: tags meet window arithmetic, or print bare or after `:§`.
- **AC15** — When `grep -nE "section[- ][0-9]"` runs over tier2-review's `SPEC_LENSES` literal (by
  `sed -n '/^const SPEC_LENSES/,/^]/p'`), over the texts of its coverage, probe-policy and `emit-spec` units in
  `instructions.toml`, and over unattended-build's `FOLD the confirmed findings` order, it prints nothing, and `COVERAGE_BRIEF` holds `design_lib.py --section`.
  Red when: a tier-dependent number remains.
- **AC16** — When `--phase BUILDING` and `--dispatch` run on a fixture whose committed policy file is
  invalid, and again with the policy kit absent, by a driver copy with no loop kit beside it, both refuse
  naming the exit; with the loop kit beside it the move is refused first by check 82, which cannot read
  `autonomy`, the dispatch names the exit, and the phase stands. A `bash -x` trace of `--phase BUILDING` over a
  three-unit roster shows one `--design-exit` run. Red when: an exit 2 admits, or `--design-exit` runs per unit.
- **AC17** — When `python replay_scorer.py --experiment <manifest>` scores a planted run whose arm parsed
  10 of 47 cases with high precision, it prints `unarmed — parsed 10 of 47`. Red when: it prints `armed`.
- **AC18** — When each S24 twin reads a scratch spec holding a tagged heading inside a fence and a
  numbered heading ending in CR, `extract_open_questions` and the reader of `S10_RE` by `python -c`,
  `plan_state` by the `sed -n` slice from `^plan_state()` to its closing brace of `unattended.sh`, and
  `read_consumes_from` by sourcing `lib-unattended.sh`, none reads the fenced one and each reads the CR
  one. Red when: a twin differs.
- **AC19** — When `design_lib.py --bundle feature.nope-not-a-tag` runs with `gov_tag.py` stubbed to exit 1
  with a traceback, it exits non-zero naming the tag and exit 1. Red when: empty output reads clean.
- **AC20** — When `gen_build_index.py --audit-pins tFix` reads a unit pinned at its revision by a record
  whose `## Verdict:` is `BLOCKED` and whose blockers name the unit, or name units that cannot be told apart, it
  prints `blocked`, and `--dispatch` under `ready-plus-audit` refuses it. Red when: it reads `current`.
- **AC21** — When unit 13's grader reads MUSTs whose symbol is only in a comment and only inside a longer
  identifier, each exits 1, a MUST on a TOML key exits 0; and unit 4's grammar admits
  `BUILD-METHOD.md:34-37` and refuses `the table above` naming the form. Red when: presence passes, or
  a line suffix reds.
- **AC22** — When `design_lib.py --decompose` runs over plants of a preference fork recorded `fact`, a
  `FACT-QUESTION` item recorded `preference` and `Class: preferences`, each is a finding. Red when: one
  admits.
- **AC23** — When `design_lib.py --reentry tFix --base <rev>` runs where a feature record is misnamed at
  base, it exits 2 naming it. Red when: it diffs as `interface added`.
- **AC24** — When unit 7's instrument runs `--fixture divergence`, where a `TOOL-tFix-12` commit precedes
  unit 1's, M2 takes unit 1's own commit, and `grep -c "extract_section_ref"` over the instrument prints
  at least 1. Red when: a substring match wins, or M1 maps ordinals itself. permission: at the close.
- **AC25** — When `grep -n "TOOL-dIndexedDesign-38 S"` runs over the acceptance ledgers of units 2, 3, 4,
  6, 7, 8, 9, 12 and 16 at the close, it prints the notes of S1, S3, S11, S15 to S17, S32 to S34 and
  S37 to S39, each under its criterion, and S37's carry a token found whole on that criterion's first
  line. Red when: a note is missing or is a `- AC` line of its own. permission: at the close.
- **AC26** — When a `python -c` resolves `x.md:AC2` and `x.md:section 5` over a scratch Tier-1 subject
  through review_replay, both print `section.acceptance`. Red when: either prints a number.
- **AC27** — When `git log --format=%s` lists the build's pass commits at the close, unit 13's precedes
  unit 20's. Red when: the order is reversed. permission: at the close.

## 7. Gates

`kit/dogfood doc parity` · `routed-commits selftest` · `pre-push run-log line` · `check-wiring self-test` · `verifier fan-out self-test` · `tier2-review self-test` · `unattended-build self-test` · `review-join self-test` · `codebase-map kit selftest` · `codebase-map gate coverage` · `codebase-map adopter e2e` · `recall floor` · `recall floor arms` · `runlog selftest` · `run-gates run-log line` · `lexicon naming predicates` · `transition-audit arms` · `straggler-guard arms` · `policy fixtures` · `memory hygiene` · `memory-hygiene self-test` · `build-index selftest` · `unattended kit gate` · `harness arms (fail branches armed or pinned)` · `drift-audit records` · `marker contracts` · `python resolver (behaviour + inline parity + idiom ban)` · `roles render wiring` · `spawn-guard self-test` · `review-replay selftest` · `govkit selftest` · `spec tokens (a spec's own names resolve)` · `driver populations (verbs rowed, free-text verbs driven, conf keys defaulted)` · `branch-guard self-test` · `drift-audit selftest` · `scratch-guard self-test`

The shape arm that parses a line carrying `coverage=only`, which AC11 rests on, landed with TOOL-dIndexedDesign-16's coverage stage, so this unit declares none.

New arm: tools/unattended/unattended.test.sh · covers AC9 AC16 · an absent policy kit and an invalid policy file under both verbs, by a driver copy with no loop kit beside it, staged by `check_design_exit` admitting on exit 2 · none
New arm: tools/memory-tree/marker-contract.test.sh · covers AC18 · the fourth contract's CRLF row and fenced row over every twin, staged by removing one twin's fence tracking · none
New arm: tools/memory-tree/check-memory-hygiene.test.sh · covers AC8 · an `**overlaps**` bullet with a root payload, staged by admitting any non-empty payload · none

## 8. Open questions

- **F1 — How does this build run pass the window between unit 16's pass and its first lens reading
  (id 2)?** After unit 16 lands, `--dispatch` refuses every unit with no `coverage-lens` reading under
  this repo's defaults, `design.coverage` `refuse` and `design.coverage.semantic` `every-exit`. No
  reading can be made until unit 35 lands, because unit 16's six-lens harness is denied by the
  agent-cap hook (report id 28), and unit 35's own dispatch is refused in that window. Options: (a) the
  owner commits `design.coverage = "warn"` to `.governance/policy.toml` on the run branch at unit 16's
  pass, and restores `refuse` once S2's record lands; the policy guard keeps that value from an agent.
  (b) A grace in `check_design_exit`: a unit whose newest pinning spec-audit record carries no
  `coverage=` field reads its lens line as `WARN`. Built here at order 17, it lands after the window,
  and it relaxes `design.coverage` for every unit audited before the lens. (c) Unit 16's S8 and S9 moved
  to the build's last order, the skeptic's second fix: a re-scope of unit 16, which no repair unit may
  make. Recommendation: (a), the one option that passes the window without weakening the gate for later
  builds. RESOLVED (owner, 2026-11-05): (a) the owner's `warn` at unit 16's pass. At unit 16's pass
  boundary the owner commits `design.coverage = "warn"` on the run branch, and restores `refuse` once
  S2's record lands.
- **F2 — Raise `REFUSAL_CEILINGS` or fold the sites (ids 13 to 15)?** Options: (a) raise by a dated
  decision; (b) fold into existing sites. (a) moves a declared ceiling the conf gives no run the terms to
  move (M3). RESOLVED (agent, 2026-10-28, delegated): (b), rung 3, the one survivor. widens: none · relaxes: none
- **F3 — Raise `cutoff_keys_armed` or ship the three keys blank (ids 30 to 32)?** Options: (a) raise 36 to
  39 with a reason; (b) ship blank and arm at an owner-attended landing. Every past raise was an owner
  ruling, so (a) is an owner turn. RESOLVED (agent, 2026-10-28, delegated): (b), rung 3; the arming is
  an ask for this build, accept line "the three keys armed and `cutoff_keys_armed` raised 36 to 39 by
  owner ruling". widens: none · relaxes: none
- **F4 — Change the `plan` entry here, or wait on ask TOOL-dIndexedDesign-27 to dBoundRoles (id 34)?**
  Options: (a) S18 here, as unit 5 changes the `research` entry; (b) make the ask a build-run
  precondition. (b) leaves the harness denied if the parent does not move. RESOLVED (agent, 2026-10-28,
  delegated): (a), rung 3, the most feature-rich survivor; it meets that ask's accept line. The change
  now lands in TOOL-dIndexedDesign-15 S10, the unit that lands the harness, and the ask is withdrawn.
  grants: PLAY-dClosedLoop-3 the `plan` entry's `driver`, `harness` and `stages`. widens: none · relaxes: none
- **F5 — When is S2's reading made, now that the spawn guard admits only a landed harness?** Options: (a)
  after the landing, the close filing the run as an ask, the route TOOL-dIndexedDesign-5 F6 takes; (b) in
  the run, the harness's three stages spawned directly from its unlanded prompts; (c) a guard exemption for
  the run's own branch. (c) loosens a security guard. (b) runs by hand what that guard refuses until the bar
  has read it, against M4's "as a `Workflow` script". (a) keeps F1's owner act as it is worded, `refuse`
  restored once S2's record lands, and lengthens the `warn` window to the landing; AC2's place "at the
  close" is what the tree no longer allows. RESOLVED (agent, 2026-12-26, delegated): (a). options: (a) > (b)
  > (c) · pick: (a) · admitted-by: principle.p18 · widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-28 · initial draft, the minors batch of the round-1 spec audit of this build: 31
  MEDIUM and 11 LOW findings by raw id, each its own scope item.
- rev-2 · 2026-10-28 · §3 · the Edges block gains the hands-off bullets mirroring the consumes-from
  edges of TOOL-dIndexedDesign-40, TOOL-dIndexedDesign-41 and TOOL-dIndexedDesign-46 and the
  consumes-from bullets mirroring the hands-off edges of TOOL-dIndexedDesign-39 and
  TOOL-dIndexedDesign-44, promoted by the round-1 spec audit of units 31 to 38; nothing else moved.
- rev-3 · 2026-10-28 · §3 · the Edges block gains the hands-off bullets mirroring the consumes-from
  edges of TOOL-dIndexedDesign-51, TOOL-dIndexedDesign-52 and TOOL-dIndexedDesign-53 and the
  consumes-from bullet mirroring the hands-off edge of TOOL-dIndexedDesign-50, promoted by the round-1
  spec audit of units 39 to 46; nothing else moved.
- rev-4 · 2026-11-05 · §2 S2 · §4 Rollout · §5 risks · §8 F1 · the owner resolved F1 to (a), by
  `2026-11-05-prompt-TOOL-dIndexedDesign-38-1-spec-writer`: the owner commits `design.coverage = "warn"`
  at unit 16's pass and restores `refuse` once S2's record lands; no design moved.
- rev-5 · 2026-11-05 · §2 S3, S9 · §3 Edges · §6 AC3, AC7 · S3 derives the opt-in from
  TOOL-dDeclaredLoop-19 S8's table in its order, `review.design` first and the README key only under
  `opt-in`, and AC3 plants `off` with a present README key; S9's `new` gains `--purpose`
  (TOOL-dTotalRecall-16 S2) and TOOL-dTotalRecall-18 S1's columns through its landed verb, and AC7
  reds a missing column, by the brief
  prompts/2026-11-05-prompt-TOOL-dIndexedDesign-1-parents-reground.md
- rev-6 · 2026-12-03 · §7 · the leg line spells the retired agent-cap self-test leg by the name `tools/gate-legs.json` holds for it, `spawn-guard self-test` and gains `driver populations (verbs rowed, free-text verbs driven, conf keys defaulted)`, `branch-guard self-test`, `drift-audit selftest`, `scratch-guard self-test`, each tripped by a path Files touched already names, as the spec-token checker named it at 7c685cecc, by the brief 2026-12-03-prompt-TOOL-dIndexedDesign-1-spec-tokens-brief; nothing else moved.
- rev-7 · 2026-12-04 · §2 S15, S18 · §3 Edges · §4 Evidence, Files touched · §5 security · §6 AC12 · §8 F4 · the external edge re-cites `tools/memory-tree/record_kinds.py#add_record_kind` and `tools/loop/breakpoints.py#read_stage_review` and drops the wait, S18's `plan` entry change moves to TOOL-dIndexedDesign-15 S10, read through the existing consumes-from edge, and the `cutoff_keys_armed` pin is re-cited to `tools/drift-audit/drift_report.py#build_cutoff_keys_armed` in place of line numbers the checker refuses, by the brief 2026-12-04-prompt-TOOL-dIndexedDesign-1-askfold-brief and the record 2026-12-04-build-TOOL-dIndexedDesign-1-askfold, rows 27, 36.
- rev-8 · 2026-12-26 · §2 S1 to S4, S7 to S10, S12, S14, S15, S19, S20, S24, S35, S40, S42 · §3, its Edges · §4 · §5 · AC2, AC4 to AC6, AC11 to AC15, AC18 · §7 · §8 F5 · §10 · the spawn guard admits only a landed harness, so S2 runs after the landing; S7 and S8 are served; one of S4's items holds a stand-in row; the census, the cutoff pin, the shape grammar, the scorer and the prompts have new homes; the leg line gains `govkit selftest`; units 2 and 15 write the witness of the overlaps and streams items, so S4 writes two, by the brief 2026-12-26-prompt-TOOL-dIndexedDesign-1-reground-brief.
- rev-9 · 2026-12-27 · §2 preamble, S10, S12, S13, S19, S22, S24, S29 · §3 Edges · §4 Inventory, Rollout, Files touched · §5 user docs · AC9, AC14, AC16 · §7 New arm · folds `2026-12-27-build-TOOL-dIndexedDesign-38-deviation-627`, `2026-12-27-build-TOOL-dIndexedDesign-38-deviation-628`, `2026-12-27-build-TOOL-dIndexedDesign-38-deviation-629`, `2026-12-27-build-TOOL-dIndexedDesign-38-deviation-630`, `2026-12-27-build-TOOL-dIndexedDesign-38-deviation-631`, `2026-12-27-build-TOOL-dIndexedDesign-38-deviation-632`, `2026-12-27-build-TOOL-dIndexedDesign-38-deviation-633` against the pass commit fdeaf90599: `print_score` keeps the bracketed tag TOOL-dIndexedDesign-9 landed; the policy resolver serves the reads of units 1, 2 and 16; with the loop kit the move is refused first by check 82; the fork join reds either mismatch of `FACT-QUESTION`; the overlap record requires `Policy` and `Read at`; Files touched gains the paths the repairs needed, `help/policy.md` among them as that commit holds it, and drops those the pass left alone; and the items earlier passes landed are named, by `2026-12-26-prompt-TOOL-dIndexedDesign-53-fold`.
- rev-10 · 2026-12-27 · §4 Files touched · §7 New arm · folds `2026-12-27-build-TOOL-dIndexedDesign-38-deviation-658` against the pass commit fdeaf90599: S14 wrote the workflows README alone, so the review suite leaves Files touched and its arm line leaves §7, TOOL-dIndexedDesign-16's pass having written both, by `2026-12-27-prompt-TOOL-dIndexedDesign-46-fold`.
- rev-11 · 2026-12-27 · §2 S26 · folds `2026-12-27-build-TOOL-dIndexedDesign-38-deviation-700` against TOOL-dIndexedDesign-16's pass commit 3c71f4f323: `--audit-pins` reads `blocked` for the units the record's blockers name, or for every unit it pins where those cannot be told apart, as the Design exit does, by `2026-12-27-prompt-TOOL-dIndexedDesign-16-fold`.
- rev-12 · 2026-12-27 · §6 AC20 · folds `2026-12-27-build-TOOL-dIndexedDesign-38-deviation-703` against TOOL-dIndexedDesign-16's pass commit 3c71f4f323: the criterion carries the condition S26 gained at rev-11, by `2026-12-27-prompt-TOOL-dIndexedDesign-16-fold`.

## 10. Reuse audit

Each item extends the seam its finding names: `resolve_kit_dir` and `resolve_index_generator` for S12,
`tree_lib.read_blobs_at` and `read_git_output` for S13 and S30, `run_unattended_verb` for S8,
`PROBE_TIMEOUT_SECONDS` for S25, `backlog.SLUG_RE` for S42, `check_meet_path` for S11 and S21, and
`record_kinds.py new` for S9. The probe
`python tools/codebase-map/reuse_lookup.py "resolve a sibling kit directory from the unattended driver"`
(retired since) ranked `resolve_kit_dir` second, the seam S12 builds on, beside
`resolve`, `kit_rel` and `kit_dir`, none a driver-side resolver of the policy kit; so S12 extends
`resolve_kit_dir` as `resolve_index_generator` already does, and no item
builds a seam that exists.

Recall terms used: `python tools/memory-recall/query.py "how were spec audit findings promoted into repair units placed beside the unit they repair" --terms "spec audit promoted finding repair unit order minors batch blocker high disposition rescope"`
