# TOOL-dLinkedLibrary-93 — the CI decoder splits on LF alone and refuses every job of a file holding any other line break

**Status:** CLOSED · rev-3 · 2026-12-14 · node d · Tier-2 · base 5fede642 · streams tooling · order 35 · advances TOOL-dLinkedLibrary-26

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md) | log | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-10-27-build-TOOL-dLinkedLibrary-93-deviation-931.md](../build/2026-10-27-build-TOOL-dLinkedLibrary-93-deviation-931.md) | deviation | — |
| [2026-12-14-build-TOOL-dLinkedLibrary-93-acceptance-ledger.md](../build/2026-12-14-build-TOOL-dLinkedLibrary-93-acceptance-ledger.md) | journal | — |
| [2026-12-16-build-TOOL-dLinkedLibrary-1-runlog-84129256.md](../build/2026-12-16-build-TOOL-dLinkedLibrary-1-runlog-84129256.md) | log | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-102 TOOL-dLinkedLibrary-105 TOOL-dLinkedLibrary-106 TOOL-dLinkedLibrary-107 TOOL-dLinkedLibrary-112 TOOL-dLinkedLibrary-113 TOOL-dLinkedLibrary-114 TOOL-dLinkedLibrary-115 TOOL-dLinkedLibrary-116 TOOL-dLinkedLibrary-117 |
| [2026-12-14-prompt-TOOL-dLinkedLibrary-93-1-prompt-writer.md](../prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-93-1-prompt-writer.md) | log | — |
| [2026-12-14-prompt-TOOL-dLinkedLibrary-93-2-spec-writer.md](../prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-93-2-spec-writer.md) | log | — |
| [2026-12-14-prompt-TOOL-dLinkedLibrary-93-build-brief.md](../prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-93-build-brief.md) | journal | — |
| [2026-12-14-prompt-TOOL-dLinkedLibrary-93-rev3-brief.md](../prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-93-rev3-brief.md) | journal | — |
| [2026-10-27-review-TOOL-dLinkedLibrary-92-spec-audit.md](../reviews/2026-10-27-review-TOOL-dLinkedLibrary-92-spec-audit.md) | spec-audit | TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 |
| [2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round1.md](../reviews/2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round1.md) | diff-review | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 TOOL-dLinkedLibrary-105 TOOL-dLinkedLibrary-106 TOOL-dLinkedLibrary-107 |
| [2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round2.md](../reviews/2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round2.md) | diff-review | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 TOOL-dLinkedLibrary-105 TOOL-dLinkedLibrary-106 TOOL-dLinkedLibrary-107 |

<!-- /gen:spec-records -->

## 1. Goal

The spec audit of units 87 to 91
(`memory/builds/dLinkedLibrary/reviews/2026-10-27-review-TOOL-dLinkedLibrary-87-spec-audit.md`) confirmed
finding **id 21 at HIGH**, report item **H2**. No other id shares the item.

The defect, re-read at the run head `9e18a4576`: the census reads a CI file as the text
`tools/memory-tree/adopt_program.py#run_git` decodes, and `tools/memory-tree/adopt_program.py#read_ci_jobs`
splits that text on LF alone. Git's stdout is read in text mode, so every CR LF and every lone CR
reaches the split as LF, which is how every YAML parser reads both. U+0085, U+2028 and U+2029 reach it
unchanged. YAML 1.1, whose break set GitLab's libyaml uses, reads each as a line break, and YAML 1.2
reads none. So a top-level key after one of the three sits inside the line before it, and the jobs
grade `importable` in all three dialects (§4 Evidence).

This unit makes the census deny by default on those three: a file holding any of them refuses every
job it holds, the reason naming the first one. It repairs `TOOL-dLinkedLibrary-90`, CLOSED at
`cbd49d6ae`, which built no `ci_lines` and left the split as it stood.

**Rows that stay to build at rev-3: S1, rewritten by §8 F2, S2, S3 and S5, each rewritten.** S4 is held
by the built plants and carries no row; AC3 and AC4 have no row. The unit does not retire.

## 2. Scope (IN)

