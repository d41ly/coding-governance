# TOOL-dBoundRoles-54 — unit 49's overlay check reads its expected side from the roster, one `house/<slot>.md` per role slot, never from the seed rule it is compared with

**Status:** CLOSED · rev-7 · 2026-11-22 · node d · Tier-2 · base 462d20f3 · streams tooling · order 6 · advances TOOL-dBoundRoles-27

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-26-build-TOOL-dBoundRoles-1-agent-ledger.md](../build/2026-10-26-build-TOOL-dBoundRoles-1-agent-ledger.md) | log | TOOL-dBoundRoles-1 TOOL-dBoundRoles-2 TOOL-dBoundRoles-3 TOOL-dBoundRoles-4 TOOL-dBoundRoles-5 TOOL-dBoundRoles-6 TOOL-dBoundRoles-7 TOOL-dBoundRoles-8 TOOL-dBoundRoles-9 TOOL-dBoundRoles-10 TOOL-dBoundRoles-11 TOOL-dBoundRoles-12 TOOL-dBoundRoles-13 TOOL-dBoundRoles-14 TOOL-dBoundRoles-15 TOOL-dBoundRoles-16 TOOL-dBoundRoles-17 TOOL-dBoundRoles-18 TOOL-dBoundRoles-19 TOOL-dBoundRoles-20 TOOL-dBoundRoles-21 TOOL-dBoundRoles-22 TOOL-dBoundRoles-23 TOOL-dBoundRoles-24 TOOL-dBoundRoles-25 TOOL-dBoundRoles-26 TOOL-dBoundRoles-37 TOOL-dBoundRoles-38 TOOL-dBoundRoles-39 TOOL-dBoundRoles-40 TOOL-dBoundRoles-41 TOOL-dBoundRoles-42 TOOL-dBoundRoles-43 TOOL-dBoundRoles-44 TOOL-dBoundRoles-45 TOOL-dBoundRoles-46 TOOL-dBoundRoles-47 TOOL-dBoundRoles-48 TOOL-dBoundRoles-49 TOOL-dBoundRoles-50 TOOL-dBoundRoles-51 TOOL-dBoundRoles-52 TOOL-dBoundRoles-53 TOOL-dBoundRoles-55 TOOL-dBoundRoles-56 TOOL-dBoundRoles-57 TOOL-dBoundRoles-58 TOOL-dBoundRoles-59 TOOL-dBoundRoles-60 TOOL-dBoundRoles-61 TOOL-dBoundRoles-62 TOOL-dBoundRoles-63 TOOL-dBoundRoles-64 TOOL-dBoundRoles-65 TOOL-dBoundRoles-66 TOOL-dBoundRoles-67 TOOL-dBoundRoles-68 TOOL-dBoundRoles-69 TOOL-dBoundRoles-81 TOOL-dBoundRoles-82 TOOL-dBoundRoles-83 TOOL-dBoundRoles-84 TOOL-dBoundRoles-85 TOOL-dBoundRoles-86 TOOL-dBoundRoles-87 TOOL-dBoundRoles-88 TOOL-dBoundRoles-89 TOOL-dBoundRoles-90 TOOL-dBoundRoles-91 TOOL-dBoundRoles-92 TOOL-dBoundRoles-93 TOOL-dBoundRoles-95 TOOL-dBoundRoles-96 |
| [2026-10-26-build-TOOL-dBoundRoles-54-deviation-541.md](../build/2026-10-26-build-TOOL-dBoundRoles-54-deviation-541.md) | deviation | — |
| [2026-10-26-build-TOOL-dBoundRoles-54-deviation-542.md](../build/2026-10-26-build-TOOL-dBoundRoles-54-deviation-542.md) | deviation | — |
| [2026-11-22-build-TOOL-dBoundRoles-54-1-acceptance-ledger.md](../build/2026-11-22-build-TOOL-dBoundRoles-54-1-acceptance-ledger.md) | journal | — |
| [2026-11-22-build-TOOL-dBoundRoles-54-1-builder-return.md](../build/2026-11-22-build-TOOL-dBoundRoles-54-1-builder-return.md) | journal | — |
| [2026-11-22-build-TOOL-dBoundRoles-54-2-builder-return.md](../build/2026-11-22-build-TOOL-dBoundRoles-54-2-builder-return.md) | journal | — |
| [2026-11-22-build-TOOL-dBoundRoles-54-deviation-543.md](../build/2026-11-22-build-TOOL-dBoundRoles-54-deviation-543.md) | deviation | — |
| [2026-11-22-build-TOOL-dBoundRoles-54-widen-6.md](../build/2026-11-22-build-TOOL-dBoundRoles-54-widen-6.md) | widen | — |
| [2026-11-22-build-TOOL-dBoundRoles-54-widen-7.md](../build/2026-11-22-build-TOOL-dBoundRoles-54-widen-7.md) | widen | — |
| [2026-11-29-build-TOOL-dBoundRoles-1-runlog-062906ff.md](../build/2026-11-29-build-TOOL-dBoundRoles-1-runlog-062906ff.md) | log | TOOL-dBoundRoles-1 TOOL-dBoundRoles-2 TOOL-dBoundRoles-3 TOOL-dBoundRoles-4 TOOL-dBoundRoles-5 TOOL-dBoundRoles-6 TOOL-dBoundRoles-7 TOOL-dBoundRoles-8 TOOL-dBoundRoles-9 TOOL-dBoundRoles-10 TOOL-dBoundRoles-11 TOOL-dBoundRoles-12 TOOL-dBoundRoles-13 TOOL-dBoundRoles-14 TOOL-dBoundRoles-15 TOOL-dBoundRoles-16 TOOL-dBoundRoles-17 TOOL-dBoundRoles-18 TOOL-dBoundRoles-19 TOOL-dBoundRoles-20 TOOL-dBoundRoles-21 TOOL-dBoundRoles-22 TOOL-dBoundRoles-23 TOOL-dBoundRoles-24 TOOL-dBoundRoles-25 TOOL-dBoundRoles-26 TOOL-dBoundRoles-37 TOOL-dBoundRoles-38 TOOL-dBoundRoles-39 TOOL-dBoundRoles-40 TOOL-dBoundRoles-41 TOOL-dBoundRoles-42 TOOL-dBoundRoles-43 TOOL-dBoundRoles-44 TOOL-dBoundRoles-45 TOOL-dBoundRoles-46 TOOL-dBoundRoles-47 TOOL-dBoundRoles-48 TOOL-dBoundRoles-49 TOOL-dBoundRoles-50 TOOL-dBoundRoles-51 TOOL-dBoundRoles-52 TOOL-dBoundRoles-53 TOOL-dBoundRoles-55 TOOL-dBoundRoles-56 TOOL-dBoundRoles-57 TOOL-dBoundRoles-58 TOOL-dBoundRoles-59 TOOL-dBoundRoles-60 TOOL-dBoundRoles-61 TOOL-dBoundRoles-62 TOOL-dBoundRoles-63 TOOL-dBoundRoles-64 TOOL-dBoundRoles-65 TOOL-dBoundRoles-66 TOOL-dBoundRoles-67 TOOL-dBoundRoles-68 TOOL-dBoundRoles-69 TOOL-dBoundRoles-81 TOOL-dBoundRoles-82 TOOL-dBoundRoles-83 TOOL-dBoundRoles-84 TOOL-dBoundRoles-85 TOOL-dBoundRoles-86 TOOL-dBoundRoles-87 TOOL-dBoundRoles-88 TOOL-dBoundRoles-89 TOOL-dBoundRoles-90 TOOL-dBoundRoles-91 TOOL-dBoundRoles-92 TOOL-dBoundRoles-93 TOOL-dBoundRoles-95 TOOL-dBoundRoles-96 |
| [2026-10-26-prompt-TOOL-dBoundRoles-1-parents-crosscheck.md](../prompts/2026-10-26-prompt-TOOL-dBoundRoles-1-parents-crosscheck.md) | research | TOOL-dBoundRoles-1 TOOL-dBoundRoles-2 TOOL-dBoundRoles-3 TOOL-dBoundRoles-5 TOOL-dBoundRoles-6 TOOL-dBoundRoles-9 TOOL-dBoundRoles-11 TOOL-dBoundRoles-12 TOOL-dBoundRoles-14 TOOL-dBoundRoles-15 TOOL-dBoundRoles-16 TOOL-dBoundRoles-17 TOOL-dBoundRoles-20 TOOL-dBoundRoles-21 TOOL-dBoundRoles-22 TOOL-dBoundRoles-23 TOOL-dBoundRoles-24 TOOL-dBoundRoles-25 TOOL-dBoundRoles-37 TOOL-dBoundRoles-42 TOOL-dBoundRoles-43 TOOL-dBoundRoles-49 TOOL-dBoundRoles-50 TOOL-dBoundRoles-55 TOOL-dBoundRoles-56 TOOL-dBoundRoles-57 TOOL-dBoundRoles-58 TOOL-dBoundRoles-59 TOOL-dBoundRoles-60 TOOL-dBoundRoles-62 TOOL-dBoundRoles-63 TOOL-dBoundRoles-64 TOOL-dBoundRoles-66 TOOL-dBoundRoles-69 |
| [2026-11-22-prompt-TOOL-dBoundRoles-14-spec-tokens-a-brief.md](../prompts/2026-11-22-prompt-TOOL-dBoundRoles-14-spec-tokens-a-brief.md) | journal | TOOL-dBoundRoles-14 TOOL-dBoundRoles-2 TOOL-dBoundRoles-1 TOOL-dBoundRoles-21 TOOL-dBoundRoles-37 TOOL-dBoundRoles-22 TOOL-dBoundRoles-49 TOOL-dBoundRoles-16 TOOL-dBoundRoles-55 TOOL-dBoundRoles-15 |
| [2026-11-22-prompt-TOOL-dBoundRoles-49-reground-f-brief.md](../prompts/2026-11-22-prompt-TOOL-dBoundRoles-49-reground-f-brief.md) | journal | TOOL-dBoundRoles-49 TOOL-dBoundRoles-16 TOOL-dBoundRoles-55 |
| [2026-11-22-prompt-TOOL-dBoundRoles-54-build-brief.md](../prompts/2026-11-22-prompt-TOOL-dBoundRoles-54-build-brief.md) | journal | — |
| [2026-11-22-prompt-TOOL-dBoundRoles-54-fix-1-spec-writer.md](../prompts/2026-11-22-prompt-TOOL-dBoundRoles-54-fix-1-spec-writer.md) | journal | — |
| [2026-11-22-prompt-TOOL-dBoundRoles-54-fix-2-spec-writer.md](../prompts/2026-11-22-prompt-TOOL-dBoundRoles-54-fix-2-spec-writer.md) | journal | — |
| [2026-11-22-prompt-TOOL-dBoundRoles-54-spec-fix-1-brief.md](../prompts/2026-11-22-prompt-TOOL-dBoundRoles-54-spec-fix-1-brief.md) | journal | — |
| [2026-11-22-prompt-TOOL-dBoundRoles-54-spec-fix-2-brief.md](../prompts/2026-11-22-prompt-TOOL-dBoundRoles-54-spec-fix-2-brief.md) | journal | — |
| [2026-10-26-review-TOOL-dBoundRoles-52-spec-audit-round1.md](../reviews/2026-10-26-review-TOOL-dBoundRoles-52-spec-audit-round1.md) | spec-audit | TOOL-dBoundRoles-55 TOOL-dBoundRoles-52 TOOL-dBoundRoles-53 TOOL-dBoundRoles-56 TOOL-dBoundRoles-57 TOOL-dBoundRoles-58 |
| [2026-11-24-review-TOOL-dBoundRoles-1-closing-diff-review-round1.md](../reviews/2026-11-24-review-TOOL-dBoundRoles-1-closing-diff-review-round1.md) | diff-review | TOOL-dBoundRoles-1 TOOL-dBoundRoles-2 TOOL-dBoundRoles-3 TOOL-dBoundRoles-4 TOOL-dBoundRoles-5 TOOL-dBoundRoles-6 TOOL-dBoundRoles-7 TOOL-dBoundRoles-8 TOOL-dBoundRoles-9 TOOL-dBoundRoles-10 TOOL-dBoundRoles-11 TOOL-dBoundRoles-12 TOOL-dBoundRoles-13 TOOL-dBoundRoles-14 TOOL-dBoundRoles-15 TOOL-dBoundRoles-16 TOOL-dBoundRoles-17 TOOL-dBoundRoles-18 TOOL-dBoundRoles-19 TOOL-dBoundRoles-20 TOOL-dBoundRoles-21 TOOL-dBoundRoles-22 TOOL-dBoundRoles-23 TOOL-dBoundRoles-24 TOOL-dBoundRoles-25 TOOL-dBoundRoles-26 TOOL-dBoundRoles-37 TOOL-dBoundRoles-38 TOOL-dBoundRoles-39 TOOL-dBoundRoles-40 TOOL-dBoundRoles-41 TOOL-dBoundRoles-42 TOOL-dBoundRoles-43 TOOL-dBoundRoles-44 TOOL-dBoundRoles-45 TOOL-dBoundRoles-46 TOOL-dBoundRoles-47 TOOL-dBoundRoles-48 TOOL-dBoundRoles-49 TOOL-dBoundRoles-50 TOOL-dBoundRoles-51 TOOL-dBoundRoles-52 TOOL-dBoundRoles-53 TOOL-dBoundRoles-55 TOOL-dBoundRoles-56 TOOL-dBoundRoles-57 TOOL-dBoundRoles-58 TOOL-dBoundRoles-59 TOOL-dBoundRoles-60 TOOL-dBoundRoles-61 TOOL-dBoundRoles-62 TOOL-dBoundRoles-63 TOOL-dBoundRoles-64 TOOL-dBoundRoles-65 TOOL-dBoundRoles-66 TOOL-dBoundRoles-67 TOOL-dBoundRoles-68 TOOL-dBoundRoles-69 TOOL-dBoundRoles-81 TOOL-dBoundRoles-82 TOOL-dBoundRoles-83 TOOL-dBoundRoles-84 TOOL-dBoundRoles-85 |

