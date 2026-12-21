# TOOL-dLinkedLibrary-63 — the CI census reads the lines a GitLab or Azure job runs, and refuses one whose credentials it cannot read

**Status:** CLOSED · rev-3 · 2026-12-08 · node d · Tier-2 · base 5fede642 · streams tooling · order 22 · advances TOOL-dLinkedLibrary-26

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md) | log | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-10-27-build-TOOL-dLinkedLibrary-54-promoted-fix-return.md](../build/2026-10-27-build-TOOL-dLinkedLibrary-54-promoted-fix-return.md) | research | TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-20 |
| [2026-10-27-build-TOOL-dLinkedLibrary-63-deviation-631.md](../build/2026-10-27-build-TOOL-dLinkedLibrary-63-deviation-631.md) | deviation | — |
| [2026-12-08-build-TOOL-dLinkedLibrary-63-acceptance-ledger.md](../build/2026-12-08-build-TOOL-dLinkedLibrary-63-acceptance-ledger.md) | log | — |
| [2026-12-16-build-TOOL-dLinkedLibrary-1-runlog-84129256.md](../build/2026-12-16-build-TOOL-dLinkedLibrary-1-runlog-84129256.md) | log | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-102 TOOL-dLinkedLibrary-105 TOOL-dLinkedLibrary-106 TOOL-dLinkedLibrary-107 TOOL-dLinkedLibrary-112 TOOL-dLinkedLibrary-113 TOOL-dLinkedLibrary-114 TOOL-dLinkedLibrary-115 TOOL-dLinkedLibrary-116 TOOL-dLinkedLibrary-117 |
| [2026-10-27-prompt-TOOL-dLinkedLibrary-54-promoted-fix-brief.md](../prompts/2026-10-27-prompt-TOOL-dLinkedLibrary-54-promoted-fix-brief.md) | research | TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-20 |
| [2026-12-08-prompt-TOOL-dLinkedLibrary-63-1-prompt-writer.md](../prompts/2026-12-08-prompt-TOOL-dLinkedLibrary-63-1-prompt-writer.md) | log | — |
| [2026-12-08-prompt-TOOL-dLinkedLibrary-63-2-spec-writer.md](../prompts/2026-12-08-prompt-TOOL-dLinkedLibrary-63-2-spec-writer.md) | log | — |
| [2026-12-08-prompt-TOOL-dLinkedLibrary-63-alignment-brief.md](../prompts/2026-12-08-prompt-TOOL-dLinkedLibrary-63-alignment-brief.md) | journal | — |
| [2026-12-08-prompt-TOOL-dLinkedLibrary-63-build-brief.md](../prompts/2026-12-08-prompt-TOOL-dLinkedLibrary-63-build-brief.md) | journal | — |
| [2026-10-27-review-TOOL-dLinkedLibrary-54-spec-audit.md](../reviews/2026-10-27-review-TOOL-dLinkedLibrary-54-spec-audit.md) | spec-audit | TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-64 |
| [2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round1.md](../reviews/2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round1.md) | diff-review | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 TOOL-dLinkedLibrary-105 TOOL-dLinkedLibrary-106 TOOL-dLinkedLibrary-107 |
| [2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round2.md](../reviews/2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round2.md) | diff-review | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 TOOL-dLinkedLibrary-105 TOOL-dLinkedLibrary-106 TOOL-dLinkedLibrary-107 |

<!-- /gen:spec-records -->

## 1. Goal

The spec audit of units 37 to 53
(`memory/builds/dLinkedLibrary/reviews/2026-10-27-review-TOOL-dLinkedLibrary-37-spec-audit.md`) confirmed
finding **id 27 at HIGH**, report item **H7**. No other id shares the item.

