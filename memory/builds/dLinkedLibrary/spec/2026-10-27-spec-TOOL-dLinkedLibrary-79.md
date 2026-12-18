# TOOL-dLinkedLibrary-79 — the CI census reads the credentials of every block that applies to a job, file-level blocks included

**Status:** CLOSED · rev-4 · 2026-12-14 · node d · Tier-2 · base 5fede642 · streams tooling · order 31 · advances TOOL-dLinkedLibrary-26

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md) | log | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-10-27-build-TOOL-dLinkedLibrary-79-deviation-791.md](../build/2026-10-27-build-TOOL-dLinkedLibrary-79-deviation-791.md) | deviation | — |
| [2026-10-27-build-TOOL-dLinkedLibrary-79-deviation-792.md](../build/2026-10-27-build-TOOL-dLinkedLibrary-79-deviation-792.md) | deviation | — |
| [2026-12-14-build-TOOL-dLinkedLibrary-79-acceptance-ledger.md](../build/2026-12-14-build-TOOL-dLinkedLibrary-79-acceptance-ledger.md) | journal | — |
| [2026-12-16-build-TOOL-dLinkedLibrary-1-runlog-84129256.md](../build/2026-12-16-build-TOOL-dLinkedLibrary-1-runlog-84129256.md) | log | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-102 TOOL-dLinkedLibrary-105 TOOL-dLinkedLibrary-106 TOOL-dLinkedLibrary-107 TOOL-dLinkedLibrary-112 TOOL-dLinkedLibrary-113 TOOL-dLinkedLibrary-114 TOOL-dLinkedLibrary-115 TOOL-dLinkedLibrary-116 TOOL-dLinkedLibrary-117 |
| [2026-12-14-prompt-TOOL-dLinkedLibrary-79-1-prompt-writer.md](../prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-79-1-prompt-writer.md) | log | — |
| [2026-12-14-prompt-TOOL-dLinkedLibrary-79-2-spec-writer.md](../prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-79-2-spec-writer.md) | log | — |
| [2026-12-14-prompt-TOOL-dLinkedLibrary-79-build-brief.md](../prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-79-build-brief.md) | journal | — |
| [2026-12-14-prompt-TOOL-dLinkedLibrary-79-rev4-brief.md](../prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-79-rev4-brief.md) | journal | — |
| [2026-10-27-review-TOOL-dLinkedLibrary-75-spec-audit.md](../reviews/2026-10-27-review-TOOL-dLinkedLibrary-75-spec-audit.md) | spec-audit | TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-80 |
| [2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round1.md](../reviews/2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round1.md) | diff-review | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 TOOL-dLinkedLibrary-105 TOOL-dLinkedLibrary-106 TOOL-dLinkedLibrary-107 |
| [2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round2.md](../reviews/2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round2.md) | diff-review | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 TOOL-dLinkedLibrary-105 TOOL-dLinkedLibrary-106 TOOL-dLinkedLibrary-107 |

<!-- /gen:spec-records -->

## 1. Goal

The spec audit of units 65 to 74
(`memory/builds/dLinkedLibrary/reviews/2026-10-27-review-TOOL-dLinkedLibrary-65-spec-audit.md`) confirmed
finding **id 36 at HIGH**, report item **H5**. No other id shares the item.

`TOOL-dLinkedLibrary-74` S18, built at rev-6 and merged at `7834c75f9`, refuses a GitLab job keyed
`secrets:` or `id_tokens:`. `TOOL-dLinkedLibrary-63` S3's reference rule already reads every line of a
job, with its own `variables:` and an Azure step's `env:`. Both read the job's own lines, and GitLab's
`default:` lines only where they are script keys. Nothing reads a top-level `variables:` in GitLab, the
`id_tokens:` or `secrets:` of GitLab's `default:`, or Azure's pipeline- and stage-level `variables:`.
GitHub has the same gap: `TOOL-dLinkedLibrary-51` S5 refuses a `secrets.` reference on "any line of the
job", and a workflow-level `env:` is not one. A file with a top-level
`variables: { TWINE_PASSWORD: $PYPI_TOKEN }` and a job running only `./release.sh` has no credential name
on any line of its own, so it grades `importable`.

