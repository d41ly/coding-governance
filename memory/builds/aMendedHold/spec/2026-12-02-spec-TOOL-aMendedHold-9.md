# TOOL-aMendedHold-9 — the work-order plant installs the kits the roles kit requires and pins the handoff it prints today

**Status:** CLOSED · rev-1 · 2026-12-03 · node a · Tier-1 · base 41554698 · streams tooling · order 8

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-02-prompt-TOOL-aMendedHold-1-brief.md](../prompts/2026-12-02-prompt-TOOL-aMendedHold-1-brief.md) | research | TOOL-aMendedHold-1 TOOL-aMendedHold-3 TOOL-aMendedHold-4 TOOL-aMendedHold-5 TOOL-aMendedHold-6 TOOL-aMendedHold-7 TOOL-aMendedHold-8 TOOL-aMendedHold-10 TOOL-aMendedHold-11 TOOL-aMendedHold-12 TOOL-aMendedHold-13 TOOL-aMendedHold-14 TOOL-aMendedHold-15 TOOL-aMendedHold-16 TOOL-aMendedHold-17 TOOL-aMendedHold-18 TOOL-aMendedHold-19 TOOL-aMendedHold-20 TOOL-aMendedHold-21 TOOL-aMendedHold-22 TOOL-aMendedHold-23 TOOL-aMendedHold-24 TOOL-aMendedHold-25 TOOL-aMendedHold-26 TOOL-aMendedHold-27 TOOL-aMendedHold-28 TOOL-aMendedHold-29 TOOL-aMendedHold-30 |
| [2026-12-03-review-TOOL-aMendedHold-1-diff-review-round1.md](../reviews/2026-12-03-review-TOOL-aMendedHold-1-diff-review-round1.md) | diff-review | TOOL-aMendedHold-1 TOOL-aMendedHold-3 TOOL-aMendedHold-4 TOOL-aMendedHold-5 TOOL-aMendedHold-6 TOOL-aMendedHold-7 TOOL-aMendedHold-8 TOOL-aMendedHold-10 TOOL-aMendedHold-11 TOOL-aMendedHold-12 TOOL-aMendedHold-13 TOOL-aMendedHold-14 TOOL-aMendedHold-15 TOOL-aMendedHold-16 TOOL-aMendedHold-17 TOOL-aMendedHold-18 TOOL-aMendedHold-19 TOOL-aMendedHold-20 TOOL-aMendedHold-21 TOOL-aMendedHold-22 TOOL-aMendedHold-23 TOOL-aMendedHold-24 TOOL-aMendedHold-25 TOOL-aMendedHold-26 TOOL-aMendedHold-27 TOOL-aMendedHold-28 TOOL-aMendedHold-29 TOOL-aMendedHold-30 |

<!-- /gen:spec-records -->

## 1. Goal

The leg `instruction units selftest` fails alone at 41554698 on two expectations of one plant,
`work-order`. The plant copies the roles kit alone into a throwaway tree, and the copied
`handoff.py` dies at import because the roles kit now loads its slug grammar from the memory-tree
kit. The plant changes to build the install the roles kit declares, and its two pins move to the
handoff that install prints.

## 2. Scope (IN)

- **S1** — `tools/playbook/instruction_units.py#arm_work_order` copies the memory-tree kit and the
  policy kit beside the roles kit, each found through `resolve_kit_dir`, and seeds the fixture with
  one commit on a branch named `main`. Observed by AC1.
- **S2** — `ORDER_HEAD` and the two task shas of `ORDER_CASES` move to the bytes section 4 lists,
  and to no other. Observed by AC1 and AC2.
- **S3** — The comment above `ORDER_ROLE` names each unit a pin moved for, as it does for the
  earlier moves. Observed by AC2.
- **S4** — The leg is green alone at the fix commit and prints no fewer `ok` lines than at the
  base. Observed by AC3.

## 3. Non-goals (OUT)

- No edit under `tools/roles/`, `tools/memory-tree/` or `tools/policy/`. The defect is in the
  suite, and section 4 says why.
- No change to how the plant compares: `got == pinned` over the whole text stays, and
  `instruction_units.py#run_tool` keeps joining the standard error to the standard output.