<!-- /gen:spec-records -->

## 1. Goal

The round-1 spec audit of the seven promoted specs 45 to 51
(`memory/builds/dBoundRoles/reviews/2026-10-26-review-TOOL-dBoundRoles-45-spec-audit-round1.md`) confirmed
finding **id 14 at HIGH**, report item **H2**. Id 40 shares the item at HIGH and takes
`TOOL-dBoundRoles-55`.

Id 14 is the grounding face of the item. `TOOL-dBoundRoles-49` S3 checks that every entry of the
`overlays` set `derive_roles_expected` returns is the source of one roles seed row of the default plan.
`TOOL-dBoundRoles-37` S1 defines `overlays` as the `house/*.md` includes of the descriptor's seed rows,
and `planned_writes` builds those rows from the same includes: a list include's pool is
`tools/govkit/govkit.py#rule_sources`' paths, returned by `tools/govkit/govkit.py#resolve_rule_pool`
unchecked, one plan row each. Both sides come from one `[[files]]` seed rule in
`tools/roles/kit.toml@b9102919:38-43`, so 49
AC2, which drops an overlay's seed row, removes it from both sides and is red against a correct build,
and 49 §4's claim that S3 ties the figure to the roster is false: a role added with no seeded overlay,
or an include removed while its file stays, passes.

