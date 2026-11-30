# TOOL-dBoundRoles-43 — the round-1 audit's 46 roles-code minors: one grammar each for returns, shapes and slots, one reader and writer each, bounded readers, resumable steps, and the registries they feed

**Status:** CLOSED · rev-8 · 2026-11-23 · node d · Tier-2 · base 462d20f3 · streams tooling · order 28 · advances TOOL-dBoundRoles-27

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-26-build-TOOL-dBoundRoles-1-agent-ledger.md](../build/2026-10-26-build-TOOL-dBoundRoles-1-agent-ledger.md) | log | TOOL-dBoundRoles-1 TOOL-dBoundRoles-2 TOOL-dBoundRoles-3 TOOL-dBoundRoles-4 TOOL-dBoundRoles-5 TOOL-dBoundRoles-6 TOOL-dBoundRoles-7 TOOL-dBoundRoles-8 TOOL-dBoundRoles-9 TOOL-dBoundRoles-10 TOOL-dBoundRoles-11 TOOL-dBoundRoles-12 TOOL-dBoundRoles-13 TOOL-dBoundRoles-14 TOOL-dBoundRoles-15 TOOL-dBoundRoles-16 TOOL-dBoundRoles-17 TOOL-dBoundRoles-18 TOOL-dBoundRoles-19 TOOL-dBoundRoles-20 TOOL-dBoundRoles-21 TOOL-dBoundRoles-22 TOOL-dBoundRoles-23 TOOL-dBoundRoles-24 TOOL-dBoundRoles-25 TOOL-dBoundRoles-26 TOOL-dBoundRoles-37 TOOL-dBoundRoles-38 TOOL-dBoundRoles-39 TOOL-dBoundRoles-40 TOOL-dBoundRoles-41 TOOL-dBoundRoles-42 TOOL-dBoundRoles-44 TOOL-dBoundRoles-45 TOOL-dBoundRoles-46 TOOL-dBoundRoles-47 TOOL-dBoundRoles-48 TOOL-dBoundRoles-49 TOOL-dBoundRoles-50 TOOL-dBoundRoles-51 TOOL-dBoundRoles-52 TOOL-dBoundRoles-53 TOOL-dBoundRoles-54 TOOL-dBoundRoles-55 TOOL-dBoundRoles-56 TOOL-dBoundRoles-57 TOOL-dBoundRoles-58 TOOL-dBoundRoles-59 TOOL-dBoundRoles-60 TOOL-dBoundRoles-61 TOOL-dBoundRoles-62 TOOL-dBoundRoles-63 TOOL-dBoundRoles-64 TOOL-dBoundRoles-65 TOOL-dBoundRoles-66 TOOL-dBoundRoles-67 TOOL-dBoundRoles-68 TOOL-dBoundRoles-69 TOOL-dBoundRoles-81 TOOL-dBoundRoles-82 TOOL-dBoundRoles-83 TOOL-dBoundRoles-84 TOOL-dBoundRoles-85 TOOL-dBoundRoles-86 TOOL-dBoundRoles-87 TOOL-dBoundRoles-88 TOOL-dBoundRoles-89 TOOL-dBoundRoles-90 TOOL-dBoundRoles-91 TOOL-dBoundRoles-92 TOOL-dBoundRoles-93 TOOL-dBoundRoles-95 TOOL-dBoundRoles-96 |
| [2026-10-26-build-TOOL-dBoundRoles-37-round1-fix-return.md](../build/2026-10-26-build-TOOL-dBoundRoles-37-round1-fix-return.md) | research | TOOL-dBoundRoles-37 TOOL-dBoundRoles-40 TOOL-dBoundRoles-42 TOOL-dBoundRoles-44 |
| [2026-10-26-build-TOOL-dBoundRoles-43-deviation-431.md](../build/2026-10-26-build-TOOL-dBoundRoles-43-deviation-431.md) | deviation | — |
| [2026-10-26-build-TOOL-dBoundRoles-43-deviation-432.md](../build/2026-10-26-build-TOOL-dBoundRoles-43-deviation-432.md) | deviation | — |
| [2026-10-26-build-TOOL-dBoundRoles-43-deviation-433.md](../build/2026-10-26-build-TOOL-dBoundRoles-43-deviation-433.md) | deviation | — |
| [2026-10-26-build-TOOL-dBoundRoles-43-round1-size-return.md](../build/2026-10-26-build-TOOL-dBoundRoles-43-round1-size-return.md) | research | TOOL-dBoundRoles-3 TOOL-dBoundRoles-24 TOOL-dBoundRoles-44 |
| [2026-10-26-build-TOOL-dBoundRoles-45-round2-fix-return.md](../build/2026-10-26-build-TOOL-dBoundRoles-45-round2-fix-return.md) | research | TOOL-dBoundRoles-45 TOOL-dBoundRoles-49 TOOL-dBoundRoles-50 TOOL-dBoundRoles-51 |
| [2026-11-05-build-TOOL-dBoundRoles-43-deviation-434.md](../build/2026-11-05-build-TOOL-dBoundRoles-43-deviation-434.md) | deviation | — |
| [2026-11-22-build-TOOL-dBoundRoles-43-2-acceptance-ledger.md](../build/2026-11-22-build-TOOL-dBoundRoles-43-2-acceptance-ledger.md) | journal | — |
| [2026-11-23-build-TOOL-dBoundRoles-43-1-main-loop-decision.md](../build/2026-11-23-build-TOOL-dBoundRoles-43-1-main-loop-decision.md) | journal | — |
| [2026-11-23-build-TOOL-dBoundRoles-43-3-main-loop-decision.md](../build/2026-11-23-build-TOOL-dBoundRoles-43-3-main-loop-decision.md) | journal | — |
| [2026-11-23-build-TOOL-dBoundRoles-43-deviation-435.md](../build/2026-11-23-build-TOOL-dBoundRoles-43-deviation-435.md) | deviation | — |
| [2026-11-23-build-TOOL-dBoundRoles-43-red-fix-46.md](../build/2026-11-23-build-TOOL-dBoundRoles-43-red-fix-46.md) | red-fix | — |
| [2026-11-23-build-TOOL-dBoundRoles-43-red-fix-47.md](../build/2026-11-23-build-TOOL-dBoundRoles-43-red-fix-47.md) | red-fix | — |
| [2026-11-23-build-TOOL-dBoundRoles-43-red-fix-48.md](../build/2026-11-23-build-TOOL-dBoundRoles-43-red-fix-48.md) | red-fix | — |
| [2026-11-23-build-TOOL-dBoundRoles-43-widen-10.md](../build/2026-11-23-build-TOOL-dBoundRoles-43-widen-10.md) | widen | — |
| [2026-11-23-build-TOOL-dBoundRoles-43-widen-11.md](../build/2026-11-23-build-TOOL-dBoundRoles-43-widen-11.md) | widen | — |
| [2026-11-23-build-TOOL-dBoundRoles-43-widen-12.md](../build/2026-11-23-build-TOOL-dBoundRoles-43-widen-12.md) | widen | — |
| [2026-11-23-build-TOOL-dBoundRoles-43-widen-9.md](../build/2026-11-23-build-TOOL-dBoundRoles-43-widen-9.md) | widen | — |
| [2026-11-29-build-TOOL-dBoundRoles-1-runlog-062906ff.md](../build/2026-11-29-build-TOOL-dBoundRoles-1-runlog-062906ff.md) | log | TOOL-dBoundRoles-1 TOOL-dBoundRoles-2 TOOL-dBoundRoles-3 TOOL-dBoundRoles-4 TOOL-dBoundRoles-5 TOOL-dBoundRoles-6 TOOL-dBoundRoles-7 TOOL-dBoundRoles-8 TOOL-dBoundRoles-9 TOOL-dBoundRoles-10 TOOL-dBoundRoles-11 TOOL-dBoundRoles-12 TOOL-dBoundRoles-13 TOOL-dBoundRoles-14 TOOL-dBoundRoles-15 TOOL-dBoundRoles-16 TOOL-dBoundRoles-17 TOOL-dBoundRoles-18 TOOL-dBoundRoles-19 TOOL-dBoundRoles-20 TOOL-dBoundRoles-21 TOOL-dBoundRoles-22 TOOL-dBoundRoles-23 TOOL-dBoundRoles-24 TOOL-dBoundRoles-25 TOOL-dBoundRoles-26 TOOL-dBoundRoles-37 TOOL-dBoundRoles-38 TOOL-dBoundRoles-39 TOOL-dBoundRoles-40 TOOL-dBoundRoles-41 TOOL-dBoundRoles-42 TOOL-dBoundRoles-44 TOOL-dBoundRoles-45 TOOL-dBoundRoles-46 TOOL-dBoundRoles-47 TOOL-dBoundRoles-48 TOOL-dBoundRoles-49 TOOL-dBoundRoles-50 TOOL-dBoundRoles-51 TOOL-dBoundRoles-52 TOOL-dBoundRoles-53 TOOL-dBoundRoles-54 TOOL-dBoundRoles-55 TOOL-dBoundRoles-56 TOOL-dBoundRoles-57 TOOL-dBoundRoles-58 TOOL-dBoundRoles-59 TOOL-dBoundRoles-60 TOOL-dBoundRoles-61 TOOL-dBoundRoles-62 TOOL-dBoundRoles-63 TOOL-dBoundRoles-64 TOOL-dBoundRoles-65 TOOL-dBoundRoles-66 TOOL-dBoundRoles-67 TOOL-dBoundRoles-68 TOOL-dBoundRoles-69 TOOL-dBoundRoles-81 TOOL-dBoundRoles-82 TOOL-dBoundRoles-83 TOOL-dBoundRoles-84 TOOL-dBoundRoles-85 TOOL-dBoundRoles-86 TOOL-dBoundRoles-87 TOOL-dBoundRoles-88 TOOL-dBoundRoles-89 TOOL-dBoundRoles-90 TOOL-dBoundRoles-91 TOOL-dBoundRoles-92 TOOL-dBoundRoles-93 TOOL-dBoundRoles-95 TOOL-dBoundRoles-96 |
| [2026-10-26-prompt-TOOL-dBoundRoles-1-parents-crosscheck.md](../prompts/2026-10-26-prompt-TOOL-dBoundRoles-1-parents-crosscheck.md) | research | TOOL-dBoundRoles-1 TOOL-dBoundRoles-2 TOOL-dBoundRoles-3 TOOL-dBoundRoles-5 TOOL-dBoundRoles-6 TOOL-dBoundRoles-9 TOOL-dBoundRoles-11 TOOL-dBoundRoles-12 TOOL-dBoundRoles-14 TOOL-dBoundRoles-15 TOOL-dBoundRoles-16 TOOL-dBoundRoles-17 TOOL-dBoundRoles-20 TOOL-dBoundRoles-21 TOOL-dBoundRoles-22 TOOL-dBoundRoles-23 TOOL-dBoundRoles-24 TOOL-dBoundRoles-25 TOOL-dBoundRoles-37 TOOL-dBoundRoles-42 TOOL-dBoundRoles-49 TOOL-dBoundRoles-50 TOOL-dBoundRoles-54 TOOL-dBoundRoles-55 TOOL-dBoundRoles-56 TOOL-dBoundRoles-57 TOOL-dBoundRoles-58 TOOL-dBoundRoles-59 TOOL-dBoundRoles-60 TOOL-dBoundRoles-62 TOOL-dBoundRoles-63 TOOL-dBoundRoles-64 TOOL-dBoundRoles-66 TOOL-dBoundRoles-69 |
| [2026-10-26-prompt-TOOL-dBoundRoles-1-parents-reground.md](../prompts/2026-10-26-prompt-TOOL-dBoundRoles-1-parents-reground.md) | research | TOOL-dBoundRoles-1 TOOL-dBoundRoles-2 TOOL-dBoundRoles-3 TOOL-dBoundRoles-5 TOOL-dBoundRoles-6 TOOL-dBoundRoles-11 TOOL-dBoundRoles-12 TOOL-dBoundRoles-14 TOOL-dBoundRoles-20 TOOL-dBoundRoles-21 TOOL-dBoundRoles-22 TOOL-dBoundRoles-23 TOOL-dBoundRoles-25 TOOL-dBoundRoles-60 |
| [2026-10-26-prompt-TOOL-dBoundRoles-37-round1-fix-brief.md](../prompts/2026-10-26-prompt-TOOL-dBoundRoles-37-round1-fix-brief.md) | research | TOOL-dBoundRoles-37 TOOL-dBoundRoles-40 TOOL-dBoundRoles-42 |
| [2026-10-26-prompt-TOOL-dBoundRoles-43-round1-size-brief.md](../prompts/2026-10-26-prompt-TOOL-dBoundRoles-43-round1-size-brief.md) | research | TOOL-dBoundRoles-3 TOOL-dBoundRoles-24 |
| [2026-10-26-prompt-TOOL-dBoundRoles-45-round2-fix-brief.md](../prompts/2026-10-26-prompt-TOOL-dBoundRoles-45-round2-fix-brief.md) | research | TOOL-dBoundRoles-45 TOOL-dBoundRoles-49 TOOL-dBoundRoles-50 TOOL-dBoundRoles-51 |
| [2026-11-05-prompt-TOOL-dBoundRoles-3-owner-forks.md](../prompts/2026-11-05-prompt-TOOL-dBoundRoles-3-owner-forks.md) | research | TOOL-dBoundRoles-3 TOOL-dBoundRoles-6 TOOL-dBoundRoles-20 TOOL-dBoundRoles-22 |
| [2026-11-22-prompt-TOOL-dBoundRoles-20-spec-tokens-d-brief.md](../prompts/2026-11-22-prompt-TOOL-dBoundRoles-20-spec-tokens-d-brief.md) | journal | TOOL-dBoundRoles-20 TOOL-dBoundRoles-19 TOOL-dBoundRoles-18 TOOL-dBoundRoles-25 TOOL-dBoundRoles-44 TOOL-dBoundRoles-50 TOOL-dBoundRoles-58 TOOL-dBoundRoles-60 |
| [2026-11-22-prompt-TOOL-dBoundRoles-25-reground-n-brief.md](../prompts/2026-11-22-prompt-TOOL-dBoundRoles-25-reground-n-brief.md) | journal | TOOL-dBoundRoles-25 TOOL-dBoundRoles-42 |
| [2026-11-22-prompt-TOOL-dBoundRoles-43-build-brief.md](../prompts/2026-11-22-prompt-TOOL-dBoundRoles-43-build-brief.md) | journal | — |
| [2026-11-23-prompt-TOOL-dBoundRoles-43-2-spec-writer.md](../prompts/2026-11-23-prompt-TOOL-dBoundRoles-43-2-spec-writer.md) | journal | — |
| [2026-11-23-prompt-TOOL-dBoundRoles-43-leg-rename-brief.md](../prompts/2026-11-23-prompt-TOOL-dBoundRoles-43-leg-rename-brief.md) | journal | TOOL-dBoundRoles-50 TOOL-dBoundRoles-56 TOOL-dBoundRoles-58 TOOL-dBoundRoles-60 TOOL-dBoundRoles-62 TOOL-dBoundRoles-63 TOOL-dBoundRoles-64 TOOL-dBoundRoles-66 TOOL-dBoundRoles-69 |
| [2026-10-26-review-TOOL-dBoundRoles-37-spec-audit-round1.md](../reviews/2026-10-26-review-TOOL-dBoundRoles-37-spec-audit-round1.md) | spec-audit | TOOL-dBoundRoles-37 TOOL-dBoundRoles-38 TOOL-dBoundRoles-39 TOOL-dBoundRoles-40 TOOL-dBoundRoles-41 TOOL-dBoundRoles-42 TOOL-dBoundRoles-44 |
| [2026-11-24-review-TOOL-dBoundRoles-1-closing-diff-review-round1.md](../reviews/2026-11-24-review-TOOL-dBoundRoles-1-closing-diff-review-round1.md) | diff-review | TOOL-dBoundRoles-1 TOOL-dBoundRoles-2 TOOL-dBoundRoles-3 TOOL-dBoundRoles-4 TOOL-dBoundRoles-5 TOOL-dBoundRoles-6 TOOL-dBoundRoles-7 TOOL-dBoundRoles-8 TOOL-dBoundRoles-9 TOOL-dBoundRoles-10 TOOL-dBoundRoles-11 TOOL-dBoundRoles-12 TOOL-dBoundRoles-13 TOOL-dBoundRoles-14 TOOL-dBoundRoles-15 TOOL-dBoundRoles-16 TOOL-dBoundRoles-17 TOOL-dBoundRoles-18 TOOL-dBoundRoles-19 TOOL-dBoundRoles-20 TOOL-dBoundRoles-21 TOOL-dBoundRoles-22 TOOL-dBoundRoles-23 TOOL-dBoundRoles-24 TOOL-dBoundRoles-25 TOOL-dBoundRoles-26 TOOL-dBoundRoles-37 TOOL-dBoundRoles-38 TOOL-dBoundRoles-39 TOOL-dBoundRoles-40 TOOL-dBoundRoles-41 TOOL-dBoundRoles-42 TOOL-dBoundRoles-44 TOOL-dBoundRoles-45 TOOL-dBoundRoles-46 TOOL-dBoundRoles-47 TOOL-dBoundRoles-48 TOOL-dBoundRoles-49 TOOL-dBoundRoles-50 TOOL-dBoundRoles-51 TOOL-dBoundRoles-52 TOOL-dBoundRoles-53 TOOL-dBoundRoles-54 TOOL-dBoundRoles-55 TOOL-dBoundRoles-56 TOOL-dBoundRoles-57 TOOL-dBoundRoles-58 TOOL-dBoundRoles-59 TOOL-dBoundRoles-60 TOOL-dBoundRoles-61 TOOL-dBoundRoles-62 TOOL-dBoundRoles-63 TOOL-dBoundRoles-64 TOOL-dBoundRoles-65 TOOL-dBoundRoles-66 TOOL-dBoundRoles-67 TOOL-dBoundRoles-68 TOOL-dBoundRoles-69 TOOL-dBoundRoles-81 TOOL-dBoundRoles-82 TOOL-dBoundRoles-83 TOOL-dBoundRoles-84 TOOL-dBoundRoles-85 |