- No substitution added to the compared text beyond the date the plant replaces today.
- The plant's other two expectations, `the tree holds no playbook kit` and `a template moving a
  slot moves the bytes`, keep their text and their conditions.
- No other plant of the leg, and no speed-up of the leg.

## 4. Design

### The reading, diagnosed

`arm_work_order` resolves the roles kit, copies it to the fixture, and runs the copy's
`handoff.py render` for two cases (`tools/playbook/instruction_units.py@78296826:2387` to
`:2396`). Each case's output must equal a pinned text of `ORDER_CASES`.

`tools/roles/roles_lib.py` binds `SLUG_RE` at import through `roles_lib.py#load_slug_pattern`
(`tools/roles/roles_lib.py@87e5a419:600`). That function resolves the memory-tree kit before it
builds the pattern (`tools/roles/roles_lib.py@87e5a419:593`). The fixture holds no memory-tree
kit, so `resolve_kit_dir` raises `LookupError` and both cases print a traceback. A probe of the
plant alone on 2026-12-02 printed `no memory-tree kit holding id_grammar.py in this install` and
exited 1 with two failed expectations.

The import arrived with commit 202a354a4, TOOL-dTotalRecall-5 S7, which derived every slug reader
from one grammar. The plant is older: commit 0bbaaa17d, PLAY-dOrderedCharter-20.

A second probe on 2026-12-02 wrapped the plant in a scratch script, with no edit to the tree, and
copied the memory-tree kit in first. The import then held, and the two cases still failed: the
handoff has changed four times since the pins were last moved, each time by a landed unit.

| Change in the printed handoff | Unit | Commit |
|---|---|---|
| The binding kind reads `log` where it read `journal` | TOOL-dTotalRecall-18 | 305b6e9d1 |
| A `**Caused-by:**` line follows the binding line | TOOL-dTotalRecall-36 S3 | 7ffe749aa |
| The role section closes with `## Ceiling` and its three rows | TOOL-dBoundRoles-2 S6 | 8795c820a |
| The task opens with the sentence `Your root is this work order` | TOOL-dTotalRecall-4 | dcd8b10f7 |

That probe also printed one more line, on standard error: `roles: note — no policy kit answers`,
followed by the three paths it looked in. The paths sit under the throwaway tree, so the line
differs on every run and no pin can hold it. It is the roles kit's stated answer where the policy
kit is absent, from TOOL-dBoundRoles-21, commit 4c2cf2a3d.

### Product or suite

The defect is in the suite. `tools/roles/kit.toml` requires both `memory-tree` and `policy`
(`tools/roles/kit.toml@10f7a109:18`), so a tree holding the roles kit alone is an install the
product does not support, and refusing it loudly is correct. Each of the four changes is a
deliberate product change with its own unit. The plant's pins were moved by hand at five earlier
changes of this kind, which the comment at
`tools/playbook/instruction_units.py@78296826:2120` records. The leg sits in the held tier, so
these four went unseen. The ceiling always renders
(`tools/roles/roles_lib.py#render_role_fields`), and its commit is older than the last pin move,
commit af9af7ba5, which did not carry it: the pins were already behind the product then.

### The fix

The plant builds the install the roles kit declares. After it copies the roles kit, it copies the
memory-tree kit and the policy kit to the same parent, each resolved with
`tools/playbook/policy_value.py#resolve_kit_dir` from `KIT_DIR` and each skipping `__pycache__`.
The anchors are `id_grammar.py` and `policy.py`. A kit that does not resolve fails the plant with
the existing `this case needs it` expectation's shape, never a skip.

The policy reader refuses a repository whose default branch names no commit
(`tools/policy/policy.py@82f06a99:505`). So the plant names its branch `main` and makes one empty
commit before the first render, with the identity flags `instruction_units.py#run_commit` passes.

The pins move to the text below. It was read on 2026-12-02 from a third probe that copied both
kits and seeded the commit; two runs printed identical bytes, and no `roles: note` line.