This unit names every block that applies to a job in each dialect and reads the credential rule over all
of them. It repairs `TOOL-dLinkedLibrary-74` and builds one step after it (order 31).

**Rows left to build at rev-4.** Rev-4 re-read every row at the run head `7834c75f9` (§4 Evidence). S1,
S2, S3 and S5 stay whole. S4 stays without its `NODE_ENV` tree, so AC4 has no row: unit 84 already plants
that case. The rows stay to build because none of their blocks is read at the head.

## 2. Scope (IN)

Each row of rev-3, re-read at `7834c75f9` by this revision's probes:

| Row | At `7834c75f9` | Evidence |
|---|---|---|
| S1 | stays | `tools/memory-tree/adopt_program.py#read_ci_jobs` joins only `default:`'s `GITLAB_DEFAULT_KEYS` children and a top-level `before_script:` or `after_script:` into a job. It reads no other block outside a job for credentials. |
| S2 | stays | No reader of a variable's name, or of an Azure `- group:` item, exists. `tools/memory-tree/adopt_program.py#CI_VARIABLE_RE` matches references alone. |
| S3 | stays | Every S4 tree but the stage without `variables:` read `importable` in this revision's probe, though it should refuse. |
| S4 | stays, narrowed | The `NODE_ENV: test` tree is held: `tools/memory-tree/adopt_program.py#FX_CI_JOB_WIDE`'s case `TOOL-dLinkedLibrary-84 AC4` puts a top-level `variables:` mapping `NODE_ENV: test` between a `release` job and a `test` job, both `importable`, so a change refusing a credential-free block reds that case. AC4 has no row. |
| S5 | stays | `help/adopt.md` as `git show` prints it at `7834c75f9` holds no `workflow-level`. |

- **S1** — The blocks that apply to a job. In `tools/memory-tree/adopt_program.py#read_ci_jobs`, the
  credential rule reads, for each job, its own lines and every block that applies to it:

  | File | Blocks applied to every job, beside the job's own lines |
  |---|---|
  | `.github/workflows/*.yml`, `*.yaml` | the workflow-level `env:`, the column-0 key |
  | `.gitlab-ci.yml` | the top-level `variables:`, and the `id_tokens:` and `secrets:` children of `default:` |
  | `azure-pipelines.yml` | the pipeline-level `variables:`, the column-0 key, and the `variables:` of the stage holding the job |

  The stage holding an Azure job is the nearest `- stage:` item above the job's head at a smaller indent.
  Observed by AC1 to AC3.
- **S2** — What is a credential there. In a `variables:` or `env:` block a credential is a variable whose
  name holds one of `tools/memory-tree/adopt_program.py#CI_CREDENTIAL_WORDS`, or one whose value, on its
  line or the lines under it, references such a name in a form `tools/memory-tree/adopt_program.py#CI_VARIABLE_RE`
  matches. A variable is a key at the block's first child indent, or an Azure list item `- name: <name>`.
  For GitHub, a `secrets.` reference other than `secrets.GITHUB_TOKEN` in the workflow-level `env:` is read
  as 51 S5 reads one on a job line. A GitLab `default:` child keyed `id_tokens:` or `secrets:` is read as
  74 S18 reads one on a job. An Azure `variables:` item `- group: <name>`, at any level S1 names or on the
  job, links a variable group whose values live in the forge's library, outside the file, so it is a
  credential the census cannot read, named `group <name>`. Observed by AC1 to AC3.
- **S3** — The refusal and its place. Each block of S1 is read once per file, as `workflow_grant` is in
  `tools/memory-tree/adopt_program.py#read_ci_jobs`. A hit in a top-level, pipeline-level or
  workflow-level block applies to every job of the file. A stage-level hit applies to that stage's jobs
  only. In GitLab and Azure, a job whose own lines give no reason, 74 S18's key test included, reads
  `refused: unreadable credentials <name>`. `<name>` is the first credential's variable name, the
  `default:` child's key, or `group <name>`, lowercased as `read_block` yields it, and a pipeline-level
  hit reads before a stage-level one. In GitHub, a job whose own lines name no secret takes the workflow
  `env:`'s first secret at 51 S5's secret step, reading `refused: secrets.<name>`. Every reason a job's own
  lines give keeps its spelling (§8 F2). Observed by AC1 to AC3.