This unit derives S3's expected side from the roster, independent of the seed rule, and restates 49's
criterion for it. It repairs `TOOL-dBoundRoles-49` and builds one step after it (order 6).

## 2. Scope (IN)

- **S1** — The expected side, `derive_overlay_expected(kit)` in `tools/govkit/selftest.py`: the set
  `house/<slot>.md` for every slot of the installed kit's roster, read through the same
  `roles_lib.load_roles` load `TOOL-dBoundRoles-37` S1 makes. Every slot counts, `agent: false`
  included. Where unit 37 left that load inline, this pass lifts it into `load_kit_roster`, which both
  derivations, `derive_roles_expected` and `derive_overlay_expected`, call, so the selftest holds one
  loader. At HEAD `6f93ab7fd` unit 37 is built and the load is inline in
  `tools/govkit/selftest.py#derive_roles_expected`, which keeps only the agent-true slots, and which
  `check_roles_install` and unit 49's S3 check both call. Observed by AC1.
- **S2** — The compare, both ways. S3 of unit 49 compares S1's set with the `src` of every roles-kit row
  `derive_seed_expected` returns whose source matches `house/*.md`. A row's `src` is the repo path
  `tools/roles/house/<file>`, since `read_descriptors` homes the kit and `rule_sources` joins the include
  to that home, so the compare reads its `house/<file>` tail. A slot whose overlay is not seeded
  reds naming the slot; a seeded overlay no slot owns reds naming the file. Each failure prints both
  sets. Observed by AC1 and AC2.
