# TOOL-dFurnishedOrders-29 — the round-1 audit's 35 roles, hooks and runlog minors: one reader per value, bounded slot readers, the verifier hooks' failure paths and registries, and fixtures that read only what they plant

**Status:** CLOSED · rev-12 · 2026-12-23 · node d · Tier-2 · base 5ff43572 · streams tooling · order 22 · advances TOOL-dFurnishedOrders-21

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-26-build-TOOL-dFurnishedOrders-22-round1-fix-return.md](../build/2026-10-26-build-TOOL-dFurnishedOrders-22-round1-fix-return.md) | research | TOOL-dFurnishedOrders-22 TOOL-dFurnishedOrders-30 |
| [2026-10-27-build-TOOL-dFurnishedOrders-29-deviation-291.md](../build/2026-10-27-build-TOOL-dFurnishedOrders-29-deviation-291.md) | deviation | — |
| [2026-10-27-build-TOOL-dFurnishedOrders-29-deviation-292.md](../build/2026-10-27-build-TOOL-dFurnishedOrders-29-deviation-292.md) | deviation | — |
| [2026-10-28-build-TOOL-dFurnishedOrders-1-agent-ledger.md](../build/2026-10-28-build-TOOL-dFurnishedOrders-1-agent-ledger.md) | log | TOOL-dFurnishedOrders-1 TOOL-dFurnishedOrders-2 TOOL-dFurnishedOrders-3 TOOL-dFurnishedOrders-4 TOOL-dFurnishedOrders-5 TOOL-dFurnishedOrders-6 TOOL-dFurnishedOrders-7 TOOL-dFurnishedOrders-8 TOOL-dFurnishedOrders-9 TOOL-dFurnishedOrders-10 TOOL-dFurnishedOrders-11 TOOL-dFurnishedOrders-12 TOOL-dFurnishedOrders-13 TOOL-dFurnishedOrders-14 TOOL-dFurnishedOrders-15 TOOL-dFurnishedOrders-16 TOOL-dFurnishedOrders-17 TOOL-dFurnishedOrders-18 TOOL-dFurnishedOrders-19 TOOL-dFurnishedOrders-20 TOOL-dFurnishedOrders-22 TOOL-dFurnishedOrders-23 TOOL-dFurnishedOrders-24 TOOL-dFurnishedOrders-25 TOOL-dFurnishedOrders-26 TOOL-dFurnishedOrders-27 TOOL-dFurnishedOrders-28 TOOL-dFurnishedOrders-30 TOOL-dFurnishedOrders-31 TOOL-dFurnishedOrders-32 TOOL-dFurnishedOrders-33 TOOL-dFurnishedOrders-34 TOOL-dFurnishedOrders-35 TOOL-dFurnishedOrders-36 TOOL-dFurnishedOrders-37 TOOL-dFurnishedOrders-38 TOOL-dFurnishedOrders-39 TOOL-dFurnishedOrders-40 TOOL-dFurnishedOrders-41 TOOL-dFurnishedOrders-42 TOOL-dFurnishedOrders-43 TOOL-dFurnishedOrders-44 TOOL-dFurnishedOrders-45 TOOL-dFurnishedOrders-46 TOOL-dFurnishedOrders-47 TOOL-dFurnishedOrders-48 TOOL-dFurnishedOrders-49 TOOL-dFurnishedOrders-50 TOOL-dFurnishedOrders-51 TOOL-dFurnishedOrders-52 TOOL-dFurnishedOrders-53 TOOL-dFurnishedOrders-54 TOOL-dFurnishedOrders-55 TOOL-dFurnishedOrders-56 TOOL-dFurnishedOrders-57 TOOL-dFurnishedOrders-58 TOOL-dFurnishedOrders-59 TOOL-dFurnishedOrders-60 TOOL-dFurnishedOrders-61 |
| [2026-10-28-build-TOOL-dFurnishedOrders-29-deviation-293.md](../build/2026-10-28-build-TOOL-dFurnishedOrders-29-deviation-293.md) | deviation | — |
| [2026-11-05-build-TOOL-dFurnishedOrders-29-deviation-294.md](../build/2026-11-05-build-TOOL-dFurnishedOrders-29-deviation-294.md) | deviation | — |
| [2026-12-23-build-TOOL-dFurnishedOrders-29-1-acceptance-ledger.md](../build/2026-12-23-build-TOOL-dFurnishedOrders-29-1-acceptance-ledger.md) | journal | — |
| [2026-12-23-build-TOOL-dFurnishedOrders-29-deviation-849.md](../build/2026-12-23-build-TOOL-dFurnishedOrders-29-deviation-849.md) | deviation | — |
| [2026-12-23-build-TOOL-dFurnishedOrders-29-deviation-850.md](../build/2026-12-23-build-TOOL-dFurnishedOrders-29-deviation-850.md) | deviation | — |
| [2026-12-23-build-TOOL-dFurnishedOrders-29-deviation-851.md](../build/2026-12-23-build-TOOL-dFurnishedOrders-29-deviation-851.md) | deviation | — |
| [2026-12-23-build-TOOL-dFurnishedOrders-29-red-fix-26.md](../build/2026-12-23-build-TOOL-dFurnishedOrders-29-red-fix-26.md) | red-fix | — |
| [2026-12-23-build-TOOL-dFurnishedOrders-29-widen-41.md](../build/2026-12-23-build-TOOL-dFurnishedOrders-29-widen-41.md) | widen | — |
| [2026-12-23-build-TOOL-dFurnishedOrders-29-widen-42.md](../build/2026-12-23-build-TOOL-dFurnishedOrders-29-widen-42.md) | widen | — |
| [2026-12-23-build-TOOL-dFurnishedOrders-29-widen-49.md](../build/2026-12-23-build-TOOL-dFurnishedOrders-29-widen-49.md) | widen | — |
| [2026-12-24-build-TOOL-dFurnishedOrders-1-runlog-f4d57a71.md](../build/2026-12-24-build-TOOL-dFurnishedOrders-1-runlog-f4d57a71.md) | log | TOOL-dFurnishedOrders-1 TOOL-dFurnishedOrders-2 TOOL-dFurnishedOrders-3 TOOL-dFurnishedOrders-4 TOOL-dFurnishedOrders-5 TOOL-dFurnishedOrders-6 TOOL-dFurnishedOrders-7 TOOL-dFurnishedOrders-8 TOOL-dFurnishedOrders-9 TOOL-dFurnishedOrders-10 TOOL-dFurnishedOrders-11 TOOL-dFurnishedOrders-12 TOOL-dFurnishedOrders-13 TOOL-dFurnishedOrders-14 TOOL-dFurnishedOrders-15 TOOL-dFurnishedOrders-16 TOOL-dFurnishedOrders-17 TOOL-dFurnishedOrders-18 TOOL-dFurnishedOrders-19 TOOL-dFurnishedOrders-20 TOOL-dFurnishedOrders-22 TOOL-dFurnishedOrders-23 TOOL-dFurnishedOrders-24 TOOL-dFurnishedOrders-25 TOOL-dFurnishedOrders-26 TOOL-dFurnishedOrders-27 TOOL-dFurnishedOrders-28 TOOL-dFurnishedOrders-30 TOOL-dFurnishedOrders-31 TOOL-dFurnishedOrders-32 TOOL-dFurnishedOrders-33 TOOL-dFurnishedOrders-34 TOOL-dFurnishedOrders-35 TOOL-dFurnishedOrders-36 TOOL-dFurnishedOrders-37 TOOL-dFurnishedOrders-38 TOOL-dFurnishedOrders-39 TOOL-dFurnishedOrders-40 TOOL-dFurnishedOrders-41 TOOL-dFurnishedOrders-42 TOOL-dFurnishedOrders-43 TOOL-dFurnishedOrders-44 TOOL-dFurnishedOrders-45 TOOL-dFurnishedOrders-46 TOOL-dFurnishedOrders-47 TOOL-dFurnishedOrders-48 TOOL-dFurnishedOrders-49 TOOL-dFurnishedOrders-50 TOOL-dFurnishedOrders-51 TOOL-dFurnishedOrders-52 TOOL-dFurnishedOrders-53 TOOL-dFurnishedOrders-54 TOOL-dFurnishedOrders-55 TOOL-dFurnishedOrders-56 TOOL-dFurnishedOrders-57 TOOL-dFurnishedOrders-58 TOOL-dFurnishedOrders-59 TOOL-dFurnishedOrders-60 TOOL-dFurnishedOrders-61 TOOL-dFurnishedOrders-63 TOOL-dFurnishedOrders-72 TOOL-dFurnishedOrders-73 |
| [2026-12-24-build-TOOL-dFurnishedOrders-29-red-fix-34.md](../build/2026-12-24-build-TOOL-dFurnishedOrders-29-red-fix-34.md) | red-fix | — |
| [2026-12-24-build-TOOL-dFurnishedOrders-29-red-fix-36.md](../build/2026-12-24-build-TOOL-dFurnishedOrders-29-red-fix-36.md) | red-fix | — |
| [2026-10-26-prompt-TOOL-dFurnishedOrders-22-round1-fix-brief.md](../prompts/2026-10-26-prompt-TOOL-dFurnishedOrders-22-round1-fix-brief.md) | research | TOOL-dFurnishedOrders-22 TOOL-dFurnishedOrders-30 |
| [2026-10-28-prompt-TOOL-dFurnishedOrders-1-parents-crosscheck.md](../prompts/2026-10-28-prompt-TOOL-dFurnishedOrders-1-parents-crosscheck.md) | research | TOOL-dFurnishedOrders-1 TOOL-dFurnishedOrders-2 TOOL-dFurnishedOrders-3 TOOL-dFurnishedOrders-4 TOOL-dFurnishedOrders-5 TOOL-dFurnishedOrders-6 TOOL-dFurnishedOrders-7 TOOL-dFurnishedOrders-8 TOOL-dFurnishedOrders-9 TOOL-dFurnishedOrders-10 TOOL-dFurnishedOrders-11 TOOL-dFurnishedOrders-12 TOOL-dFurnishedOrders-13 TOOL-dFurnishedOrders-14 TOOL-dFurnishedOrders-15 TOOL-dFurnishedOrders-16 TOOL-dFurnishedOrders-17 TOOL-dFurnishedOrders-18 TOOL-dFurnishedOrders-19 TOOL-dFurnishedOrders-20 TOOL-dFurnishedOrders-22 TOOL-dFurnishedOrders-23 TOOL-dFurnishedOrders-24 TOOL-dFurnishedOrders-25 TOOL-dFurnishedOrders-26 TOOL-dFurnishedOrders-27 TOOL-dFurnishedOrders-28 TOOL-dFurnishedOrders-30 TOOL-dFurnishedOrders-31 TOOL-dFurnishedOrders-32 TOOL-dFurnishedOrders-33 TOOL-dFurnishedOrders-34 TOOL-dFurnishedOrders-37 TOOL-dFurnishedOrders-39 TOOL-dFurnishedOrders-41 TOOL-dFurnishedOrders-42 TOOL-dFurnishedOrders-45 TOOL-dFurnishedOrders-46 TOOL-dFurnishedOrders-48 TOOL-dFurnishedOrders-49 TOOL-dFurnishedOrders-50 TOOL-dFurnishedOrders-52 TOOL-dFurnishedOrders-53 TOOL-dFurnishedOrders-54 TOOL-dFurnishedOrders-55 TOOL-dFurnishedOrders-56 TOOL-dFurnishedOrders-58 TOOL-dFurnishedOrders-59 TOOL-dFurnishedOrders-60 TOOL-dFurnishedOrders-61 |
| [2026-10-28-prompt-TOOL-dFurnishedOrders-1-parents-reground.md](../prompts/2026-10-28-prompt-TOOL-dFurnishedOrders-1-parents-reground.md) | research | TOOL-dFurnishedOrders-1 TOOL-dFurnishedOrders-2 TOOL-dFurnishedOrders-3 TOOL-dFurnishedOrders-5 TOOL-dFurnishedOrders-6 TOOL-dFurnishedOrders-7 TOOL-dFurnishedOrders-8 TOOL-dFurnishedOrders-10 TOOL-dFurnishedOrders-11 TOOL-dFurnishedOrders-12 TOOL-dFurnishedOrders-14 TOOL-dFurnishedOrders-15 TOOL-dFurnishedOrders-16 TOOL-dFurnishedOrders-17 TOOL-dFurnishedOrders-18 TOOL-dFurnishedOrders-20 TOOL-dFurnishedOrders-37 TOOL-dFurnishedOrders-42 TOOL-dFurnishedOrders-46 TOOL-dFurnishedOrders-48 TOOL-dFurnishedOrders-50 TOOL-dFurnishedOrders-58 |
| [2026-10-28-prompt-TOOL-dFurnishedOrders-29-1-spec-writer.md](../prompts/2026-10-28-prompt-TOOL-dFurnishedOrders-29-1-spec-writer.md) | journal | — |
| [2026-11-05-prompt-TOOL-dFurnishedOrders-7-owner-forks.md](../prompts/2026-11-05-prompt-TOOL-dFurnishedOrders-7-owner-forks.md) | research | TOOL-dFurnishedOrders-7 TOOL-dFurnishedOrders-11 TOOL-dFurnishedOrders-14 TOOL-dFurnishedOrders-46 |
| [2026-12-23-prompt-TOOL-dFurnishedOrders-29-1-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-dFurnishedOrders-29-1-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dFurnishedOrders-29-2-spec-writer.md](../prompts/2026-12-23-prompt-TOOL-dFurnishedOrders-29-2-spec-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dFurnishedOrders-29-3-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-dFurnishedOrders-29-3-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dFurnishedOrders-29-4-spec-writer.md](../prompts/2026-12-23-prompt-TOOL-dFurnishedOrders-29-4-spec-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dFurnishedOrders-29-fold.md](../prompts/2026-12-23-prompt-TOOL-dFurnishedOrders-29-fold.md) | research | — |
| [2026-12-23-prompt-TOOL-dFurnishedOrders-29-landed-minors.md](../prompts/2026-12-23-prompt-TOOL-dFurnishedOrders-29-landed-minors.md) | research | TOOL-dFurnishedOrders-30 |
| [2026-10-26-review-TOOL-dFurnishedOrders-22-spec-audit-round1.md](../reviews/2026-10-26-review-TOOL-dFurnishedOrders-22-spec-audit-round1.md) | spec-audit | TOOL-dFurnishedOrders-25 TOOL-dFurnishedOrders-24 TOOL-dFurnishedOrders-22 TOOL-dFurnishedOrders-23 TOOL-dFurnishedOrders-26 TOOL-dFurnishedOrders-27 TOOL-dFurnishedOrders-28 TOOL-dFurnishedOrders-30 |
| [2026-12-24-review-TOOL-dFurnishedOrders-1-closing-diff-review-round1.md](../reviews/2026-12-24-review-TOOL-dFurnishedOrders-1-closing-diff-review-round1.md) | diff-review | TOOL-dFurnishedOrders-1 TOOL-dFurnishedOrders-2 TOOL-dFurnishedOrders-3 TOOL-dFurnishedOrders-4 TOOL-dFurnishedOrders-5 TOOL-dFurnishedOrders-6 TOOL-dFurnishedOrders-7 TOOL-dFurnishedOrders-8 TOOL-dFurnishedOrders-9 TOOL-dFurnishedOrders-10 TOOL-dFurnishedOrders-11 TOOL-dFurnishedOrders-12 TOOL-dFurnishedOrders-13 TOOL-dFurnishedOrders-14 TOOL-dFurnishedOrders-15 TOOL-dFurnishedOrders-16 TOOL-dFurnishedOrders-17 TOOL-dFurnishedOrders-18 TOOL-dFurnishedOrders-19 TOOL-dFurnishedOrders-20 TOOL-dFurnishedOrders-22 TOOL-dFurnishedOrders-23 TOOL-dFurnishedOrders-24 TOOL-dFurnishedOrders-25 TOOL-dFurnishedOrders-26 TOOL-dFurnishedOrders-27 TOOL-dFurnishedOrders-28 TOOL-dFurnishedOrders-30 TOOL-dFurnishedOrders-31 TOOL-dFurnishedOrders-32 TOOL-dFurnishedOrders-33 TOOL-dFurnishedOrders-34 TOOL-dFurnishedOrders-35 TOOL-dFurnishedOrders-36 TOOL-dFurnishedOrders-37 TOOL-dFurnishedOrders-38 TOOL-dFurnishedOrders-39 TOOL-dFurnishedOrders-40 TOOL-dFurnishedOrders-41 TOOL-dFurnishedOrders-42 TOOL-dFurnishedOrders-43 TOOL-dFurnishedOrders-44 TOOL-dFurnishedOrders-45 TOOL-dFurnishedOrders-46 TOOL-dFurnishedOrders-47 TOOL-dFurnishedOrders-48 TOOL-dFurnishedOrders-49 TOOL-dFurnishedOrders-50 TOOL-dFurnishedOrders-51 TOOL-dFurnishedOrders-52 TOOL-dFurnishedOrders-53 TOOL-dFurnishedOrders-54 TOOL-dFurnishedOrders-55 TOOL-dFurnishedOrders-56 TOOL-dFurnishedOrders-57 TOOL-dFurnishedOrders-58 TOOL-dFurnishedOrders-59 TOOL-dFurnishedOrders-60 TOOL-dFurnishedOrders-61 TOOL-dFurnishedOrders-63 |

