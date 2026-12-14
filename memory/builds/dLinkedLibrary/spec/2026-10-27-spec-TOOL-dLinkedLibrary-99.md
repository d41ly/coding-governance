# TOOL-dLinkedLibrary-99 — the `variables:` locator reads a block list at the key's own indentation as the value

**Status:** WONTDO · rev-2 · 2026-12-14 · node d · Tier-2 · base 5fede642 · streams tooling · order 35 · advances TOOL-dLinkedLibrary-26 · retired by F2, TOOL-dLinkedLibrary-84 built S1 at 40b6a0a87

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md) | log | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-10-27-build-TOOL-dLinkedLibrary-99-deviation-991.md](../build/2026-10-27-build-TOOL-dLinkedLibrary-99-deviation-991.md) | deviation | — |
| [2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md](../prompts/2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-12-14-prompt-TOOL-dLinkedLibrary-99-1-prompt-writer.md](../prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-99-1-prompt-writer.md) | log | — |
| [2026-12-14-prompt-TOOL-dLinkedLibrary-99-2-spec-writer.md](../prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-99-2-spec-writer.md) | log | — |
| [2026-12-14-prompt-TOOL-dLinkedLibrary-99-rev2-brief.md](../prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-99-rev2-brief.md) | journal | — |
| [2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round1.md](../reviews/2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round1.md) | diff-review | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-26 TOOL-dLinkedLibrary-27 TOOL-dLinkedLibrary-35 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 TOOL-dLinkedLibrary-103 TOOL-dLinkedLibrary-104 TOOL-dLinkedLibrary-105 TOOL-dLinkedLibrary-106 TOOL-dLinkedLibrary-107 TOOL-dLinkedLibrary-108 TOOL-dLinkedLibrary-109 |
| [2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round2.md](../reviews/2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round2.md) | diff-review | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-26 TOOL-dLinkedLibrary-27 TOOL-dLinkedLibrary-28 TOOL-dLinkedLibrary-29 TOOL-dLinkedLibrary-30 TOOL-dLinkedLibrary-31 TOOL-dLinkedLibrary-32 TOOL-dLinkedLibrary-33 TOOL-dLinkedLibrary-34 TOOL-dLinkedLibrary-35 TOOL-dLinkedLibrary-36 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 TOOL-dLinkedLibrary-103 TOOL-dLinkedLibrary-104 TOOL-dLinkedLibrary-105 TOOL-dLinkedLibrary-106 TOOL-dLinkedLibrary-107 TOOL-dLinkedLibrary-108 TOOL-dLinkedLibrary-109 TOOL-dLinkedLibrary-110 TOOL-dLinkedLibrary-111 |

<!-- /gen:spec-records -->

## 1. Goal

The spec audit of units 92 to 96
(`memory/builds/dLinkedLibrary/reviews/2026-10-27-review-TOOL-dLinkedLibrary-92-spec-audit.md`) confirmed
finding **id 24 at HIGH**, report item **H3**. Id 17 binds the same defect at MEDIUM, item M8, and is
batched in `TOOL-dLinkedLibrary-102`.

The defect, as rev-1 read it: `TOOL-dLinkedLibrary-94` S1 was to build a locator taking a `variables:`
value from the next content line only when that line sits deeper than the key, so a block sequence at
the key's own indentation, the house Azure form, would read as empty and a `- group:`, `- template:` or
`- ${{ if }}:` item would grade `importable`. This unit was promoted to name every legal start of the
value (S1), to read the value as empty only otherwise (S2), to keep a same-indent `- ` line out of the
next-line scalar test (S3), to plant a column-0 group tree and name tree (S4), and to stage the
deeper-only locator red (S5).

**No row stays to build at rev-2.** Rev-2 re-read every row at the run head `d647c8a7f`, after unit 94
closed at its rev-3, merged at `d2f468f1c`, with no locator built. S1, S2 and S3 are held by the built
reader, S4's name tree is a built case and its group tree a new instance of a class the built cases
already discriminate, and S5's staged red already turns five built cases (DERIVED, §4's probe) to
`importable`. §2 names the evidence for each.

- `tools/memory-tree/adopt_program.py#read_ci_jobs`'s nested `read_block` keeps, inside a bare key's
  block, every following line at the key's own indentation that opens `- `. Unit 84's pass built that
  arm at `40b6a0a87`.
- The nested `read_ci_credential` reads that block item by item at the list's own indentation, so the
  column-0 `- group: release-vars` tree reads `unreadable credentials group release-vars` on both jobs.