- **S3** — Unit 49's criterion is superseded by a record, not edited. `TOOL-dBoundRoles-49`'s spec is
  CLOSED at rev-5 and `doc.build-method#m4-the-spec-audit-owed-only-where-the-build-or-its-project-declares-it`
  freezes a CLOSED spec, so the pass edits no line of it. This
  spec's AC2 is unit 49's AC2 restated for S1's set. Before it edits the check, the pass writes one
  deviation record, `memory/builds/dBoundRoles/build/2026-11-22-build-TOOL-dBoundRoles-54-deviation-543.md`,
  in memory hygiene's deviation grammar, graded under the build's deviation values `report` and
  `author-recorded`. Its fields: Departs from `TOOL-dBoundRoles-49@rev-5` [AC2], the criterion bracket outside the code span as
  `tools/memory-tree/deviation_join.py#DEPARTS` admits it; Hand-off `spec-revised`;
  Cause `review finding`; Risk `stricter`; Approver `spec writer`, citing this spec's §8 F3 and the
  `author-recorded` value; Follow-through `new unit TOOL-dBoundRoles-54`; Caused-by `TOOL-dBoundRoles-54`.
  Its Before quotes unit 49's AC2 and its §4 "Why two checks" claim that S3 ties the figure to the
  roster. Its After says both are superseded by this spec's AC2 and S1's roster set. Its Reason says
  the frozen spec cannot carry the restatement, since M4 corrects a CLOSED spec only by a unit on top.
  Observed by AC3.

