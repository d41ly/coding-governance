# TOOL-dLinkedLibrary-81 — the CI census reads an Azure `variables:` list as a closed set of item forms, refusing any other

**Status:** CLOSED · rev-5 · 2026-12-14 · node d · Tier-2 · base 5fede642 · streams tooling · order 32 · advances TOOL-dLinkedLibrary-26

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md) | log | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-10-27-build-TOOL-dLinkedLibrary-81-deviation-811.md](../build/2026-10-27-build-TOOL-dLinkedLibrary-81-deviation-811.md) | deviation | — |
| [2026-10-27-build-TOOL-dLinkedLibrary-81-deviation-812.md](../build/2026-10-27-build-TOOL-dLinkedLibrary-81-deviation-812.md) | deviation | — |
| [2026-12-14-build-TOOL-dLinkedLibrary-81-acceptance-ledger.md](../build/2026-12-14-build-TOOL-dLinkedLibrary-81-acceptance-ledger.md) | journal | — |
| [2026-12-16-build-TOOL-dLinkedLibrary-1-runlog-84129256.md](../build/2026-12-16-build-TOOL-dLinkedLibrary-1-runlog-84129256.md) | log | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-102 TOOL-dLinkedLibrary-105 TOOL-dLinkedLibrary-106 TOOL-dLinkedLibrary-107 TOOL-dLinkedLibrary-112 TOOL-dLinkedLibrary-113 TOOL-dLinkedLibrary-114 TOOL-dLinkedLibrary-115 TOOL-dLinkedLibrary-116 TOOL-dLinkedLibrary-117 |
| [2026-12-14-prompt-TOOL-dLinkedLibrary-81-1-prompt-writer.md](../prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-81-1-prompt-writer.md) | log | — |
| [2026-12-14-prompt-TOOL-dLinkedLibrary-81-2-spec-writer.md](../prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-81-2-spec-writer.md) | log | — |
| [2026-12-14-prompt-TOOL-dLinkedLibrary-81-build-brief.md](../prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-81-build-brief.md) | journal | — |
| [2026-12-14-prompt-TOOL-dLinkedLibrary-81-rev5-brief.md](../prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-81-rev5-brief.md) | journal | — |
| [2026-10-27-review-TOOL-dLinkedLibrary-81-spec-audit.md](../reviews/2026-10-27-review-TOOL-dLinkedLibrary-81-spec-audit.md) | spec-audit | TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-86 |
| [2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round1.md](../reviews/2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round1.md) | diff-review | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 TOOL-dLinkedLibrary-105 TOOL-dLinkedLibrary-106 TOOL-dLinkedLibrary-107 |
| [2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round2.md](../reviews/2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round2.md) | diff-review | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 TOOL-dLinkedLibrary-105 TOOL-dLinkedLibrary-106 TOOL-dLinkedLibrary-107 |

<!-- /gen:spec-records -->

## 1. Goal

The spec audit of units 75 to 80
(`memory/builds/dLinkedLibrary/reviews/2026-10-27-review-TOOL-dLinkedLibrary-75-spec-audit.md`) confirmed
finding **id 13 at HIGH**, report item **H1**. Id 34 shares the item and is its own unit,
`TOOL-dLinkedLibrary-82`.

`TOOL-dLinkedLibrary-79` is CLOSED, merged at `66eba9d3a`. Its S2, as built in
`tools/memory-tree/adopt_program.py#read_ci_jobs`, reads an Azure `variables:` block by three forms: a list item
`- name:`, a list item `- group:`, and a plain mapping key. A line opening with anything else names no
variable and is passed over, with the lines under it. That covers `- template: <file>`, which id 34 names,
and the template-expression items Azure also admits there: a conditional insertion `- ${{ if <cond> }}:` or
an `- ${{ each ... }}:` loop, whose nested items the reader never reaches. A form outside the ones the
reader knows is an import it cannot read, and at `762399554` it grades the jobs it applies to `importable`
(§4 Evidence).

This unit turns the item read into a closed set: the forms the census reads are listed, and any item
outside the list refuses the jobs its block applies to. Id 34's unit gives `- template:` its own
reason; this unit makes the class deny by default, so the next unlisted form cannot pass either. It
repairs `TOOL-dLinkedLibrary-79` and builds one step after it (order 32).

