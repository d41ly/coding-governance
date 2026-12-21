# TOOL-dLinkedLibrary-51 — the CI census reads every workflow file, every line a job runs, and refuses a job that publishes, pushes or holds a write grant

**Status:** CLOSED · rev-3 · 2026-12-08 · node d · Tier-2 · base 5fede642 · streams tooling · order 21 · advances TOOL-dLinkedLibrary-26

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md) | log | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-10-26-build-TOOL-dLinkedLibrary-51-deviation-511.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-51-deviation-511.md) | deviation | — |
| [2026-12-08-build-TOOL-dLinkedLibrary-51-acceptance-ledger.md](../build/2026-12-08-build-TOOL-dLinkedLibrary-51-acceptance-ledger.md) | log | — |
| [2026-12-16-build-TOOL-dLinkedLibrary-1-runlog-84129256.md](../build/2026-12-16-build-TOOL-dLinkedLibrary-1-runlog-84129256.md) | log | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-102 TOOL-dLinkedLibrary-105 TOOL-dLinkedLibrary-106 TOOL-dLinkedLibrary-107 TOOL-dLinkedLibrary-112 TOOL-dLinkedLibrary-113 TOOL-dLinkedLibrary-114 TOOL-dLinkedLibrary-115 TOOL-dLinkedLibrary-116 TOOL-dLinkedLibrary-117 |
| [2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md](../prompts/2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-12-08-prompt-TOOL-dLinkedLibrary-51-1-prompt-writer.md](../prompts/2026-12-08-prompt-TOOL-dLinkedLibrary-51-1-prompt-writer.md) | log | — |
| [2026-12-08-prompt-TOOL-dLinkedLibrary-51-2-spec-writer.md](../prompts/2026-12-08-prompt-TOOL-dLinkedLibrary-51-2-spec-writer.md) | log | — |
| [2026-12-08-prompt-TOOL-dLinkedLibrary-51-alignment-brief.md](../prompts/2026-12-08-prompt-TOOL-dLinkedLibrary-51-alignment-brief.md) | journal | — |
| [2026-12-08-prompt-TOOL-dLinkedLibrary-51-build-brief.md](../prompts/2026-12-08-prompt-TOOL-dLinkedLibrary-51-build-brief.md) | journal | — |
| [2026-10-27-review-TOOL-dLinkedLibrary-37-spec-audit.md](../reviews/2026-10-27-review-TOOL-dLinkedLibrary-37-spec-audit.md) | spec-audit | TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 |
| [2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round1.md](../reviews/2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round1.md) | diff-review | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 TOOL-dLinkedLibrary-105 TOOL-dLinkedLibrary-106 TOOL-dLinkedLibrary-107 |
| [2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round2.md](../reviews/2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round2.md) | diff-review | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 TOOL-dLinkedLibrary-105 TOOL-dLinkedLibrary-106 TOOL-dLinkedLibrary-107 |

<!-- /gen:spec-records -->

## 1. Goal

The round-1 spec audit, `memory/builds/dLinkedLibrary/reviews/2026-10-26-review-TOOL-dLinkedLibrary-1-spec-audit.md`,
confirmed finding id 67 at HIGH, report item R15. No other id shares the item.

`TOOL-dLinkedLibrary-8`, CLOSED, landed the `ci-job` census in `tools/memory-tree/adopt_program.py`. Its
`tools/memory-tree/adopt_program.py#scan_practices` reads `.github/workflows/*.yml` and never a `.yaml`
workflow, and `tools/memory-tree/adopt_program.py#read_ci_jobs` refuses a job only when one of its lines
holds one of the six substrings of `tools/memory-tree/adopt_program.py#CI_REFUSE_PATTERNS`. So
`git -C x push`, `yarn publish`, `cargo publish` and `terraform apply` read `importable`, and so does a job
holding a write grant or a publishing secret. An owner ruling `import` on such a job hands dShippedRelease
a job that pushes or publishes as a gate leg, defeating the deny-by-default rule at the one place unit 8's
section 5 prices it.