<!-- /gen:spec-records -->

## 1. Goal

The round-1 spec audit of the 26 unit specs
(`memory/builds/dBoundRoles/reviews/2026-10-26-review-TOOL-dBoundRoles-1-spec-audit-round1.md`) confirmed
six HIGH findings, `TOOL-dBoundRoles-37` to `-42`, and 43 MEDIUM and 14 LOW, which M4 batches in two by M6
(§4). This unit takes the 34 MEDIUM and 12 LOW that write or read the roles code, hooks, govkit steps and
playbook extractor, each id named on its item in §2; `TOOL-dBoundRoles-44` takes the other 11 (§3). Each
id is its own item, even where the report merged two; ids 47 and 53 are the MEDIUM halves of `-37` and
`-41`. Items keep their pre-split numbers, so eleven S-numbers are absent.

## 2. Scope (IN)

- **S1** — id 1. `parse_return_template` in
  `tools/roles/roles_lib.py` reads `type := … | value ("|" value)*`; R2 refuses an empty set and a value named
  twice, not a set of one. The five one-value templates of unit 2 §4 (`gov-spec-writer` `done`,
  `gov-skeptic` `judged`, `gov-synthesizer` `reported`, `gov-orienter` `oriented`, `gov-session` `sent`) pass,
  and the grammar line in `tools/roles/README.md` says so. At HEAD the parser already reads a bare word
  as a set of one (`tools/roles/roles_lib.py#parse_return_template`), as unit 2 built it, so the pass
  records that end state. Observed by AC1.