**Rows left to build at rev-5.** Rev-5 re-read every row at the run head `762399554` (§2's table, §4
Evidence). S1, S2, S3 and S4 all stay to build. S1 is the closed set over the forms 79 S2 already reads.
S3's `- group:` clause is held by 79's built case and stays as a constraint. S4's cases join
`tools/memory-tree/adopt_program.py#FX_CI_APPLIED_BLOCKS`. AC1, AC2 and AC3 all stay, each red at the head.
The unit does not retire.

## 2. Scope (IN)

Each row of rev-4, re-read at `762399554` by this revision's probes (§4 Evidence):

| Row | At `762399554` | Evidence |
|---|---|---|
| S1 | stays, as the closed set | 79 S2's item read already reads `- name:`, `- group:` and a plain key. It passes over `- template:` and every other form without refusing it, so no set of known forms exists for S2 to close over. |
| S2 | stays | Nothing refuses an unread item: `git grep -n 'unreadable variables item' 762399554 -- tools help` prints nothing. In this revision's probe every job read `importable` beside an `${{ if }}` item, an `${{ if }}` key, a stage-level `${{ each }}` item, a scalar `variables: ${{ parameters.vars }}`, an unknown item `- foo: bar`, or a job-level `${{ if }}` item. |
| S3 | stays | The `- group:` clause is held: case `TOOL-dLinkedLibrary-79 AC2 stages` of `tools/memory-tree/adopt_program.py#FX_CI_APPLIED_BLOCKS` reads stage `b`'s job `refused: unreadable credentials group release-vars`, and stays the guard that the closed set keeps that reason. The `- template:` clause is not held: a pipeline-level `- template: vars.yml` item read its job `importable`, and `TOOL-dLinkedLibrary-82` is DEFERRED. |
| S4 | stays | No case of the `ci-census` plant holds a template expression or a credential-free `- name:` item: `git grep -n -F '${{ if' 762399554 -- tools/memory-tree/adopt_program.py` and the same grep for `${{ each` print nothing, and the one `- name:` item in the file is the `DEPLOY_TOKEN` credential of 79's `stages` case. |

- **S1** — The known forms. In `tools/memory-tree/adopt_program.py#read_ci_jobs`, the `variables:` item
  read 79 S2 built reads an `azure-pipelines.yml` `variables:` block at any level 79 S1 names, and on a job,
  as one of two shapes. That read is the nested `read_ci_credential` for a pipeline-level or stage-level
  block and the nested `read_block_credential` for a job's own block. A list: each item at the list's own
  indentation opens with `- name:` (its `value:` and `readonly:` keys read as 79 S2 states), `- group:`
  (79 S2) or `- template:` (`TOOL-dLinkedLibrary-82`). A block mapping: each key a plain variable name, read
  as 79 S2 reads a name. These forms are the closed set S2 tests every item against. Observed by AC1 and AC3.
- **S2** — Every other form refuses. A list item opening with any other key, or with `${{`, and a
  mapping key opening with `${{`, refuses every job its block applies to, scoped as 79 S3 scopes a hit:
  a pipeline-level hit refuses every job, a stage-level hit that stage's jobs, a job-level hit that job.
  Each reads `refused: unreadable variables item <form>`, `<form>` being `expression` for an item or key
  opening `${{` and the item's first key otherwise. A `variables:` whose value is a scalar on its own
  line, `variables: ${{ parameters.vars }}` say, refuses the same way with `<form>` `expression`. The
  reason takes the slot 79 S3 gives a block's credential: last in each job's chain, where the job's own
  lines give none, and within one block the first item in file order whose read gives a reason names it
  (§8 F2). Observed by AC1 and AC2.
- **S3** — Precedence. `- group:` keeps 79 S2's reason, `unreadable credentials group <name>`. A
  `- template:` item keeps the reason unit 82 gives it where unit 82 has landed, and reads S2's
  `refused: unreadable variables item template` until then, so the item never reads `importable` in
  either order of the two passes. Observed by AC3.
