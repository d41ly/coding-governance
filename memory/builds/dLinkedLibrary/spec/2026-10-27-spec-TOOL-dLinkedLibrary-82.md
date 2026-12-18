# TOOL-dLinkedLibrary-82 — the CI census refuses the jobs an Azure variables template applies to, at every level

**Status:** CLOSED · rev-3 · 2026-12-14 · node d · Tier-2 · base 5fede642 · streams tooling · order 32 · advances TOOL-dLinkedLibrary-26

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md) | log | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-10-27-build-TOOL-dLinkedLibrary-82-deviation-821.md](../build/2026-10-27-build-TOOL-dLinkedLibrary-82-deviation-821.md) | deviation | — |
| [2026-12-14-build-TOOL-dLinkedLibrary-82-acceptance-ledger.md](../build/2026-12-14-build-TOOL-dLinkedLibrary-82-acceptance-ledger.md) | journal | — |
| [2026-12-16-build-TOOL-dLinkedLibrary-1-runlog-84129256.md](../build/2026-12-16-build-TOOL-dLinkedLibrary-1-runlog-84129256.md) | log | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-102 TOOL-dLinkedLibrary-105 TOOL-dLinkedLibrary-106 TOOL-dLinkedLibrary-107 TOOL-dLinkedLibrary-112 TOOL-dLinkedLibrary-113 TOOL-dLinkedLibrary-114 TOOL-dLinkedLibrary-115 TOOL-dLinkedLibrary-116 TOOL-dLinkedLibrary-117 |
| [2026-12-14-prompt-TOOL-dLinkedLibrary-82-1-prompt-writer.md](../prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-82-1-prompt-writer.md) | log | — |
| [2026-12-14-prompt-TOOL-dLinkedLibrary-82-2-spec-writer.md](../prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-82-2-spec-writer.md) | log | — |
| [2026-12-14-prompt-TOOL-dLinkedLibrary-82-build-brief.md](../prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-82-build-brief.md) | journal | — |
| [2026-12-14-prompt-TOOL-dLinkedLibrary-82-rev3-brief.md](../prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-82-rev3-brief.md) | journal | — |
| [2026-10-27-review-TOOL-dLinkedLibrary-81-spec-audit.md](../reviews/2026-10-27-review-TOOL-dLinkedLibrary-81-spec-audit.md) | spec-audit | TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-86 |
| [2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round1.md](../reviews/2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round1.md) | diff-review | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 TOOL-dLinkedLibrary-105 TOOL-dLinkedLibrary-106 TOOL-dLinkedLibrary-107 |
| [2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round2.md](../reviews/2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round2.md) | diff-review | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 TOOL-dLinkedLibrary-105 TOOL-dLinkedLibrary-106 TOOL-dLinkedLibrary-107 |

<!-- /gen:spec-records -->

## 1. Goal

The spec audit of units 75 to 80
(`memory/builds/dLinkedLibrary/reviews/2026-10-27-review-TOOL-dLinkedLibrary-75-spec-audit.md`) confirmed
finding **id 34 at HIGH**, report item **H1**. Id 13 shares the item and is its own unit,
`TOOL-dLinkedLibrary-81`.

`TOOL-dLinkedLibrary-79`, CLOSED and merged at `66eba9d3a`, reads the credential of every block applied to
a job; its S2 names `- group: <name>` as the one `variables:` item whose values live outside the file. A
`- template: <path>` item under `variables:` does the same: Azure reads the variables from that file, at
pipeline, stage or job level. At pipeline and stage level no unit reads it. `TOOL-dLinkedLibrary-72` S1
refuses `- template:` only under `stages:` or `jobs:`, 72 S2 only a top-level `extends:`, and
`TOOL-dLinkedLibrary-63` S2 only a `template:` key on a job's own lines. So a pipeline-level
`variables: [ - template: release-vars.yml ]` whose file maps a token, beside a job running
`./publish.sh`, grades `importable`.

This unit refuses every job a pipeline-level or stage-level variables template applies to, as 79 refuses a
variable group there, and plants both levels. It repairs `TOOL-dLinkedLibrary-79` and builds one step
after it (order 32).