Each row of rev-2, re-read at `9e18a4576` by rev-3's probe (§4 Evidence). A row that does not stay is
NOT OBSERVED here and carries no criterion: its pass writes nothing for it, and the pass's acceptance
ledger copies its line.

| Row | Id | Verdict | Evidence |
|---|---|---|---|
| S1 | 21 | stays, rewritten by §8 F2 | No `ci_lines` is built. The one split is in `tools/memory-tree/adopt_program.py#read_ci_jobs` (`tools/memory-tree/adopt_program.py@1d5229dc2f6f:297`), after the text-mode decode (`:150-151`) has folded each CR. §4's probe reads a lone CR as a break and each of U+0085, U+2028 and U+2029 as none. |
| S2 | 21 | stays, rewritten | 71 S2's function is built as `tools/memory-tree/adopt_program.py#derive_ci_file_refusal`, and every file-wide return of `tools/memory-tree/adopt_program.py#read_ci_jobs` calls it (`tools/memory-tree/adopt_program.py@1d5229dc2f6f:544-549`). No return refuses a line break. |
| S3 | 21 | stays, rewritten | No case of `tools/memory-tree/adopt_program.py#FX_CI_STATES`, `tools/memory-tree/adopt_program.py#FX_CI_APPLIED_BLOCKS` or `tools/memory-tree/adopt_program.py#FX_CI_BOM_TREES` holds U+0085, U+2028, U+2029 or a lone CR, literal or escaped (§4 Evidence), so every plant is new. Rev-2's lone-CR plants read correctly at the head (§8 F2) and are not built. |
| S4 | 21 | held by the built plants | `tools/memory-tree/adopt_program.py#FX_CI_BOM_TREES` holds 90 S3's three BOM-led CRLF trees, graded by 90 AC1 to AC3 in `tools/memory-tree/adopt_program.py#check_ci_census_plant`, so a CR LF misread as a break already reds them. S1's scan reads no CR. AC3 has no row. |
| S5 | 21 | stays, rewritten | `help/adopt.md` names no line break today: §4's grep for `line break` over it prints nothing. |

- **S1** — The scan. `tools/memory-tree/adopt_program.py#read_ci_jobs` finds, in the text it receives
  and before its split, the first U+0085, U+2028 or U+2029 in file order, or none. The scan reads the
  text and not the split lines, since the split's whitespace trim leaves none of the three at a line's
  end. It is inline in the function, which adds no function, and its docstring gains one sentence naming
  it. The split, its BOM handling and `tools/memory-tree/adopt_program.py#run_git` are unchanged.
  Observed by AC1 and AC2.
- **S2** — The refusal. Where S1 finds a break, `tools/memory-tree/adopt_program.py#read_ci_jobs` returns
  `tools/memory-tree/adopt_program.py#derive_ci_file_refusal` over every job its dialect reader finds,
  each reading `unreadable line break U+<hex>`, the hex being the four upper-case digits of the break S1
  found. That return comes before the `include:`, `extends:` and job-wide returns, since a hidden key
  leaves every other file-wide reading unknown, and before any per-job reading. One return serves all
  three dialects. Observed by AC1 and AC2.
- **S3** — The plants, five whole-file cases of `adopt_program.py --fixture --plant ci-census`, each a
  scratch tree of its own, joined into `tools/memory-tree/adopt_program.py#check_ci_census_plant`'s
  `trees` as `tools/memory-tree/adopt_program.py#FX_CI_BOM_TREES` is: path, whole file, and the `State`
  each job reads. Each file is LF-ended except for its one planted character.
  - Three `.gitlab-ci.yml` files, each holding a job `test` whose line `  script: [npm test]` is
    followed by the planted character and then `include: remote.yml`, and a job `lint` whose step is
    `script: [npm run lint]`: the character is U+0085 in the first, U+2028 in the second and U+2029 in
    the third.
  - A GitHub workflow `.github/workflows/ci.yml` opening `on: push`, holding one job `test` carrying
    `permissions:` with `contents: read` and the step `- run: npm test`, followed by U+0085 and then
    `permissions: write-all`.
  - An `azure-pipelines.yml` whose first line `trigger: none` is followed by U+0085 and then `extends:`,
    its block `template: base.yml`, then `jobs:` holding one job `test` whose step is
    `- script: npm test`.

  Observed by AC1 and AC2.