- **S4** — The plants, cases of `python tools/memory-tree/adopt_program.py --fixture --plant ci-census`.
  Each case is a whole-file scratch tree of its own, added to
  `tools/memory-tree/adopt_program.py#FX_CI_APPLIED_BLOCKS` as `(path, text, {job: State})` and named for
  the criterion observing it. The loop of `tools/memory-tree/adopt_program.py#check_ci_census_plant` that
  writes 79's cases runs them. Each tree holds two plain jobs, `publish` running `./publish.sh` and `test`
  running `npm test`, one before and one after the block where YAML allows. The trees:
  - an Azure file whose pipeline-level `variables:` list holds
    `- ${{ if eq(variables['Build.SourceBranchName'], 'main') }}:` over a nested `- group: release-vars`;
  - an Azure file whose pipeline-level `variables:` mapping holds a key
    `${{ if eq(parameters.release, true) }}:` over a nested `NUGET_API_KEY: $(nugetKey)`;
  - an Azure file with two stages: stage `a`, first, holds a stage-level `variables:` item
    `- ${{ each v in parameters.vars }}:` and the jobs `publish_a` and `test_a`, and stage `b` holds no
    `variables:` and the jobs `publish_b` and `test_b`. The constant keys each tree's states by job name,
    so the jobs are named per stage, as 79's `stages` case names `test_a` to `test_c`;
  - an Azure file whose pipeline-level `variables:` list holds only `- name: BUILD_CONFIGURATION` with
    `value: Release`.

  Observed by AC1 to AC3.

## 3. Non-goals (OUT)

- The `- template:` item's own reason: `TOOL-dLinkedLibrary-82` (id 34).
- Evaluating a template expression or a condition: the census stays a text reader, as 63 §3 keeps it.
- GitLab's and GitHub's variable blocks: 79 S1's rows for them are unchanged.
- The block levels, the `- name:` and `- group:` reads and their scoping: built by `TOOL-dLinkedLibrary-79`
  S1 to S3.

### Edges

- **consumes-from** `TOOL-dLinkedLibrary-79` — S1's Azure levels, S2's `- name:` and `- group:` reads and S3's scoping, which S1 and S2 close over every other item form (id 13)
- **hands-off** `TOOL-dLinkedLibrary-87` — S2's unknown-key and scalar branches and S3's interim template refusal, which unit 87 plants and stages red (id 1)
- **hands-off** `TOOL-dLinkedLibrary-88` — S1's closed set and S2's `unreadable variables item <form>` reason, which unit 88 extends to a flow-style value and item (id 27)
- **hands-off** `TOOL-dLinkedLibrary-91` — S4's plant trees, S3's "Observed by" claim, §5's user docs, its Rollout and §4's 79 cite, which unit 91's S1 to S5 and S30 correct at this unit's pass (ids 2, 28, 7, 25, 11, 17)
- **hands-off** `TOOL-dLinkedLibrary-94` — S1's list and mapping reading and S2's scalar branch, which unit 94 applies to a `variables:` value on the line after its key (id 22)
- **hands-off** `TOOL-dLinkedLibrary-99` — S1's item reading at the list's own indentation and S3's precedence keeping 79 S2's `- group:` reason, which unit 99 feeds from 94's locator for a list at the key's own indentation (id 24)

## 4. Design

### Evidence

Each probe ran at `762399554`.

- 79 S1 to S3 as built, CLOSED and merged at `66eba9d3a`, with its acceptance ledger
  (`memory/builds/dLinkedLibrary/build/2026-12-14-build-TOOL-dLinkedLibrary-79-acceptance-ledger.md`, AC2):
  in `tools/memory-tree/adopt_program.py#read_ci_jobs`, the nested `read_ci_credential` reads a
  `variables:` block's lines at its first child indent, an item `- name:` or `- group:` by one pattern and a
  plain key by another. A line matching neither names no variable, and the deeper lines under it join it
  unread. The pipeline-level block is read once, each `- stage:`'s own block once, and a job's own
  `- group:` item by the nested `read_block_credential`, whose reason is last in the job's chain (79 §8 F2).
- This revision's probe: `read_ci_jobs` over a tree for each form S2's row names, and over a
  pipeline-level `- template: vars.yml` item, read every job `importable`. Over a pipeline-level list
  holding only `- name: BUILD_CONFIGURATION` with `value: Release` it read both jobs `importable`, which
  AC3 keeps as the guard against a closed set refusing a known form.
- 72 S1 as built: `read_ci_jobs` takes a `- template:` item as a row of its own only where its parent key
  is `stages:` or `jobs:`. 63 S2 refuses a step-level `template:` key through
  `tools/memory-tree/adopt_program.py#CI_OPAQUE_KEYS`. Neither reads an item of a `variables:` list.