- **S2** — id 2. No unit builds a shape refusal (unit 16 §8 F3; unit 25 §3 moves
  each rule unchanged), so a rev bump of unit 25's spec, its §9 line naming id 2 and this unit, made by its
  pass or else this one, amends AC3 to the moved `checkHarnessCall` refusing a `roles` value naming no
  agent-true role, answered AMENDED in its ledger (§8 F3). Observed by AC2.
- **S5** — id 6. `gov-prompt-writer`'s `return` drops `refused`
  from its own `outcome` set, leaving `outcome:framed, …` (legal under S1), and `--framed-by`'s refusal (unit
  4 S3) reads unit 26's composed arm, `outcome: refused`, so unit 26's no-redeclaration rule holds on gov's
  tree (§8 F5). Observed by AC5.
  **Readers:** by name: `tools/roles/handoff.py` (unit 4 S3's refusal) and `tools/roles/check_roles.py` (unit
  26's no-redeclaration rule); READER NOT IN TREE: the role file, which unit 4 adds after base · by value:
  `check_return` (unit 5's, `validate_return` in its spec until that rename), which reads a refused
  return against unit 26's arm.
- **S6** — id 7. `render_agent_file` and `render_handoff`,
  both `render_role` callers, pass the legs of the role's `gates` field, the house `[gates]` row as
  fallback, through the `check_gate_names` path unit 21 S6 gives `render_roles_index`, so each rendered
  `## Ceiling` lists the legs `.claude/roles.json` grants. Observed by AC6.
- **S7** — id 8. `tools/roles/role-schema.toml` holds one `[[field]]`
  row `key = "budget"`, `owner = "gov"`, `shape = "int"`, `required = "every"`, with no `type` or `meaning`
  key; `FRONT_MATTER_KEYS` gains `budget` by derivation; the shape table gains `int`, a non-negative decimal
  integer. Observed by AC7.
- **S8** — id 32. The rows units 1, 16 and 21 add each name a shape of unit 2's
  closed table: `shapes` and `gates` are `list`, and the table gains, stated in the README, `tag`, a tag of
  the namespace the row's `ns` key names (`layer`), and `choice`, one value of the list its `values` key
  names or of the constant it names (`acts-as`, `effort`). `load_role_schema` reads every row without
  refusal (§8 F4). Observed by AC8.
- **S9** — id 9. Unit 19's step `surfaces` and its seed-rule edit
  act on every `house/*.md` the roles descriptor seeds at unit 19's parent commit, unit 1's four new overlays
  among them, never a typed ten. Observed by AC9.
- **S10** — id 10. Where unit 18's up carries an old stem's house text, it writes a level-5 `[[unit]]`
  selecting `role.gov-reviewer` through `write_overlay_units` by S23's route, tagged
  `repo.house.gov-reviewer.<stem>`, not an append to `house/gov-reviewer.md`, which unit 19's render no
  longer reads; unit 18's ledger answers AC6 AMENDED. Observed by AC10.
  **Readers:** by name: `tools/roles/roles_lib.py` (`render_role`), `tools/roles/check_roles.py` (R10)
  and `tools/roles/kit.toml` (the seed include); READER NOT IN TREE: the merged role's house file, unit
  1's · by value: `render_role`, rendering the text (`tools/roles/roles_lib.py@5cf7c56f:1040-1047`),
  and R10, counting its bytes (`tools/roles/check_roles.py@15b68874:433`) in the overlay walk at
  `tools/roles/check_roles.py@15b68874:430-442`, over the files the seed include names
  (`tools/roles/kit.toml@b9102919:38-42`).
- **S11** — id 11. The slot is the overlay row's bare `<name>`: the
  index key, the agent file stem and the actor id `role:<name>` spell it, and the tag `role.adopter.<name>`
  maps to it by one stated rule in `roles_lib.py`. The composition refuses a repository role named as a gov
  slot. Unit 20's ledger answers AC6 AMENDED, its actor patch spelled `role:triager` (§8 F6). Observed by
  AC11.
- **S12** — id 12. `tools/roles/adopt-roles.test.sh`'s stand-in case
  (unit 15 AC2) sets `roles.no-spawn = "recorded-stand-in"` in its fixture policy, and a sibling case without
  it expects the default's refusal naming `roles.no-spawn` (§8 F7). Observed by AC12.
- **S13** — id 13. `render_role` composes the arm into
  `## Return` after the role's template, from `role-schema.toml`'s `[return.refusal]` table, and
  `render_agents.py` appends nothing, so the arm sits inside `render_static_block`, R5's budget and the
  `role-sha`. Observed by AC13.
- **S14** — id 36. For every agent-true role, the `## Return` section
  of `.claude/agents/<slot>.md` is byte-equal to the one `handoff.py render --role <slot>` writes under
  `## Role`, and `gov-session`'s handoff carries `outcome: refused` once. Observed by AC14.
- **S15** — id 24. `memory/project/method-carriers.txt` holds
  no row for `.claude/agents/gov-spec-reviewer.md` or `.claude/agents/gov-diff-reviewer.md`. Observed by AC15.
- **S16** — id 46. Each `.claude/agents/*.md` naming
  `BUILD-METHOD.md` has one row in `method-carriers.txt`, a declared-set ledger keyed by path whose rows
  are `<path>\t<count>\t<sha>\t<disposition>` (`memory/project/method-carriers.txt@eb65744f:1`); a
  gained row's reason is its record's (§8 F18). Observed by AC16.
- **S17** — id 25. `tools/govkit/steps/reviewer_merge.py`'s up
  replaces every row of the target's `<memory root>/project/method-carriers.txt` naming either old type with
  one `.claude/agents/gov-reviewer.md` row, de-duplicated, in that ledger's grammar and carrying the
  disposition §8 F18 gives, the file in its before-image and its down; govkit case
  `reviewer-merge-carriers` holds it. Observed by AC17.
- **S19** — id 27. Over `tools/hooks/scratch-guard.js`
  and `tools/roles/spawn-guard.js`, the hooks reading the three keys after unit 25,
  `git grep -n -E "policy\.toml|\.governance/"` prints only the `readPolicy` import and locator lines.
  At HEAD it prints none in `scratch-guard.js` and one locator line in the hook, the receipt comment of
  its `resolveKitDir` port (`tools/hooks/agent-cap.js@935a910d:1187`), which unit 25's §8 F7 carries
  into both hooks. Observed by AC19.
- **S21** — id 31. `read_policy_setting` (unit 21 S1) is the one
  runner of `policy.py get`, the seam PLAY-dOrderedCharter-7 §4 gives a sibling kit: unit 15's
  `instructions.task-charter` read (`None` meaning `when-not-static`), unit 10's `roles.no-spawn`, unit 11's
  key, unit 5's `roles.retries` and unit 22's agent limit each call it, with `with_default` where they read
  the catalogue default, and no file under `tools/roles/` runs `get` outside it or imports the policy kit.
  Observed by AC21.
- **S22** — id 35. `WRITE_FOLDERS` has one home, `roles_lib.py`: `render_role`,
  `derive_allowance` and `check_roles.py`, as `lib.WRITE_FOLDERS`, read it, and `roles_lib.py` imports
  nothing from `check_roles.py`. `check_roles.py`'s alias line `WRITE_FOLDERS = lib.WRITE_FOLDERS`
  (`tools/roles/check_roles.py@15b68874:137`) goes, so its readers spell `lib.WRITE_FOLDERS`. Observed by AC22.
- **S23** — id 37. `reviewer_merge.py`'s value edit of
  `.governance/instructions.toml` goes through `write_overlay_units` in `tools/playbook/overlay.py`, given a
  re-key mode mapping old tag values to new, so the one writer keeps its ordering and its byte-identical
  file on refusal. No `write_overlay_values` exists (§8 F8). A govkit module imports no playbook module
  (TOOL-dWitnessedBar-28 S5), so the step runs a playbook verb as a subprocess (§8 F17). Observed by AC23.
- **S24** — id 38. `extract_role` in
  `tools/playbook/tag_index.py` also yields `role.adopter.<name>` for each `[[role]]` row of
  `instructions.toml`, the `role` row of `tools/playbook/namespaces.toml` names that file in its
  `source`, and `gov_tag.py --fixture` gains the plant `role-rows-adopter`. Observed by AC24.
- **S25** — id 63. In the fixture, an actor patch citing
  `role.adopter.triager` leaves unit 14 S6's cited-but-undeclared join green, and the join reds naming the
  citation once the overlay row is removed. Observed by AC25.
  **Readers:** by name: READER NOT IN TREE: the row and its citation live in the plant S24 adds to the tag
  fixture of PLAY-dOrderedCharter-19 S13, unbuilt at base · by value: `check_namespace_joins`, unit 14 S6's
  join, which compares the citation with the extractor's declarations.
- **S27** — id 44. `memory/project/testsuite-count-waivers.txt`
  holds no `tools/hooks/agent-cap.test.sh` row, and `tools/roles/spawn-guard.test.sh` prints
  `PASS (<n> assertions)` against a pinned `FLOOR_ASSERTIONS`, the form the count check reads, so it needs
  no row. Observed by AC27.
  **Readers:** by name: `memory/project/testsuite-count-waivers.txt` and `tools/check-testsuite-counts.sh`
  · by value: `tools/check-testsuite-counts.sh@d4bad437:145`, which reds a waiver naming a suite the
  manifest does not run, read from the register its `WAIVERS` line names
  (`tools/check-testsuite-counts.sh@d4bad437:45`), whose row for the suite is
  `memory/project/testsuite-count-waivers.txt@99516f65:9`.
- **S28** — id 45. Citations of deleted files are waived where they cannot move.
  `memory/project/spec-token-waivers.txt` gains one row each for `tools/hooks/agent-cap.js` and
  `tools/hooks/agent-cap.test.sh`, its reason naming `aDeclaredBound-4` and every live dBoundRoles spec citing
  them at the pass, and one row for `tools/roles/house/gov-diff-reviewer.md`, its reason naming unit 18 AC6,
  never a basename (§8 F16). The register is a shrink-only ledger keyed by token, and a row holds no
  reason (`tools/check-spec-tokens.py#read_waivers`). A gained key is admitted only as
  `widened:<record>` (`tools/memory-tree/legacy_ledger.py@eca5d963:491-497`), so each reason is a widen
  record's, written with its row by `python tools/memory-tree/ratchet.py widen spec-token-waivers --key
  <token> --reason <reason> --unit TOOL-dBoundRoles-43`, one call per reason, under the catalogue
  default `retrofit.widen = "record-reason"`. Observed by AC28.
  **Readers:** by name: the live specs citing the paths, listed at the pass by git grep,
  `memory/builds/aDeclaredBound/spec/2026-08-18-spec-TOOL-aDeclaredBound-4.md` among them at base, and
  `memory/project/spec-token-waivers.txt` · by value: `tools/check-spec-tokens.py`, which reds an untracked
  citation, reads the registry (`tools/check-spec-tokens.py#read_waivers`) and reds a stale row
  (`tools/check-spec-tokens.py@a9fc9498:2579-2582`); and `ratchet.py never-gains`, which grades each
  `widened:` row against its record (`tools/memory-tree/ratchet.py@8ee6db8a:37-39`).
- **S29** — id 47. `check_roles_install`'s docstring
  (`tools/govkit/selftest.py#check_roles_install`) says the case expects one agent type per agent-true role and every seeded
  house overlay, as `TOOL-dBoundRoles-37`'s `derive_roles_expected` computes, with no number. At HEAD it
  already types none, its counts read from the source kit (TOOL-dWitnessedBar-23 S6), so the pass names
  `derive_roles_expected` there. Observed by AC29.
- **S32** — id 50. `print_stage_efforts` and every `.get("stages")` reader
  at the build run's base read unit 22's rows through `load_workflows` and `derive_stage_map`. At HEAD
  `c93f676e2` those are `print_harness_args` and `print_stage_efforts` (`tools/roles/handoff.py@c6d87bbb:797`,
  `@c6d87bbb:818`), `load_policy` and `resolve_stage_efforts` (`tools/roles/roles_lib.py@5cf7c56f:840`,
  `@5cf7c56f:1030`), `check_roles` and `print_tag_rows` (`tools/roles/check_roles.py@15b68874:372`,
  `@15b68874:521`), `derive_effort_index` (`tools/roles/render_agents.py@f7385dcf:267`) and the
  adopter suite's staged-workflow probe (`tools/roles/adopt-roles.test.sh@70af238b:332`), which AC32's
  pathspec also reads. Observed by AC32.
- **S34** — id 53. The pass counts the tracked specs and
  brief records under `memory/builds/` holding a backticked `blob:`, `record:` or `cmd:` span, renders a
  builder work order handing each such file of this build as `input:spec` through `TOOL-dBoundRoles-41`'s
  graded text, and records both counts in its ledger; one handing unit 24's spec renders. Observed by AC34.
- **S35** — id 54. Unit 7's `readWorkOrderAllowance` reads the `### allowance`
  heading of the task section outside every fence, walked by `TOOL-dBoundRoles-38`'s `readUnfencedLines`:
  more than one denies the write, naming the count, and one inside a handed block's fence is content; the
  plant `allowance-shadowed` holds it. Observed by AC35.
- **S36** — id 55. Before `--framed-by` places a framing field,
  the render refuses it when any line matches `^#{1,3} `, `FACT_RE`, `MARKER_RE` or `^Framed by:`, naming the
  field and the line. Unit 4 §5's "no new write path" is answered in its ledger. Observed by AC36.
- **S37** — id 57. `reviewer_merge.py`'s up restores every path from its
  before-image and exits 1 on any failure after the image is written, and its step row declares
  `resume = "atomic"` (§8 F11). Observed by AC37.
- **S38** — id 58. `house_overlays_to_instructions.py`'s up
  skips a file whose unit already holds a byte-equal text, removes that file, and refuses only on a tag
  holding different text (§8 F12). Observed by AC38.
  **Readers:** by name: S10's three overlay readers and `tools/roles/render_agents.py`, whose self-test
  fixture writes one; READER NOT IN TREE: the step program, unit 19's · by value: S10's
  `render_role` read, until unit 19 re-points it to the level-5 unit; the fixture's write,
  `tools/roles/render_agents.py@f7385dcf:404-410`.
- **S39** — id 59. `readWorkOrderAllowance` reads the transcript's
  first JSONL line whole up to 8 MiB, denying past it, and denies a typed agent whose first record does not
  parse rather than fall back to the class verdict. Unit 13's ledger answers its Migration's assumption of specs
  under 49152 bytes with the measured count. Observed by AC39.
- **S40** — id 60. `checkDriverRead` admits, with one
  witness line, when `readPolicy` throws or returns a refusal; a plant `policy-refusal` holds it (§8 F13).
  Observed by AC40.
- **S41** — id 61. `spawn_guard_pack.py`'s up, on a
  target with the policy kit and no roles kit, exits non-zero naming the roles kit as rule 7's home and its
  install command, leaving `agent-cap.js` wired; its witness checks the same; a govkit case holds it.
  Observed by AC41.
  **Readers:** by name: `.claude/settings.json`, `tools/settings-merge.py` (`HOOK_MARKER`),
  `tools/hooks/kit.toml` and the rest unit 25 S8 lists; READER NOT IN TREE: the step program, unit 25's
  · by value: `.claude/settings.json`'s `Workflow|Agent` matcher (`.claude/settings.json@0428723e:9`),
  which runs the wired hook and rule 7, and `HOOK_MARKER` (`tools/settings-merge.py@54bc224f:213`).
- **S43** — id 64. `tools/loop/placement.py place --return <file>`
  takes `--agent <agent-id>` and refuses unless the file equals that agent's last assistant text and its
  `.meta.json` names `gov-orienter`, both printed by S56's `handoff.py agent-return`, run as a subprocess
  through the loop kit's inline `resolve_kit_dir`; with no roles kit, `--agent` refuses naming it. The build
  Skill's orientation step passes `--agent` (§8 F15). Observed by AC43.
- **S44** — id 15. `"work-order"` is in
  `READ_FAMILIES["input"]` (unit 14 S4), not a `READ_KEYS` literal, and `gov-prompt-writer`'s `reads` is
  spelled `field.input.question, field.input.work-order`. Observed by AC44.
- **S45** — id 33. `handoff.py`'s `--input` admission refuses
  `work-order`, which only `render --for` fills. Observed by AC45.
- **S46** — id 14. `gov-orienter`'s `return` spells `outcome` with its closed
  set, `card`, and the four placement keys typed as `TOOL-dPlacedRequest-4` S3 and S4 spell them, and a return
  carrying all six validates. Observed by AC46.
- **S49** — id 18. `check_effort_floor` applies at steps 4 to 6 of unit
  22's effort order: the house file, the stage row's `effort` and the role's declared `effort`. Observed by
  AC49.
- **S50** — id 19. `tools/roles/spawn-guard.js` carries unit 3's
  card binding, unit 13's fact re-cut and `TOOL-dBoundRoles-38`'s fence-aware readers, each with its planted
  payload in `spawn-guard.test.sh`. Observed by AC50.
- **S51** — id 20. The roles `.claude/roles.json` gives `writes = none`
  after unit 1, `gov-session` included, are listed in this unit's ledger with what each writes in its
  workflow, and none writes a repository file. Observed by AC51.
- **S52** — id 29. For every role, `budget` less the bytes of
  `render_static_block` over the tree units 2 and 15 leave is recorded in this unit's ledger, and none is
  negative. Observed by AC52.
- **S53** — id 30. `derive_fact_key`'s `blob12` for a file equals the
  first 12 hex digits `git hash-object` prints for its LF bytes, the call `verb_brief` makes at
  `tools/unattended/unattended.sh@7548da57:16915`. Observed by AC53.
- **S54** — id 34. `TASK_FIELDS` is `lib.READ_FAMILIES["task"]`,
  and `INPUT_NAMES` is `READ_FAMILIES["input"]` less a named tuple of render-filled inputs,
  `RENDER_FILLED_INPUTS`, holding `work-order`. Observed by AC54.
- **S55** — id 39. `load_agent_transcript` (`tools/roles/handoff.py#load_agent_transcript`) also returns
  the first `user` record's text and the last assistant text; `check-return` reads through it, reads the
  marker with `extract_prompt_marker` and checks ids with `PATH_ID_RE`, and walks no JSONL of its own.
  Observed by AC55.
- **S56** — id 40. `resolve_agent_transcript(session_dir, agent_id)` is a
  module-level function of `handoff.py` in place of the closure `read_transcript`
  (`tools/roles/handoff.py@c6d87bbb:1273-1276`, inside `print_agent_lines`), and
  `print_agent_lines`, `--framed-by` and the verb `agent-return --agent <id> [--session <file>]` call it; the
  verb finds the session as `agents` does and prints one JSON object, the agent's last assistant text (S55)
  and its meta `agentType`, for S43. Observed by AC56.
- **S57** — id 41. `RUN_ID_RE`, `WORKFLOW_RUNS_DIR` and the session
  directory's derivation sit in `scratch-guard.js`'s exports; `format-guard.js` imports them in
  place of its own (`tools/hooks/format-guard.js@cbfbcff2:113-115`), and `readWorkOrderAllowance` uses them.
  Observed by AC57.

## 3. Non-goals (OUT)

- Rewording the specs of units 1 to 26 (§4); S2 amends by M2's AMEND act.
- The HIGH findings: `TOOL-dBoundRoles-37` to `-42`, whose mechanisms S29 and S34 build on.
- The 11 minors of `TOOL-dBoundRoles-44`: ids 3, 5, 16, 17, 26, 28, 43, 48, 49, 51 and 62.
- The report's left-shift gates (spec-lint joins, build-order check, checklist entries, duplicate-constant
  gate): no clause names them; the items' criteria and §7's arms are the regressions.
- A shape binding for a `Workflow` call's roles: dWellOiledMachine's, per unit 16 §8 F3.

### Edges

- **consumes-from** `TOOL-dBoundRoles-1` — the merged roster and the reviewer files it removes (S15, S16, S28)
- **consumes-from** `TOOL-dBoundRoles-2` — `parse_return_template`, the shape table and `render_role` (S1, S7, S8, S13)
- **consumes-from** `TOOL-dBoundRoles-3` — `derive_allowance` and the card binding (S22, S50)
- **consumes-from** `TOOL-dBoundRoles-4` — `gov-prompt-writer`, `--framed-by` and its transcript read (S5, S36, S44, S45, S56)
- **consumes-from** `TOOL-dBoundRoles-5` — `check-return` and `roles.retries` (S21, S55)
- **consumes-from** `TOOL-dBoundRoles-7` — `readWorkOrderAllowance` (S35, S39, S57)
- **consumes-from** `TOOL-dBoundRoles-9` — the `none` class, whose population S51 re-derives
- **consumes-from** `TOOL-dBoundRoles-10` — `checkDriverRead`, `roles.no-spawn` and AC6 (S12, S19, S21, S40)
- **consumes-from** `TOOL-dBoundRoles-11` — its policy key, which S21 routes through `read_policy_setting`
- **consumes-from** `TOOL-dBoundRoles-12` — the orientation return and the placement step (S43, S46)
- **consumes-from** `TOOL-dBoundRoles-13` — `derive_fact_key` and the Migration's size claim (S39, S53)
- **consumes-from** `TOOL-dBoundRoles-14` — `READ_FAMILIES`, `extract_role` and the cited-but-undeclared join (S24, S25, S44, S54)
- **consumes-from** `TOOL-dBoundRoles-15` — the `budget` row, `render_static_block` and the charter read (S7, S21, S52)
- **consumes-from** `TOOL-dBoundRoles-16` — §8 F3, under which S2 answers unit 25's AC3
- **consumes-from** `TOOL-dBoundRoles-18` — the reviewers' step program (S10, S17, S23, S37)
- **consumes-from** `TOOL-dBoundRoles-19` — the house step and its seed rule (S9, S38)
- **consumes-from** `TOOL-dBoundRoles-20` — the composition and the repository role's tag (S11, S24, S25)
- **consumes-from** `TOOL-dBoundRoles-21` — `read_policy_setting` and the `gates` field (S6, S21)
- **consumes-from** `TOOL-dBoundRoles-22` — the stage rows, the effort order and the limit read (S21, S32, S49)
- **consumes-from** `TOOL-dBoundRoles-23` — `check_effort_floor` (S49)
- **consumes-from** `TOOL-dBoundRoles-24` — the anchor check (S34)
- **consumes-from** `TOOL-dBoundRoles-25` — the pack, the retirement and its step (S2, S19, S27, S28, S41, S50)
- **consumes-from** `TOOL-dBoundRoles-26` — the refusal arm (S5, S13, S14)
- **consumes-from** `TOOL-dBoundRoles-37` — `derive_roles_expected`, whose docstring S29 writes
- **consumes-from** `TOOL-dBoundRoles-38` — `readUnfencedLines`, which S35 walks
- **consumes-from** `TOOL-dBoundRoles-39` — the route test in `check-return`, which S55's transcript read serves
- **consumes-from** `TOOL-dBoundRoles-41` — the graded text (S34)
- **consumes-from** `TOOL-dBoundRoles-42` — the class table, whose count and spec-token rows S27 and S28 dispose
- **hands-off** `TOOL-dBoundRoles-50` — §7, S41's lines, S2's rev bump and S34's counts, which unit 50 completes (ids 4, 5, 6, 22, 29, 30)
- **hands-off** `TOOL-dBoundRoles-58` — S56's `resolve_agent_transcript`, into which unit 58 folds unit 50's second resolver (id 25 of the round-1 audit of units 45 to 51)
- **hands-off** `TOOL-dBoundRoles-64` — the pinned spawn-guard floor and S27's waiver half, which unit 64 keeps as the base term and completes (ids 12, 16 and 32 of the round-1 audit of units 61 to 63)

## 4. Design

### Why two units

M6 admits two batches with disjoint write sets, neither reading the other's writes as a contract or
acceptance input nor sharing a mutable record. This unit holds every item touching the roles kit, hooks,
govkit steps and self-test, playbook extractor or `tools/loop/placement.py`, and the registries reading
their outputs (S16, S27, S2, S28). `TOOL-dBoundRoles-44` holds the docs, Skills, hygiene check, gotcha
pages, dead-path rows, workflows suites' role maps and build README. No path is in both Files touched
lists. Neither touches `memory/DECISIONS.md`, a backlog shard, the run-state file or a generator.

### How an item closes

The batch builds after the units it repairs. Each item states the built tree's end state; the pass does
what is missing or records that a landed unit left it. A contradicted landed criterion (S2, S10, S11) is
answered AMENDED in that unit's ledger; only S2 revises a spec.

### The slot rule S11 states

```
tag role.<slot>          a gov role, slot = the role file's stem
tag role.adopter.<name>  a repository role, slot = <name>; refused where <name> is a gov slot
```

A slot is an agent type and reaches paths, so it satisfies `PATH_ID_RE` (`tools/roles/handoff.py@c6d87bbb:181`),
which a dot fails.

### Inventory

Minted: the shapes `int`, `tag` and `choice`; the tag rule of S11; `rekey` as a mode of
`write_overlay_units`; the plants `allowance-shadowed`, `policy-refusal` and `role-rows-adopter`; the
govkit cases `reviewer-merge-carriers` and the roles-kit-absent case of S41; `RENDER_FILLED_INPUTS`;
`resolve_agent_transcript` and the verb `agent-return`; and the `--agent` flag of `placement.py place`. Each function and constant is asked of `python tools/lexicon/lexicon.py --suggest
<name>` with its `--as` cell.

### Migration

An adopter's one-value `outcome` set becomes legal (S1); its `method-carriers.txt` is re-keyed by the
reviewers' step (S17). No other stored data changes.

### Rollout

Live at landing, at order 28, after every unit it repairs.

### Files touched (estimate)

- `tools/roles/roles_lib.py`
- `tools/roles/role-schema.toml`
- `tools/roles/check_roles.py`
- `tools/roles/render_agents.py`
- `tools/roles/handoff.py`
- `tools/roles/agents/gov-prompt-writer.agent.md`
- `tools/roles/agents/gov-orienter.agent.md`
- `tools/roles/README.md`
- `tools/roles/adopt-roles.test.sh`
- `tools/roles/spawn-guard.js`
- `tools/roles/spawn-guard.test.sh`
- `tools/roles/SKILL.template.md`, rendered to `.claude/skills/build/SKILL.md`
- `tools/hooks/scratch-guard.js`
- `tools/hooks/scratch-guard.test.sh`
- `tools/hooks/format-guard.js`
- `tools/govkit/selftest.py`
- `tools/govkit/steps/reviewer_merge.py`
- `tools/govkit/steps/house_overlays_to_instructions.py`
- `tools/govkit/steps/spawn_guard_pack.py`
- `tools/playbook/overlay.py`
- `tools/playbook/tag_index.py`
- `tools/playbook/namespaces.toml`
- `tools/playbook/gov_tag.py`
- `tools/loop/placement.py`
- `memory/project/method-carriers.txt`
- `memory/project/testsuite-count-waivers.txt`
- `memory/project/spec-token-waivers.txt`
- `memory/builds/dBoundRoles/build/<date>-build-TOOL-dBoundRoles-43-widen-<n>.md` (new, S28 and §8 F18)
- `memory/builds/dBoundRoles/spec/2026-10-25-spec-TOOL-dBoundRoles-25.md`

### Alternatives rejected

- **A cut between code and records.** S16, S27 and S28 read the code's outputs (§4).
- **Folding each fix into its unit's spec now.** M4 refuses a fold at the exit.

## 5. Production-readiness checklist

- security — S35, S36, S39 and S43 narrow forging and fall-back paths; S40 lets the driver repair a broken
  policy; S41 refuses rather than drop a guard. No new write path but S23's mode (§8 F17).
- perf / scale — S39 reads a first record of at most 8 MiB; the rest are greps and existing reads.
- error / empty / loading states — S37 and S38 recover after a kill; S40 states a throw's verdict.
- observability — every new refusal names its rule, field or line.
- risks — S2 amends a criterion of unit 25.
- testing — by probe, grep, fixture, plant or a one-case slice; the arms of §7 at the close.
- migration — as §4 says.
- user docs — `help/roles.md` is `TOOL-dBoundRoles-44`'s; no item here changes a page.

## 6. Acceptance criteria

The slice below is
`python -c "import sys,pathlib,tempfile; sys.path.insert(0,'tools/govkit'); import selftest as s; s.<case function>(pathlib.Path(tempfile.mkdtemp())); print(s.FAILURES)"`,
from the repo root: one govkit case function, no suite.

- **AC1** — When `python tools/roles/check_roles.py` runs over gov's built tree it exits 0, and
  `python -c "import roles_lib as r; print(r.parse_return_template('outcome:done'))"` in `tools/roles/` prints
  one entry whose type is the one-value tuple `('done',)`.
  Red when: R2 refuses a set of one, so the five templates red.
- **AC2** — When `grep -n 'AC3' <unit 25's acceptance ledger>` runs, its answer is AMENDED naming the
  revision, unit 25's §9 logs it naming id 2, and the moved spawn guard exits 2 on a `Workflow` payload whose
  `args.roles` names a role that is not agent-true.
  Red when: AC3 is answered OBSERVED with no refusal behind it.
- **AC5** — When the prompt writer's role file is read, the `outcome` set of its `return:` line holds no
  `refused`, and `check_roles.py` over gov's tree exits 0.
  Red when: the role redeclares the arm, or the checker admits it.
- **AC6** — When a probe compares each rendered agent file's `gate legs:` line under `## Ceiling` with
  `.claude/roles.json`'s `gates` for that slot, every pair is equal and `gov-builder`'s is not `none`.
  Red when: the ceiling reads the moved house row and renders none.
- **AC7** — When `python -c` calls `roles_lib.load_role_schema()` it returns a `budget` row with shape `int`
  and required `every`, and `grep -n '"budget"' tools/roles/roles_lib.py` prints no tuple literal.
  Red when: the row carries `type`, or `budget` is typed beside the schema.
- **AC8** — When `python -c` loads every role-schema row through `load_role_schema`, none raises `RolesError`
  and each row's shape keys the README's shape table.
  Red when: a later row names a shape the table lacks, so every roles run refuses at load.
- **AC9** — When a probe reads unit 19's step row in `tools/roles/kit.toml`, its `surfaces` equal one `file:`
  member per `house/*.md` that file's seed row lists as `git show` prints it at unit 19's parent.
  Red when: the step names a typed ten and leaves unit 1's overlays seeded.
  figure: DERIVED from the parent commit at observation time.
- **AC10** — When the reviewers' step's up runs on a fixture target whose old diff reviewer's house file holds
  one line, its overlay gains a level-5 unit selecting `role.gov-reviewer` holding it, and the merged role's
  re-rendered agent file carries it between `<!-- gov:repo -->` and its close.
  Red when: the text is appended to a house file no render reads.
- **AC11** — When `check_roles.py` and the index render run in unit 20's fixture, `.claude/roles.json` keys
  the repository role `triager`, `check_item_roles` resolves `role:triager`, and a repository role named
  `gov-builder` is refused.
  Red when: the index, the actor and the tag spell the slot two ways.
- **AC12** — When `grep -n 'recorded-stand-in' tools/roles/adopt-roles.test.sh` runs, it names the stand-in
  case, and `handoff.py render --stand-in` in a fixture with `roles.no-spawn` unset exits non-zero naming it.
  Red when: the stand-in case leans on the old default.
- **AC13** — When `grep -c "outcome: refused"` runs over every file under `.claude/agents/`, each counts 1,
  and `grep -n "outcome: refused" tools/roles/render_agents.py` prints nothing.
  Red when: the arm is appended outside `render_role`, unseen by R5 and the role-sha.
- **AC14** — When a probe extracts `## Return` from `.claude/agents/gov-builder.md` and from
  `handoff.py render --role gov-builder --build tFix --stdout`, they are byte-equal, and
  `handoff.py render --role gov-session … --stdout` carries `outcome: refused` once.
  Red when: the two routes compose different return blocks.
- **AC15** — When `grep -c -E 'gov-(spec|diff)-reviewer' memory/project/method-carriers.txt` runs, it prints
  0. Red when: a declared carrier names a file that is gone.
- **AC16** — When `comm -23` compares the sorted output of `grep -l BUILD-METHOD .claude/agents/*.md` with the
  sorted first fields of `memory/project/method-carriers.txt`, it prints nothing.
  Red when: a rendered agent file names the method undeclared.
- **AC17** — When the slice runs the `reviewer-merge-carriers` case, whose up meets a registry naming both old
  types, the registry holds one row for the merged role's agent file, the down restores it byte-identical,
  and `FAILURES` prints empty.
  Red when: the adopter's registry keeps a row for a deleted type.
- **AC19** — When `git grep -n -E "policy\.toml|\.governance/"` runs over `tools/hooks/scratch-guard.js` and
  the roles pack's spawn guard, it prints only `readPolicy`'s import and locator lines, the resolver port's
  receipt comment among them; over a scratch copy
  that reads the policy file with `fs` it prints that line too.
  Red when: a hook parses the policy file beside the reader.
- **AC21** — When `git grep -n -E "policy\.py.*get|from policy import|import policy" -- 'tools/roles/*.py'`
  runs, it prints only lines inside `read_policy_setting`, none an import.
  Red when: a second reader runs `get`, or the roles kit imports `resolve`.
- **AC22** — When `git grep -n "^WRITE_FOLDERS = " -- tools/roles` runs it prints one line, in
  `tools/roles/roles_lib.py`, and `grep -n "import check_roles" tools/roles/roles_lib.py` prints nothing.
  Red when: the library imports its importer, or the folders are copied.
- **AC23** — When the reviewers' step program is read, it imports no playbook module and writes the overlay
  only by §8 F17's verb, and `write_overlay_units` in re-key mode on a fixture overlay with a refused value
  leaves the file byte-identical.
  Red when: the step writes the overlay through a second writer or an import.
- **AC24** — When the tag fixture runs with `--plant role-rows-adopter`, the index holds
  `role.adopter.triager`.
  Red when: an overlay role row yields no tag.
- **AC25** — When the plant's actor patch cites `role.adopter.triager`, the cited-but-undeclared join is
  green; with the overlay row removed it reds naming the citation's path and line.
  Red when: an adopter role citation reds while declared, or passes while undeclared.
- **AC27** — When `grep -c 'agent-cap.test' memory/project/testsuite-count-waivers.txt` runs it prints 0, and
  the pack's suite holds a `PASS ($n assertions)` line beside its `FLOOR_ASSERTIONS`.
  Red when: the waiver names a suite no leg runs, or the new suite prints no count.
- **AC28** — When `memory/project/spec-token-waivers.txt` is read, it holds one row per retired hook path
  and one for the old diff reviewer's house file, each `widened:` to a record whose Reason names the
  citing specs.
  Red when: a live spec's citation of a deleted file has no row.
- **AC29** — When `grep -n -E 'nine agent types|ten seeded' tools/govkit/selftest.py` runs it prints nothing.
  Red when: the docstring keeps the counts the code no longer types.
- **AC32** — When `git grep -n '\.get("stages")' -- tools/roles` runs it prints only lines inside
  `load_workflows`, and `python tools/roles/handoff.py stage-efforts build` in the roles fixture exits 0.
  Red when: a reader still needs the inline table, so `stage-efforts` refuses every workflow.
- **AC34** — When this unit's ledger is read, it holds the two counts of S34, and
  `handoff.py render --role gov-builder --input spec=<unit 24's spec> --stdout` exits 0 in the roles fixture.
  Red when: a work order handing spec 24 refuses on its own grammar spans.
- **AC35** — When the `allowance-shadowed` plant hands a spec whose fenced content holds a wider
  `### allowance`, the narrower authored block governs; with a second authored block outside every fence the
  write is denied naming the count.
  Red when: a first-match reader takes a shadow block.
- **AC36** — When `--framed-by` reads a fixture return whose `job` holds a `### allowance` line and a fact
  line, the render exits non-zero naming `job` and the first offending line.
  Red when: a framing field places an executor-shaped line in the hashed task.
- **AC37** — When the slice runs S37's case, stubbing `render_agents.py` to exit 1 during the reviewers' up,
  every before-image path is byte-identical and the up exits 1; a re-run without the stub completes.
  Red when: a failure after re-keying leaves the target half-migrated.
- **AC38** — When the house step is killed after writing a unit and before removing its file, a re-run
  completes and `witness` exits 0; with the unit's text changed, the re-run refuses naming the tag.
  Red when: the step refuses its own partial state.
- **AC39** — When `readWorkOrderAllowance` reads a fixture transcript whose first record is 300 KB with an
  allowance block at its end, the allowance narrows the write; with that record truncated mid-JSON the write
  is denied for the typed agent.
  Red when: a large work order falls back to the class verdict.
- **AC40** — When the `policy-refusal` plant makes `readPolicy` throw, `checkDriverRead` admits a `Read` and
  prints one witness line.
  Red when: a broken mirror locks the driver out of the reads that repair it.
- **AC41** — When the slice runs S41's case, an up on a target with the hooks and policy kits and no roles
  kit, it exits non-zero naming the roles kit and its install command, and `.claude/settings.json` still
  wires the retired hook.
  Red when: the up drops rule 7 with a witness that exits 0.
- **AC43** — When the placement verb runs with
  `--return <hand-written file> --agent <a gov-orienter agent id>`, it refuses naming the byte mismatch; with
  the agent's own last text it records the placement; `grep -nE "^(import|from) (handoff|roles_lib)"
  tools/loop/placement.py` prints nothing.
  Red when: driver-typed text becomes an agent placement, or the loop kit imports the roles kit.
- **AC44** — When `python -c` calls `roles_lib.parse_read_key('field.input.work-order')` it returns
  `('input:work-order', False)`, and the prompt writer's role file spells `field.input.work-order` on its
  reads line.
  Red when: the work order is a literal beside the families.
- **AC45** — When `handoff.py render --role gov-researcher --input work-order=x` runs, it exits non-zero
  naming `work-order`.
  Red when: the driver can retype the work order.
- **AC46** — When `check_return("gov-orienter", text)` checks a return carrying `outcome`, `card` and the
  four placement keys, it returns no defect, and `parse_return_template` over the role's `return` lists all
  six.
  Red when: the template drops `outcome` or `card`.
- **AC49** — When R12 runs over a fixture whose `build` stage row sets `effort = "low"` and no policy key, it
  reds naming the floor.
  Red when: the floor misses the stage row's step.
- **AC50** — When the pack's `spawn-guard` hook reads a payload whose card binding is broken, one whose handed
  spec moved after rendering, and one quoting a marker inside its fence, it denies the first two and admits
  the third.
  Red when: a rule-6 change was left behind in the deleted hook.
- **AC51** — When `python -c` lists the slots `.claude/roles.json` gives `writes` `none`, the list equals the
  one in this unit's ledger.
  Red when: the population is the base tree's.
- **AC52** — When a probe prints `budget - len(render_static_block(...))` per role over the built tree, no
  value is negative and each is in this unit's ledger.
  Red when: a role's block exceeds its budget unseen.
- **AC53** — When `python -c` compares `roles_lib.derive_fact_key` on a scratch LF file with `git hash-object`
  on it, the first 12 hex digits agree.
  Red when: the key and its precedent hash differently.
- **AC54** — When `grep -nE '^(TASK_FIELDS|INPUT_NAMES) = \(' tools/roles/handoff.py` runs it prints nothing,
  and `grep -n 'RENDER_FILLED_INPUTS' tools/roles/handoff.py` names the tuple.
  Red when: `handoff.py` keeps a literal vocabulary.
- **AC55** — When `python -c` calls `load_agent_transcript` on a fixture transcript, the result holds the
  first user record's text and the last assistant text, and `check-return`'s body holds no `json.loads` of its
  own.
  Red when: two readers walk one transcript.
- **AC56** — When `grep -n "def read_transcript" tools/roles/handoff.py` runs it prints nothing, and
  `grep -n "^def resolve_agent_transcript" tools/roles/handoff.py` prints one line, and `agent-return` over a
  fixture session prints its agent's last text and `gov-orienter`.
  Red when: the resolver is still a closure, or the verb prints other text.
- **AC57** — When `grep -nE "^const (RUN_ID_RE|WORKFLOW_RUNS_DIR) " tools/hooks/format-guard.js` runs it
  prints nothing, and `node -e` requiring `tools/hooks/scratch-guard.js` reads both names from its exports.
  Red when: the layout is typed twice.

## 7. Gates

`roles catalogue` · `roles render wiring` · `roles render selftest` · `roles adopter self-test` · `agent-cap self-test` · `scratch-guard self-test` · `format-guard self-test` · `verifier fan-out self-test` · `review-join self-test` · `hook destinations self-test` · `govkit selftest` · `govkit refusal join` · `govkit acceptance matrix` · `recall floor` · `recall floor arms` · `template size <=48KiB` · `policy fixtures` · `memory hygiene` · `method carriers (every pointer declared)` · `testsuite counts (every bar self-test prints one)` · `playbook render selftest` · `check-wiring self-test` · `lexicon naming predicates` · `spec tokens (a spec's own names resolve)`

New arm: tools/roles/adopt-roles.test.sh · covers AC12 AC34 AC36 AC45 · the stand-in per `roles.no-spawn` value, a render handing spec 24, a forged framing heading and a CLI `work-order`, staged by a `render_handoff` admitting a forged field · none
New arm: tools/hooks/scratch-guard.test.sh · covers AC35 AC39 AC40 · `allowance-shadowed`, a 300 KB first record and `policy-refusal`, staged by a first-match allowance reader · none
New arm: tools/govkit/selftest.py · covers AC17 AC37 AC38 AC41 · `reviewer-merge-carriers`, a stubbed render failure, a killed house step and a roles-kit-less target, staged by an up that skips its restore · none
New arm: tools/roles/spawn-guard.test.sh · covers AC50 · the card-binding, moved-fact and fenced-marker payloads, staged by a pack without the fact re-cut · `FLOOR_ASSERTIONS` raised

## 8. Open questions

F9 and F14 moved to `TOOL-dBoundRoles-44` with S31 and S42.

- **F1 — Which binding line does a unit the spec audit promoted carry?** Options: (a) `**Derived:**` naming
  `PLAY-dClosedLoop-2`; (b) a carry of a clause. The batch carries no clause; veto 1 discards (b). RESOLVED
  (agent, 2026-10-26, delegated): (a), rung 3, the precedent `TOOL-dDeclaredLoop-36` §8 F1 set.
- **F2 — One-value sets, or a second outcome for five roles (id 1)?** Options: (a) admit a set of one; (b) a
  second outcome per role, which no `returns` sentence names. RESOLVED (agent, 2026-10-26, delegated): (a),
  rung 3, fewest follow-ups.
- **F3 — Build the shape refusal, or amend unit 25 AC3 (id 2)?** Options: (a) refuse a role lacking the
  harness's kind, re-opening unit 16 §8 F3, which M7 forbids; (b) amend AC3 to the moved rule's refusal.
  RESOLVED (agent, 2026-10-26, delegated): (b), rung 3, the one survivor.
- **F4 — Which shapes join unit 2's table (ids 8, 32)?** Options: (a) `int`, `tag` and `choice`; (b) one shape
  per key. RESOLVED (agent, 2026-10-26, delegated): (a), rung 3.
- **F5 — Where does the prompt writer's refusal live (id 6)?** Options: (a) unit 26's arm, its own `refused`
  dropped; (b) its own copy, which unit 26 §4 forbids. RESOLVED (agent, 2026-10-26, delegated): (a), rung 3.
- **F6 — The repository slot's spelling (id 11)?** Options: (a) `adopter.<name>`, which fails `PATH_ID_RE`;
  (b) the bare `<name>` with §4's tag rule; (c) `adopter-<name>`, changing the `role.adopter.<name>` form
  units 14 and 20 hand off. RESOLVED (agent, 2026-10-26, delegated): (b), rung 3, the one survivor.
- **F7 — Fix the stand-in case in the suite or in unit 15's AC (id 12)?** Options: (a) the fixture sets
  `recorded-stand-in`, a sibling case asserting the default; (b) amend unit 15 AC2, the default untested.
  RESOLVED (agent, 2026-10-26, delegated): (a), rung 3.
- **F8 — A re-key mode in the one writer, or a second door (id 37)?** Options: (a) a mode of
  `write_overlay_units`; (b) a sibling function; (c) the step's own edit; (b) and (c) are second writers
  PLAY-dOrderedCharter-32 S8 rules out. RESOLVED (agent, 2026-10-26, delegated): (a), rung 3.
- **F10 — Name the heading, or require exactly one (id 54)?** Options: (a) the heading in the `boundaries`
  slot, a name unit 23 owns; (b) one heading outside every fence, deny on more. RESOLVED (agent, 2026-10-26,
  delegated): (b), rung 3, on `TOOL-dBoundRoles-38`'s walker.
- **F11 — Atomic, or a resume over the after-state (id 57)?** Options: (a) `resume = "atomic"` with a restore
  on failure; (b) a hash per carrier per step against the after-state. RESOLVED (agent, 2026-10-26,
  delegated): (a), rung 3.
- **F12 — Skip equal units, or atomic (id 58)?** Options: (a) skip a byte-equal unit and remove its file, as
  the row promises; (b) `resume = "atomic"`. RESOLVED (agent, 2026-10-26, delegated): (a), rung 3.
- **F13 — On a policy refusal, admit the read or refuse search tools (id 60)?** Options: (a) admit with a
  witness; (b) refuse `Grep` and `Glob` on a fault not the driver's. RESOLVED (agent, 2026-10-26,
  delegated): (a), rung 3.
- **F15 — `--from-agent` in place of `--return`, or `--agent` beside it (id 64)?** Options: (a) replace
  `--return`, changing `TOOL-dPlacedRequest-4` S1's interface; (b) bind it with `--agent`. RESOLVED (agent,
  2026-10-26, delegated): (b), rung 3, additive.