**Rows left to build at rev-3.** Rev-3 re-read every row at the run head `762399554` (§4 Evidence). S1, S2
and S4 stay, narrowed to the pipeline and stage levels, observed by AC1 and AC2. The job level, S3, AC3
and AC4 carry no row: the head already refuses a job-level variables template by the job's own lines, and
72's existing cases already hold the stage-template and job-template rows. The unit does not retire,
because a pipeline-level or stage-level variables template still leaves every job `importable` at the
head.

## 2. Scope (IN)

Each row of rev-2, re-read at `762399554` by this revision's probes:

| Row | At `762399554` | Evidence |
|---|---|---|
| S1 | stays, narrowed | `tools/memory-tree/adopt_program.py#read_ci_jobs`'s nested `read_ci_credential` matches an item only as `- name:` or `- group:`, and its key match cannot open on a dash, so a `- template:` item under a pipeline-level or stage-level `variables:` is neither read nor refused there. The job level is read: see S2. |
| S2 | stays, narrowed | The probe read both jobs beside a pipeline-level `- template: release-vars.yml`, and all four jobs of a file whose first stage holds `- template: stage-vars.yml`, as `importable`. Beside a job-level `- template: job-vars.yml` the job read `opaque step template job-vars.yml` and its sibling `importable`: the nested `read_job_refusal` runs `read_opaque_step` over the job's own lines, the key `template` of `tools/memory-tree/adopt_program.py#CI_OPAQUE_KEYS` matching the item, before the applied-block reason that 79 §8 F2 places last. That reason keeps its spelling, as F2 keeps every own-line reason. |
| S3 | no row | Green at the head and guarded already: the case `TOOL-dLinkedLibrary-72 AC1` of `tools/memory-tree/adopt_program.py#FX_CI_STATES` holds the job template's `opaque step template publish-job.yml` row, and the case `TOOL-dLinkedLibrary-72 stages` of `tools/memory-tree/adopt_program.py#FX_CI_AZURE_TEMPLATES` the stage template's, so a parent-key test that misreads a `stages:` or `jobs:` template reds them. |
| S4 | stays, narrowed | The job-level tree is dropped with S2's job level. The stage tree's jobs are renamed per stage, because the plant keys each record by `<path>#<job>` and one name in two stages would be one record. |

- **S1** — The item. In `tools/memory-tree/adopt_program.py#read_ci_jobs`'s nested `read_ci_credential`, an
  `azure-pipelines.yml` list item `- template: <path>` of a pipeline-level or stage-level `variables:`
  block is a credential the census cannot read, named `template <path>`, as 79 S2 reads `- group: <name>`
  and names it `group <name>`. Like a group, it is a credential whatever its path, and the block's first
  credential in item order is its credential. Observed by AC1 and AC2.
- **S2** — The refusal. It refuses every job its `variables:` block applies to, scoped as 79 S3 scopes a
  hit: a pipeline-level item every job, a stage-level item that stage's jobs, a pipeline-level hit reading
  before a stage-level one. Each job whose own lines give no reason reads `refused: unreadable credentials
  template <path>`, `<path>` the item's value lowercased as `read_block` yields it. A job-level item keeps
  the reason the job's own lines give it today, `opaque step template <path>`. Observed by AC1 and AC2.
- **S4** — The plants, cases of `adopt_program.py --fixture --plant ci-census` added to
  `tools/memory-tree/adopt_program.py#FX_CI_APPLIED_BLOCKS`, each a whole-file scratch tree of its own:
  an Azure file whose pipeline-level `variables:` list holds `- template: release-vars.yml` beside two
  plain jobs, `publish` running `./publish.sh` and `test` running `npm test`; and an Azure file of two
  stages, `a` holding a stage-level `variables:` item `- template: stage-vars.yml` and jobs `publish_a`
  and `test_a`, and `b` holding no `variables:` and jobs `publish_b` and `test_b`, each `publish_` job
  running `./publish.sh` and each `test_` job `npm test`. Observed by AC1 and AC2.

## 3. Non-goals (OUT)

- Every other item form outside `- name:`, `- group:` and `- template:`: `TOOL-dLinkedLibrary-81` (id 13),
  whose fallback refuses a `- template:` item too until this unit lands.