<!-- /gen:spec-records -->

## 1. Goal

The round-1 spec audit of the 20 unit specs
(`memory/builds/dFurnishedOrders/reviews/2026-10-26-review-TOOL-dFurnishedOrders-1-spec-audit-round1.md`)
confirmed 35 MEDIUM and 16 LOW findings. BUILD-METHOD M4 batches them into two units because they
split into disjoint write sets by M6 (§4 "Why two units"). This unit takes the 35 whose fixes write the
roles, hooks and runlog kits and the records those kits feed: 23 MEDIUM and 12 LOW. Each report id is
named once below and closed by its scope item; `TOOL-dFurnishedOrders-30` takes the other 16.

| Report item | Report id | Lands on | Scope item |
|---|---|---|---|
| M1 | 2 | unit 6 S1, S7, AC5 | S1 |
| M7 | 23 | unit 6 S7, AC5 | S2 |
| M8 | 24, 51 | unit 15 §5, F3 | S3 |
| M9 | 25 | unit 3 S1, S3 | S4 |
| M27 | 58 | unit 3 S1, §5 | S5 |
| L5, L9 | 14, 38, 27 | units 3 S4, 10 S2 and F3, 11 §4 | S6 |
| L6 | 15 | unit 15 AC7 | S7 |
| L8 | 26 | units 3 AC3, 11 AC4, 12 AC2, 17 AC1 | S8 |
| M10 | 29 | units 11 S7, 12 S6, 7 S4 | S9 |
| M11, L7 | 30, 16 | units 11 S3, 17 S2, 20 S5 and F5 | S10 |
| M12 | 31 | unit 12 S3 | S11 |
| M13 | 32 | unit 19 S2, S4, S5 | S12 |
| M14 | 33 | unit 2 S4 | S13 |
| M15 | 34 | unit 10 S5 | S14 |
| M16 | 35 | unit 8 S2, F1 | S15 |
| M17 | 36 | unit 2 S5 | S16 |
| M18 | 39 | unit 8 S5, §7 | S17 |
| M20 | 43 | unit 6 S8, S9, §7 | S18 |
| M21 | 44 | unit 6 S9 | S19 |
| M22 | 45 | units 6 S1, 14 S2 | S20 |
| L11 | 37 | unit 14 S1 | S21 |
| L13 | 47 | unit 8 S5, S10 | S22 |
| M25 | 56 | unit 1 S6 | S23 |
| M26 | 57 | units 17, 4, 9, 11, 12, 18, 2 | S24 |
| M28 | 59 | unit 12 S1, AC1 | S25 |
| L1 | 10 | unit 18 S2, F3 | S26 |
| L3 | 12 | unit 2 S2 | S27 |
| L15 | 61 | unit 7 S5 | S28 |
| L14 | 60 | unit 16 AC1 | S29 |
| M2 | 5 | unit 19 S1 | S30 |
| M4 | 7 | unit 14 AC5 | S31 |

