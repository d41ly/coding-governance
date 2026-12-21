# TOOL-dLinkedLibrary-94 — the CI census reads an Azure `variables:` value written on the line after its key

**Status:** CLOSED · rev-3 · 2026-12-14 · node d · Tier-2 · base 5fede642 · streams tooling · order 34 · advances TOOL-dLinkedLibrary-26

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md) | log | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-10-27-build-TOOL-dLinkedLibrary-94-deviation-941.md](../build/2026-10-27-build-TOOL-dLinkedLibrary-94-deviation-941.md) | deviation | — |
| [2026-12-14-build-TOOL-dLinkedLibrary-94-acceptance-ledger.md](../build/2026-12-14-build-TOOL-dLinkedLibrary-94-acceptance-ledger.md) | journal | — |
| [2026-12-16-build-TOOL-dLinkedLibrary-1-runlog-84129256.md](../build/2026-12-16-build-TOOL-dLinkedLibrary-1-runlog-84129256.md) | log | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-102 TOOL-dLinkedLibrary-105 TOOL-dLinkedLibrary-106 TOOL-dLinkedLibrary-107 TOOL-dLinkedLibrary-112 TOOL-dLinkedLibrary-113 TOOL-dLinkedLibrary-114 TOOL-dLinkedLibrary-115 TOOL-dLinkedLibrary-116 TOOL-dLinkedLibrary-117 |
| [2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md](../prompts/2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-12-14-prompt-TOOL-dLinkedLibrary-94-1-prompt-writer.md](../prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-94-1-prompt-writer.md) | log | — |
| [2026-12-14-prompt-TOOL-dLinkedLibrary-94-2-spec-writer.md](../prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-94-2-spec-writer.md) | log | — |
| [2026-12-14-prompt-TOOL-dLinkedLibrary-94-build-brief.md](../prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-94-build-brief.md) | journal | — |
| [2026-12-14-prompt-TOOL-dLinkedLibrary-94-rev3-brief.md](../prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-94-rev3-brief.md) | journal | — |
| [2026-10-27-review-TOOL-dLinkedLibrary-92-spec-audit.md](../reviews/2026-10-27-review-TOOL-dLinkedLibrary-92-spec-audit.md) | spec-audit | TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 |
| [2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round1.md](../reviews/2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round1.md) | diff-review | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 TOOL-dLinkedLibrary-105 TOOL-dLinkedLibrary-106 TOOL-dLinkedLibrary-107 |
| [2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round2.md](../reviews/2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round2.md) | diff-review | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 TOOL-dLinkedLibrary-105 TOOL-dLinkedLibrary-106 TOOL-dLinkedLibrary-107 |

<!-- /gen:spec-records -->

## 1. Goal

The spec audit of units 87 to 91
(`memory/builds/dLinkedLibrary/reviews/2026-10-27-review-TOOL-dLinkedLibrary-87-spec-audit.md`) confirmed
finding **id 22 at HIGH**, report item **H3**. No other id shares the item.

The defect, re-read at the run head `15feb28c4`: YAML lets a `variables:` value sit on the next, deeper
line, after blank and comment lines. The built reader already finds that line and already refuses its
jobs, so no next-line value grades `importable` by mistake (§4 Evidence). Two readings of it are wrong.
A deeper line opening `[` or `{` reads its text up to the first colon, `[ { group` or `{ config`, where
`TOOL-dLinkedLibrary-88` names a flow value `flow`. A deeper line that is the whole of `{}` or `[]` refuses
both jobs as `unreadable variables item {}`, where 88 S4 reads an empty flow collection as no variable.

This unit widens the flow test in the item read of `tools/memory-tree/adopt_program.py#read_ci_jobs` to
a line with no dash, has that item read pass over a line that is the whole of `[]` or `{}`, and plants
three next-line trees.

**Rows that stay to build at rev-3: S2, rewritten, and S4, narrowed to three trees, observed by AC1, AC2
and AC4.** S1 and S3 are held by the built reader and carry no row; AC3 and AC5 have no row. The unit
does not retire.

## 2. Scope (IN)

Each row of rev-2, re-read at `15feb28c4` by rev-3's probe (§4 Evidence). A row that does not stay is NOT
OBSERVED here and carries no criterion: its pass writes nothing for it, and the pass's acceptance ledger
copies its line.