**Retired by F2.** §8 F2 gives the unit no build, and the status is `WONTDO`, as
`TOOL-dLinkedLibrary-57`, `TOOL-dLinkedLibrary-75` and `TOOL-dLinkedLibrary-92` were retired. The main
loop runs `--rescope`.

## 2. Scope (IN)

Each row of rev-1, re-read at `d647c8a7f` by this revision's probe (§4 Evidence). No row stays: each is
NOT OBSERVED here and carries no criterion, and a pass writes nothing for it.

| Row | Verdict | Evidence |
|---|---|---|
| S1 | held by the built reader | A bare `variables:` key's block takes every same-indent `- ` line after it, and the item read reads it at the list's own indentation; the probe read both S4 trees as S1 states. |
| S2 | held by the built reader | A bare `variables:` key followed at its own indentation by any line not opening `- ` ends its block there, and the item read finds no item; the probe read a bare key over `jobs:` as `importable`. |
| S3 | held, no test to keep it out of | Unit 94's rev-3 built no next-line scalar test. A same-indent `- ` line reaches the item read's dash matchers, never the key-line value read. |
| S4 | name tree built; group tree a redundant instance, §8 F2 | The case `TOOL-dLinkedLibrary-81 AC3` is S4's name tree under the name `BUILD_CONFIGURATION`. No built case plants a pipeline-level column-0 `- group:`, but the staged red turns five built same-indent cases (DERIVED, §4's probe) to `importable`. |
| S5 | held by the built cases | Removing the bare-key arm from the block read, the deeper-only locator rev-1 staged, turns `TOOL-dLinkedLibrary-79 AC2 stages`, `TOOL-dLinkedLibrary-81 AC1 list`, `TOOL-dLinkedLibrary-82 AC1`, `TOOL-dLinkedLibrary-82 AC2` and `TOOL-dLinkedLibrary-87 AC1` to `importable`. |

- **S1** — The value's starts, held. The nested `read_block` of
  `tools/memory-tree/adopt_program.py#read_ci_jobs` marks a key line holding nothing after its colon but
  whitespace and a comment as bare (`tools/memory-tree/adopt_program.py@098fac5c5f63:306`), and keeps in
  its block every following line at the key's own indentation that opens `- `
  (`tools/memory-tree/adopt_program.py@098fac5c5f63:309`), beside every deeper line, blank and comment
  lines kept. The nested `read_ci_credential` drops the blank and comment-only lines
  (`tools/memory-tree/adopt_program.py@098fac5c5f63:405`) and reads each item at the least indentation
  of what remains (`tools/memory-tree/adopt_program.py@098fac5c5f63:406`), the list's own, which is the
  item reading unit 81 built. A column-0 `- group: <name>` item reads `unreadable credentials group
  <name>`, the reason unit 79 built and unit 81 keeps. NOT OBSERVED: held by the built reader.
- **S2** — Only then empty, held. The same block read stops at the first following content line at the
  key's indentation or shallower that does not open `- `, so a bare key whose next content line is such
  a line has no body, and the item read returns no reason, the empty block unit 81 reads. NOT OBSERVED:
  held by the built reader.
- **S3** — Not a scalar, held. Unit 94's rev-3 dropped the next-line scalar test this row was to keep
  narrow. The key-line value read takes only the text after the key's own colon
  (`tools/memory-tree/adopt_program.py@098fac5c5f63:400`), so a same-indent `- ` line is read only as an
  item, by the item read's dash matchers. NOT OBSERVED: no test exists to narrow.
- **S4** — The plants. The `- name: CONFIG` tree is held by the built case
  `TOOL-dLinkedLibrary-81 AC3`, which differs only in the variable's name. The pipeline-level column-0
  `- group: release-vars` tree is new to `tools/memory-tree/adopt_program.py#FX_CI_APPLIED_BLOCKS`, and
  `tools/memory-tree/adopt_program.py#FX_CI_STATES` holds neither tree. NOT OBSERVED: §8 F2 gives the
  group tree no build, since the built cases already red on the staged locator.
- **S5** — The staged red, held. NOT OBSERVED: §4's probe ran it over the built cases, and
  `tools/memory-tree/adopt_program.py#check_ci_census_plant` already runs every case of
  `tools/memory-tree/adopt_program.py#FX_CI_APPLIED_BLOCKS`
  (`tools/memory-tree/adopt_program.py@098fac5c5f63:1605`).

## 3. Non-goals (OUT)