## 2. Scope (IN)

Each item is read against `02ecf7d9f0`, the commit its parents landed at. "Held" means that commit
carries the item, so the pass owes its observation alone; "Left" names what is still to build.

- **S1** — id 2. A broken role index is a recorded failure. Held: `checkAnsweredCall` of
  `tools/roles/answered-calls.js` throws on an index of state `broken`, and its catch writes the
  `hook-failed` record carrying the index's `why`. Observed by AC1.
- **S2** — id 23. The dashed version read. Held: `readSessionCli(env)` of that file folds dashes to dots,
  so the real `AI_AGENT` shape `claude-code_2-1-308_agent` and the dotted one both read `2.1.308`, and a
  value naming no version reads the empty string. Observed by AC1 and AC2.
- **S3** — ids 24, 51. The tester's Write and Edit confined. Held by TOOL-dBoundRoles-9: `checkRouted` of
  `tools/hooks/scratch-guard.js` hands a role agent's target to `checkRoleWrite`, which refuses a role
  whose index row reads `writes` `none` any target inside the repository; one outside is admitted, and a
  broken index denies. Observed by AC3.
- **S4** — id 25. The labelled guard form. Left, whole: `derive_notices` of `tools/runlog/extract.py`
  reads a notice only at the head of a result. Each line of a Workflow result's logs that opens
  `[<label>] [harness: `, whatever that label's spelling, goes to `derive_notices` with the label stripped,
  cut at `RESULT_LEAD` of its own; the event's `src` is the label where `_derive_label` keeps it, such as
  `verify:ids-1`, else `workflow`, as for a label holding a space; and `build_notice_rows` admits it as it
  admits an agent's result. Observed by AC4.
- **S5** — id 58. A cut pattern list. Left, whole: a list with no terminating `.` inside `RESULT_LEAD`
  keeps its last name as cut. `derive_notices` leaves that name out and adds the label `truncated`, and
  the comment above `NOTICE_RE` that owes this goes. Observed by AC4.
- **S6** — ids 14, 38, 27. No runlog, ledger or resolver module in process. Held: the roles kit runs
  runlog's verbs, `legacy_ledger.py registrations --json` and `gov_tag.py` as subprocesses found by
  `resolve_kit_dir`, so memory-recall's `extract.py` can shadow nothing. Seven functions import another
  sibling's module after a `sys.path.insert`; this unit moves none (§8 F7). Observed by AC5.
- **S7** — id 15. `help/roles.md` and `tools/roles/README.md` each carry the string `outcome: probe`.
  Left: the README, which lacks it. Observed by AC6.
- **S8** — id 26. Policy fixtures that read what they plant. Held: the policy fixtures of units 3, 11, 12
  and 17 each commit `.governance/policy.toml` on the branch `main` their scratch repository is set to, so
  `resolve` of `tools/policy/policy.py` reads the landed revision. Observed by AC6.
- **S9** — id 29. One policy reader. Held: `read_slot_setting` reads `retrofit.slot-bytes`,
  `roles.orientation.house-index`, `memory.project-map` and `memory.map-unfold`, and
  `print_repair_routes` reads `roles.on-contradiction`, each by `read_policy_setting` with
  `with_default=True`. Nothing else under `tools/roles/` runs `policy.py get` or imports the policy kit.
  Observed by AC7.
- **S10** — ids 30, 16. One seed read. Held: unit 11 landed
  `read_item_seed(root, slug, unit, item, question=None)` in `tools/roles/handoff.py`, `render_handoff`
  caches it, and the legacy, code and problems slots read its one answer. Observed by AC8.