- **S5** — The page. `help/adopt.md`'s census section carries the sentence "A CI file holding U+0085,
  U+2028 or U+2029 refuses every job in the file as `refused: unreadable line break U+<hex>`, because
  YAML 1.1 reads each as a line break and YAML 1.2 does not, so the census cannot know the file's
  lines." Observed by AC5.

## 3. Non-goals (OUT)

- Reading the file the way one forge's parser does: the census stays a text reader, as 63 §3 keeps it,
  and refuses what YAML versions disagree on.
- A lone CR: git's text-mode read folds it to LF, which is how both YAML versions read it (§8 F2).
- U+000B, U+000C and other characters neither YAML version reads as a break: neither admits them as
  printable, so a forge's parser rejects the file and runs none of its jobs.
- A row for a file whose reader finds no job: unit 102's S5 asks for one, and this revision keeps none.
- A bug-class checklist entry that every security text reader names its line-break set: the report's
  left-shift, a separate record this unit does not write.

### Edges

- **consumes-from** `TOOL-dLinkedLibrary-90` — S1's BOM drop at the one split in `tools/memory-tree/adopt_program.py#read_ci_jobs`, built at `cbd49d6ae`, ahead of which S1 scans; 90's S2 is held by the built reader, and no `ci_lines` or second read path was built (id 21)
- **consumes-from** `TOOL-dLinkedLibrary-71` — S2's one file-wide refusal function, built as `tools/memory-tree/adopt_program.py#derive_ci_file_refusal`, which S2 calls with the `unreadable line break` reason (id 21)
- **hands-off** `TOOL-dLinkedLibrary-96` — S2's call to `tools/memory-tree/adopt_program.py#derive_ci_file_refusal`, which unit 96's S4 lists among the call sites 91 AC17 prints; at 91's rev-4 S17 and AC17 carry no row, so that listing has no subject (id 21)
- **hands-off** `TOOL-dLinkedLibrary-102` — S1 to S3 and §5, which unit 102's S4 to S7 plant, order and record, §4's cites, by its S20, and the naming leg, by its S21; at rev-3 no `ci_lines` is built, no plant holds a lone CR, AC3 and AC4 carry no row, S2's return comes before every other file-wide return, and the pass adds no function (ids 4, 26, 19, 12, 8, 20)

## 4. Design

### Evidence

Rev-3's probe ran on 2026-12-14 at `9e18a4576`, loading `tools/memory-tree/adopt_program.py` (blob
`1d5229dc2f6f`) under `python -I` by its path. Each tree was committed with `core.autocrlf` false to a
scratch repository once per break and read through
`tools/memory-tree/adopt_program.py#scan_practices` at the commit, so every byte passed through
`tools/memory-tree/adopt_program.py#read_blob`. In every case `git cat-file` showed the planted bytes
kept in the blob, and no CR reached the text (DERIVED, this probe).

| Tree | LF, lone CR, CR LF | U+0085, U+2028, U+2029, U+000C, U+000B |
|---|---|---|
| GitLab `test` with `include: remote.yml` after its step, then `lint` | both `refused: opaque step include remote.yml` | both `importable` |
| GitHub `test` with `permissions: write-all` after its step | `refused: write-all` | `importable` |
| Azure `trigger: none`, then `extends:` with `template: base.yml`, job `test` | `refused: opaque step extends base.yml` | `importable` |

- `tools/memory-tree/adopt_program.py#run_git` reads git's stdout with `text=True`
  (`tools/memory-tree/adopt_program.py@1d5229dc2f6f:150-151`), and Python's text-mode read turns each
  CR LF and each lone CR into LF. The split at `tools/memory-tree/adopt_program.py@1d5229dc2f6f:297`
  then splits on LF alone.