`TOOL-dLinkedLibrary-51`, CLOSED at `3998d5c99`, keeps `.gitlab-ci.yml` and `azure-pipelines.yml` in the
`ci-job` census, and its credential rules are GitHub's alone: the nested `read_job_refusal` of
`tools/memory-tree/adopt_program.py#read_ci_jobs` returns the `CI_REFUSE_PATTERNS` hit for a GitLab or
Azure job and never reads a grant or a secret there. Unit 8's indentation reader already reads every line
of a GitLab or Azure job, so `npm publish` in a GitLab `script:` list reads `refused: npm publish`. Three
holes stay open. A GitLab `default:` block's script lines run in every job and are read in none. A GitLab
`trigger:` job or an Azure `task:` step runs text the census never holds and reads `importable`. A job
that calls `./release.sh` with a publishing token reads `importable`, so unit 51's section 3 fallback,
catching an unlisted publish verb through its credentials, does not exist for either dialect.

This unit applies `default:`'s script lines to every GitLab job, refuses an opaque step, states each
dialect's credential rule, and plants one case per dialect per refusal rule. It repairs
`TOOL-dLinkedLibrary-51` and builds one step after it (order 22).

## 2. Scope (IN)

Preconditions this unit calls and does not build, each CLOSED and re-read at the run branch's head
`3998d5c99`. Landed by `TOOL-dLinkedLibrary-8`: the census reader
`tools/memory-tree/adopt_program.py#read_ci_jobs`, its GitLab job heads (a top-level key outside
`tools/memory-tree/adopt_program.py#GITLAB_KEYS`), its Azure job heads (a `- job:` or `- deployment:`
entry) and its nested `read_block`, which lowercases a job's head and every line indented past it; the
class scan `tools/memory-tree/adopt_program.py#scan_practices`, which renders a reason as the `State`
`refused: <reason>`; the fixture `tools/memory-tree/adopt_program.py#run_fixture`, its scratch adopter
`tools/memory-tree/adopt_program.py#write_fixture` and the self-test
`tools/memory-tree/adopt_program.py#run_selftest`; the record reader
`tools/memory-tree/adopt_program.py#read_build_records`; and the dispatcher `core.py adopt census`
(`tools/playbook/core.py#ADOPT_VERBS`). Landed by `TOOL-dLinkedLibrary-51`: the line fold
`tools/memory-tree/adopt_program.py#derive_ci_line`; the table
`tools/memory-tree/adopt_program.py#CI_REFUSE_PATTERNS`, `cargo publish` among its entries; the GitHub
grant reader `tools/memory-tree/adopt_program.py#read_ci_grant`; the nested `read_job_refusal` of
`read_ci_jobs`, whose `if hit or not github: return hit` ends every GitLab and Azure job at the pattern
hit; the plant list `tools/memory-tree/adopt_program.py#PLANTS` holding `ci-census`, its tree
`tools/memory-tree/adopt_program.py#FX_CI_TREE` of GitHub workflows only, its expected states
`tools/memory-tree/adopt_program.py#FX_CI_STATES` keyed by unit 51's criteria, and its check
`tools/memory-tree/adopt_program.py#check_ci_census_plant`, which runs `core.py adopt census` and demands
one record per job of `FX_CI_STATES`; and the `ci-job` row of `help/adopt.md` section "1. `adopt census`".

Divergences at the head, each restated below. `read_block` reads a job's whole block, so a GitLab
`script:` list, an Azure `bash: |` block and every other key under a job are read already: rev-2's S1
key table is built for a job's own keys, probed in process at `3998d5c99` over S4's GitLab and Azure
texts, where the `publish` job read `npm publish` and the `crates` job read `cargo publish`. AC1 and AC2
are staged regression checks. Unit 51 built no block-scalar reader of its own: `read_block`'s indentation
is the block-scalar rule S1 states. A top-level `default:` is in `GITLAB_KEYS`, read for no job, and the
same probe gave a `test` job under `default: before_script: [npm publish]` no reason. An Azure file whose
`steps:` sit at the top level, with no `- job:` entry, yields no practice, as unit 51's section 5 states
for a GitHub file with no `jobs:` key; rev-2's `refused: unreadable` for such a file is withdrawn.