- **S11** — id 31. The `all` unfold reads the registry through its owner. Left, whole:
  `derive_map_unfolds` parses `namespaces.toml` itself. It runs S32's `gov_tag.py namespaces --json` by
  `run_slot_reader` under `MAP_BOUND_S`, the map slot's landed bound, found by `resolve_kit_dir`. With no
  playbook kit the list stays `unarmed`; any other failure, a RolesError today, renders the map slot
  `not-installed:` with the reader's why. Observed by AC8.
- **S12** — id 32. One rule, one checker. Held: `check_return` evaluates by `check_return_schema` only the
  `upstream` property, through `check_upstream_answers`; template fields stay `check_return_value`'s and
  establishes rows `check_establishes_rows`'. S13 adds `tasks` the same way. Observed by AC9.
- **S13** — id 33. The batch join in the schema. Left, whole: `check_batch_tasks` still joins at the
  split, past the return check. `render_return_schema` takes the batch units and shapes `tasks` in the
  shared member as it shapes `upstream`, required on the role's own branch alone, so a refusal owes none:
  each `unit` an `enum` of the batch, `maxItems` its count, one `contains` per unit, `job` and `nostop`
  required, each framing field a non-empty string. `read_batch_units` moves to `roles_lib.py`, so
  `check_return` reads the batch off the work order, and names each fault `tasks · <class> · <unit>`, a
  class `dropped`, `doubled` or `invented`, or the evaluator's own line where none names it, so the retry
  fires. `check_batch_tasks` is deleted; `read_framing` keeps the split's `--unit` membership. Observed
  by AC9.
  **Readers:** by name: `tools/roles/handoff.py`, `tools/roles/README.md` · by value: NO VALUE READERS —
  its lines are printed in one refusal and compared by nothing.
- **S14** — id 34. One location rule for a build's ledgers. Held under another name:
  `resolve_build_ledger(root, memory_root, build, tail, noun)` of `handoff.py` answers
  `(path, ids, None)` or a why, and `write_agent_ledger` and `write_role_metrics` both call it. Observed
  by AC10.
- **S15** — id 35. One cutter for a section. Held: `check_slices` takes path and line from
  `gov_tag.py where <tag> --json`. Left: the extent, which it still cuts by `parse_sections`. It takes
  `end_line` and `text` from `gov_tag.py show <tag> --json`, from the `section` row whose tag is the one
  asked, and leaves out the heading line, the document's envelope lines and blank edges, as today;
  `parse_sections` stays only where `parse_charter` needs it. The index's extent is fence-aware, so no
  ask is owed. Observed by AC11.
- **S16** — id 36. The batch key's default. Held: `check_batch_bound` reads `prompts.batch` by
  `read_slot_setting`, so the catalogue answers `per-batch` where the key is unset, and with no policy kit
  the slot takes `per-task` with a note saying so. Observed by AC12.
- **S17** — id 39. Method carriers. Held: `memory/project/method-carriers.txt`, a ledger now, has a
  `.claude/agents/` row for each agent file that mentions `BUILD-METHOD.md` and for no other; its rows hold
  no words. Observed by AC13.
- **S18** — id 43. The new leg's registries. Held: `memory/map/features/roles.md` names the leg
  `answered-calls self-test` and the hook `PreToolUse tools/roles/answered-calls.js`, and
  `answered-calls.test.sh` pins `FLOOR_ASSERTIONS` above zero and prints the agreed count line. Observed
  by AC14.
- **S19** — id 44. The leg's guard. Held: the `answered-calls self-test` row of
  `tools/govkit/registry.toml` names the files the hook reads and the policy and lib directories, and
  `tools/run-gates/leg_factory.py` renders it into `tools/gate-legs.json`. Observed by AC14.
- **S20** — id 45. A missing hooks kit fails no read. Held: the `requires_if` row of `tools/roles/kit.toml`
  naming `agent-cap`, the hooks kit's id. Left: `loadScratchGuard` throws where no `scratch-guard.js`
  resolves, so the hook exits 1. That case alone judges nothing, exits 0 and writes one stderr line naming
  the hooks kit; a guard that is there and does not load stays a recorded failure. Observed by AC15.
- **S21** — id 37. An excerpt's anchor. Held: a heading anchor is a `doc` tag, which `resolve_slices`
  answers with the lines `read_excerpt` cuts, and a symbol anchor stays refused there as no
  `doc.<name>#<seg>` tag (§8 F8). Observed by AC11.
- **S22** — id 47. `memory/map/features/roles.md` says a role carries its Facts and Method slices, never
  the Protocols section. Held. Observed by AC14.
- **S23** — id 56. A record nobody checked says so. Held: `read_stale_records` of `handoff.py` finds
  `map_diff.py` by `resolve_kit_dir`, and with none, or a run that fails, notes why and marks nothing.
  Left: each claimed `record:` fact it hands the verb gets ` stale=unchecked` where the kit is absent, the
  run fails or the verb answers `unmeasured` for it; `FACT_RE` and its copy in
  `tools/roles/spawn-guard.js` admit it; and the note reads `recall unchecked: <why>`. The card's records
  stay unmarked, as landed. Observed by AC16.
- **S24** — id 57. Bounded slot readers. Held: `run_slot_reader(argv, root, bound, refusal=None,
  program=None, stdin=None)` landed with unit 11, each caller passing its own bound, and unit 2's batch
  with no loop kit refuses naming the kit and the per-task route. Left: the three moves of §4 "The slot
  readers"; a run that says nothing named `<script> exited <n>`; and `read_code_notes` handing on a refused
  bundle's why. A reader that did not answer never renders `searched-empty` or `filled`: its slot reads
  `not-installed:` with the why, or the render refuses (§8 F9). Observed by AC17.
- **S25** — id 59. Left, whole: `derive_role_set` raises on a typed member of `ROLE_SETS` no role file
  holds. It leaves the member out and writes one render note, and `check_roles` reds on it unless
  `instructions.exclude` (TOOL-dBoundRoles-20 S7) names it. Observed by AC18.
- **S26** — id 10. `ORDER_SLOTS` holds `instructions` exactly once. Held. Observed by AC19.
- **S27** — id 12. The batch's bounds. Held: `check_batch_bound` refuses more units than
  `read_agent_limit(root)`, naming `runtime.agents-in-flight`, and a batch with no `--item`, naming the
  flag. Observed by AC19.
- **S28** — id 61. A producer is a build that exists. Held: `derive_repair_producer` refuses a segment that
  fails `SLUG_RE`. Left: it refuses one that names no `<MEMORY_ROOT>/builds/<slug>/README.md` too, before
  any write, so it takes the root from its one caller, `print_repair_routes`. Observed by AC20.
- **S29** — id 60. A fixture's own transcripts. Left, whole:
  `derive_attended(root, session=None, build=None, since=None)` takes `transcripts=None` last, passed as
  `--transcripts` to its `runlog.py turns` run, which already admits the flag. Unit 28, which builds
  first, gives that turn half an `except` and a bound of its own; both stay. Observed by AC20.
- **S30** — id 5. `[return.establishes]` is no arm: `derive_return_arms` reads only tables carrying
  `outcome`, and `load_return_template` closes each role's own template with the field, a field of every
  outcome, which `render_role_fields` renders as `establishes (a list of rows, ...)`. Held: the filter
  from unit 15 and the field from unit 19, by unit 31's cases. Observed by AC21.
- **S31** — id 7. The repair carry's two rows planted. Held, by arm 65 of
  `tools/roles/adopt-roles.test.sh` over `derive_repair_carry`: an ask whose `handed=` is the spec's
  `record:` key renders the `### repair:<ask id>` block, and one whose `handed=` is the key of a handed
  `blob:` excerpt renders the repaired fact in its place. Observed by AC21.