- **S4** — The plants, cases of `adopt_program.py --fixture --plant ci-census`. Each case is a whole-file
  scratch tree of its own, held in a new constant `FX_CI_APPLIED_BLOCKS` that maps each case name to
  `(path, text, {job: State})`. Each case is named for the criterion observing it. They run through the
  loop in `tools/memory-tree/adopt_program.py#check_ci_census_plant` that writes the
  `tools/memory-tree/adopt_program.py#FX_CI_HEADERS` trees. That loop writes each tree at its path, and the
  existing cases keep `.gitlab-ci.yml`. The trees:
  - a GitLab file whose top-level `variables:` maps `TWINE_PASSWORD: $PYPI_TOKEN` beside a job running
    `./release.sh`;
  - a GitLab file whose `default:` carries `id_tokens:` beside a job running `npm test`;
  - an Azure file whose pipeline-level `variables:` maps `NUGET_API_KEY: $(nugetKey)` beside a job running
    `./publish.sh`;
  - an Azure file of stages `a`, `b` and `c`, each with a job running `npm test`: stage `a` holds a
    `variables:` item `- name: DEPLOY_TOKEN`, stage `b` a `variables:` item `- group: release-vars`, and
    stage `c` no `variables:`;
  - a GitHub workflow with a workflow-level `permissions:` granting `contents: read`, so
    `TOOL-dLinkedLibrary-64` S9 does not refuse, whose workflow-level `env:` maps
    `NPM_TOKEN: ${{ secrets.NPM_TOKEN }}` beside a job running `./release.sh`.

  Observed by AC1 to AC3.
- **S5** — The page. The `ci-job` row of `help/adopt.md`'s census section, after 74 S18's `secrets:` and
  `id_tokens:` clause, carries the sentence "Credentials in a top-level, pipeline-level or stage-level
  `variables:` block, in GitLab's `default:`, or in a workflow-level `env:` refuse every job that block
  applies to." Observed by AC5.

## 3. Non-goals (OUT)

- Reading a forge's protected or masked variable settings: outside the repository, as 63 §4 rejects.
- The indirection keys under `default:`: built by `TOOL-dLinkedLibrary-76`.
- A credential-free block's plant: `TOOL-dLinkedLibrary-84` AC4's case holds it (§2).
- Routing the file-wide hit through `TOOL-dLinkedLibrary-71` S2's file-wide function: `TOOL-dLinkedLibrary-102`
  S15 does that at its pass (§8 F2).

### Edges

- **consumes-from** `TOOL-dLinkedLibrary-74` — S18's credential rule, narrowed at rev-6 to GitLab's `secrets:` and `id_tokens:` keys on a job, and AC14's plants, which S1 to S3 extend to every block applying to a job (id 36)
- **hands-off** `TOOL-dLinkedLibrary-81` — S1's Azure levels, S2's `- name:` and `- group:` reads and S3's scoping, which unit 81 closes over every other `variables:` item form (id 13 of the spec audit of units 75 to 80)
- **hands-off** `TOOL-dLinkedLibrary-82` — S2's `- group:` reading and S3's scoping, which unit 82 extends to a `- template:` item under `variables:` (id 34 of the spec audit of units 75 to 80)
- **hands-off** `TOOL-dLinkedLibrary-86` — S4's plant trees, which unit 86 gives two jobs each (id 37 of the spec audit of units 75 to 80)
- **hands-off** `TOOL-dLinkedLibrary-102` — S3's scoping, whose pipeline-level branch unit 102's S15 routes through 71 S2's file-wide function at 96's pass and whose stage-level loop it names as excluded (id 2)

## 4. Design

### Evidence

Each probe ran at `7834c75f9`.

- 74 S18 as built: `tools/memory-tree/adopt_program.py#read_ci_jobs`'s nested `read_job_refusal`, in a
  GitLab job, tests `secrets:` and `id_tokens:` over the job's own lines plus `joined`, after the
  variable-reference test. `joined` holds only the `GITLAB_DEFAULT_KEYS` children of `default:` and a
  top-level `before_script:` or `after_script:`. Unit 74's ledger
  (`memory/builds/dLinkedLibrary/build/2026-12-13-build-TOOL-dLinkedLibrary-74-acceptance-ledger.md`, AC14)
  records the `oidc` and `vault` jobs of `tools/memory-tree/adopt_program.py#FX_CI_TREE` refused by their
  own keys.