- **S1** — The lines a job runs. In `read_ci_jobs`, a GitLab or Azure job's text stays its block as
  `read_block` reads it: every key under the job, a scalar, a list of scalars, or a block scalar (`|`,
  `>`, with or without a chomping indicator) up to the first line indented no deeper than the key. The
  keys that carry its commands are these:

  | File | Keys whose lines a job runs |
  |---|---|
  | `.github/workflows/*.yml`, `*.yaml` | `steps[].run`, `uses`, as unit 51 landed them, unchanged |
  | `.gitlab-ci.yml` | `script`, `before_script`, `after_script`, and `default:`'s `before_script`, `script` and `after_script`, applied to every job |
  | `azure-pipelines.yml` | `script`, `bash`, `pwsh`, `powershell` |

  The new rule is `default:`'s: in a `.gitlab-ci.yml`, the lines of each `before_script:`, `script:` or
  `after_script:` child of the top-level `default:`, read by `read_block` from that child's line, join
  every job's block before `derive_ci_line` folds it, so `CI_REFUSE_PATTERNS`, S2 and S3 run over them.
  `default:` keeps no census row of its own. Observed by AC1, AC2 and AC3.
- **S2** — The opaque step. A line of a GitLab job's folded block, its head excepted, whose key is
  `trigger:` or `include:`, and a line of an Azure job's folded block whose key is `task:` or `template:`,
  either bare or as a list item `- <key>:`, runs text the census does not hold. The job reads
  `refused: opaque step <key> <value>`, `<value>` the rest of that line stripped and lowercased as
  `read_block` yields it, and the reason ends at `<key>` when the key opens a map. The first such line in
  block order names the refusal. A GitHub workflow is unchanged. Observed by AC4.
- **S3** — The credential rule per dialect. GitLab and Azure jobs carry no grant the census can read, so
  a job of either dialect any of whose folded lines references a variable whose name contains `token`,
  `secret`, `password`, `passwd`, `key`, `credential` or `auth` reads
  `refused: unreadable credentials <name>`. A reference is `$name`, `${name}`, `$(name)`, `$env:name` or
  `%name%`, the name a run of word characters and dots, `$env:` tried before a bare `$`. The name is
  lowercased as `read_block` yields it, as unit 51's `refused: secrets.<name>` is, and the first
  reference in block order names the refusal. Order in `read_job_refusal` for these dialects, by F3: the
  `CI_REFUSE_PATTERNS` hit, else S2's opaque step, else this rule. Observed by AC5 and AC6.
- **S4** — The plants. `FX_CI_TREE` gains two files beside unit 51's GitHub workflows, and
  `check_ci_census_plant` grades them under the same `core.py adopt census` run.
  `.gitlab-ci.yml` holds a `default:` whose `before_script:` runs `npm ci`, and four jobs: `publish`,
  whose `script:` list runs `npm ci` then `npm publish`; `ship`, whose `script:` runs
  `./release.sh "$CI_RELEASE_TOKEN"`; `child`, holding `trigger: group/downstream`; and `test`, whose
  `script:` list runs `npm ci` then `npm test -- --ref "$CI_COMMIT_SHA"`. `azure-pipelines.yml` holds a
  `jobs:` list of three: `crates`, a step `bash: |` whose block runs `cargo build` then `cargo publish`;
  `nuget`, a step `task: NuGetCommand@2`; and `feed`, a step `pwsh: ./push.ps1 -ApiKey $(NUGET_API_KEY)`.
  `FX_CI_STATES` gains one entry per criterion of this unit, keyed `TOOL-dLinkedLibrary-63 AC<n>`, unit
  51's keys unchanged. The `default:` case cannot share that file, since a publish under `default:`
  refuses every GitLab job in it: a new `.gitlab-ci.yml` text, `default:` whose `before_script:` runs
  `npm publish` beside one job `test` running `npm test`, is graded by `check_ci_census_plant` through an
  in-process `read_ci_jobs` call, with no adopter of its own. The comments and docstrings of
  `FX_CI_TREE` and `check_ci_census_plant` stop saying GitHub only. Observed by AC1 to AC6.