| Row | Id | Verdict | Evidence |
|---|---|---|---|
| S1 | 22 | held by the built reader | A `variables:` key with nothing after its colon but whitespace and a comment is a bare key (`tools/memory-tree/adopt_program.py@2ceea1c215f4:304`), and its block is every deeper line after it, with blank and comment lines kept (`:305-309`). The nested `read_ci_credential` reads the value on the key's line first (`:396-400`) and otherwise drops the block's blank and comment-only lines (`:402`), so its first item is the next content line. §4's probe reached that line in every tree. No locator is built. |
| S2 | 22 | stays, rewritten | The item read's flow test matches only a line opening `-` before `[` or `{` (`:416`), so a next-line `  [ { group: release-vars } ]` falls through to the first-key form and reads `[ { group`. No item test passes over `{}` or `[]`. |
| S3 | 22 | held by the built reader | The item read's expression test makes the dash optional (`:415`), so a next-line `  ${{ parameters.vars }}` reads `expression`. The case `TOOL-dLinkedLibrary-81 AC1 mapping` already plants a deeper non-dash line opening `${{` through that branch (`:1304-1308`). AC3 has no row. |
| S4 | 22 | stays, narrowed | No case of `tools/memory-tree/adopt_program.py#FX_CI_STATES` or `tools/memory-tree/adopt_program.py#FX_CI_APPLIED_BLOCKS` plants a `variables:` value on the line after its key. Units 87 and 88 plant the same-line forms (`:1337-1358`). The flow trees and the `{}` tree are new. The expression tree is dropped with S3. |

- **S2** — The next-line flow and empty readings. In `tools/memory-tree/adopt_program.py#read_ci_jobs`'s
  nested `read_ci_credential`, the item read's flow test (`:416`) matches a line opening `[` or `{`
  after an optional `- `, as the expression test on the line above it already does (`:415`). Ahead of
  that test, a line at the block's first child indent that opens no `- `, and whose text, cut by the
  key-line comment strip (`:396`), is wholly a member of the empty set the key-line test reads (`:397`),
  gives no reason and records no item. The set is written once and both tests read it. A `[ ]` with a
  space is not in the set and reads `flow`, as it does on the key's line (§8 F2). A `- {}` item still
  reads `flow`, as 88 S2 reads every dash item opening a bracket. The test serves every level the
  function reads: the pipeline's (`:440-441`), a stage's (`:442-447`) and a job's own (`:504-506`).
  Observed by AC1, AC2 and AC4.
- **S4** — The plants. Cases of `tools/memory-tree/adopt_program.py#FX_CI_APPLIED_BLOCKS`, which
  `tools/memory-tree/adopt_program.py#check_ci_census_plant` joins into its whole-file trees (`:1570`),
  each an `azure-pipelines.yml` over `tools/memory-tree/adopt_program.py#FX_CI_AZURE_PLAIN_JOBS`, the
  jobs `publish` and `test`:
  - a pipeline-level `variables:` alone over `  [ { group: release-vars } ]`;
  - a pipeline-level `variables: # vars` over a blank line, the comment line `  # release settings` and
    `  { CONFIG: Release }`;
  - a pipeline-level `variables:` alone over `  {}`.

  Observed by AC1, AC2 and AC4.

## 3. Non-goals (OUT)

- Reading a flow collection's items: 88 §3 keeps the census a text reader, and a flow value refuses.
- The same-line order between 88's empty, flow and scalar tests: built at 88's pass, the empty test
  first and then the first character choosing `flow` or `expression` (`:397-400`).
- A next-line scalar or `${{` value: held at the head (S3).
- A flow collection whose items span several lines: its first line opens `[` or `{`, so S2's widened test
  refuses it, and §7 states that no plant checks it.
- GitLab's and GitHub's variable blocks: unchanged.

### Edges

- **consumes-from** `TOOL-dLinkedLibrary-88` — S1's flow form and S4's empty-collection set, built at `417860e5d`, which S2 applies to a line at the block's first child indent with no dash (id 22)
- **consumes-from** `TOOL-dLinkedLibrary-81` — S1's item read and S2's expression branch, built, whose dash-optional expression test S2 copies for the flow test; S3 is held by that branch (id 22)
- **hands-off** `TOOL-dLinkedLibrary-99` — §5's empty-block sentence, which unit 99 extends to a block list at the key's own indentation; at rev-3 no locator is built and S1 and S3 carry no row, and the built block read already takes a same-indent `- ` line into a bare key's block (`:305-307`) (id 24)
- **hands-off** `TOOL-dLinkedLibrary-102` — the naming leg at this pass, by its S21; at rev-3 S1, S3 and AC5 carry no row, so its S8 and S9 settle and stage nothing of this unit, and §4 cites the code at a pinned blob, not 88's spec lines, so its S20 corrects nothing here (ids 3, 25, 8, 20)

## 4. Design

### Evidence

Rev-3's probe ran on 2026-12-14 at `15feb28c4`, loading `tools/memory-tree/adopt_program.py` (blob
`2ceea1c215f4`) under `python -I` by its path and passing each tree's text, with
`tools/memory-tree/adopt_program.py#FX_CI_AZURE_PLAIN_JOBS` after it, to
`tools/memory-tree/adopt_program.py#read_ci_jobs` as `azure-pipelines.yml`. Each row gives the reason both
jobs read; `None` is `importable`.

