# TOOL-dLinkedLibrary-90 — the CI census reads every CI file through one decoder that drops a UTF-8 BOM and every line's CR, in every dialect

**Status:** CLOSED · rev-4 · 2026-12-14 · node d · Tier-2 · base 5fede642 · streams tooling · order 34 · advances TOOL-dLinkedLibrary-26

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md) | log | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-10-27-build-TOOL-dLinkedLibrary-87-promoted-fix-return.md](../build/2026-10-27-build-TOOL-dLinkedLibrary-87-promoted-fix-return.md) | research | TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-91 |
| [2026-10-27-build-TOOL-dLinkedLibrary-90-deviation-901.md](../build/2026-10-27-build-TOOL-dLinkedLibrary-90-deviation-901.md) | deviation | — |
| [2026-10-27-build-TOOL-dLinkedLibrary-90-deviation-902.md](../build/2026-10-27-build-TOOL-dLinkedLibrary-90-deviation-902.md) | deviation | — |
| [2026-12-14-build-TOOL-dLinkedLibrary-90-acceptance-ledger.md](../build/2026-12-14-build-TOOL-dLinkedLibrary-90-acceptance-ledger.md) | journal | — |
| [2026-12-16-build-TOOL-dLinkedLibrary-1-runlog-84129256.md](../build/2026-12-16-build-TOOL-dLinkedLibrary-1-runlog-84129256.md) | log | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-102 TOOL-dLinkedLibrary-105 TOOL-dLinkedLibrary-106 TOOL-dLinkedLibrary-107 TOOL-dLinkedLibrary-112 TOOL-dLinkedLibrary-113 TOOL-dLinkedLibrary-114 TOOL-dLinkedLibrary-115 TOOL-dLinkedLibrary-116 TOOL-dLinkedLibrary-117 |
| [2026-10-27-prompt-TOOL-dLinkedLibrary-87-promoted-fix-brief.md](../prompts/2026-10-27-prompt-TOOL-dLinkedLibrary-87-promoted-fix-brief.md) | research | TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-91 |
| [2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md](../prompts/2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-12-14-prompt-TOOL-dLinkedLibrary-90-1-prompt-writer.md](../prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-90-1-prompt-writer.md) | log | — |
| [2026-12-14-prompt-TOOL-dLinkedLibrary-90-2-spec-writer.md](../prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-90-2-spec-writer.md) | log | — |
| [2026-12-14-prompt-TOOL-dLinkedLibrary-90-build-brief.md](../prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-90-build-brief.md) | journal | — |
| [2026-12-14-prompt-TOOL-dLinkedLibrary-90-rev4-brief.md](../prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-90-rev4-brief.md) | journal | — |
| [2026-10-27-review-TOOL-dLinkedLibrary-87-spec-audit.md](../reviews/2026-10-27-review-TOOL-dLinkedLibrary-87-spec-audit.md) | spec-audit | TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-91 |
| [2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round1.md](../reviews/2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round1.md) | diff-review | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 TOOL-dLinkedLibrary-105 TOOL-dLinkedLibrary-106 TOOL-dLinkedLibrary-107 |
| [2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round2.md](../reviews/2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round2.md) | diff-review | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 TOOL-dLinkedLibrary-105 TOOL-dLinkedLibrary-106 TOOL-dLinkedLibrary-107 |

<!-- /gen:spec-records -->

## 1. Goal

The spec audit of units 81 to 86
(`memory/builds/dLinkedLibrary/reviews/2026-10-27-review-TOOL-dLinkedLibrary-81-spec-audit.md`) confirmed
finding **id 33 at HIGH**, report item **H4**. No other id shares the item.

The defect, re-read at the run head `684b91c40`: a leading U+FEFF survives the census's one decode, so a
BOM-led first line no longer matches its column-0 key. In GitLab the global refusals do not fire, and
both jobs under `before_script: [npm publish]`, `include:`, `default:` or `variables: *creds` grade
`importable`. A GitHub workflow opening `jobs:` prints no row at all. An Azure file opening `extends:` or a
credential `variables:` grades its job `importable`. The CR half is already held: no CR reaches the
reader in any dialect (§4 Evidence).

This unit drops one leading U+FEFF where the census splits a CI file into lines, ahead of every dialect's
reader, and plants one BOM-led CRLF file per dialect.