- **S32** — The namespaces verb. Left, whole. `python gov_tag.py namespaces --json` prints one JSON list
  holding an object per row `tools/playbook/tag_index.py#read_namespaces` returns for the kit's
  `namespaces.toml`, each with every field its row carries, unfiltered. `tools/playbook/gov_tag.py#main`
  dispatches it beside `anchors`, before the repository root resolves, since the registry is the kit's own
  file; without `--json` it exits 2 naming the flag, and the usage lines name the verb. An unreadable
  registry or a malformed row is `read_namespaces`' `TagError`, which `main` prints as `tags: refused`
  with exit 2. S11 runs it (§8 F6). Observed by AC22.

## 3. Non-goals (OUT)

- Rewording the spec text of units 1 to 20. Each item is closed by what this pass builds; where a
  landed criterion cannot hold as written (unit 6 AC5, unit 14 AC5, unit 15 AC7), that unit's ledger
  answers it AMENDED, naming this unit.
- The 16 minors of `TOOL-dFurnishedOrders-30`, and the BLOCKER and HIGH findings units 22 to 28 close.
- The report's left-shift gates: the spec-lint rules, the checklist entries and the import gate. No
  clause of this build names them.

### Edges

- **consumes-from** `TOOL-dFurnishedOrders-1` — the fact-line recall run, whose resolution and failure form S23 add (id 56)
- **consumes-from** `TOOL-dFurnishedOrders-2` — the batch render, whose join, key read, bounds and loop-kit branch S13, S16, S24 and S27 settle (ids 33, 36, 57, 12)
- **consumes-from** `TOOL-dFurnishedOrders-3` — `derive_notices` and the `notices` verb the roles kit reaches it by, which S4 to S6 and S8 extend (ids 25, 58, 14, 38, 26)
- **consumes-from** `TOOL-dFurnishedOrders-4` — `render_slot`, `ORDER_SLOTS` and the bug-class lookup, whose reader S24 bounds and whose slot list S26 holds (ids 57, 10)
- **consumes-from** `TOOL-dFurnishedOrders-6` — `answered-calls.js`, its suite and its leg, whose failure path, version read, registries and sibling reach S1, S2 and S18 to S20 settle (ids 2, 23, 43, 44, 45)
- **consumes-from** `TOOL-dFurnishedOrders-7` — the contradiction key and the producer, read and checked by S9 and S28 (ids 29, 61)
- **consumes-from** `TOOL-dFurnishedOrders-8` — `resolve_slices` and the Protocols carry, which S15, S17, S21 and S22 settle (ids 35, 39, 37, 47)
- **consumes-from** `TOOL-dFurnishedOrders-9` — the matrix verb, whose subprocess S24 bounds (id 57)
- **consumes-from** `TOOL-dFurnishedOrders-10` — `write_role_metrics` and the `orientation` verb, which S14 re-points and S6 holds to a subprocess (ids 14, 27, 34)
- **consumes-from** `TOOL-dFurnishedOrders-11` — the legacy slot's seed, key reads and ledger read, which S6, S8, S9, S10 and S24 settle (ids 27, 26, 29, 30, 57)
- **consumes-from** `TOOL-dFurnishedOrders-12` — `derive_role_set`, the map slot's keys and unfolds, which S8, S9, S11, S24 and S25 settle (ids 26, 29, 31, 57, 59)
- **consumes-from** `TOOL-dFurnishedOrders-14` — `read_excerpt` and the repair carry, whose anchor and fixture S21 and S31 settle (ids 37, 7)
- **consumes-from** `TOOL-dFurnishedOrders-15` — the tester's Write and Edit and its docs, which S3 confines and S7 tightens (ids 24, 51, 15)
- **consumes-from** `TOOL-dFurnishedOrders-16` — `derive_attended`, which S29 gives a transcripts root (id 60)
- **consumes-from** `TOOL-dFurnishedOrders-17` — the code slot's seed, reader and fixture, which S8, S10 and S24 settle (ids 26, 30, 16, 57)
- **consumes-from** `TOOL-dFurnishedOrders-18` — the instructions slot and its readers, which S24 bounds and S26 holds once (ids 57, 10)
- **consumes-from** `TOOL-dFurnishedOrders-19` — `check_return`, `render_return_schema` and the `establishes` field, which `load_return_template` closes every role's template with and no arm yields, which S12, S13 and S30 settle (ids 32, 33, 5)
- **consumes-from** `TOOL-dFurnishedOrders-20` — the problems slot's seed, which S10 reads from one call (ids 30, 16)
- **consumes-from** `TOOL-dFurnishedOrders-24` — the outcome branches, which S12 keeps out of `check_return`'s own evaluation (id 32)
- **consumes-from** `TOOL-dFurnishedOrders-31` — S30 whole, the outcome filter of `derive_return_arms` and the `establishes` field on the template line, landed by units 15 and 19 and held by unit 31's cases from order 10, which this pass finds present and records as closed (id 1 of the second audit)
- **hands-off** `TOOL-dFurnishedOrders-37` — AC5's import grep, `run_slot_reader`'s bound and class, the answered-call guard, the broken-index branch and the `FACT_RE` widening, which unit 37 S2, S3, S12, S24 to S26 and S32 settle, and the kickoff manifest re-stamp S17 makes after this unit's `tools/gate-legs.json` render (ids 5, 14, 20, 38, 39, 37, 15, 26 of the second audit)
- **hands-off** `TOOL-dFurnishedOrders-39` — `run_slot_reader`'s body, which unit 39 S3 runs through the canonical file-backed block (id 27 of the third audit)
- **hands-off** `TOOL-dFurnishedOrders-42` — `run_slot_reader`, whose bound unit 42 S17 lowers, and `read_cap_answer`'s in-process `budgets` import, which unit 42 S7 replaces with the policy kit's `budgets.py resolve` verb (ids 4, 26 of the third audit)

## 4. Design

### Why two units

This unit's write set is its Files touched below; `TOOL-dFurnishedOrders-30`'s is the workflows,
unattended, kickoff and memory-tree files, none of them here, so the split follows the kits. No
criterion here reads a file unit 30 writes: the roles render reads no workflows script, the hooks read
no kickoff file, and S17's criterion reads only the `.claude/agents/` files. The two build concurrently.

### The slot readers

The first row's reads run through `run_slot_reader` at `02ecf7d9f0`, the others outside it. No landed
bound moves.

| Reads | Bound as landed | S24 |
|---|---|---|
| the legacy ledger; the project map; the code record; the house index; the seed and the load sets; the problems register; the feature bundles | `LEDGER_BOUND_S`; `MAP_BOUND_S`; `CODE_BOUND_S`; `HOUSE_INDEX_BOUND_S`; `DECLARATION_BOUND_S`; `PROBLEMS_BOUND_S`; `BUNDLE_BOUND_S` | under it already |
| `read_bug_class_slot`, `gotchas.py --for-names` | `CHECKER_BOUND_S` | moved, same bound |
| `read_item_matrix`, `loop_items.py matrix --json` | `ITEM_MATRIX_BOUND_S` | moved, same bound |
| `read_tracked_paths`, `git ls-tree`, for the code slot | none | moved, `CODE_BOUND_S`, as `program` `git` |
| `read_reuse_slot`, `read_stale_records`, `resolve_card_path` and `render_handoff`'s `--task-skeleton` run | `CHECKER_BOUND_S` | not moved: none fills a slot id 57 names, and unit 37 S26 takes the class |

### Inventory

Minted: the attribute value `stale=unchecked`; the label `truncated`; the `gov_tag.py` verb
`namespaces`. No function is minted; S13 moves `read_batch_units`.

### Migration

None: no stored data changes shape. S23's attribute is additive to the fact line's grammar.

### Rollout

Live at landing, at order 22, after every unit it lands on. The pass leaves each kit's version line as it
found it, and the lander mints every move at the landing.

### Files touched (estimate)