| Tree | Reason at the head |
|---|---|
| `variables:` over `  [ { group: release-vars } ]` | `unreadable variables item [ { group` |
| `variables: # vars`, a blank line, `  # release settings`, `  { CONFIG: Release }` | `unreadable variables item { config` |
| `parameters:` holding `vars`, then `variables:` over `  ${{ parameters.vars }}` | `unreadable variables item expression` |
| `variables:` over `  {}` | `unreadable variables item {}` |
| `variables:` over `  []` | `unreadable variables item []` |
| `variables:` over `  [ ]` | `unreadable variables item [ ]` |
| `variables: [ ]` | `unreadable variables item flow` |
| `variables:` with no deeper line | `None` |
| stage `a`'s `variables:` over `    [ { group: stage-vars } ]` | `publish_a` reads `unreadable variables item [ { group` |

- Unit 88 is CLOSED, merged at `417860e5d`. In `read_ci_credential` an Azure key-line value is the text
  after the colon with a comment cut off (`tools/memory-tree/adopt_program.py@2ceea1c215f4:396`); the
  empty test reads first and passes only the exact `[]` and `{}` (`:397-398`); any other value reads
  `flow` when it opens `[` or `{`, else `expression` (`:399-400`). Its pass wrote no reading for `[ ]`
  with a space: the exact set refuses it as `flow`, which the probe's same-line row shows, and 88's
  acceptance ledger records `{}` and `[]` alone as empty.
- A key-line value that is empty falls to the block read (`:401-417`). Units 81, 82, 86 and 87 changed
  that read since rev-2. Their tests take each line at the block's first child indent in turn: a
  `- name:` or `- group:` item, a `- template:` item, a plain mapping key (`:408-410`), then the
  expression test with an optional dash (`:415`), the flow test with a required dash (`:416`), and
  otherwise the line's text before its first colon as the form.
- So no next-line value is read as an empty block: a `variables:` with nothing after its colon is a block
  whose first item is the next content line, and every row above but the key-only one refuses.
  What S2 changes is which form a refusal names, and that a next-line `[]` or `{}` stops refusing.

### An Azure file under S2

```yaml
variables:                        # the block's first item
  [ { group: release-vars } ]     # S2: refused, item form flow (at the head: [ { group)
jobs:
- job: publish
  steps:
  - script: ./publish.sh          # refused: unreadable variables item flow
```

### Rollout

Order 34, after `TOOL-dLinkedLibrary-90`, which is in its build pass and changes only where
`tools/memory-tree/adopt_program.py#read_ci_jobs` splits its text. Both write
`tools/memory-tree/adopt_program.py`, so `doc.build-method#m6-passes-commits-parallelism` sequences the
passes; neither reads the other's plant. S2 edits two tests inside a nested function and S4 adds cases to
an existing table, so no top-level function is added and no codebase-map re-render is owed.

### Files touched (estimate)

- `tools/memory-tree/adopt_program.py`: S2 in the nested `read_ci_credential`, the docstring sentence of
  `tools/memory-tree/adopt_program.py#read_ci_jobs` naming 88's flow and empty readings, and S4's cases

### Alternatives rejected