This unit makes the census read every GitHub workflow file, fold a command's leading options before it
matches the verb, refuse the publish and apply verbs of common package managers and infrastructure tools,
and refuse a GitHub job holding a write grant or reading a secret. It repairs `TOOL-dLinkedLibrary-8` and
builds one step after it, order 21 of the status header.

## 2. Scope (IN)

Preconditions this unit calls and does not build, each CLOSED and re-read at the run branch's head
`507f1fa94`, all landed by `TOOL-dLinkedLibrary-8`: the census reader
`tools/memory-tree/adopt_program.py#read_ci_jobs`, its GitHub, GitLab and Azure job heads and its nested
`read_block`; the class scan `tools/memory-tree/adopt_program.py#scan_practices` over
`tools/memory-tree/adopt_program.py#CI_WORKFLOWS`, which renders a refusing reason as the `State`
`refused: <reason>`; the table `tools/memory-tree/adopt_program.py#CI_REFUSE_PATTERNS`; the fixture
`tools/memory-tree/adopt_program.py#run_fixture`, its scratch adopter
`tools/memory-tree/adopt_program.py#write_fixture`, its plant list
`tools/memory-tree/adopt_program.py#PLANTS` and the self-test over it,
`tools/memory-tree/adopt_program.py#run_selftest`; the record reader
`tools/memory-tree/adopt_program.py#read_build_records`; and the dispatcher `core.py adopt census`
(`tools/playbook/core.py#ADOPT_VERBS`).

Divergences at the head, each restated below. `read_block` lowercases every line and reads the job's
head and every line under it indented past it, so a block scalar's later lines are read already: S2's
rule is built at the head, probed in process at `507f1fa94` over a `run: |` block holding `npm publish`
on its third line, which read `refused: npm publish`. `PLANTS` holds no `ci-census` plant, and
`TOOL-dLinkedLibrary-8` S11 names none: S6 adds it. `pnpm publish` and `yarn npm publish` already read
`refused: npm publish`, and `mvn deploy` reads `refused: deploy`, by substring: S4 leaves them out. A
workflow file with no `jobs:` key yields no practice, never `refused: unreadable`: section 5 says so. No
leg of `tools/gate-legs.json` runs `adopt_program.py --selftest`; unit 8's acceptance ledger,
`memory/builds/dLinkedLibrary/build/2026-12-07-build-TOOL-dLinkedLibrary-8-acceptance-ledger.md`, marks
that arm OWED, and section 7 says what this unit's arm is and is not.

- **S1** — The files. `CI_WORKFLOWS` gains `.github/workflows/*.yaml`, and `scan_practices` admits a path
  matching either GitHub glob at depth two, beside `.gitlab-ci.yml` and `azure-pipelines.yml` as before.
  `read_ci_jobs` reads a `.yaml` file by its GitHub branch, the branch every path but the two root files
  takes at the head. Observed by AC1.
- **S2** — The lines a job runs: every line of its block as `read_block` reads it, a block scalar's lines
  (`run: |`, `run: >`, with or without a chomping indicator) and every job-level and step-level `uses:`
  included. Built at the head; this unit changes nothing in `read_block` and the plant holds the rule.
  Observed by AC2.
- **S3** — Normalisation before matching. Each line `read_block` yields is folded before
  `CI_REFUSE_PATTERNS` is matched: after the token `git`, any run of `-c <value>` and `--<name>=<value>`
  tokens is skipped, so `git -C <dir> push`, `git -c <k>=<v> push` and `git --git-dir=<d> push` read as
  `git push`, the lowercased line folding `-C` and `-c` alike; a leading `npx`, `pnpm dlx` or `yarn dlx`
  is stripped. Observed by AC3.
- **S4** — The refusal list. `CI_REFUSE_PATTERNS` holds, after its six: `yarn publish`, `cargo publish`,
  `gem push`, `poetry publish`, `gradle publish`, `helm push`, `terraform apply`, `pulumi up`,
  `kubectl apply`, `aws s3 cp` and `aws s3 sync`. The first pattern in table order names the refusal, as
  at the head. Observed by AC3.