**Rows that stay to build at rev-4: S1, rewritten by §8 F2, and S3, its Azure plant rewritten by §8 F3.**
S2 is held by the built reader and carries no row; AC4 has no row. The unit does not retire.

## 2. Scope (IN)

Each row of rev-3, re-read at `684b91c40` by rev-4's probes (§4 Evidence). A row that does not stay is NOT
OBSERVED here and carries no criterion: its pass writes nothing for it, and the pass's acceptance ledger
copies its line.

| Row | Id | Verdict | Evidence |
|---|---|---|---|
| S1 | 33 | stays, rewritten by §8 F2 | The census reads a CI file once, by `tools/memory-tree/adopt_program.py#read_blob` through `tools/memory-tree/adopt_program.py#run_git`, which decodes git's stdout as `utf-8` with `errors="replace"` in text mode (`tools/memory-tree/adopt_program.py@01acb9d56a4c:150-151`). §4's probe read every BOM-led blob back opening with U+FEFF. No `ci_lines` is built, and the decode serves every git call, so S1 drops the BOM at the split instead. |
| S2 | 33 | held by the built reader | `tools/memory-tree/adopt_program.py#read_ci_jobs` is the one reader of all three dialects, splitting the text once (`tools/memory-tree/adopt_program.py@01acb9d56a4c:294`) before any dialect branch, and `tools/memory-tree/adopt_program.py#scan_practices` is its one census caller (`:572`). That split folds each CRLF and strips each line's tail, and §4's probe found no CR left in any dialect's blob text. So the CR strip of unit 86's S2 already happens once, ahead of every reader. AC4 has no row. |
| S3 | 33 | stays, Azure plant rewritten by §8 F3 | No case of `tools/memory-tree/adopt_program.py#FX_CI_STATES` or `tools/memory-tree/adopt_program.py#FX_CI_APPLIED_BLOCKS` plants a BOM or a CR: §4's grep finds none in any fixture text. All three plants are new. §4's probe reds the GitLab and GitHub plants at the head, and reads rev-3's Azure plant correctly, since Azure job heads match `- job:` at any column. |

- **S1** — Past the BOM. `tools/memory-tree/adopt_program.py#read_ci_jobs` splits its text past one
  leading U+FEFF at `tools/memory-tree/adopt_program.py@01acb9d56a4c:294`, by the idiom
  `tools/lib/extract_code.py@021d3ef531a2:2288` already writes. Every dialect branch, and every
  in-process fixture text, reads the lines that split returns. `tools/memory-tree/adopt_program.py#run_git`
  and `tools/memory-tree/adopt_program.py#read_blob` are unchanged. Observed by AC1 to AC3.
- **S3** — The plants. Three cases of `adopt_program.py --fixture --plant ci-census`, each a
  whole-file scratch tree of its own, joined into `tools/memory-tree/adopt_program.py#check_ci_census_plant`'s
  `trees` as `FX_CI_APPLIED_BLOCKS` is: path, whole file, and the `State` each job reads. Each file opens
  with U+FEFF, which `tools/memory-tree/adopt_program.py#write_fixture` commits as the bytes `EF BB BF`,
  and ends every line with CR LF.
  - A `.gitlab-ci.yml` whose first line is `before_script: [npm publish]`, over two plain jobs, `test`
    running `npm test` and `lint` running `npm run lint`.
  - An `azure-pipelines.yml` whose first line is `extends:`, its block `template: base.yml`, then `jobs:`
    holding one job `test` whose step is `- script: npm test`.
  - A GitHub workflow `.github/workflows/release.yml` whose first line is `jobs:`, holding a job
    `release` whose step is `- run: npm publish` and a job `test` whose step is `- run: npm test`, each
    job carrying `permissions:` with `contents: read`.

  Observed by AC1 to AC3.

## 3. Non-goals (OUT)

- UTF-16 or other non-UTF-8 CI files: GitLab, GitHub and Azure read their pipeline files as UTF-8, and §5
  states what the existing replacement decode does with stray bytes.
- What a refusal reads: units 63, 71, 72, 77, 78, 79 and 84 are unchanged; this unit changes only the
  first line they receive.
- The CR fold: held at the head (S2), and §7 states that the plants do not check it.
- Other blobs `tools/memory-tree/adopt_program.py#read_blob` serves, a `pyproject.toml` among them: this
  unit reads CI files.