- **Rev-2's locator.** A second reader of where the value starts, beside a block read that already finds
  it (S1's row); the charter's yagni rule vetoes it.
- **A separate next-line flow test beside the item read.** Two tests for one form; widening the one flow
  test's dash, as the expression test already is, covers every placement.
- **Retiring the unit because every next-line value already refuses.** It keeps two false readings: a
  flow value named by a fragment, and an empty `{}` refusing its jobs where the same text on the key's
  line refuses nothing.

## 5. Production-readiness checklist

- security — unchanged deny by default: every next-line flow value still refuses its jobs; only a
  next-line `[]` or `{}`, which declares no variable, stops refusing, as on the key's line.
- perf / scale — one more membership test per item line.
- error / empty / loading states — a key with nothing deeper after it is an empty block and refuses
  nothing; `[]` or `{}` on the next line refuses nothing; `[ ]` with a space refuses as `flow`.
- observability — a next-line flow refusal names the form `flow`, not a fragment of its text.
- risks — a pipeline writing harmless variables in flow style on the next line still refuses its jobs;
  the owner may rule a job in.
- testing — S4's plants under `adopt_program.py --fixture --plant ci-census`.
- migration — none: a census re-run at a new SHA re-reads.
- user docs — none under `help/`: the forms and reasons 88 and 81 name are unchanged.

## 6. Acceptance criteria

- **AC1** — When `python tools/memory-tree/adopt_program.py --fixture --plant ci-census` runs `adopt
  census`, both jobs of the tree whose `variables:` stands alone over `  [ { group: release-vars } ]`
  read `refused: unreadable variables item flow`.
  Red when: the flow test still requires a dash, and both jobs read `refused: unreadable variables item
  [ { group`, as at the head.
- **AC2** — When the same plant runs, both jobs of the tree whose `variables: # vars` sits over a blank
  line, a comment line and `  { CONFIG: Release }` read `refused: unreadable variables item flow`.
  Red when: the flow test still requires a dash, and both jobs read `refused: unreadable variables item
  { config`, as at the head.
- **AC4** — When the same plant runs, both jobs of the tree whose `variables:` stands alone over `  {}`
  read `importable`.
  Red when: no item test passes over a whole `{}` line, and both jobs read `refused: unreadable variables
  item {}`, as at the head.

## 7. Gates

`memory hygiene` · `spec tokens (a spec's own names resolve)`

New arm: tools/memory-tree/adopt_program.py · covers AC1 AC2 AC4 · the `ci-census` plant's three next-line `variables:` trees, the failing case staged by the head's item read, whose flow test requires a dash and which passes over no `{}` line · none

What the arm does not check: a next-line `[]`, a `[ ]` with a space, a flow collection spanning several
lines, or a next-line value at a stage's or a job's own `variables:`; the plants are pipeline-level, and
the same function reads every level.

## 8. Open questions

- **F1 — Which binding line does a unit the spec audit promoted carry?** Options: (a) `**Derived:**`
  naming `PLAY-dClosedLoop-2`; (b) a `part k/n` carry of the repaired unit's clause. (b) splits a clause
  unit 8 carries whole; veto 1 discards it. RESOLVED (agent, 2026-10-27, delegated): (a), rung 3, the
  precedent `TOOL-dTotalRecall-40` set for this chain. widens: none · relaxes: none
- **F2 — What does a next-line `[ ]` with a space read?** Options: (a) `flow`, the built key-line
  reading, by one exact empty set for both placements; (b) empty, by stripping the collection's inner
  whitespace, on the next line alone; (c) empty on both lines, changing 88's built key-line test. (b)
  reads one text two ways by its placement. (c) reopens a CLOSED unit's built reading, outside this
  finding. (a) refuses a harmless form, which the owner may rule in.
  RESOLVED (agent, 2026-12-14, delegated): (a).
  options: (a) > (c) > (b) · pick: (a) · admitted-by: principle.p18 · widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-27 · initial draft, promoted from the spec audit of units 87 to 91, id 22 (HIGH, item
  H3).
- rev-2 · 2026-10-27 · §3 · the hands-off edges to units 99 and 102, the mirrors of the
  consumes-from edges their specs declare, promoted from the spec audit of units 92 to 96;
  no scope or criterion moved.
- rev-3 · 2026-12-14 · §1, §2 S2 and S4 rewritten and S1 and S3 dropped, §3 and its Edges, §4, §5, §6
  AC1, AC2 and AC4 rewritten and AC3 and AC5 dropped, §7, §8 F2 added and resolved, §10 · re-read at
  `15feb28c4` by the brief 2026-12-14-prompt-TOOL-dLinkedLibrary-94-rev3-brief. R1: 88's key-line
  reading is built, its empty test first and then the first character, and its exact set refuses `[ ]`
  as `flow` (F2); §4 cites the code at a pinned blob. R2: a `variables:` with nothing after its colon is
  read as a block whose first item is the next content line; a deeper `${{` line reads `expression`, and
  a deeper `[` or `{` line a fragment of its text, so S1 and S3 are held and S2 is rewritten. R3: no
  built case plants a next-line value; the flow trees and the `{}` tree are new, and the expression
  tree's branch is planted by 81's mapping case. R4: no top-level function is added, so the map
  re-render is not owed and Files touched is `adopt_program.py` alone; the hands-offs to units 99 and
  102 named S1, S3 or AC5 and are re-worded, so their mirrors moved. Rows that stay to build: S2 and S4,
  observed by AC1, AC2 and AC4; the unit does not retire.

## 10. Reuse audit

The seam extended is the item read inside `tools/memory-tree/adopt_program.py#read_ci_jobs`'s nested
`read_ci_credential`, which serves every `variables:` level the census reads. S2 copies the dash-optional
prefix the expression test already writes (`tools/memory-tree/adopt_program.py@2ceea1c215f4:415`) and
reads the key-line test's empty set (`:397`) rather than a second copy of it. `git grep` finds that set
nowhere else in `tools/` but a policy fixture's answer list, so no shared helper fits. No existing seam
fits beyond the census being extended.

Recall terms used: `git grep -n '"\[\]", "{}"' -- tools`, `git grep -n '[\[{]' -- tools/memory-tree/adopt_program.py`,
and rev-2's `python tools/memory-recall/query.py "how does the census find a variables value written on the line after its key" --terms "census ci-job azure variables flow value next line indented locator refused item"`.