- `tools/roles/answered-calls.js` and `tools/roles/answered-calls.test.sh` (S20)
- `tools/roles/roles_lib.py`
- `tools/roles/handoff.py`
- `tools/roles/check_roles.py` (S25)
- `tools/roles/adopt-roles.test.sh`
- `tools/roles/README.md`
- `tools/roles/spawn-guard.js` (S23)
- `tools/roles/render_agents.py` (S15): its self-test's resolver stub answers `show` rows
- `tools/roles/role-schema.toml` (S15): the comment on `slices` names the `show` verb
- `tools/hooks/README.md` (S23): its fact grammar states the unchecked mark
- `tools/runlog/extract.py`, `tools/runlog/selftest.py` and `tools/runlog/README.md`
- `tools/playbook/gov_tag.py`
- `help/roles.md` (S13, S23, S25)

### Alternatives rejected

- **One batch.** M4 has disjoint minors build concurrently.
- **A scout-reported failure form for a slot reader (S24).** Each reader would invent its own.

## 5. Production-readiness checklist

- security — S28 validates an agent-written path segment before any write; S20 never fails closed on a
  missing sibling kit; S3's refusal is landed and observed.
- perf / scale — S24 puts a bound on the one unbounded slot read, `git ls-tree`; S11 adds one bounded
  subprocess, under `memory.map-unfold = all` alone.
- error / empty / loading states — S11, S20, S23 and S24 each turn a failure into a named state.
- observability — S20's stderr line, S23's note and S24's why name the cause.
- risks — S13 moves a join from the split to the return check; AC9 shows each defect reported once.
- testing — AC1 to AC22 by probes and fixtures a pass builds; the arms of §7 at the close.
- migration — none.
- user docs — `help/roles.md`, by S13, S23 and S25.

## 6. Acceptance criteria

A criterion whose items all read held in §2 holds at `02ecf7d9f0`; one held in part says which part.

- **AC1** — When the AC5 payload of unit 6 is piped to `node answered-calls.js` with `.claude/roles.json`
  invalid and `AI_AGENT` `claude-code_2-1-292_agent`, it exits 0 recording `hook-failed` with the
  index's `why`; with `claude-code_2-1-308_agent`, it exits 1.
  Red when: a broken index runs silently, or a dashed version reads unreadable.
- **AC2** — When `node -e` calls `readSessionCli` with an object whose `AI_AGENT` is
  `claude-code_2-1-308_agent`, and `claude-code_2.1.308_x`, each returns `2.1.308`; with `claude-code_x` it
  returns the empty string.
  Red when: the dash fold is missing.
- **AC3** — When `node scratch-guard.js` reads a `Write` payload with `agent_type` `gov-tester` aimed at
  a new file under `memory/`, it exits 2 naming the role; aimed outside the repository, it exits 0; with
  `agent_type` `gov-builder` aimed at the same file under `memory/`, it exits 0 as today.
  Red when: a `writes: none` role edits a record.
- **AC4** — When `python tools/runlog/runlog.py extract` reads, in a repository whose committed policy
  sets `notices.record` to `security-and-failures`, a fixture whose Workflow result logs hold
  `[verify:ids-1] [harness: subagent output matched instruction-shaped pattern(s): a, b.`, the session
  holds one `notice` of class `security`, labels `a,b`, `src` `verify:ids-1`; a list past `RESULT_LEAD`
  yields whole names and `truncated`.
  Red when: a harness-route notice is dropped, or a cut name is recorded as a label.
- **AC5** — When `git grep -n -E "^\s*(import|from) (extract|gov_tag|legacy_ledger|backlog)\b|spec_from_file_location|load_kit_module|import_module" -- 'tools/roles/*.py'`
  runs it prints nothing, and over a scratch copy whose `handoff.py` gains
  `importlib.util.spec_from_file_location("x", p)` it prints that line; and
  `git grep -n -W "sys.path.insert" -- 'tools/roles/*.py'` shows each insert of a path but `str(KIT_DIR)`
  inside one of `read_unit_tags`, `read_scorer_instances`, `read_agent_root`, `read_cap_answer`,
  `load_loop_lib`, `read_role_units` and `read_kind_composition`.
  Red when: runlog, the ledger or the resolver is loaded in process, or an eighth sibling import lands.
- **AC6** — When `grep -n "outcome: probe"` runs over `help/roles.md` and `tools/roles/README.md` each
  prints a line, the README's being S7's; when a scratch repository on `main` with a commit of
  `.governance/policy.toml` holding `bypass = "never"` under `[core]` is read by `python -c` calling
  `policy.resolve("core.bypass", <scratch>)`, it answers `never` with source `file`, and the same file
  written into a repository with no commit raises `Refusal`; and
  `grep -n "refs/heads/main" tools/runlog/selftest.py tools/roles/adopt-roles.test.sh` prints lines in
  both files. All but the README's line holds at `02ecf7d9f0`.
  Red when: the README names no probe outcome, or a fixture's read passes by refusal.