- Fetching or reading the template file: the census stays a text reader, as 72 §3 keeps it.
- Stage and job templates under `stages:` and `jobs:`: 72 S1, unchanged and held by its cases (§2, S3).
- A job-level variables template's reason: the job's own lines refuse it at the head as `opaque step
  template <path>`, and 79 §8 F2 keeps an own-line reason's spelling (§2, S2).

### Edges

- **consumes-from** `TOOL-dLinkedLibrary-79` — S2's `- group:` reading and S3's scoping, which S1 and S2 extend to a `- template:` item under a pipeline-level or stage-level `variables:` (id 34)
- **hands-off** `TOOL-dLinkedLibrary-87` — S2's `unreadable credentials template <path>` reason, which unit 87's pipeline-level template tree reads (id 1)
- **hands-off** `TOOL-dLinkedLibrary-91` — S2's template reason, which unit 91's S3 names on the page (id 7)

## 4. Design

### Evidence

Each probe ran at `762399554`.

- 79 as built: `tools/memory-tree/adopt_program.py#read_ci_jobs` reads the pipeline-level `variables:`
  into `applied` and each `- stage:` item's own `variables:` into `stages`, both through the nested
  `read_ci_credential`, and its nested `read_block_credential` names a job's reason `group or applied or
  stages.get(stage)`, reading a job's own `- group:` item under `variables:` there. 79's acceptance ledger
  (`memory/builds/dLinkedLibrary/build/2026-12-14-build-TOOL-dLinkedLibrary-79-acceptance-ledger.md`, AC2)
  records the case `TOOL-dLinkedLibrary-79 AC2 stages` of
  `tools/memory-tree/adopt_program.py#FX_CI_APPLIED_BLOCKS` refusing stage `b`'s job as `group
  release-vars`.
- 72 S1 as built: the `templates` map of `read_ci_jobs` holds a `- template:` item only where its parent
  key, by the nested `read_parent_key`, is `stages` or `jobs`; a `variables:` item is not a row.
- 63 S2 as built: `read_opaque_step` matches a `template:` key on any line of a job's own block, a
  job-level `variables:` item included.
- This revision's probe: `read_ci_jobs` over S4's two trees read every job `importable`; over a job-level
  `- template: job-vars.yml` beside a plain job, it read `opaque step template job-vars.yml` and
  `importable`.
- `git ls-files` lists no `azure-pipelines.yml` at the head, so S4's plants are the whole population.

### An Azure file after S1 and S2

```yaml
variables:
- template: release-vars.yml   # S1: values from outside the file
jobs:
- job: publish
  steps:
  - script: ./publish.sh       # S2: refused, unreadable credentials template release-vars.yml
```

### Rollout

Order 32 beside `TOOL-dLinkedLibrary-81`. Both write `adopt_program.py`, so the build method's sequencing
rule (`doc.build-method#m6-passes-commits-parallelism`) orders the passes; 81 S3 holds the template item refused in either order.

### Files touched (estimate)

- `tools/memory-tree/adopt_program.py`: S1, S2 and S4, the `read_ci_jobs` docstring with them

### Alternatives rejected

- **72's `opaque step template` form for the item.** That form names a census row the template supplies;
  a variables template supplies values to jobs that are rows already, which is 79's credential reading.
- **Refusing only a job whose own lines reference a variable.** A release script reads its token from the
  environment without naming it, the case 79 exists for.
- **Re-spelling a job-level template as a credential.** It reorders a reason the job's own lines already
  give, which 79 §8 F2 keeps, and the job is refused either way.

## 5. Production-readiness checklist

- security — closes the import of a job whose credentials arrive from a pipeline-level or stage-level
  variables template; deny by default.
- perf / scale — one more item form per `variables:` block, each block read once as 79 reads it.
- error / empty / loading states — a `- template:` with an empty value refuses as `unreadable credentials
  template`.
- observability — each refusal names the template path.
- risks — a pipeline that keeps harmless variables in a template refuses its jobs; the owner may rule a
  job in.
- testing — S4's plants under `adopt_program.py --fixture`.
- migration — none: a census re-run at a new SHA re-reads.
- user docs — none under `help/` from this unit: 79 S5's sentence on `help/adopt.md` already says
  credentials in a pipeline-level or stage-level `variables:` block refuse every job it applies to, and a
  template is one such source.

## 6. Acceptance criteria