### Edges

- **consumes-from** `TOOL-dLinkedLibrary-86` — S2's per-line CR strip, held at its rev-4 by the built reader and built as no 86 row, which this unit's S2 reads as held; and §8 F2's CRLF plant half, which S3's CRLF plants carry (id 33)
- **consumes-from** `TOOL-dLinkedLibrary-84` — S3's global `before_script:` reading, built, which S3's BOM-led GitLab plant grades through (id 33)
- **hands-off** `TOOL-dLinkedLibrary-92` — S3's BOM-led CRLF plants, which unit 92 commits as raw bytes and proves kept before AC1 to AC3 grade them (id 7)
- **hands-off** `TOOL-dLinkedLibrary-93` — S1's BOM drop at the one split in `tools/memory-tree/adopt_program.py#read_ci_jobs`, which unit 93 gives a stated LF-only split and a refusal for every other line break; at rev-4 no `ci_lines` is built and S2 carries no row (id 21)
- **hands-off** `TOOL-dLinkedLibrary-96` — S1, S3, §7 and §10, which unit 96's S5 to S9 widen, plant and seam, and the map re-render, by S12; at rev-4 no `ci_lines` or `utf-8-sig` decode is built, and S2 and AC4 carry no row (ids 4, 18, 28, 8, 14, 11)
- **hands-off** `TOOL-dLinkedLibrary-102` — AC2's BOM-led CRLF Azure tree, which unit 102's S11 turns red and leaves green through two scratch copies; at rev-4 that tree opens with `extends:` and holds no `- bash: |` block, and no `ci_lines` strips its CR (id 15)

## 4. Design

### Evidence

Rev-4's probes ran on 2026-12-14 at `684b91c40`, loading `tools/memory-tree/adopt_program.py` (blob
`01acb9d56a4c`) under `python -I` by its path. Each tree was committed with `core.autocrlf` false to a
scratch repository three ways, LF, CRLF and BOM-led CRLF, and read through
`tools/memory-tree/adopt_program.py#scan_practices` at the commit, so every byte passed through
`tools/memory-tree/adopt_program.py#read_blob`.

| Tree, first line | LF and CRLF | BOM-led CRLF |
|---|---|---|
| GitLab `before_script: [npm publish]`, jobs `test`, `lint` | both `refused: npm publish` | both `importable` |
| GitLab `before_script:` block holding `- npm publish` | both `refused: npm publish` | both `importable` |
| GitLab `include:` | `refused: opaque step include` | `importable` |
| GitLab `default:` holding `before_script:` | `refused: npm publish` | `importable` |
| GitLab `variables: *creds` | `refused: opaque step alias variables:` | `importable` |
| Azure `jobs:`, jobs `publish` and `test` | `refused: npm publish`, `importable` | the same |
| Azure `extends:` with `template: base.yml`, job `test` | `refused: opaque step extends base.yml` | `importable` |
| Azure `variables:` holding `- group: release-creds` | `test` refused `unreadable credentials group release-creds` | `test` `importable` |
| GitHub `jobs:`, jobs `release` and `test` | `refused: npm publish`, `importable` | no row |
| GitHub `on: push`, then `jobs:` | `refused: npm publish`, `importable` | the same |
| GitHub `permissions: write-all` | `refused: write-all` | refused with the no-permissions reason |

- In every row the blob text held no CR, and each BOM-led text opened with U+FEFF. Git's stdout is read in
  text mode, which folds each CRLF and lone CR before the split's own fold
  (`tools/memory-tree/adopt_program.py@01acb9d56a4c:150-151`, `:294`).
- The Azure reader finds job heads with `^\s*- (job|deployment):` at any column, and reads `extends:` and
  `variables:` at column 0 only (`tools/memory-tree/adopt_program.py@01acb9d56a4c:424-434`). That is why
  rev-3's `jobs:` plant reads correctly at the head and its `extends:` plant reds.
- `git grep -n` for a CR escape and for `ufeff` over `tools/memory-tree/adopt_program.py` finds the CR
  only in reader-side folds, `:294` among them, and no U+FEFF anywhere: no fixture text plants either.