- **AC7** — When `git grep -n -E "policy\.py.*get|from policy import|import policy" -- 'tools/roles/*.py'`
  runs (TOOL-dBoundRoles-43 AC21's predicate), it prints only lines inside `read_policy_setting`,
  none an import; over a scratch copy whose `handoff.py` gains a `policy.py` `get` subprocess line
  outside it, it prints that line too; and each of S9's five reads passes `with_default=True`.
  Red when: a second policy reader is left, or the roles kit imports the policy kit.
- **AC8** — When `python handoff.py render --role gov-builder --item <tag>` runs in a fixture whose stub
  `loop_lib.py` answers `declaration --item <tag> --json` with a declaration whose actor is
  `role:gov-builder`, answers `seed` with the seed's line, and appends its verb to a counter file on
  every call, the counter gains one `seed` line per render, which holds at `02ecf7d9f0`; and with
  `memory.project-map = every-role`, `memory.map-unfold = all` and a stub `gov_tag.py` whose
  `namespaces --json` prints two namespaces, the map slot, `not-installed` while the tree holds no
  `gov_map.py`, names both in its `unfolds`, and with that stub exiting 1 reads `not-installed:` with its why.
  Red when: one render cuts slots from different seeds, or the registry is parsed twice.
- **AC9** — When `check_return` reads a return with one wrong-typed template field and one malformed
  `establishes` row, it reports exactly two defects, neither a schema keyword, which holds at
  `02ecf7d9f0`; and handed the batch's work order, a return dropping one unit names
  `tasks · dropped · <unit>`, while a refusal names no `tasks` fault.
  Red when: one fault is reported in two vocabularies, or a dropped task passes.
- **AC10** — When `write_agent_ledger` and `write_role_metrics` write in a fixture build, both files are
  named `<today>-build-<first id><tail>`, and two `-role-metrics.tsv` files raise `RolesError` naming both;
  the locating glob and id regex appear once in `tools/roles/handoff.py`, inside `resolve_build_ledger`.
  Red when: the two writers keep two location rules.
- **AC11** — When `python -c` calls `roles_lib.resolve_slices` on a `doc` tag whose section holds a
  fenced `## ` line, its lines and text are those of the tag's `section` row in `gov_tag.py show <tag>
  --json`, less the heading, envelope and blank edge lines; and on an entry naming a file and a function
  of it, it raises naming the entry as no `doc.<name>#<seg>` tag, which holds at `02ecf7d9f0`.
  Red when: two cutters disagree on one section's extent, or a symbol anchor is cut.
- **AC12** — When unit 2's batch render, `handoff.py render --role gov-prompt-writer --for <dest> --item
  <tag> --unit <a> --unit <b>`, runs with the policy kit removed, it refuses the second `--unit` as
  `per-task` does and its notes say the slot takes `per-task` for want of a policy kit; with the policy
  kit present and the key unset, it renders per batch.
  Red when: the caller probes the kit privately, or the absent kit reads as `per-batch`.
- **AC13** — When `grep -c "BUILD-METHOD.md"` runs over each `.claude/agents/` file
  `memory/project/method-carriers.txt` names, each prints at least 1, and every agent file that prints at
  least 1 has a row.
  Red when: the registry declares a carrier that no longer points at the method.
- **AC14** — When `python -c` reads the rendered `tools/gate-legs.json`, the `answered-calls self-test`
  row's guard is the registry row's of S19, prefix filled, and holds `answered-calls.js` and
  `scratch-guard.js`, and `python tools/run-gates/leg_factory.py --check` exits 0; `grep -n "answered-calls self-test" memory/map/features/roles.md` prints the
  claims line; `grep -c "Protocols and Facts" memory/map/features/roles.md` prints 0; and
  the suite of S18 holds a `FLOOR_ASSERTIONS=` above 0.
  Red when: the new leg reds the map and testsuite-count legs, skips on a change to the hook, or is edited
  into the manifest beside its declaration.
- **AC15** — When `node answered-calls.js` runs in a fixture holding the roles kit and no hooks kit, with
  `AI_AGENT` `claude-code_2-1-308_agent`, it exits 0 with one stderr line naming the hooks kit; and
  `tools/roles/kit.toml` holds a `requires_if` row naming `agent-cap`, which holds at `02ecf7d9f0`.
  Red when: a missing sibling fails every role read.
- **AC16** — When `handoff.py render` runs with the codebase-map kit removed, every claimed `record:`
  fact line but the card's carries ` stale=unchecked`, both `FACT_RE` copies parse it, and one
  `recall unchecked` note is printed.
  Red when: an unchecked fact reads as fresh.
- **AC17** — When each reader of §4 "The slot readers" S24 holds or moves is replaced by a stub that exits
  1 printing nothing, its slot renders `not-installed:` or the render refuses, each with a why naming the
  script and 1; one sleeping past a lowered bound names the bound; the map slot, the bug classes and the
  item matrix are the refusals (§8 F9); and unit 2's batch with no loop kit exits 1 naming the kit, which
  holds at `02ecf7d9f0`.
  Red when: a reader that never ran renders `searched-empty`.
- **AC18** — When `memory.project-map` is `structural-roles` and `instructions.exclude` names
  `gov-planner`, `handoff.py render` for `gov-builder` and `gov-architect` succeeds with one note naming
  `gov-planner` where no loop row acts as that role; with the shipped rows, which seat it, the item matrix
  refuses the render first, naming a row to move; with no exclusion, `check_roles.py` names it.
  Red when: one missing structural role refuses every render.
- **AC19** — When `python -c` counts `instructions` in `roles_lib.ORDER_SLOTS` it prints 1; and unit 2's
  render with five units over a limit of four, or with no `--item`, exits 1 naming
  `runtime.agents-in-flight` or `--item`.
  Red when: a slot is declared twice, or a bound is unreadable.
- **AC20** — When `roles_lib.derive_repair_producer` reads a `record:` key whose segment under
  `memory/builds/` is `..`, which holds at `02ecf7d9f0`, or a slug whose build has no README, it raises
  before any write; and `derive_attended(root, session=<a lowercase UUID>, transcripts=<scratch>)`, under a
  posture that does not add `ask-live`, reads only the scratch root while `CLAUDE_CONFIG_DIR` names another.
  Red when: an agent-written segment reaches a path, or a fixture reads the live session.
- **AC21** — When `render_agents.py --write` runs, `.claude/agents/gov-builder.md`'s template line,
  the one opening `Return one object holding these fields`, holds `establishes (a list of rows`, and
  `grep -c "returning outcome: establishes"` over the file prints 0; and unit 14's render over a
  `record:` repair ask holds a `### repair:` block, over the `blob:` key of a handed excerpt the fact in
  place.
  Red when: a field renders as an outcome, or the carry's block row is never planted.
- **AC22** — When `python tools/playbook/gov_tag.py namespaces --json` runs at the repository root, its
  stdout parses as a JSON list as long as the `[[namespace]]` tables `python -c` counts in
  `tools/playbook/namespaces.toml` with `tomllib`, each object carrying `ns` and `role`; without
  `--json` it exits 2; and in a scratch copy of the kit whose `namespaces.toml` registers one `ns`
  twice, it exits 2 printing `tags: refused` and no JSON.
  Red when: the verb prints a filtered or re-parsed registry.
  fixture: a scratch repository under `%TEMP%` holding a copy of `tools/playbook/`.
  figure: the count is DERIVED from the registry at observation.

## 7. Gates

`roles catalogue` · `roles render wiring` · `roles render selftest` · `roles adopter self-test` · `scratch-guard self-test` · `spawn-guard self-test` · `format-guard self-test` · `verifier fan-out self-test` · `review-join self-test` · `hook destinations self-test` · `runlog selftest` · `pre-push run-log line` · `run-gates canary` · `run-gates gov canary` · `run-gates run-log line` · `govkit selftest` · `govkit refusal join` · `govkit acceptance matrix` · `method carriers (every pointer declared)` · `method-carriers self-test` · `codebase-map coverage + freshness` · `testsuite counts (every bar self-test prints one)` · `measure-legs selftest` · `recall floor` · `recall floor arms` · `check-wiring self-test` · `policy fixtures` · `kit epoch (shipped bytes move, the version moves)` · `lexicon naming predicates` · `memory hygiene` · `spec tokens (a spec's own names resolve)` · `unattended-build self-test` · `tags (the resolver's checks)` · `adopt instructions selftest` · `answered-calls self-test`

New arm: tools/roles/adopt-roles.test.sh · covers AC8 AC9 AC11 AC16 AC17 AC18 AC20 · stub readers, a dropped batch unit, a fenced section, an absent set member and a fixture's transcripts, staged by parsing the registry in place and by reading no batch in the return check · none
New arm: tools/roles/answered-calls.test.sh · covers AC15 · a tree with no hooks kit, staged by letting the loader's throw through · none
New arm: tools/runlog/selftest.py · covers AC4 · a labelled log line and a list past the lead, staged by reading a result's head only · none

## 8. Open questions

- **F1 — How long may a slot reader run?** Options: (a) 30 seconds per reader; (b) unbounded; (c) the
  key's own budget; (d) the bound its caller passes, as landed. (b) is the defect; (c) prices bytes, not
  time; (a), picked 2026-10-26, cuts the map, house index and bundle reads below their landed bounds.
  RESOLVED (agent, 2026-12-23, delegated): (d), rung 3, the reuse of a seam. options: (d) >
  (a) > (c) > (b) · pick: (d) · admitted-by: principle.p18. widens: none · relaxes: none
- **F2 — What does a slot with no loop kit do in a batch?** Options: (a) refuse the batch naming the
  per-task route; (b) admit with a note. (b) frames tasks of a role at an item nobody checked it acts in.
  RESOLVED (agent, 2026-10-26, delegated): (a), rung 3, deny by default. widens: none · relaxes: none
- **F3 — How is a `writes: none` role's write held?** Options: (a) S3's step; (b) correct unit 15's §5
  and record a widening. (b) needs an owner grant (veto 3). RESOLVED (agent, 2026-10-26, delegated):
  (a), rung 3, the survivor. widens: none · relaxes: none
- **F4 — Which binding line does a unit the spec audit promoted carry?** RESOLVED (agent, 2026-10-26,
  delegated): `**Derived:**` naming `PLAY-dClosedLoop-2`, rung 3, the precedent `TOOL-dBoundRoles-39`
  §8 F1 records. widens: none · relaxes: none
- **F5 — How does this unit meet the units it lands on?** Units 1 to 20 and 24 are built at `02ecf7d9f0`.
  RESOLVED (agent, 2026-10-26, delegated): it re-grounds on each and records what a landed unit closed,
  rung 1, the brief's rule, as §2 now does. widens: none · relaxes: none
- **F6 — How does unit 12's `all` unfold read the namespace registry without loading the playbook
  kit (S11)?** A kit imports no sibling kit (TOOL-dGroundRules-1 §4, PLAY-dOrderedCharter-7 §4), and
  no verb of `gov_tag.py` prints `read_namespaces`' rows. Options: (a) an ask of dOrderedCharter: `gov_tag.py namespaces
  --json` prints one JSON object per row `read_namespaces` returns, and S11 runs it by subprocess; (b)
  a declared `requires_if` row on `tools/roles/kit.toml` naming `playbook`, admitting an in-process
  `read_namespaces` call; (c) the roles kit parses `namespaces.toml` itself. (c) is the second parser
  id 31 closes. (b) needs no parent change, but it is the in-process sibling edge the rule names, and
  no reason the rule admits holds for one registry read. (a) is one verb over a reader that already
  exists. Recommendation (a). RESOLVED (owner, 2026-11-05): (a) a `namespaces --json`
  verb. The ask of dOrderedCharter, a closed build, is withdrawn by the owner's ask fold of
  2026-12-04, never filed, and this unit builds the verb itself as S32.
- **F7 — What of the seven sibling imports the roles kit landed with (S6)?** Options: (a) leave each to
  its unit and hold the class to runlog, the ledger and the resolver; (b) run each by subprocess here. No
  finding names them, and unit 42 S7 already takes `read_cap_answer`'s. RESOLVED (agent, 2026-12-23,
  delegated): (a), rung 3, no new open question. options: (a) > (b) · pick: (a) · admitted-by:
  principle.p18. widens: none · relaxes: none
- **F8 — Does a symbol anchor resolve through unit 17's code record (S21)?** Options: (a) resolve it by
  `code_record.py`; (b) refuse it. (a) fails AC11 (veto 1), nothing hands such an anchor, and the record
  answers HEAD's lines where `read_excerpt` reads the working tree. RESOLVED (agent, 2026-12-23,
  delegated): (b), rung 3, the survivor. options: (b) > (a) · pick: (b) · admitted-by: principle.p18.
  widens: none · relaxes: none
- **F9 — What does a failed bug-class lookup or item matrix do (S24)?** Options: (a) refuse the render, as
  landed; (b) render `not-installed:`. (b) hides an unknown class name, and the report's fix admits a
  refusal. RESOLVED (agent, 2026-12-23, delegated): (a), rung 3, deny by default. options: (a) > (b) ·
  pick: (a) · admitted-by: principle.p18. widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-26 · initial draft, the round-1 spec audit's roles, hooks and runlog minors batched.
- rev-2 · 2026-10-26 · §3 · a consumes-from edge to unit 31, which lands S30 at order 10, and a
  hands-off edge to unit 37 (ids 1, 5, 14, 20, 38, 39, 37, 15 and 26 of the second audit).
- rev-3 · 2026-10-27 · §3 · the Edges block gains the **hands-off** bullet(s) mirroring TOOL-dFurnishedOrders-39, TOOL-dFurnishedOrders-42, promoted from the spec audit of the round-2 promotions (`memory/builds/dFurnishedOrders/reviews/2026-10-27-review-TOOL-dFurnishedOrders-31-spec-audit-round1.md`); nothing else moved.
- rev-4 · 2026-10-28 · §2 S6, S9, S11, S16, S19; §3 Edges; §4 Inventory, Files touched; §6 AC5, AC7, AC8,
  AC12, AC14; §7; §8 F6 (new, open); §10 · re-grounded on the parents at `1a61f21a2` by the cross-check
  record `memory/builds/dFurnishedOrders/build/2026-10-28-build-TOOL-dFurnishedOrders-1-parents-crosscheck.md`,
  rows 98, 99, 104, 105 and 107; S16 and AC12 follow unit 2's rev-3 S5, and S6 follows unit 11's §8 F5.
- rev-5 · 2026-11-05 · §8 F6 · F6 resolved by the owner to (a), per the brief
  `2026-11-05-prompt-TOOL-dFurnishedOrders-7-1-spec-writer`: the fork holds the ask the build run files
  in dOrderedCharter's `BACKLOG.md`; nothing else moved.
- rev-6 · 2026-12-03 · §2 S12, S13, S14, S20, S23 · §3 Edges · §4 Files touched · §6 AC9, AC10 · §7 · §10 · the return checker respelled `check_return`, `resolve_kit_dir` and `write_agent_ledger` cited by symbol, the retired `tools/hooks/agent-cap.js` re-pointed at `tools/roles/spawn-guard.js` where TOOL-dBoundRoles-25 moved the guard, and on the leg line `agent-cap self-test`, no name in `tools/gate-legs.json`, replaced by `spawn-guard self-test`, the leg that now carries that check, with `unattended-build self-test` added, a leg whose guard a Files touched path trips, by the brief 2026-12-03-prompt-TOOL-dFurnishedOrders-15-reground-brief and the record 2026-12-03-build-TOOL-dFurnishedOrders-1-asbuilt-crosscheck, rows 49, 50.
- rev-7 · 2026-12-04 · §2 S6 S11 S32, §4 Inventory, Rollout and Files touched, §5 testing, §6 AC22, §7, §8 F6, §10 · the ask of dOrderedCharter for `gov_tag.py namespaces --json` withdrawn and built here as S32, with AC22 and the legs `tools/playbook/gov_tag.py` trips, so S11 runs this unit's own verb; S6 cites the ledger verb at unit 11 S9, which now builds it, by the brief 2026-12-04-prompt-TOOL-dFurnishedOrders-7-askfold-brief and the record 2026-12-04-build-TOOL-dFurnishedOrders-1-askfold, rows 14, 4.
- rev-8 · 2026-12-22 · §7 · the leg line gains `adopt instructions selftest`, whose guard the Files touched path `tools/govkit/registry.toml` trips; nothing else moved, by the brief 2026-12-22-prompt-TOOL-dFurnishedOrders-1-leg-lines.
- rev-9 · 2026-12-22 · §7 · the leg line gains `answered-calls self-test`, whose guard the Files touched path `tools/roles/answered-calls.js` trips; nothing else moved, by the brief 2026-12-22-prompt-TOOL-dFurnishedOrders-23-leg-line.
- rev-10 · 2026-12-22 · §2 S30, §3 Edges, §6 AC21 · `establishes` is a field and no arm, by `2026-12-22-build-TOOL-dFurnishedOrders-19-deviation-696`: S30 names the functions that render it and what the pass finds present, the edges on units 19 and 31 say the same, and AC21 reads the two shapes a role file renders, those of `TOOL-dFurnishedOrders-31` AC2; nothing else moved, by the brief 2026-12-22-prompt-TOOL-dFurnishedOrders-10-built-parents.
- rev-11 · 2026-12-23 · §2 to §8, §10 · re-grounded on the parents at `02ecf7d9f0`: each item reads held or left, `run_slot_reader` keeps its callers' bounds, a symbol anchor stays refused, S31's two rows are the landed ones, and no version line is a pass's to move, by the brief 2026-12-23-prompt-TOOL-dFurnishedOrders-29-landed-minors.
- rev-12 · 2026-12-23 · §2 S4, §4 Files touched, §6 AC18 · folds the deviation records of the built unit: `2026-12-23-build-TOOL-dFurnishedOrders-29-deviation-849` (any bracketed label ahead of a notice is admitted), `2026-12-23-build-TOOL-dFurnishedOrders-29-deviation-850` (the files S15 and S23 also changed) and `2026-12-23-build-TOOL-dFurnishedOrders-29-deviation-851` (the shipped loop rows refuse the exclusion first); no other criterion moved, by the brief 2026-12-23-prompt-TOOL-dFurnishedOrders-29-fold.

## 10. Reuse audit

The seams extended: `run_slot_reader` of `tools/roles/roles_lib.py` for S11 and S24, no second reader
minted; `check_upstream_answers` and `render_return_schema` there for S13; `check_slices` for S15;
`tools/playbook/gov_tag.py#main`'s dispatch beside `anchors`, over `read_namespaces`, for S32;
`loadScratchGuard` of `tools/roles/spawn-guard.js` for S20; `derive_notices` and `build_notice_rows` for S4
and S5. `python tools/codebase-map/reuse_lookup.py "locate or create a build folder record file by its
name tail"` ranked no record locator; `resolve_build_ledger` is unit 10's since. The recall probe returned
two earlier minors batches and units 6 and 14's file lists, none disagreeing with source.

Recall terms used: `python tools/memory-recall/query.py "which minor findings of the dFurnishedOrders
spec audit land on the roles kit" --terms "minors batch roles handoff read_policy_setting read_item_seed
resolve_build_record slot subprocess not-installed answered-calls scratch-guard"`