- **S5** — The page. The `ci-job` row of `help/adopt.md` section "1. `adopt census`", and the census
  paragraph of `adopt_program.py`'s module docstring, which unit 51 wrote, add: `default:`'s
  `before_script`, `script` and `after_script` applied to every GitLab job, the opaque-step refusal and
  its keys, and the credential rule with its words. Observed by AC7.

## 3. Non-goals (OUT)

- GitHub's rules: `TOOL-dLinkedLibrary-51`'s, unchanged, and a GitHub workflow with no `permissions:` key
  is id 28 of the same audit, a minor in `TOOL-dLinkedLibrary-64`.
- A YAML library: the census stays a text reader, read by indentation without one, as
  `TOOL-dLinkedLibrary-8` section 4 "The census" states and unit 51's section 4 keeps.
- Other CI dialects: the census reads the files of `tools/memory-tree/adopt_program.py#CI_WORKFLOWS`, and
  an unlisted file is not a `ci-job` source.
- GitLab's deprecated global `before_script:` and `after_script:`, and every other job-wide top-level
  block: `TOOL-dLinkedLibrary-84`. A top-level `variables:`: `TOOL-dLinkedLibrary-79`.
- An Azure file whose steps sit at the top level, with no job: it yields no practice, so nothing in it can
  be imported.

### Edges

- **consumes-from** `TOOL-dLinkedLibrary-51` — `tools/memory-tree/adopt_program.py#derive_ci_line`, `tools/memory-tree/adopt_program.py#CI_REFUSE_PATTERNS`, the nested `read_job_refusal` of `tools/memory-tree/adopt_program.py#read_ci_jobs` and the `ci-census` plant (`tools/memory-tree/adopt_program.py#FX_CI_TREE`, `tools/memory-tree/adopt_program.py#FX_CI_STATES`, `tools/memory-tree/adopt_program.py#check_ci_census_plant`), which S1 to S4 extend to the two other dialects, and the `ci-job` row of `help/adopt.md`, which S5 extends (id 27)
- **hands-off** `TOOL-dLinkedLibrary-71` — S2's opaque-step refusal and the `ci-census` plant, which unit 71 extends to GitLab's inheritance and include keys (id 15 of the spec audit of units 54 to 64)
- **hands-off** `TOOL-dLinkedLibrary-72` — S2's opaque-step refusal and the `ci-census` plant, which unit 72 extends to Azure's stage, job and pipeline templates (id 40 of the spec audit of units 54 to 64)
- **hands-off** `TOOL-dLinkedLibrary-73` — S1's block-scalar rule, whose extent unit 73 restates (id 39 of the spec audit of units 54 to 64)
- **hands-off** `TOOL-dLinkedLibrary-74` — S3's credential rule and the `ci-census` plant, which unit 74 completes (id 41 of the spec audit of units 54 to 64)

## 4. Design

### Evidence

- `tools/memory-tree/adopt_program.py#read_ci_jobs`, nested `read_job_refusal`: for a file outside
  `.github/workflows/` it returns the first `CI_REFUSE_PATTERNS` entry a folded line holds, else None.
- `tools/memory-tree/adopt_program.py#GITLAB_KEYS` holds `default`, `before_script` and `after_script`,
  so none of them is read as a job and none is read for one.
- An in-process probe of `read_ci_jobs` at `3998d5c99`, over S4's texts, gave `publish` the reason
  `npm publish` and `crates` the reason `cargo publish`, and gave `ship`, `child`, `nuget`, `feed` and the
  `default:` text's `test` no reason (DERIVED by that probe).