- 81's `- ${{ if ... }}:` tree and 82's `- template: release-vars.yml` tree read through the built block
  read: id 17, `TOOL-dLinkedLibrary-102`'s S10, whose trees are the built cases
  `TOOL-dLinkedLibrary-81 AC1 list` and `TOOL-dLinkedLibrary-82 AC1`.
- A bug-class checklist entry that a YAML value locator names every legal placement of the value: the
  report's left-shift, a separate record this unit does not write.
- GitLab's and GitHub's variable blocks: unchanged.
- The rescope of this unit and of the row unit 102 holds against it: the main loop's `--rescope`.

### Edges

- **consumes-from** `TOOL-dLinkedLibrary-94` — §5's empty-block sentence, which rev-1's S1 to S3 extended; at rev-2 unit 94 built no locator and no next-line scalar test, and the built block read already holds a same-indent list in a bare key's block, so no pass of this unit extends it (id 24)
- **consumes-from** `TOOL-dLinkedLibrary-81` — S1's item reading at the list's own indentation and S3's precedence keeping 79 S2's `- group:` reason, built, which hold S1 and S2 here (id 24)
- **hands-off** `TOOL-dLinkedLibrary-102` — S1's same-indent sequence start and S5's staged copy, which unit 102's S10 runs over 81's and 82's column-0 trees; at rev-2 no pass of this unit builds S1 or stages S5, the built block read holds S1, and S10's two trees are the built cases `TOOL-dLinkedLibrary-81 AC1 list` and `TOOL-dLinkedLibrary-82 AC1`, which §4's staged copy already reds, so the edge no longer reads true of what this revision keeps (id 17)

## 4. Design

### Evidence

Rev-2's probe ran on 2026-12-14 at `d647c8a7f`. It loaded `tools/memory-tree/adopt_program.py` (blob
`098fac5c5f63`) under `python -I` by its path and called
`tools/memory-tree/adopt_program.py#read_ci_jobs` on each tree with the path `azure-pipelines.yml`,
each tree followed by `tools/memory-tree/adopt_program.py#FX_CI_AZURE_PLAIN_JOBS`. The staged column ran
a scratch copy with the bare-key clause of the block read
(`tools/memory-tree/adopt_program.py@098fac5c5f63:309`) removed, so a bare key's block takes only deeper
lines, the locator rev-1's S5 staged. The probe called the reader directly, not the fixture.

| Tree | Built reader | Staged copy |
|---|---|---|
| S4 group: `variables:` over `- group: release-vars`, both at column 0 | both jobs `unreadable credentials group release-vars` | both jobs `importable` |
| S4 name: `variables:` over `- name: CONFIG` over `  value: Release` | both jobs `importable` | not read |
| the group tree with a comment after the key, a blank line and a comment line before the item | both jobs `unreadable credentials group release-vars` | not read |
| a bare `variables:` over `jobs:` | both jobs `importable` | not read |
| case `TOOL-dLinkedLibrary-79 AC2 stages` | matches its `State`s | `test_a` and `test_b` `importable` |
| case `TOOL-dLinkedLibrary-81 AC1 list` | matches | both jobs `importable` |
| case `TOOL-dLinkedLibrary-81 AC3` | matches | matches, its jobs `importable` either way |
| case `TOOL-dLinkedLibrary-82 AC1` | matches | both jobs `importable` |
| case `TOOL-dLinkedLibrary-82 AC2` | matches | stage a's jobs `importable` |
| case `TOOL-dLinkedLibrary-87 AC1` | matches | both jobs `importable` |

- The bare-key clause landed in unit 84's pass at `40b6a0a87`, whose record reads: a list item at a bare
  key's own indent stays inside that key's block. It serves every bare key, `variables:` among them.
- The staged red needs no new plant: the case `TOOL-dLinkedLibrary-79 AC2 stages` already plants a
  same-indent `- group: release-vars` under a stage's `variables:`, and `TOOL-dLinkedLibrary-82 AC1` a
  column-0 list under a pipeline-level one; both red on the staged copy.

### Files touched (estimate)

- none: §8 F2 leaves no row to build.

### Alternatives rejected

- **Planting S4's group tree alone.** A pipeline-level column-0 `- group:` case reds on the staged copy
  as `TOOL-dLinkedLibrary-82 AC1` already does, through the same block read and item read; §8 F2.
- **Building rev-1's locator.** It would be a second reader answering where a `variables:` value starts,
  beside the block read that already answers it; §8 F2.

## 5. Production-readiness checklist

- security — N/A: no row builds; the built block read already keeps a same-indent group, template or
  expression item from escaping its refusal.