- **S5** — Grants and secrets, for a file under `.github/workflows/` only. A job with no refusing pattern
  refuses `refused: write-all` when it or its workflow grants `permissions: write-all`, and
  `refused: <scope>: write` for the first `<scope>: write` under a job-level or workflow-level
  `permissions:` key; else `refused: secrets.<name>` for the first line of the job naming a secret other
  than `secrets.github_token`, the name lowercased as `read_block` yields it. `read_ci_jobs` keeps its
  return shape, the reason in place of the pattern. Observed by AC4 and AC5.
- **S6** — The plant. `PLANTS` gains `ci-census`, and `run_fixture` builds its adopter from a tree of its
  own holding no other practice. `.github/workflows/release.yaml` holds a job running `npm publish`.
  `.github/workflows/ci.yml` holds six jobs: one whose `run: |` block holds `npm publish` on its third
  line; one running `yarn publish`; one running `git -C x push`; one granted `contents: write`; one
  running a step that reads `secrets.NPM_TOKEN`; and a test job granted `contents: read` that uses
  `actions/checkout`, runs `pytest` and reads `secrets.GITHUB_TOKEN`. `.github/workflows/pkg.yml` grants
  `packages: write` at its top level and holds one job running `make`. The plant's check runs
  `core.py adopt census` and reads each record's `State` through `read_build_records`. Observed by AC1 to
  AC5.
- **S7** — The docs. The `ci-job` row of `help/adopt.md` section "1. `adopt census`" and the census
  paragraph of `adopt_program.py`'s module docstring name both GitHub globs, the option folding, the grant
  and secret rules, and point at `CI_REFUSE_PATTERNS` for the verbs rather than typing its six.
  Observed by AC6.

## 3. Non-goals (OUT)

- A YAML library: the census stays a text reader, as `TOOL-dLinkedLibrary-8` section 5 prices it.
- Importing a job as a leg: dShippedRelease's.
- A complete list of every publishing tool: the list is a table this unit extends, and S5's grant and
  secret rules refuse a publishing job whose verb the list misses but whose credentials it needs.
- Wiring `adopt_program.py --selftest` into a leg: unit 8's OWED arm.

### Edges

- **consumes-from** `TOOL-dLinkedLibrary-8` — `tools/memory-tree/adopt_program.py#read_ci_jobs`, `tools/memory-tree/adopt_program.py#scan_practices`, `tools/memory-tree/adopt_program.py#CI_WORKFLOWS` and `tools/memory-tree/adopt_program.py#CI_REFUSE_PATTERNS`, which S1 to S5 widen, and `tools/memory-tree/adopt_program.py#PLANTS`, which S6 extends (id 67)
- **hands-off** `TOOL-dLinkedLibrary-63` — S2's block-scalar reader, S3's normalisation and `CI_REFUSE_PATTERNS`, which unit 63 extends to GitLab and Azure (id 27 of the spec audit of units 37 to 53)
- **hands-off** `TOOL-dLinkedLibrary-64` — S5's grant and secret rules, which unit 64 completes for an absent `permissions:` key (id 28 of the spec audit of units 37 to 53)

## 4. Design

### Evidence

- `tools/memory-tree/adopt_program.py#CI_REFUSE_PATTERNS` holds `git push`, `npm publish`,
  `twine upload`, `docker push`, `gh release` and `deploy`; `read_ci_jobs` returns, per job, the first of
  them a line of `read_block` holds, by substring.
- `tools/memory-tree/adopt_program.py#scan_practices` admits a CI path by
  `fnmatch.fnmatchcase(p, CI_WORKFLOWS[0]) and p.count("/") == 2 or p in CI_WORKFLOWS[1:]`, so a new
  glob placed first or last changes which entry that test reads: S1 restates the test, not the index.
- `help/adopt.md` section "1. `adopt census`" types the six patterns in its `ci-job` row, a second copy
  of `CI_REFUSE_PATTERNS` that S7 turns into a pointer.
- The skeptic's note: `gh release create` and `actions/deploy-pages` already match `gh release` and
  `deploy`.

### A job's text after S3 and S5

```yaml
permissions:
  packages: write            # S5: every job of this workflow refused
jobs:
  release:
    permissions:
      contents: write        # S5: refused, a write grant
    steps:
      - run: |
          npm ci
          npm publish        # S2: read at the head
      - run: git -C dist push  # S3: read as `git push`
```