```text
**Serves:** log PLAY-fixture-1
**Caused-by:** PLAY-fixture-1

# gov-fixture handoff — PLAY-fixture-1

<!-- gov:handoff role=gov-fixture build=fixture unit=PLAY-fixture-1 item=- path=memory/builds/fixture/prompts/{date}-prompt-PLAY-fixture-1-1-fixture.md role-sha=1aedc03f5168 task-sha=TASK -->

## Role

You are the fixture role of memory.

## Ceiling

- tools: none
- writes: none
- gate legs: none

## Task

This handoff is for build `fixture`, unit `PLAY-fixture-1`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:spec`, `input:code`.
```

| Case | `task-sha` at the base | `task-sha` pinned |
|---|---|---|
| `every slot` | `cad635aee1d1` | `a2ca469e5fe5` |
| `two slots with nothing to fill` | `d6544825734a` | `7536efaad77e` |

The `role-sha` moves from `e883c92f6c96` to `1aedc03f5168`, because the role section now holds the
ceiling. All five shas are PINNED, measured 2026-12-02 on node `a`. The tail of the `every slot`
case, its `### input:question` block and fact line, is unchanged.

The builder pins what the plant prints only where it equals this text. A printed handoff that
differs from it in any other byte is a finding the builder returns, and is not pinned.

The comment above `ORDER_ROLE` gains one sentence per row of the table above. The census marker on
the `ORDER_HEAD` line stays as written. Whether `tools/memory-tree/record_causes.py` still wants a
marker on a line that now carries its cause is UNVERIFIED; the pass legs after the commit answer
it.

The two copies add about 6 MB to one plant: PINNED, `du` on 2026-12-02. The leg ran 166.9 s
against a ceiling of 300 s (PINNED) at the base.

### Alternatives rejected

- Copying the memory-tree kit alone and pinning the `roles: note` line. Its paths change on every
  run, so the plant would need a substitution in the compared text, which loosens the comparison.
- Comparing the standard output alone. That drops the standard error from an assertion that holds
  it today.
- Binding `SLUG_RE` at first use so the roles kit imports without its sibling. The roles kit
  requires the memory-tree kit, so the import is correct as it stands, and the render would fail
  on its first slug check anyway.

### Files touched (estimate)

- `tools/playbook/instruction_units.py`

## 5. Acceptance criteria

- **AC1** — When `python tools/playbook/instruction_units.py fixture --plant work-order` runs, it
  exits 0, prints four `ok ·` lines and the line `fixture · green · 0 expectation(s) failed`.
  Red when: the fixture holds no memory-tree kit, so both cases print the `LookupError` traceback,
  the base reading; or a pin differs from the printed handoff.
  - `cost:` under two minutes; the plant copies three kits into a throwaway repository.
- **AC2** — When `git diff 41554698 -- tools/playbook/instruction_units.py` is read, `ORDER_HEAD`
  and the two task shas differ from the base in the changes section 4 lists and no other, the
  condition `got == pinned` is unchanged, and `run_tool` is unchanged.
  Red when: a pin moved in a byte section 4 does not list, or the comparison reads less than the
  whole printed text.
- **AC3** — When the leg `instruction units selftest` runs alone, it exits 1 at 41554698 and 0 at
  the fix commit, and the count of `ok ·` lines at the fix commit is not below the base's.
  Red when: any plant of the leg prints a `FAILED ·` line.
  - `permission:` the main loop runs the leg; a role agent runs no suite.
  - `figure:` DERIVED, both counts read from the two runs' own logs.

## 6. Gates

`instruction units selftest` · `policy fixtures` · `lexicon naming predicates`

The main loop observes the first leg red at the base and green at the fix commit, alone, and
records both readings under `build/`. This unit adds no arm: the plant `work-order` is red at the
base and is the regression arm.

## 7. Open questions

none

## 8. Revision log

- rev-1 · 2026-12-02 · initial draft.

## 9. Reuse audit

The seam is `tools/playbook/instruction_units.py#arm_work_order` itself, which already resolves
and copies one kit, and `tools/playbook/policy_value.py#resolve_kit_dir`, which finds the other
two. `tools/codebase-map/reuse_lookup.py` was asked "a self-test fixture copies a sibling kit into
a throwaway tree so the kit under test resolves it" and ranked `resolve_kit_dir` first among the
kit finders. The shape has a landed instance: `tools/codebase-map/selftest.py@ec84ac79:449` and
`:450` copy the memory-tree kit beside the kit under test. Recall returned the
PLAY-dOrderedCharter-5 deviation 53 record, which moved both pins of `ORDER_CASES` at an earlier
product change.

Recall terms used: handoff work-order ORDER_CASES pinned bytes re-pinned fixture roles kit slug
grammar resolve_kit_dir memory-tree policy