- **AC1** — When `python tools/memory-tree/adopt_program.py --fixture --plant ci-census` runs `adopt
  census`, both jobs of the tree whose pipeline-level list holds `- template: release-vars.yml` read
  `refused: unreadable credentials template release-vars.yml`.
  Red when: a pipeline-level variables template leaves a job `importable`, as both did in this
  revision's probe.
- **AC2** — When the same plant runs, `publish_a` and `test_a`, of the stage holding `- template:
  stage-vars.yml`, read `refused: unreadable credentials template stage-vars.yml`, and `publish_b` and
  `test_b` read `importable`.
  Red when: a stage-level template misses one of its stage's jobs, or reaches another stage.

## 7. Gates

`adopt program selftest` · `memory hygiene` · `spec tokens (a spec's own names resolve)`

New arm: tools/memory-tree/adopt_program.py · covers AC1 AC2 · the `ci-census` plant's pipeline-level and stage-level variables-template trees, the failing case staged by 79's `- name:` and `- group:`-only item read in `read_ci_credential` · none

## 8. Open questions

- **F1 — Which binding line does a unit the spec audit promoted carry?** Options: (a) `**Derived:**`
  naming `PLAY-dClosedLoop-2`; (b) a `part k/n` carry of the repaired unit's clause. (b) splits a clause
  unit 8 carries whole; veto 1 discards it. RESOLVED (agent, 2026-10-27, delegated): (a), rung 3, the
  precedent `TOOL-dTotalRecall-40` set for this chain. widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-27 · initial draft, promoted from the spec audit of units 75 to 80, id 34 (HIGH, item
  H1, which id 13 shares).
- rev-2 · 2026-10-27 · §3 · the hands-off edges to units 87 and 91, the mirrors of the consumes-from
  edges their specs declare, promoted from the spec audit of units 81 to 86; no scope or criterion moved.
- rev-3 · 2026-12-14 · §1, §2 S1 to S4, §3 and its Edges, §4, §5, §6 AC1 to AC4, §7 · re-aligned at
  `762399554` by the brief 2026-12-14-prompt-TOOL-dLinkedLibrary-82-rev3-brief. R1: unit 79 is CLOSED,
  merged at `66eba9d3a`; §4 re-reads its `read_ci_credential` and `read_block_credential` and its
  ledger, and cites 79 by row id and its code by full path in place of rev-2's line range. A `- template:`
  item under a pipeline-level or stage-level `variables:` is neither read nor refused there, so S1 and S2
  stay at those levels; at job level the job's own lines already refuse it as `opaque step template
  <path>`, which 79 §8 F2 keeps, so the job level, its S4 tree and AC3 carry no row. R2: S3 and AC4 are
  green at the head and held by 72's cases, so they carry no row; S4's stage tree names its jobs per
  stage, since one name in two stages is one census record; §7 names the `adopt program selftest` leg
  the touched file trips. R3: the edge to 79 still reads true, narrowed to two levels; the edge to 87
  still reads true, its tree pipeline-level; the edge to 91 moved, since AC4 is gone and 91 S5's 82 half
  has no criterion to complete, and 91 S3's page sentence holds for the pipeline and stage levels only.
  Rows left to build: S1, S2 and S4, narrowed to the pipeline and stage levels, observed by AC1 and AC2.

## 10. Reuse audit

The seam extended is 79 S2's `- group:` reading and S3's scoping inside
`tools/memory-tree/adopt_program.py#read_ci_jobs`: one more outside-source item in its nested
`read_ci_credential`, the same refusal through `read_block_credential`, and two more cases in 79's
`tools/memory-tree/adopt_program.py#FX_CI_APPLIED_BLOCKS`, run by the whole-file tree loop of
`tools/memory-tree/adopt_program.py#check_ci_census_plant` instead of a second loop. `python
tools/codebase-map/reuse_lookup.py "refuse an azure job whose variables come from a template file"`
ranked `CensusRefused`, `ScopeRefused`, `corpus_files` and `ask_filed_in`, none a CI reader, so no
existing seam fits beyond the census being extended. No reuse scout record names this unit.

Recall terms used: `python tools/memory-recall/query.py "how does the census read an azure variables list item it does not know" --terms "census ci-job azure variables group template item expression refused credentials deny-by-default"`