### Files touched (estimate)

- `tools/memory-tree/adopt_program.py`: S1 to S6, and S7's docstring paragraph
- `help/adopt.md`: S7

No path above is on the `watch:` list of the kickoff manifest, memory/guides/SESSION-KICKOFF.md, so no
manifest re-stamp is owed; the memory-tree kit's version constant is the lander's.

### Alternatives rejected

- **Refusing every job that reads any secret.** A test job reading the read-only `GITHUB_TOKEN` is
  common; S5 refuses write grants and named secrets, the credentials a publish needs.
- **A YAML parser.** It is a new dependency in a kit that ships none (veto 2).
- **Reusing the scratch guard's git grammar.** `tools/hooks/scratch-guard.js#buildGitShaped` folds git's
  value flags, but it is the hooks kit's JavaScript and the census is a copy-installed Python kit with no
  cross-kit runtime; S3 folds the two token shapes rev-2 named instead.

## 5. Production-readiness checklist

- security — closes the import of a publishing, pushing or write-granted GitHub job; the census still
  executes nothing.
- perf / scale — one more glob and one fold per line, read once per job.
- error / empty / loading states — a workflow file with no `jobs:` key yields no practice, so nothing in it
  can be imported, as unit 8 landed it.
- observability — each refused job names the matched verb, grant or secret in its `State`.
- risks — a verb neither on the list nor needing a grant or secret stays importable, and so does a
  spaced long git flag, `git --git-dir <d> push`; the owner's ruling is still required to import any job.
- testing — S6's plant under `adopt_program.py --selftest`.
- migration — none: a census record already written keeps its state; a re-run at a new SHA re-reads.
- user docs — `help/adopt.md`'s census section names the refusal rules (S7).

## 6. Acceptance criteria

- **AC1** — When `python tools/memory-tree/adopt_program.py --fixture --plant ci-census` runs
  `adopt census`, the record of the `release.yaml` workflow's job reads `refused: npm publish`.
  Red when: a `.yaml` workflow is not censused, as at the head.
  cost: one scratch adopter and one census run; unit 8's `census` plant took about 83 s wall (PINNED,
  that unit's acceptance ledger AC1, 2026-12-07).
- **AC2** — When the same plant runs, the job whose `run: |` block holds `npm publish` on its third line
  reads `refused: npm publish`.
  Red when: a block scalar's later lines are not read; the head holds it, so the red is staged.
- **AC3** — When the same plant runs, the `yarn publish` job reads `refused: yarn publish` and the
  `git -C x push` job reads `refused: git push`.
  Red when: an option-prefixed or unlisted publish verb reads `importable`, as at the head.
- **AC4** — When the same plant runs, the job granted `contents: write` reads `refused: contents: write`,
  the job of `pkg.yml` reads `refused: packages: write`, and the job reading `secrets.NPM_TOKEN` reads
  `refused: secrets.npm_token`.
  Red when: a job holding write credentials reads `importable`, as at the head.
- **AC5** — When the same plant runs, its test job reads `importable`.
  Red when: the widened rules refuse a job that neither publishes, pushes nor holds a write grant, its
  `secrets.GITHUB_TOKEN` and `contents: read` included.
- **AC6** — When `grep -n "ci-job" help/adopt.md` runs, the row names `.github/workflows/*.yaml`,
  `write-all`, `secrets.GITHUB_TOKEN` and `CI_REFUSE_PATTERNS`, and no longer types `twine upload`.
  Red when: the row still types the six patterns and names no grant or secret rule.

## 7. Gates

`memory hygiene` · `spec tokens (a spec's own names resolve)` · `lexicon naming predicates` · `docs` · `kit epoch (shipped bytes move, the version moves)`

`python tools/check-spec-tokens.py --legs-for tools/memory-tree/adopt_program.py help/adopt.md` at
`507f1fa94` gives broad guards only for the first path and no guarded leg for the second, so the join owes
no leg. The line names the legs the change reads: the lexicon for the functions S3 and S6 add, the docs leg
for `help/adopt.md`, and the kit epoch for the kit's shipped bytes.