- Unit 84 is CLOSED. Its top-level `before_script:` joins every GitLab job through the job-wide loop
  over `tools/memory-tree/adopt_program.py#GITLAB_JOB_WIDE_KEYS`
  (`tools/memory-tree/adopt_program.py@01acb9d56a4c:452`), matched at column 0. The LF and CRLF
  GitLab rows above grade through it, so S3's GitLab plant does once S1 drops the BOM.
- Unit 86 is CLOSED at rev-4, merged at `efa81e2af`. Its §2 holds S2 by the built reader and its §8 F2
  builds none of S2's or AC2's CRLF plants, leaving the plant to this unit.

### Rollout

Order 34. Units 84 and 86 are CLOSED, so nothing this unit reads is unbuilt.

### Files touched (estimate)

- `tools/memory-tree/adopt_program.py`: S1, the split in `tools/memory-tree/adopt_program.py#read_ci_jobs`, and
  S3, three `ci-census` plant trees

### Alternatives rejected

- **Stripping U+FEFF in each dialect branch.** Three copies of one rule; the split sits ahead of every
  branch, so one drop closes the class.
- **A `ci_lines` decoder reading `utf-8-sig` bytes.** §8 F2: the census holds the blob as text only, so
  it needs a second bytes reader for one leading character.
- **Dropping the BOM in `tools/memory-tree/adopt_program.py#read_blob`.** It serves every blob the census
  reads, and changing what a `pyproject.toml` read returns is outside this finding.
- **Strict decoding that refuses a file which is not valid UTF-8.** A stray byte would raise inside the
  census; replacement keeps every ASCII key byte, so each key and refusal pattern still matches.

## 5. Production-readiness checklist

- security — closes the import of jobs from a BOM-led CI file whose first line carries a key that
  refuses; deny by default holds on Windows-saved files.
- perf / scale — one prefix check per CI file.
- error / empty / loading states — an empty file reads as before; a stray non-UTF-8 byte becomes U+FFFD
  and the key bytes around it still match.
- observability — unchanged: each refusal names its reason as before.
- risks — a UTF-16 file decodes to text matching no key and prints no row; no forge reads such a file.
- testing — S3's plants under `adopt_program.py --fixture --plant ci-census`.
- migration — none: a census re-run at a new SHA re-reads.
- user docs — none under `help/`: no refusal or reason changes.

## 6. Acceptance criteria

- **AC1** — When `python adopt_program.py --fixture --plant ci-census` runs `adopt census` over S3's
  BOM-led CRLF `.gitlab-ci.yml`, both plain jobs, `test` and `lint`, read `refused: npm publish`.
  Red when: the BOM is kept, the first line's `before_script:` reaches no job, and both read `importable`.
- **AC2** — When the same plant runs over S3's BOM-led CRLF `azure-pipelines.yml`, its one job `test`
  reads `refused: opaque step extends base.yml`.
  Red when: the BOM hides `extends:` and `test` reads `importable`.
- **AC3** — When the same plant runs over S3's BOM-led CRLF GitHub workflow, it prints a row for each of
  its two jobs, `release` reading `refused: npm publish` and `test` reading `importable`.
  Red when: the BOM hides `jobs:` and no row prints.

## 7. Gates

`memory hygiene` · `spec tokens (a spec's own names resolve)`

New arm: tools/memory-tree/adopt_program.py · covers AC1 AC2 AC3 · the `ci-census` plant's three BOM-led CRLF trees, one per dialect, the failing case staged by the head's split, which keeps the leading U+FEFF · none

What the arm does not check: the CR fold. Git's text-mode stdout folds each CR before the split does,
so a split that lost its own fold stays green. Nor does it check a U+FEFF anywhere but a file's first
character, or a UTF-16 file.

## 8. Open questions

- **F1 — Which binding line does a unit the spec audit promoted carry?** Options: (a) `**Derived:**`
  naming `PLAY-dClosedLoop-2`; (b) a `part k/n` carry of the repaired unit's clause. (b) splits a clause
  unit 8 carries whole; veto 1 discards it. RESOLVED (agent, 2026-10-27, delegated): (a), rung 3, the
  precedent `TOOL-dTotalRecall-40` set for this chain. widens: none · relaxes: none