- Azure's YAML schema admits a `variables:` list of `name`/`value`, `group` and `template` items, and
  template expressions `${{ if }}`, `${{ elseif }}`, `${{ else }}` and `${{ each }}` as list items or
  mapping keys at any of those levels.

### An Azure file after S1 and S2

```yaml
variables:
- ${{ if eq(variables['Build.SourceBranchName'], 'main') }}:   # S2: refused, item form expression
  - group: release-vars
jobs:
- job: publish
  steps:
  - script: ./publish.sh       # refused: unreadable variables item expression
```

### Rollout

Order 32 beside `TOOL-dLinkedLibrary-82`. Both write `tools/memory-tree/adopt_program.py`, so
`doc.build-method#m6-passes-commits-parallelism`'s clause 1 sequences the passes; S3 holds for either
order, and neither unit's criteria read the other's plant.

### Files touched (estimate)

- `tools/memory-tree/adopt_program.py`: S1 to S4, the `read_ci_jobs` docstring and the
  `FX_CI_APPLIED_BLOCKS` comment with them

### Alternatives rejected

- **Listing `- template:` as the one missing form.** It closes the instance and leaves the class: the
  next form Azure admits, or the expression items already admitted, passes unread.
- **Descending into an expression item and reading its nested items.** Which branch applies depends on
  the condition, which the census cannot evaluate, so the read would be a guess.
- **A plant constant and loop of this unit's own.** `FX_CI_APPLIED_BLOCKS` already holds whole-file trees
  of blocks applied to a job, run by one loop; a second would copy that kind.

## 5. Production-readiness checklist

- security — closes the import of a job whose variables arrive through an item form the census does not
  read; deny by default.
- perf / scale — one test per `variables:` item, as before.
- error / empty / loading states — an empty `variables:` block refuses nothing.
- observability — each refusal names the item form.
- risks — a pipeline using a conditional variable item refuses its jobs; the owner may rule a job in.
- testing — S4's cases under `adopt_program.py --fixture`.
- migration — none: a census re-run at a new SHA re-reads.
- user docs — none under `help/` from this unit: 79 S5's sentence names the blocks read, and the closed
  item set is the census's own reading of them.

## 6. Acceptance criteria

- **AC1** — When `python tools/memory-tree/adopt_program.py --fixture --plant ci-census` runs, both jobs of
  the tree whose pipeline-level list holds the `${{ if }}` item, and both jobs of the tree whose mapping
  holds the `${{ if }}` key, read `refused: unreadable variables item expression`.
  Red when: 79's built read passes over an expression item and a job reads `importable`, as every job did
  in this revision's probe.
- **AC2** — When the same plant runs, stage `a`'s `publish_a` and `test_a`, beside the `${{ each }}` item,
  read `refused: unreadable variables item expression`, and stage `b`'s `publish_b` and `test_b` read
  `importable`.
  Red when: a stage-level hit reaches another stage's job, or misses one of its own.
- **AC3** — When the same plant runs, both jobs of the tree holding only `- name: BUILD_CONFIGURATION`
  read `importable`, and no job anywhere in the plant reads `importable` beside a `variables:` item whose
  first key is not `name`, `group` or `template`.
  Red when: the closed set refuses a known form, or an unknown form passes.

## 7. Gates

`adopt program selftest` · `memory hygiene` · `spec tokens (a spec's own names resolve)`

New arm: tools/memory-tree/adopt_program.py · covers AC1 AC2 AC3 · the `ci-census` plant's four `variables:` item-form trees in `FX_CI_APPLIED_BLOCKS`, the failing case staged by 79's built item read, which passes over a form it does not know · none

## 8. Open questions

- **F1 — Which binding line does a unit the spec audit promoted carry?** Options: (a) `**Derived:**`
  naming `PLAY-dClosedLoop-2`; (b) a `part k/n` carry of the repaired unit's clause. (b) splits a clause
  unit 8 carries whole; veto 1 discards it. RESOLVED (agent, 2026-10-27, delegated): (a), rung 3, the
  precedent `TOOL-dTotalRecall-40` set for this chain. widens: none · relaxes: none