- perf / scale — N/A: no row builds.
- error / empty / loading states — N/A: no row builds; S2's empty block is the built behaviour.
- observability — N/A: no reason changes.
- risks — none: the built cases already red on the staged locator.
- testing — N/A: §4's probe is the staged red over the built cases.
- migration — N/A: no row builds.
- user docs — none under `help/`: nothing moves.

## 6. Acceptance criteria

N/A — no row stays to build at `d647c8a7f`. Rev-1's group tree reads as its first criterion states under
the built reader, its name tree is the built case `TOOL-dLinkedLibrary-81 AC3`, and its staged copy is
§4's staged column, which turns the built same-indent cases `importable`.

## 7. Gates

`memory hygiene` · `spec tokens (a spec's own names resolve)`

No new arm: §8 F2 leaves no row to build, so rev-1's arm in `tools/memory-tree/adopt_program.py` is not
added.

## 8. Open questions

- **F1 — Which binding line does a unit the spec audit promoted carry?** Options: (a) `**Derived:**`
  naming `PLAY-dClosedLoop-2`; (b) a `part k/n` carry of the repaired unit's clause. (b) splits a clause
  unit 8 carries whole; veto 1 discards it. RESOLVED (agent, 2026-10-27, delegated): (a), rung 3, the
  precedent `TOOL-dTotalRecall-40` set for this chain. widens: none · relaxes: none
- **F2 — Does any row of this unit earn a build at `d647c8a7f`?** Options: (a) none does: S1 to S3 and
  S5 are held by the built reader and cases, S4's name tree is a built case, and the unit retires
  `WONTDO` with the main loop running `--rescope`; (b) plant S4's group tree alone as a new case of
  `tools/memory-tree/adopt_program.py#FX_CI_APPLIED_BLOCKS`. (b) adds a second instance of a class the
  built case `TOOL-dLinkedLibrary-82 AC1` already reds on under the staged copy, at the same level and
  through the same reads, and the reason it would add is graded by `TOOL-dLinkedLibrary-79 AC2 stages`:
  the charter's yagni rule vetoes it. `TOOL-dLinkedLibrary-102` holds its S10 against this unit's S1 and
  S5; its rescope is the main loop's. RESOLVED (agent, 2026-12-14, delegated): (a), the one surviving
  option. options: (a) · pick: (a) · admitted-by: principle.p18 · widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-27 · initial draft, promoted from the spec audit of units 92 to 96, id 24 (HIGH, item
  H3).
- rev-2 · 2026-12-14 · §1, §2 S1 to S5, §3 and its Edges, §4, §5, §6 AC1 to AC3, §7, §8 F2, §10 · re-read
  at `d647c8a7f` per `2026-12-14-prompt-TOOL-dLinkedLibrary-99-rev2-brief`, items R1 to R4. R1: unit 94
  is CLOSED at rev-3, merged at `d2f468f1c`, with no locator and no next-line scalar test built; the
  probe read S4's group tree refused and its name tree `importable` on both jobs, so S1 to S3 are held.
  R2: S1's item reading, the empty block and the `- group:` reason are re-cited to the built
  `read_block` and `read_ci_credential`, and no line of unit 79's or 81's spec is cited. R3: S4's name
  tree is the built case `TOOL-dLinkedLibrary-81 AC3`, its group tree is new, and neither is in
  `FX_CI_STATES`; S5's staged copy reds five built cases (DERIVED, §4's probe). R4: the hands-off to unit
  102 no longer reads true, since no pass of this unit builds S1 or stages S5; it stays, reworded, as
  the mirror of unit 102's consumes-from edge. No row stays to build;
  F2 retires the unit `WONTDO`. Mirrors moved: unit 102's consumes-from edge and its S10 and AC8 name
  this unit's S1 and S5's staged copy, which no pass will build, and unit 94's hands-off to this unit
  names an extension it will not make.

## 10. Reuse audit

At rev-2 no row builds, so no seam is extended. The seam S1 would have extended is the nested
`read_block` of `tools/memory-tree/adopt_program.py#read_ci_jobs`, whose bare-key clause already holds
it, read by the nested `read_ci_credential` that unit 81 built; 79's group reason is reused unchanged.
`git grep -n "bare" -- tools/memory-tree/adopt_program.py` finds that clause and no second locator, so no
existing seam fits beyond the block read that already holds S1.

Recall terms used: `git grep -n "bare\|read_block(at)" -- tools/memory-tree/adopt_program.py`, and
rev-1's `python tools/memory-recall/query.py "how does the census find a variables value written as a list at the key's own indentation" --terms "census ci-job azure variables locator same-indent block sequence group template refused importable"`.