## 3. Non-goals (OUT)

- The empty-set refusal and S3's end at unit 19, where the house files leave the kit:
  `TOOL-dBoundRoles-55`'s, for id 40.
- `derive_roles_expected` and its `agents` set: `TOOL-dBoundRoles-37`'s, read here.
- A tracked-file side, house files present with no role and no include. A stray file seeds nothing and
  previews nothing, and S2 reds every overlay that is seeded without a role.
- The seed-count check of 49 S2.

### Edges

- **consumes-from** `TOOL-dBoundRoles-49` — S3's check and `derive_seed_expected`, whose expected side S1 replaces (id 14)
- **consumes-from** `TOOL-dBoundRoles-37` — the installed kit's `roles_lib.load_roles` load inside `derive_roles_expected`, which S1 reads every slot through (id 14)
- **hands-off** `TOOL-dBoundRoles-55` — `derive_overlay_expected` and S2's compare, which unit 55 makes refuse an empty expected set and ends at unit 19 (ids 14 and 40)
- **hands-off** `TOOL-dBoundRoles-60` — S1, S2, AC1 to AC3, §4 and §7, which unit 60 restates: one path form, a criterion red before the bump, no typed count, the arm's life to unit 19's pass and the write set (ids 5, 13, 26, 28, 32 and 35 of the round-1 audit of units 52 to 58)
- **hands-off** `TOOL-dBoundRoles-64` — §3, which unit 64 extends by the hands-off bullet for unit 63 (id 26 of the round-1 audit of units 61 to 63)

## 4. Design

### Evidence

Read at base `462d20f3` on 2026-10-26, and re-read at HEAD `a01362eb0` on 2026-11-22:

- `tools/roles/kit.toml@b9102919:38-43` lists every house overlay and `house/policy.toml` in one seed
  rule, eleven overlays at `a01362eb0` (`@b9102919:39-42`); `tools/govkit/govkit.py#resolve_rule_pool`
  returns a list include's `rule_sources` paths unchecked, one plan row each, and a probe of
  `gk.rule_sources` over the roles descriptor printed each as `tools/roles/house/<file>`.