- A Python scan of the blob for U+0085, U+2028 and U+2029, literal or as an escape, and for a CR escape
  not followed by an LF escape, found none in `tools/memory-tree/adopt_program.py` (DERIVED, this
  revision's probe): no fixture text plants one.
- `git grep -n 'line break' -- help/adopt.md` prints nothing at `9e18a4576` (DERIVED).
- Unit 71 is CLOSED at rev-6. Its S2 is `tools/memory-tree/adopt_program.py#derive_ci_file_refusal`,
  pairing every job with the caller's reason.
- 90 S1 decodes with `errors="replace"`, so a stray single byte `85` reads U+FFFD, not U+0085; only an
  encoded NEL is a break here.

### A GitLab file under S1 and S2

```text
test:
  script: [npm test]<U+0085>include: remote.yml     # refused: unreadable line break U+0085
lint:
  script: [npm run lint]                             # refused: unreadable line break U+0085
```

At the head the `include:` sits inside `test`'s line and both jobs read `importable`. A reader splitting
on U+0085 would read both as `refused: opaque step include remote.yml`, the reading of a YAML 1.1 parser
a YAML 1.2 forge does not share. S2's reason tells this unit's rule from both.

### Rollout

Order 35, after `TOOL-dLinkedLibrary-90`, CLOSED, beside `TOOL-dLinkedLibrary-91` and
`TOOL-dLinkedLibrary-92`. All three write `tools/memory-tree/adopt_program.py`, so
`doc.build-method#m6-passes-commits-parallelism` sequences the passes. The pass adds no function, so the
generated map is not re-rendered.

### Files touched (estimate)

- `tools/memory-tree/adopt_program.py`: S1 and S2 in `tools/memory-tree/adopt_program.py#read_ci_jobs`,
  and S3's five plant trees
- `help/adopt.md`: S5

### Alternatives rejected

- **Splitting on every YAML 1.1 break.** A YAML 1.1 parser would agree and a YAML 1.2 one would not,
  so a file reads one way here and another at a forge; the refusal holds for both.
- **Refusing only the job whose line holds the break.** A break can make a column-0 key out of a job
  line, so the file's job set itself is unknown; S2 refuses all of it, as 71 S2 does for `include:`.
- **Scanning the split lines.** Each line's `rstrip` has already removed a break at its end, so the scan
  reads the text.

## 5. Production-readiness checklist

- security — closes the import of jobs from a CI file whose line structure YAML versions read
  differently; deny by default.
- perf / scale — one scan of the decoded text per file.
- error / empty / loading states — an empty file holds no break; a stray byte reads U+FFFD and is no
  break.
- observability — each refusal names the break's code point.
- risks — a file holding one of the three in a comment or a quoted value refuses every job, by design:
  the census cannot know which YAML version reads it.
- testing — S3's plants under `adopt_program.py --fixture --plant ci-census`.
- migration — none: a census re-run at a new SHA re-reads.
- user docs — `help/adopt.md`, S5.

## 6. Acceptance criteria

- **AC1** — When `python adopt_program.py --fixture --plant ci-census` runs `adopt census`, both jobs of
  each of S3's three `.gitlab-ci.yml` trees read `refused: unreadable line break` with, in turn,
  `U+0085`, `U+2028` and `U+2029`.
  Red when: the break is not scanned and both jobs read `importable`, as at the head, or it is split on
  and they read `refused: opaque step include remote.yml`.
- **AC2** — When the same plant runs, the job `test` of S3's GitHub workflow and of its
  `azure-pipelines.yml` each reads `refused: unreadable line break U+0085`.
  Red when: the refusal misses a dialect and the job reads `importable`, as at the head.
- **AC5** — When `grep -n 'unreadable line break'` runs over the help page `adopt.md` (its path in
  Files touched) at this tip, it prints S5's sentence, and over the page at this pass's start, read with
  `git show`, it prints nothing.
  Red when: the refusal ships with no line on the page.

## 7. Gates

`adopt program selftest` · `memory hygiene` · `spec tokens (a spec's own names resolve)`

New arm: tools/memory-tree/adopt_program.py · covers AC1 AC2 · the `ci-census` plant's three GitLab break trees and its GitHub and Azure U+0085 trees, the failing case staged by the head's reader, which holds no scan · none

What the arm does not check: the lone-CR fold. Git's text-mode stdout folds each CR before the split,
so no plant here sees a read that lost it. Nor does it check U+2028 or U+2029 outside GitLab, or a break
in a file whose reader finds no job.

## 8. Open questions

- **F1 — Which binding line does a unit the spec audit promoted carry?** Options: (a) `**Derived:**`
  naming `PLAY-dClosedLoop-2`; (b) a `part k/n` carry of the repaired unit's clause. (b) splits a clause
  unit 8 carries whole; veto 1 discards it. RESOLVED (agent, 2026-10-27, delegated): (a), rung 3, the
  precedent `TOOL-dTotalRecall-40` set for this chain. widens: none · relaxes: none
- **F2 — Does the census refuse a lone CR?** Options: (a) no: git's text-mode read already folds it to
  LF, which both YAML versions read as a break, so the census reads the file as every forge does (§4
  Evidence); (b) yes, as rev-2's S1 had it. After the fold a lone CR is the same character as LF, so (b)
  needs a second, bytes reader of the blob, the layer 90's §8 F2 declined for one leading character, and
  it would refuse files every parser reads alike. The charter's yagni rule vetoes (b). Units 96 and 102,
  which plant or count lone CRs against rev-2, re-read this unit at their own revisions.
  RESOLVED (agent, 2026-12-14, delegated): (a), the one surviving option.
  options: (a) · pick: (a) · admitted-by: principle.p18 · widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-27 · initial draft, promoted from the spec audit of units 87 to 91, id 21 (HIGH, item
  H2), on the skeptic's corrected fix.
- rev-2 · 2026-10-27 · §3 · the hands-off edge to unit 102, the mirror of the
  consumes-from edge its spec declares, promoted from the spec audit of units 92 to 96;
  no scope or criterion moved.
- rev-3 · 2026-12-14 · §1, §2 S1 to S5, §3 and its Edges, §4, §5, §6 AC1, AC2 and AC5 rewritten and AC3
  and AC4 given no row, §7, §8 F2 added and resolved, §10 · re-read at `9e18a4576` by the brief
  2026-12-14-prompt-TOOL-dLinkedLibrary-93-rev3-brief. R1: unit 90 built no `ci_lines`; git's text-mode
  read folds every CR before the one LF split, and U+0085, U+2028, U+2029, U+000C and U+000B each hide a
  top-level key in every dialect. S1 scans for the three YAML 1.1 breaks only (F2), S2 refuses through
  71's function, and S4 is held. R2: 71 S2's function is `derive_ci_file_refusal`, and S2's return comes
  first among its callers. R3: no case of `FX_CI_STATES`, `FX_CI_APPLIED_BLOCKS` or `FX_CI_BOM_TREES`
  plants one of the three, so S3's five plants are new; `FX_CI_BOM_TREES` holds S4's CRLF observation,
  and rev-2's lone-CR plants are not built. R4: the consumes-from edges to units 90 and 71 still read
  true, re-cited to what was built; the hands-off edges to units 96 and 102 named 91 AC17, `ci_lines`,
  lone-CR plants or AC3, and are re-worded, so their mirrors moved. Rows that stay to build: S1, S2, S3
  and S5, observed by AC1, AC2 and AC5; the unit does not retire.

## 10. Reuse audit

The seam extended is the one split in `tools/memory-tree/adopt_program.py#read_ci_jobs`, which every
dialect's branch reads, with `tools/memory-tree/adopt_program.py#derive_ci_file_refusal` reused for the
refusal and the `ci-census` plant's whole-file trees in
`tools/memory-tree/adopt_program.py#check_ci_census_plant` extended. The scan is one expression, so no
helper is extracted. No function under `tools/` scans a text for a line break outside LF: the only hits
are comments, `tools/memory-tree/id_grammar.py@d5560e1d4a30:664-665` noting that `splitlines` also
breaks on U+2028, and the `extract_code.py` copies' whitespace note. No existing seam fits beyond the
reader being extended.

Recall terms used: `git grep -n -i "u+0085\|line separator\|x85\|2028" -- tools`, and
`python tools/memory-recall/query.py "which line breaks does the census refuse in a ci file" --terms "census read_ci_jobs line break nel u+0085 u+2028 derive_ci_file_refusal"`,
which raised in `tools/playbook/tag_index.py` at the head and returned no ranking. Rev-2's
`tools/codebase-map/reuse_lookup.py` is not in the tree at the head.