- **F2 — Where does an unread item's reason sit, against a job's own reasons and a block's credential?**
  Rev-4 left this open, and 79's built chain makes it a choice. Options: (a) in 79's slot: last in each
  job's chain, where its own lines give none, the job's own block before the pipeline-level one before the
  stage-level one as `read_block_credential` orders them, and within a block the first item in file order
  whose read gives a reason, a credential, a group or an unread form; (b) ahead of every reason: an unread
  item refuses as a file-wide hit through `tools/memory-tree/adopt_program.py#derive_ci_file_refusal`,
  overriding a job's own reason. (b) re-spells reasons the census gives today, as 79 F2's option (b) would
  have, and cannot reach a stage-level or job-level hit. RESOLVED (agent, 2026-12-14, delegated): (a),
  rung 3, the precedent 79 §8 F2 set for a block's reason. options: (a) > (b) · pick: (a) ·
  admitted-by: principle.p18 · widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-27 · initial draft, promoted from the spec audit of units 75 to 80, id 13 (HIGH, item
  H1, which id 34 shares).
- rev-2 · 2026-10-27 · §3 · the hands-off edges to units 87, 88 and 91, the mirrors of the consumes-from
  edges their specs declare, promoted from the spec audit of units 81 to 86; no scope or criterion moved.
- rev-3 · 2026-10-27 · §3 · the hands-off edge to unit 94, the mirror of the
  consumes-from edge its spec declares, promoted from the spec audit of units 87 to 91;
  no scope or criterion moved.
- rev-4 · 2026-10-27 · §3 · the hands-off edge to unit 99, the mirror of the
  consumes-from edge its spec declares, promoted from the spec audit of units 92 to 96;
  no scope or criterion moved.
- rev-5 · 2026-12-14 · §1, §2 S1 to S4 and its row table, §3's last non-goal, §4, §5's testing line, §6
  AC1 to AC3, §7, §8 F2 added and resolved, §10 · re-aligned at `762399554` by the brief
  2026-12-14-prompt-TOOL-dLinkedLibrary-81-rev5-brief. R1: unit 79 is CLOSED, merged at `66eba9d3a`. Its
  item read reads `- name:`, `- group:` and a plain key and passes over every other form, refusing none.
  So S1 stays as the closed set over the forms already read, and S2 stays. S3 stays: its `- group:` clause
  is held by 79's `stages` case and its template clause is unbuilt. S4 stays, its cases joining
  `FX_CI_APPLIED_BLOCKS` with jobs named per stage. §4 cites 79 by row id and its code by full tracked
  path, not by line range. R2: AC1 to AC3 are each red at the head; AC3's name-only half is green there and
  stays as the guard against a closed set refusing a known form. F2 places the new reason in 79's slot,
  and §7 gains the `adopt program selftest` leg, which runs the plant. R3: the mirrors to units 79, 87,
  88, 91, 94 and 99 still read true of what this revision keeps, and no edge moved. Two cites into this
  spec moved: unit 91's S30 finds §4's 79 cite already by row id, and unit 99's §4 cites this spec's
  example by a line range that shifted. Rows left to build: S1, S2, S3 and S4, observed by AC1, AC2 and
  AC3.

## 10. Reuse audit

The seam extended is 79 S2's `variables:` item read, as built in
`tools/memory-tree/adopt_program.py#read_ci_jobs` by its nested `read_ci_credential` and
`read_block_credential`, inside `TOOL-dLinkedLibrary-8`'s `ci-job` class, with 79 S3's scoping and chain
slot reused for the refusal. S4's cases join `tools/memory-tree/adopt_program.py#FX_CI_APPLIED_BLOCKS`, run
by the loop of `tools/memory-tree/adopt_program.py#check_ci_census_plant`, instead of a constant and loop
of their own. No reuse scout record of dLinkedLibrary names this unit. Rev-4's `reuse_lookup.py` probe is
absent from the tree at `762399554`, so its ranking is not re-run; the seam is read from the code it
extends, and no other seam fits.

Recall terms used: `python tools/memory-recall/query.py "how does the census read an azure variables list item it does not know" --terms "census ci-job azure variables group template item expression refused credentials deny-by-default"`.
At `762399554` the query raised an `AttributeError` while `tools/playbook/tag_index.py#load_extractors`
loaded an extractor, so no recall hit is recorded.