- `tools/roles/agents/` holds one role file per slot and `tools/roles/house/` one `.md` overlay per slot,
  eleven each at `a01362eb0` (`ls tools/roles/agents tools/roles/house`); `gov-session.agent.md` sets
  `agent: false` and still has `house/gov-session.md`, so the agent-true set is not the overlay set.
  `tools/roles/roles_lib.py#load_roles` returned all eleven slots, `gov-session` included.
- `memory/builds/dBoundRoles/spec/2026-10-25-spec-TOOL-dBoundRoles-1.md` S2 seeds an empty overlay for
  each of its four new roles, and `TOOL-dWitnessedBar-23` S4, CLOSED, seeded
  `tools/roles/house/gov-tester.md`: one overlay per role is the convention every role-adding spec
  follows.
- Re-probed at HEAD `6f93ab7fd` on 2026-11-22: `gk.rule_sources` over the roles descriptor still prints
  each overlay as `tools/roles/house/<file>`; `tools/govkit/selftest.py#derive_seed_expected` returns
  rows carrying `kit` and `src`; and the roster and the overlays number thirteen each
  (`ls tools/roles/agents tools/roles/house`). `memory/builds/dBoundRoles/spec/2026-10-26-spec-TOOL-dBoundRoles-49.md`
  is CLOSED at rev-5, by `fa3e705e1`.
- `tools/memory-tree/deviation_join.py#FOLLOW` admits `amends`, `supersedes`, `new unit`, `gap`, `ask` and
  `usage` as a Follow-through, so `report` is the build's grading policy, not a field value;
  `python tools/memory-tree/build_records.py read <record>` exits 1 naming a malformed field.

### What the check ties

| Break | Seed rule's own includes (49 rev-1) | Roster slots (S1) |
|---|---|---|
| include removed, file kept | passes | reds naming the slot |
| role added, no overlay seeded | passes | reds naming the slot |
| overlay seeded for no role | passes | reds naming the file |

### Inventory

Minted (`py.function`, each asked of `python tools/lexicon/lexicon.py --suggest <name> --as py.function`
at the pass):

- `derive_overlay_expected` — S1's set: `house/<slot>.md` for every slot `load_kit_roster` reads from
  the kit at its argument.
- `load_kit_roster` — the roster of the roles kit at its argument, `{slot: {path, keys, body}}`, read by
  that kit's own `roles_lib.load_roles`; the one loader both derivations call.
- `derive_overlay_drift` — S2's compare of S1's set with the `house/*.md` tails of the roles rows
  `derive_seed_expected` returns, both ways: the sorted slots whose overlay no row seeds, and the sorted
  seeded files no slot owns.

### Migration

None: no stored data changes.

### Rollout

Live at landing, at order 6, after unit 49 at order 5. `TOOL-dBoundRoles-16` holds order 6 and writes no
file this unit writes; `TOOL-dBoundRoles-55` shares the order, consumes from this unit and writes the same
file, so `--dispatch` holds it until this unit is CLOSED.

### Files touched (estimate)

- `tools/govkit/selftest.py`
- `memory/builds/dBoundRoles/build/2026-11-22-build-TOOL-dBoundRoles-54-deviation-543.md`, the
  deviation record of S3, named here for the dispatch write set

### Alternatives rejected

- **One overlay per agent-true slot, the report's first option.** It reds at base on `gov-session`,
  which is not an agent and has an overlay (§8 F2).
- **The kit's tracked `house/*.md` files.** Independent of the seed rule, but a role added with no
  overlay file passes, the case the report's consequence names (§8 F2).

## 5. Production-readiness checklist

- security — no new write path; the selftest reads a scratch target it built.
- perf / scale — one roster load, already made by unit 37's derivation.
- error / empty / loading states — an empty set is unit 55's refusal; each S2 failure names its slot or
  file.
- observability — failures print both sets and the difference.
- risks — a future role that deliberately has no overlay reds S2; its spec then states why, and S1 is
  where the exception lives.
- testing — AC1 to AC3 by probe and grep; the arm of §7 at the close.
- migration — none.
- user docs — none under `help/`: no user-facing surface changes.

## 6. Acceptance criteria