- This repository tracks no `.gitlab-ci.yml` and no `azure-pipelines.yml` (`git ls-files`), so the plants
  are the only population either dialect has here.
- No credential-name table exists to reuse in this kit: `tools/check-microformats.sh` matches a field's
  head word in bash, a different kit and runtime.

### A GitLab job after S1 to S3

```yaml
default:
  before_script:
    - npm publish          # S1: applied to every job; refused: npm publish
ship:
  script: ./release.sh "$CI_RELEASE_TOKEN"   # S3: refused: unreadable credentials ci_release_token
child:
  trigger: group/downstream                  # S2: refused: opaque step trigger group/downstream
```

### Files touched (estimate)

- `tools/memory-tree/adopt_program.py`: S1 to S4, and S5's docstring paragraph
- `help/adopt.md`: S5

No path above is on the `watch:` list of the kickoff manifest, memory/guides/SESSION-KICKOFF.md, so no
manifest re-stamp is owed; the memory-tree kit's version constant and its `gov:kit` marker are the
lander's.

### Alternatives rejected

- **Refusing every GitLab and Azure job.** It refuses a plain test job, which unit 51's AC5 keeps
  importable for GitHub; the dialects are read, not banned.
- **Reading GitLab's protected-variable settings.** They live in the forge's settings, outside the
  repository the census reads.
- **Reading a job's command keys alone, as rev-2's table read.** `read_block` already reads the whole
  job, and narrowing it would stop S3 seeing a credential a job's `variables:` maps, which unit 74
  relies on.
- **A second scratch adopter for the `default:` case.** It costs another census run for one text that
  `read_ci_jobs` grades in process.

## 5. Production-readiness checklist

- security — closes the import of a GitLab or Azure job that publishes from `default:`, runs an opaque
  step or holds a credential; the census still executes nothing, and an opaque step or an unreadable
  credential is refused rather than guessed.
- perf / scale — the same text read; one more block joined per GitLab job and two line scans per job.
- error / empty / loading states — a GitLab file with only reserved keys, or an Azure file with no job
  entry, yields no practice, so nothing in it can be imported.
- observability — each refusal names the matched verb, the opaque key and its value, or the variable.
- risks — a test job reading a variable named like a credential, `$CI_JOB_TOKEN` or a `$CACHE_KEY` among
  them, is refused, and `tools/memory-tree/adopt_program.py#run_practices` refuses an `import` of a
  refused job, so the owner rules it `translate`, `alongside` or `retire`. A publish whose verb is not
  listed and whose token is implicit stays importable.
- testing — S4's plants under `adopt_program.py --fixture --plant ci-census`.
- migration — none: a census record already written keeps its state; a re-run at a new SHA re-reads.
- user docs — `help/adopt.md`'s `ci-job` row, S5.

## 6. Acceptance criteria