- 51 S5 as built: the GitHub secret step scans the job's own lines alone. The workflow is read only for
  `permissions:`, by `tools/memory-tree/adopt_program.py#read_ci_grant` into `workflow_grant`.
- 63 S1 and S3 as built: the reference rule runs over the job's lines and `joined`. A top-level
  `variables:` is a `tools/memory-tree/adopt_program.py#GITLAB_JOB_WIDE_KEYS` block, tested only for an
  indirection under `TOOL-dLinkedLibrary-84`. Azure joins nothing into a job.
- 71 S2 and 76 as built: `tools/memory-tree/adopt_program.py#derive_ci_file_refusal` serves `include:`,
  `extends:` and a job-wide block's indirection. None of them carries a credential.
- This revision's probe: `read_ci_jobs` over each S4 tree read every job `importable`. That covers the
  `TWINE_PASSWORD` job, the job beside `default:`'s `id_tokens:`, the `NUGET_API_KEY` job, the jobs of all
  of stages `a`, `b` and `c`, and the GitHub job beside a workflow `env:` secret. A top-level `NODE_ENV`
  beside `npm test` also read `importable`.

### A GitLab file after S1 to S3

```yaml
variables:
  TWINE_PASSWORD: $PYPI_TOKEN    # S2: a credential by name and by reference
release:
  script: ./release.sh           # S3: refused, unreadable credentials twine_password
```

### Files touched (estimate)

- `tools/memory-tree/adopt_program.py`: S1 to S4, the `read_ci_jobs` docstring with them
- `help/adopt.md`: S5

### Alternatives rejected

- **Refusing only a job whose own lines reference the file-level variable.** A release script reads the
  variable from its environment without naming it, which is the case this finding exists for.
- **Refusing every job of a file holding any `variables:` block.** It refuses `NODE_ENV: test`, which names
  no credential, and reds `TOOL-dLinkedLibrary-84` AC4's case.

## 5. Production-readiness checklist

- security: closes the import of a job whose credentials arrive from a block outside its own lines; deny
  by default.
- perf / scale: each file-level and stage-level block is read once and applied to its jobs.
- error / empty / loading states: unchanged from 63.
- observability: each refusal names the variable, key or group.
- risks: a test pipeline with a file-level token variable refuses every job; the owner may rule a job in.
- testing: S4's plants under `adopt_program.py --fixture`.
- migration: none, because a census re-run at a new SHA re-reads.
- user docs: `help/adopt.md`, S5.

## 6. Acceptance criteria

- **AC1** — When `python tools/memory-tree/adopt_program.py --fixture --plant ci-census` runs, the GitLab job
  running `release.sh` beside a top-level `TWINE_PASSWORD` reads `refused: unreadable credentials
  twine_password`, and the GitLab test job beside a `default:` carrying `id_tokens:` reads `refused:
  unreadable credentials id_tokens`.
  Red when: a credential delivered outside the job's own lines reads `importable`, as both did in this
  revision's probe.