- **F16 — Waive or reword the citations of deleted files (id 45)?** Options: (a) spec-token waiver rows; (b) a
  basename, red once the files are gone, or prose, rewriting other builds' criteria. RESOLVED (agent,
  2026-10-26, delegated): (a), rung 3, the one survivor.
- **F17 — How do S10's and S23's overlay writes reach `write_overlay_units`?** A govkit module imports no
  playbook module (TOOL-dWitnessedBar-28 S5); PLAY-dOrderedCharter-32 gives `overlay.py` no write verb.
  Options: (a) ask dOrderedCharter for one, run by step programs as a subprocess; (b) this unit adds it, a
  write surface on another build's module; (c) PLAY-dOrderedCharter-15's `instructions_edit.py rename`,
  which under the default `instructions.edit` writes nothing. (a) also serves PLAY-dOrderedCharter-31 S4's
  and -49 S11's steps; S10, S23 and AC23 wait on it. Recommendation (a). RESOLVED (owner, 2026-11-05): (a). The ask its build run files
  in dOrderedCharter's `BACKLOG.md` is "PLAY-dOrderedCharter-32 S8: an `overlay.py` verb writing rows through `write_overlay_units`, re-key mode
  included, for govkit step programs".
- **F18 — What disposition does a gained method-carriers row carry (S16, S17)?** At HEAD the register
  is a declared-set ledger, so a gained row is admitted under any disposition the factory reads
  (`tools/memory-tree/legacy_ledger.py@eca5d963:140`). Its reason is a record's, never the row's.
  Options: (a) in gov's tree, `ratchet.py widen method-carriers --key <path> --reason <why> --unit
  TOOL-dBoundRoles-43`, as `memory/project/method-carriers.txt@eb65744f:45` records a widened row; in
  an adopter's tree, the step's merged row keeps the sha and disposition of the first row it replaces
  in file order, since it declares the same pointer under the merged name; (b) `seeded` at the pass's
  sha in both trees; (c) the widen door in both. (b) claims a seed that never ran. (c) writes a record
  naming a gov unit into an adopter's memory. RESOLVED (agent, 2026-11-22, delegated): (a), rung 3,
  the survivor. widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-26 · initial draft, promoted from the round-1 spec audit of the 26 unit specs: 34
  MEDIUM and 12 LOW findings, each its own scope item; the other 11 minors are `TOOL-dBoundRoles-44`'s.
- rev-2 · 2026-10-26 · §3 · edge to TOOL-dBoundRoles-50, the round-1 minors of units 37 to 44; reworded
  for size, nothing moved.
- rev-3 · 2026-10-26 · §3 · the Edges block gains the bullet mirroring TOOL-dBoundRoles-58, the minors batch of the round-1 audit of units 45 to 51; nothing else moved.
- rev-4 · 2026-10-26 · §3 · the Edges block gains the bullet mirroring TOOL-dBoundRoles-64, the minors batch of the round-1 audit of units 61 to 63; nothing else moved.
- rev-5 · 2026-10-26 · S10 S21 S23 S43 S56 · §3 · §4 · AC21 AC23 AC43 AC56 · §8 · re-grounded per
  `build/2026-10-26-build-TOOL-dBoundRoles-1-parents-crosscheck.md` rows 49 to 51: no sibling kit
  imported; F17 open; §2's item titles, §3, §4 and §8's rung-3 `widens`/`relaxes` cut for size, no design
  moved.
- rev-6 · 2026-11-05 · §8 F17 · resolved by the owner to (a), `2026-11-05-prompt-TOOL-dBoundRoles-3-owner-forks`; no design moved.
- rev-7 · 2026-11-22 · §7 · the leg line gains `policy fixtures`, whose guard holds
  `tools/roles/roles_lib.py` that §4 Files touched names, by
  `2026-11-22-prompt-TOOL-dBoundRoles-20-reground-d-spec-writer`; nothing else moved.
- rev-8 · 2026-11-22 · S1 · S5 · S10 · S16 · S17 · S19 · S22 · S27 · S28 · S29 · S32 · S38 · S41 · S53 ·
  S55 · S56 · S57 · §4 · §4 Files touched · AC19 · AC28 · AC46 · §8 F18 · re-grounded at HEAD `c93f676e2`
  by `2026-11-22-prompt-TOOL-dBoundRoles-25-reground-n-brief`. Every bare line citation is a symbol or
  a blob-pinned line. The spec-token and method-carriers registers are ledgers now. S28's rows are
  gained through `ratchet.py widen`, the one door for a shrink-only gain, their reasons in widen records,
  and AC28 is reworded to that form. S16 and S17 state the ledger grammar, and F18 resolves the
  disposition a gained carrier row takes. S32 names the eight `.get("stages")` readers at HEAD, the
  adopter suite's probe among them, which AC32's pathspec reads. S19 and AC19 name the resolver port's
  receipt comment as a locator line. S22 names the alias line that goes. The end states of S1 and S29
  already hold at HEAD. `validate_return` is renamed `check_return`, the name the lexicon answers, which
  unit 5 builds; that and unit 25's pack, port and step are checked against those units' specs, not HEAD.

## 10. Reuse audit

Each item extends the seam its §2 entry names.
`python tools/codebase-map/reuse_lookup.py "one reader of a value shared by several kits instead of a copy per caller"`
ranked only generic stems and the kit locator (`read`, `read_text`, `kit_rel`, `resolve_kit_dir`), so no seam fits beyond those.

Recall terms used: `python tools/memory-recall/query.py "which minor defects of the roles build specs need a second reader or writer removed" --terms "read_policy_setting WRITE_FOLDERS write_overlay_units load_agent_transcript READ_FAMILIES method-carriers dead-path waiver gotcha"`