- **AC1** — When `python tools/memory-tree/adopt_program.py --fixture --plant ci-census` runs
  `adopt census`, the record of `.gitlab-ci.yml#publish` reads `refused: npm publish`.
  Red when: a GitLab `script:` list is not read; the head reads it, so the red is staged by a `read_block`
  patched in process to keep a job's head and its GitHub `run:` and `uses:` lines alone.
  cost: one scratch adopter and one census run; unit 51's `ci-census` plant took about 62 s wall (DERIVED, `memory/builds/dLinkedLibrary/build/2026-12-08-build-TOOL-dLinkedLibrary-51-acceptance-ledger.md`)
  (DERIVED by that unit's acceptance ledger, AC1, 2026-12-08).
- **AC2** — When the same plant runs, the record of `azure-pipelines.yml#crates` reads
  `refused: cargo publish`.
  Red when: an Azure block scalar is not read; staged by the same patched `read_block`.
- **AC3** — When the same plant runs, its `TOOL-dLinkedLibrary-63 AC3` case prints `held`: the in-process
  `read_ci_jobs` over the `default:` text gives its `test` job `npm publish`.
  Red when: `default:`'s lines join no job, as at the head's reader.
- **AC4** — When the same plant runs, `.gitlab-ci.yml#child` reads
  `refused: opaque step trigger group/downstream` and `azure-pipelines.yml#nuget` reads
  `refused: opaque step task nugetcommand@2`.
  Red when: a job whose step text the census cannot read is `importable`, as at the head's reader.
- **AC5** — When the same plant runs, `.gitlab-ci.yml#ship` reads
  `refused: unreadable credentials ci_release_token` and `azure-pipelines.yml#feed` reads
  `refused: unreadable credentials nuget_api_key`.
  Red when: a job whose credentials the census cannot read is `importable`, as at the head's reader.
- **AC6** — When the same plant runs, `.gitlab-ci.yml#test` reads `importable`, and every unit 51 key of
  `FX_CI_STATES` still holds.
  Red when: the dialect rules refuse a job that neither publishes nor reads a credential; staged by S3's
  rule with its word filter dropped, which refuses the test job on `ci_commit_sha`.
- **AC7** — When `grep -n "before_script\|unreadable credentials\|opaque step" help/adopt.md` runs, it
  prints the `ci-job` row.
  Red when: the page states the GitHub rules alone; at the head the grep prints nothing.

## 7. Gates

`memory hygiene` · `spec tokens (a spec's own names resolve)` · `lexicon naming predicates` · `docs` · `kit epoch (shipped bytes move, the version moves)`

`python tools/check-spec-tokens.py --legs-for tools/memory-tree/adopt_program.py help/adopt.md` at
`3998d5c99` gives broad guards only for the first path and no guarded leg for the second, so the join
owes no leg. The line names the legs the change reads: the lexicon for the names S1 to S4 add, the docs
leg for `help/adopt.md`, and the kit epoch for the kit's shipped bytes.

New arm: tools/memory-tree/adopt_program.py · covers AC1 AC2 AC3 AC4 AC5 AC6 · the `ci-census` plant's GitLab and Azure jobs and its in-process `default:` case; AC3, AC4 and AC5 are red at the head's reader, AC1 and AC2 are staged by a `read_block` patched to keep GitHub's `run:` and `uses:` lines alone, AC6 by S3's word filter dropped · none

What the arm does not check: no leg of `tools/gate-legs.json` runs `adopt_program.py --selftest` at the
head, so the arm is observed by its direct command at the close and reaches the bar only when unit 8's
OWED arm is wired; and the plant holds one file per dialect, so GitLab's inheritance keys, Azure's
templates and job-wide top-level blocks are units 71, 72 and 84's.

## 8. Open questions

- **F1 — Which binding line does a unit the spec audit promoted carry?** Options: (a) `**Derived:**`
  naming `PLAY-dClosedLoop-2`; (b) a `part k/n` carry of the repaired unit's clause. (b) splits a clause
  unit 8 carries whole; veto 1 discards it. RESOLVED (agent, 2026-10-27, delegated): (a), rung 3, the
  precedent `TOOL-dTotalRecall-40` set for this chain. widens: none · relaxes: none
- **F2 — What does the census do with a step whose text it cannot hold?** Options: (a) refuse it as
  opaque; (b) read it as `importable` and leave it to the owner. (b) widens what an import can carry past
  what unit 8's census section priced (veto 3). RESOLVED (agent, 2026-10-27, delegated): (a), rung 3,
  deny by default. widens: none · relaxes: none
- **F3 — Which reason names a GitLab or Azure job that more than one rule refuses?** Options: (a) the
  `CI_REFUSE_PATTERNS` hit, else the opaque step, else the credential; (b) the credential before the
  opaque step. Every order refuses the same jobs; (a) keeps unit 51's verb-first order and names the
  rule that hides the most text before the one a variable name triggers.
  RESOLVED (agent, 2026-12-08, delegated): (a), under the delegated mandate of
  `doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority`.
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18

## 9. Revision log

- rev-1 · 2026-10-27 · initial draft, promoted from the spec audit of units 37 to 53, id 27 (HIGH, item
  H7).
- rev-2 · 2026-10-27 · section 3 · the Edges block gains the bullets mirroring TOOL-dLinkedLibrary-71, TOOL-dLinkedLibrary-72, TOOL-dLinkedLibrary-73, TOOL-dLinkedLibrary-74, promoted from the spec audit of units 54 to 64; nothing else moved.
- rev-3 · 2026-12-08 · section 1 · section 2 preconditions, S1 to S5 · section 3, Edges · section 4 ·
  section 5 · section 6 AC1 to AC7 · section 7 · section 8 F2, F3 added, resolved · section 10 ·
  re-aligned to `3998d5c99` by the brief 2026-12-08-prompt-TOOL-dLinkedLibrary-63-alignment-brief;
  `git log 5fede642..3998d5c99` over Files touched names units 8 and 51. R1: the preconditions are
  written out, each landed by unit 8 or unit 51 and CLOSED; divergences named: `read_block` reads a whole
  GitLab or Azure job, so S1's own-key table is built and AC1 and AC2 become staged regression checks;
  unit 51 built no block-scalar reader, `read_block`'s indentation being the rule; rev-2's
  `refused: unreadable` for a jobless file is withdrawn, a jobless file yielding no practice; rev-2's
  "the owner may still rule it in" is withdrawn, `run_practices` refusing an import of a refused job.
  R2: S1's new rule is `default:`'s, the global script keys left to unit 84; S2 and S3 read the folded,
  lowercased block, their reasons lowercased; S4 adds the files to `FX_CI_TREE`, keys `FX_CI_STATES` by
  this unit's criteria, renames the credential job and variable off the `deploy` substring, and grades
  the `default:` text in process; S5 adds the docstring paragraph; AC3, AC6 and AC7 added, the
  criteria renumbered. R3: every S-item cites unit 51's `derive_ci_line`, `CI_REFUSE_PATTERNS`, nested
  `read_job_refusal`, `FX_CI_TREE`, `FX_CI_STATES`, `check_ci_census_plant` and `ci-job` row as landed;
  `read_ci_grant` stays GitHub's. Cites re-spelled by path and symbol, the section sign by name; Files
  touched holds no generated output and no watched path; the leg line is re-derived by `--legs-for`. F3,
  the reason order, settled under the delegated mandate. No hand-off payload moves: units 71, 72, 73 and
  74 read S1's block-scalar rule, S2, S3 and the plant as named.

## 10. Reuse audit

The seam extended is `TOOL-dLinkedLibrary-8`'s `ci-job` census in `tools/memory-tree/adopt_program.py`,
as unit 51 widened it: `read_ci_jobs` and its nested `read_block` and `read_job_refusal`, the fold
`derive_ci_line`, the table `CI_REFUSE_PATTERNS`, and the `ci-census` plant, each read over the new
blocks and rules rather than re-implemented. `python tools/codebase-map/reuse_lookup.py "refuse a ci job
that runs an opaque step or reads a credential variable"`, run at `3998d5c99`, ranked `read_text`, `run`
and `read`, generic readers by name stem, none a CI reader; `"refuse a ci job that publishes from a
gitlab script list"`, at rev-1, ranked `CensusRefused` and `ScopeRefused` (`tools/process-monitor/`, a
process census) and `read_id_list`. A grep for `passwd` over `tools/` found only
`tools/check-microformats.sh`, a bash field-head check of another kit. So no existing seam fits beyond the
census being extended.

Recall terms used: `python tools/memory-recall/query.py "how does a promoted high finding repair a spec-audited unit at the next order step" --terms "spec-audit promoted high finding repairs order inline parity block tree-kill witness before-image"`