New arm: tools/memory-tree/adopt_program.py · covers AC1 AC2 AC3 AC4 AC5 · the `ci-census` plant joins `adopt_program.py --selftest`; AC1, AC3 and AC4 are red at the head's reader, AC2 is staged by a `read_block` patched in process to stop at a block scalar's first line, AC5 by dropping the `secrets.github_token` exemption · none

What the arm does not check: no leg runs `adopt_program.py --selftest` at the head, so the arm is observed by
its direct command at the close and reaches the bar only when unit 8's OWED arm is wired; and the plant
holds GitHub files only, GitLab and Azure being unit 63's.

## 8. Open questions

- **F1 — Which binding line does a unit the spec audit promoted carry?** Options: (a) `**Derived:**`
  naming `PLAY-dClosedLoop-2`; (b) a `part k/n` carry of the repaired unit's clause. (b) splits a clause
  unit 8 carries whole; veto 1 discards it. RESOLVED (agent, 2026-10-26, delegated): (a), rung 3, the
  precedent `TOOL-dTotalRecall-40` set for this chain. widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-26 · initial draft, promoted from the round-1 spec audit of the 25 unit specs, id 67
  (HIGH, item R15), on the skeptic's corrected fix.
- rev-2 · 2026-10-27 · section 3 · the Edges block gains the bullets mirroring TOOL-dLinkedLibrary-63, TOOL-dLinkedLibrary-64, promoted from the spec audit of units 37 to 53; nothing else moved.
- rev-3 · 2026-12-08 · section 1 · section 2 preconditions, S1 to S7 · section 3, Edges · section 4 ·
  section 5 · section 6 AC1 to AC6 · section 7 · section 10 · re-aligned to `507f1fa94` by the brief
  2026-12-08-prompt-TOOL-dLinkedLibrary-51-alignment-brief. R1: the preconditions are written out, each
  landed by unit 8 and CLOSED; divergences named: S2's block-scalar rule is built at the head by
  `read_block`, so AC2's red is staged; no `ci-census` plant exists and unit 8's S11 names none, so S6
  adds it; `pnpm publish`, `yarn npm publish` and `mvn deploy` already refuse by substring and leave S4;
  a jobless file yields no practice, not `refused: unreadable`; no leg runs the adopt self-test, unit 8's
  arm being OWED. R2: S1 restates the `scan_practices` path test rather than its index; S5 keeps
  `read_ci_jobs`'s return shape and scopes to GitHub files, the secret name lowercased; S6 names the
  plant's tree, its workflow-level grant job added; S7 and AC6 added for the docs row and the docstring.
  R3: every S-item cites unit 8's `CI_REFUSE_PATTERNS`, `scan_practices`'s `ci-job` class and the census
  section of `help/adopt.md` as landed. The cites are re-spelled by path and symbol, the section sign by
  name, and `tools/govkit/census.py` by its docstring; Files touched holds no generated output and no
  watched path; the leg line is re-derived by `--legs-for`. No new fork. No hand-off payload moves:
  units 63 and 64 read S2, S3, S4's table and S5 as named, S2 now held by unit 8's `read_block`.

## 10. Reuse audit

The seam extended is `TOOL-dLinkedLibrary-8`'s census in `tools/memory-tree/adopt_program.py`: its
`read_ci_jobs` reader, its `scan_practices` scan and its `CI_REFUSE_PATTERNS` table.
`tools/govkit/census.py`, by its module docstring, is the read-only census shape that unit keeps.
`python tools/codebase-map/reuse_lookup.py "refuse a workflow job that publishes or pushes"`, re-run at
`507f1fa94`, ranked `load_workflows` (`tools/roles/roles_lib.py`, the roles kit's workflow entries, not
CI files) and refusal classes, none a CI reader; `"normalise a shell command line before matching its
verb"` ranked no command reader. `tools/hooks/scratch-guard.js#buildGitShaped` folds git's options for
the hooks kit in JavaScript, which section 4 rejects as a cross-kit, cross-runtime import. So no existing
seam fits beyond the census being repaired.

Recall terms used: `python tools/memory-recall/query.py "how is a promoted spec-audit finding repaired by a unit placed after the unit it repairs" --terms "spec-audit promoted finding repairs order rescope add batch minors disjoint write set"`