- **AC2** — When the same plant runs, the Azure job beside a pipeline-level `NUGET_API_KEY` reads `refused:
  unreadable credentials nuget_api_key`, stage `a`'s job reads `refused: unreadable credentials
  deploy_token`, stage `b`'s job reads `refused: unreadable credentials group release-vars`, and stage
  `c`'s job reads `importable`.
  Red when: a pipeline- or stage-level credential or a variable group passes, or a stage's credential
  reaches another stage's job.
- **AC3** — When the same plant runs, the GitHub job beside a workflow-level `env:` mapping
  `secrets.NPM_TOKEN`, its workflow granting `contents: read`, reads `refused: secrets.npm_token`.
  Red when: a workflow-level secret reads `importable`.
- **AC5** — When `grep -n 'workflow-level' help/adopt.md` runs at this pass's tip it prints S5's sentence,
  and the same grep over `help/adopt.md` as `git show` prints it at `7834c75f9` prints nothing.
  Red when: the page names the job-level carriers alone.

## 7. Gates

`adopt program selftest` · `memory hygiene` · `spec tokens (a spec's own names resolve)`

New arm: tools/memory-tree/adopt_program.py · covers AC1 AC2 AC3 · the `ci-census` plant's file-level, `default:` and stage-level trees, the failing case staged by 74 S18's job-only credential read · none

## 8. Open questions

- **F1 — Which binding line does a unit the spec audit promoted carry?** Options: (a) `**Derived:**`
  naming `PLAY-dClosedLoop-2`; (b) a `part k/n` carry of the repaired unit's clause. (b) splits a clause
  unit 8 carries whole; veto 1 discards it. RESOLVED (agent, 2026-10-27, delegated): (a), rung 3, the
  precedent `TOOL-dTotalRecall-40` set for this chain. widens: none · relaxes: none
- **F2 — Where does a block's credential sit among a job's reasons?** Rev-3 left this open. Options: (a)
  last in each job's own chain: the block's reason only where the job's own lines give none, so every
  reason the census gives today keeps its spelling; (b) file-wide now: a top-level hit through
  `tools/memory-tree/adopt_program.py#derive_ci_file_refusal`, overriding a job's own reason. (b) builds
  `TOOL-dLinkedLibrary-102` S15's routing before 102's pass, at the order 102 sets after unit 96, and it
  cannot reach a stage-level hit, which applies to some jobs only. RESOLVED (agent, 2026-12-14,
  delegated): (a), rung 3, the precedent 74 S18 set by placing its key test after the reference test.
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18 · widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-27 · initial draft, promoted from the spec audit of units 65 to 74, id 36 (HIGH, item
  H5).
- rev-2 · 2026-10-27 · §3 · the Edges block gains the bullets mirroring TOOL-dLinkedLibrary-81, TOOL-dLinkedLibrary-82, TOOL-dLinkedLibrary-86, promoted from the spec
  audit of units 75 to 80; nothing else moved.
- rev-3 · 2026-10-27 · §3 · the hands-off edge to unit 102, the mirror of the
  consumes-from edge its spec declares, promoted from the spec audit of units 92 to 96;
  no scope or criterion moved.
- rev-4 · 2026-12-14 · §1, §2 S1 to S5, §3 and its first Edge, §4, §5, §6 AC1 to AC5, §7, §8 F2 added
  and resolved · re-aligned at `7834c75f9` by the brief 2026-12-14-prompt-TOOL-dLinkedLibrary-79-rev4-brief.
  R1: unit 74 is CLOSED with S18 narrowed to GitLab's job keys. §1 and §4 re-read it in
  `read_ci_jobs` and its ledger, and S1 to S3 still read no block outside a job. R2: 51 S5, 63 S1 and S3,
  71 S2 and 76 read only a job's own lines, `default:`'s script keys or an indirection, so no block S1
  names is read. F2 places the new reason last, and 102 S15 keeps the file-wide routing. R3: the mirrors
  to units 81, 82, 86 and 102 still read true and none moved. Units 81 and 82 cite S2 by line range in
  their §4, and those lines shift. R4: S4's `NODE_ENV` tree and AC4 are held by unit 84 AC4's case. AC1
  and AC2 now read lowercased names, as the census spells them. AC3 names its reason and stages a
  `permissions:` key, without which unit 64 S9 already refuses the job. AC5 reads its baseline at
  `7834c75f9`. Rows left to build: S1, S2, S3, S4 narrowed and S5, observed by AC1, AC2, AC3 and AC5.

## 10. Reuse audit

The seam extended is 63 S3's credential rule as 74 S18 left it, and 51 S5's `secrets.` rule, inside
`tools/memory-tree/adopt_program.py#read_ci_jobs`: one rule, more blocks read. A workflow-level block is
read once, as `workflow_grant` is, and the plant extends the existing whole-file tree loop in
`tools/memory-tree/adopt_program.py#check_ci_census_plant` instead of adding a second loop.
`python tools/codebase-map/reuse_lookup.py "refuse a ci job whose credentials sit in a file level
variables block"` ranked `CensusRefused`, `ScopeRefused`, `corpus_files` and `ask_filed_in`, none a CI
reader, so no existing seam fits beyond the census being extended. No reuse scout record names this unit.

Recall terms used: `python tools/memory-recall/query.py "how does a census refuse a ci job whose text or credentials come from a block it does not read" --terms "census ci-job refused opaque step credentials default variables block scalar fold header promoted"`