- **AC1** — When a `python -c` slice puts `tools/govkit` on `sys.path`, imports govkit's self-test module
  as a library and runs no suite, the form unit 49 AC1 uses, and calls `derive_overlay_expected` on the
  installed roles kit of a default target, it returns one house overlay path per role file, as many as
  that kit's `agents/` holds (eleven at `a01362eb0`, moved by unit 1's S2 and S3 before this pass); with
  a scratch kit copy carrying one more role file and no overlay, S2's compare names that slot.
  Red when: the expected side is read from the seed rule, so a role with no overlay passes.
  figure: the set is DERIVED from the roster at observation time.
  fixture: the target and the scratch kit copy are built under the run's scratch path by the probe.
- **AC2** — When the same probe removes the entry for `tools/roles/house/gov-builder.md` from the seed
  include of a scratch `kit.toml` while the file stays present and tracked and the role exists, S2's
  compare names `gov-builder`. This is unit 49's AC2 restated for S1's set, and it supersedes that
  criterion (S3).
  Red when: dropping an include removes the overlay from both sides at once.
- **AC3** — When `python tools/memory-tree/build_records.py read <S3's record path>` runs on the built
  tree over the deviation record S3 names, it exits 0 with no `malformed` row and prints a Departs from row naming
  `TOOL-dBoundRoles-49@rev-5`, an Approver row naming `author-recorded` and an After row naming this
  spec's AC2; and `git diff --name-only <the pass's base>..HEAD -- memory/builds/dBoundRoles/spec/2026-10-26-spec-TOOL-dBoundRoles-49.md`
  prints nothing.
  Red when: the record is absent or malformed, so unit 49's frozen AC2 still stands as the criterion of
  record for a check that compares the descriptor with itself; or the pass edits the CLOSED spec.

## 7. Gates

`govkit selftest` · `govkit refusal join` · `govkit acceptance matrix` · `recall floor` · `recall floor arms` · `lexicon naming predicates` · `policy fixtures` · `memory hygiene` · `spec tokens (a spec's own names resolve)`

New arm: tools/govkit/selftest.py · covers AC1 AC2 · the roster-side overlay compare, staged by restoring the expected side to the seed rule's includes, which turns AC2's dropped include green · none

## 8. Open questions

- **F1 — Which binding line does a unit the spec audit promoted carry?** Options: (a) `**Derived:**`
  naming `PLAY-dClosedLoop-2`; (b) a `part k/n` carry of the repaired unit's clause. Unit 49 carries no
  clause; veto 1 discards (b). RESOLVED (agent, 2026-10-26, delegated): (a), rung 3, the precedent
  `TOOL-dDeclaredLoop-36` §8 F1 set. widens: none · relaxes: none
- **F2 — Where does S3's expected side come from?** Options: (a) one overlay per role slot; (b) one per
  agent-true slot; (c) the kit's tracked `house/*.md` files. (b) reds at base on `gov-session`, so it
  fails a correct tree. (c) passes a role added with no overlay. (a) catches all three breaks of §4's
  table. RESOLVED (agent, 2026-10-26, delegated): (a), rung 3, the most feature-rich survivor.
  widens: none · relaxes: none
- **F3 — Where does unit 49's restated criterion live, now that unit 49 is CLOSED?** Options: (a) this
  spec's §6 carries it, and one deviation record in `build/` says unit 49's AC2 and its "Why two
  checks" claim are superseded; (b) the pass rev-bumps unit 49's CLOSED spec and widens its write set.
  (b) edits a frozen spec, which
  `doc.build-method#m4-the-spec-audit-owed-only-where-the-build-or-its-project-declares-it` forbids,
  and fails rev-5's own write set; (a) is M4's correction by a unit on top.
  RESOLVED (agent, 2026-11-22, delegated): (a), M3, the survivor, the first builder's route (a).
  widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-26 · initial draft, promoted from the round-1 spec audit of units 45 to 51, id 14
  (HIGH, item H2, shared with id 40), on the report's fix with the expected side read from every role
  slot.
- rev-2 · 2026-10-26 · §3 · the Edges block gains the bullet mirroring TOOL-dBoundRoles-60, the minors batch of the round-1 audit of units 52 to 58; nothing else moved.
- rev-3 · 2026-10-26 · §3 · the Edges block gains the bullet mirroring TOOL-dBoundRoles-64, the minors batch of the round-1 audit of units 61 to 63; nothing else moved.
- rev-4 · 2026-11-22 · §7 · the leg line gains `policy fixtures`, whose guard holds `tools/govkit/selftest.py`
  that §4 Files touched names, by `2026-11-22-prompt-TOOL-dBoundRoles-14-spec-tokens-a-brief`; nothing else
  moved.
- rev-5 · 2026-11-22 · §1 · §2 · §4 · §6 · S1 · S2 · AC1 · re-grounded at HEAD `a01362eb0` by
  `2026-11-22-prompt-TOOL-dBoundRoles-49-reground-f-brief`: the seed rule's citation moves from
  `tools/roles/kit.toml@f9c47b2b:35-39` to `@b9102919:38-43`, and `tools/govkit/govkit.py@bc180202:321-338` to `#rule_sources` and
  `#resolve_rule_pool`, which now pools a list include; the roster and the overlays are eleven, not ten,
  since TOOL-dWitnessedBar-23 seeded `gov-tester`, so AC1's "ten at base", which a correct build would
  fail, reads the count the kit holds; S2 states the row's `src` form, probed; S1 notes HEAD's inline
  load in `check_roles_install`. Unit 37's load and unit 49's `derive_seed_expected` were checked against
  their specs, not HEAD, and unit 1's roster change against its S2 and S3; nothing else moved.
- rev-6 · 2026-11-22 · §2 · §4 · §6 · §7 · §8 · S1 · S3 · AC2 · AC3 · F3 · by
  `2026-11-22-prompt-TOOL-dBoundRoles-54-fix-1-spec-writer` on
  `2026-11-22-build-TOOL-dBoundRoles-54-1-builder-return`: unit 49's spec is CLOSED and frozen, so S3
  writes deviation record 543 instead of bumping it; Files touched names that record; AC2 states it
  restates and supersedes unit 49's AC2; AC3 observes the record and an untouched spec 49; F3 records
  the route; §7 gains `recall floor`, whose guard holds `memory/` and so the record. The record's
  Follow-through is `new unit TOOL-dBoundRoles-54`, since `deviation_join.py#FOLLOW` refuses `report`,
  which stays the build's grading policy. Re-probed at
  `6f93ab7fd`, S1's HEAD note moves from an inline load in `check_roles_install` to the one in
  `#derive_roles_expected`, now built; S2, AC1 and AC2 held. Nothing else moved.
- rev-7 · 2026-11-22 · §2 · §4 · §8 · S1 · S3 · F3 · by
  `2026-11-22-prompt-TOOL-dBoundRoles-54-fix-2-spec-writer` on
  `2026-11-22-build-TOOL-dBoundRoles-54-2-builder-return`: F3's mark takes the conforming shape, `M3`
  outside the parenthesis as F1 and F2 spell it; S3's Departs from puts the `[AC2]` bracket outside the
  code span, as `tools/memory-tree/deviation_join.py#DEPARTS` admits; the Inventory names the two helpers the pass mints,
  `load_kit_roster` and `derive_overlay_drift`, each with its contract, and S1 says both derivations
  call `load_kit_roster`; the bare build-method M4 reference in S3 and F3 becomes its tag cite. Every
  criterion keeps its number. Nothing else moved.

## 10. Reuse audit

The seams are `TOOL-dBoundRoles-37`'s installed-kit roster load and `TOOL-dBoundRoles-49`'s
`derive_seed_expected`, both in `tools/govkit/selftest.py`; S1 reads the first and S2 compares with the
second. `python tools/codebase-map/reuse_lookup.py "expected house overlay set derived from the roster agent slots"`
ranked `roster`, `derive_baseline_additions`, `derive_clause_hash` and `derive_scope`, none an overlay
derivation, so no existing seam fits beyond the two named.

Recall terms used: `python tools/memory-recall/query.py "how is a seeded overlay count tied to the roles roster" --terms "house overlay seed rows planned_writes derive_roles_expected roster agent slot govkit selftest"`