- **F2 — Where does S1 drop the BOM?** Options: (a) remove one leading U+FEFF in
  `tools/memory-tree/adopt_program.py#read_ci_jobs` before its one split; (b) rev-3's `ci_lines`, a new
  function decoding a CI blob's bytes as `utf-8-sig`. The census holds a blob only as the text
  `tools/memory-tree/adopt_program.py#run_git` decodes, so (b) also builds a bytes blob reader, a layer
  this unit uses for one leading character, and the CR strip it would move is already held (§2 S2). The
  charter's yagni rule vetoes (b). The units consuming `ci_lines`, 93, 96 and 102, re-read their seam at
  their own revisions.
  RESOLVED (agent, 2026-12-14, delegated): (a), the one surviving option.
  options: (a) · pick: (a) · admitted-by: principle.p18 · widens: none · relaxes: none
- **F3 — What does the Azure plant open with?** Rev-3's `jobs:` first line reads correctly at the head
  (§4 Evidence), so it would never red. Options: (a) `extends:` with `template: base.yml` over one job
  `test`, red through the file-wide refusal; (b) a pipeline-level `variables:` holding
  `- group: release-creds` over a job `test`, red through the applied-credential reading; (c) keep
  `jobs:`. (c) is a plant never seen red, which the charter's gate rule vetoes. (a) and (b) both red at
  the head; (a) is one key and one job, and refuses through the same file-wide path as GitLab's
  `include:`.
  RESOLVED (agent, 2026-12-14, delegated): (a).
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18 · widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-27 · initial draft, promoted from the spec audit of units 81 to 86, id 33 (HIGH, item
  H4).
- rev-2 · 2026-10-27 · §3 · the hands-off edges to units 92, 93 and 96, the mirrors of the
  consumes-from edges their specs declare, promoted from the spec audit of units 87 to 91;
  no scope or criterion moved.
- rev-3 · 2026-10-27 · §3 · the hands-off edge to unit 102, the mirror of the
  consumes-from edge its spec declares, promoted from the spec audit of units 92 to 96;
  no scope or criterion moved.
- rev-4 · 2026-12-14 · §1, §2 S1 to S3, §3 and its Edges, §4, §5, §6 AC1 to AC3 rewritten and AC4
  dropped, §7, §8 F2 and F3 added and resolved, §10 · re-read at `684b91c40` by the brief
  2026-12-14-prompt-TOOL-dLinkedLibrary-90-rev4-brief. R1: the census decodes a CI file once, in
  `run_git`, and splits it once, in `read_ci_jobs`; no CR survives, and a leading U+FEFF does, in every
  dialect. S1 is rewritten as a BOM drop at that split (F2), and S2 is held. R2: unit 84's global
  `before_script:` reading is built, and S3's GitLab plant grades through it once the BOM is dropped.
  R3: no case of `FX_CI_STATES` or `FX_CI_APPLIED_BLOCKS` plants a BOM or a CR, so all three plants are
  new; the Azure plant now opens `extends:` (F3), and the GitHub jobs carry `permissions:`. R4: the
  hands-off to unit 92 still reads true; those to units 93, 96 and 102 named `ci_lines`, S2, AC4 or the
  `- bash: |` Azure tree, and are re-worded, so their mirrors moved. Rows that stay to build: S1 and
  S3, observed by AC1 to AC3; the unit does not retire.

## 10. Reuse audit

The seam extended is the one split in `tools/memory-tree/adopt_program.py#read_ci_jobs`, which every
dialect's branch reads, and the `ci-census` plant's whole-file trees in
`tools/memory-tree/adopt_program.py#check_ci_census_plant`. The BOM drop is the idiom
`tools/lib/extract_code.py@021d3ef531a2:2288` writes, one call, so no helper is extracted. No shared
function in `tools/lib` or `tools/memory-tree/tree_lib.py` returns a text without its BOM:
`tools/memory-tree/tree_lib.py#read_text` decodes plain `utf-8` and reads a worktree path, not a blob at a
SHA. No existing seam fits beyond the census being extended.

Recall terms used: `git grep -n "ufeff\|utf-8-sig\|removeprefix" -- tools`, and
`python tools/memory-recall/query.py "where does the census drop a byte order mark before reading a ci file's lines" --terms "census ci-job bom ufeff removeprefix read_ci_jobs read_blob crlf split dialect"`, which raised in `tools/playbook/instruction_units.py` at the head and returned no ranking.
