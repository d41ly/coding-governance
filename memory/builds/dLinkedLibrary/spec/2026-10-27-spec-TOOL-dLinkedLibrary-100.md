# TOOL-dLinkedLibrary-100 — the census's decode walk classifies every helper it calls from another module

**Status:** WONTDO · rev-2 · 2026-12-14 · node d · Tier-2 · base 5fede642 · streams tooling · order 38 · advances TOOL-dLinkedLibrary-26 · retired by F2, TOOL-dLinkedLibrary-96 at rev-4 builds no decode walk for this unit to extend

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md) | log | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-10-27-build-TOOL-dLinkedLibrary-100-deviation-1001.md](../build/2026-10-27-build-TOOL-dLinkedLibrary-100-deviation-1001.md) | deviation | — |
| [2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md](../prompts/2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-12-14-prompt-TOOL-dLinkedLibrary-100-1-prompt-writer.md](../prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-100-1-prompt-writer.md) | log | — |
| [2026-12-14-prompt-TOOL-dLinkedLibrary-100-2-spec-writer.md](../prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-100-2-spec-writer.md) | log | — |
| [2026-12-14-prompt-TOOL-dLinkedLibrary-100-rev2-brief.md](../prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-100-rev2-brief.md) | journal | — |
| [2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round1.md](../reviews/2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round1.md) | diff-review | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-26 TOOL-dLinkedLibrary-27 TOOL-dLinkedLibrary-35 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 TOOL-dLinkedLibrary-103 TOOL-dLinkedLibrary-104 TOOL-dLinkedLibrary-105 TOOL-dLinkedLibrary-106 TOOL-dLinkedLibrary-107 TOOL-dLinkedLibrary-108 TOOL-dLinkedLibrary-109 |
| [2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round2.md](../reviews/2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round2.md) | diff-review | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-26 TOOL-dLinkedLibrary-27 TOOL-dLinkedLibrary-28 TOOL-dLinkedLibrary-29 TOOL-dLinkedLibrary-30 TOOL-dLinkedLibrary-31 TOOL-dLinkedLibrary-32 TOOL-dLinkedLibrary-33 TOOL-dLinkedLibrary-34 TOOL-dLinkedLibrary-35 TOOL-dLinkedLibrary-36 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 TOOL-dLinkedLibrary-103 TOOL-dLinkedLibrary-104 TOOL-dLinkedLibrary-105 TOOL-dLinkedLibrary-106 TOOL-dLinkedLibrary-107 TOOL-dLinkedLibrary-108 TOOL-dLinkedLibrary-109 TOOL-dLinkedLibrary-110 TOOL-dLinkedLibrary-111 |

<!-- /gen:spec-records -->

## 1. Goal

The spec audit of units 92 to 96
(`memory/builds/dLinkedLibrary/reviews/2026-10-27-review-TOOL-dLinkedLibrary-92-spec-audit.md`) confirmed
finding **id 27 at HIGH**, report item **H4**. No other id shares the item.

The defect, as rev-1 read it: `TOOL-dLinkedLibrary-96` S6 was to walk the census's readers inside
`tools/memory-tree/adopt_program.py` for a decode outside a `ci_lines` reader, and S8 was to seat that reader
on `tools/memory-tree/tree_lib.py#read_blobs_at` under a new `raw` keyword. A reader calling
`read_blobs_at` without `raw` would decode inside `tree_lib`, where the walk never looks, keeping the BOM
that hides a first-line `include:` and dropping the jobs of a file that is not UTF-8 (id 27). This unit was
promoted to classify every helper the walked readers import (S1), to make the walk read that table (S2),
to plant four readers that decode through it (S3), and to amend 96's ledger (S4).

**No row stays to build at rev-2.** Rev-2 re-read every row at the run head `4b5a63a17`, where unit 96 is
at rev-4, committed at `aa5f5875c`, with only its S15 left to build.

- No decode walk exists, and no `ci_lines` reader. Unit 90 at rev-4 built none, and 96 rev-4 gives its
  S5, S6, S8, AC6 and AC8 no row.
- `tools/memory-tree/tree_lib.py#read_blobs_at` takes no `raw` keyword, and the census does not read
  through it.
- The census gets a CI file's text from `tools/memory-tree/adopt_program.py#read_blob`, which calls
  `tools/memory-tree/adopt_program.py#run_git`, a `git show` decoded as UTF-8 with `errors="replace"`.
  `tools/memory-tree/adopt_program.py#read_ci_jobs` then drops one leading U+FEFF itself (id 27, its
  TOOL-dLinkedLibrary-90 S1 arm).

The finding does not reach the census by the route the tree builds: §4's probe reads a BOM-led first-line
`include:` refused and a non-UTF-8 workflow's job kept.

**Retired by F2.** §8 F2 gives the unit no build, and the status is `WONTDO`, as `TOOL-dLinkedLibrary-92`
and `TOOL-dLinkedLibrary-99` were retired. The main loop runs `--rescope`.

## 2. Scope (IN)

Each row of rev-1, re-read at `4b5a63a17` by this revision's probe (§4 Evidence). No row stays: each is
NOT OBSERVED here and carries no criterion, and a pass writes nothing for it.

| Row | Verdict | Evidence |
|---|---|---|
| S1 | no subject | The table classifies helpers for a walk no unit builds; 96 rev-4 gives S6 no row. |
| S2 | no subject | It extends 96 S6's walk, which carries no row at 96 rev-4, and no other unit builds one. |
| S3 | no subject | Its plants run under 96 AC6's structural check, which carries no row at 96 rev-4. |
| S4 | no subject | 96's ledger certifies no walk, so no amendment names the walk's reach. |

- **S1** — The helper table. No subject: it would classify the imports of the readers 96 S6 walks, and
  96 rev-4 gives S5 and S6 no row, so no walk reads a table. The census's own reader,
  `tools/memory-tree/adopt_program.py#read_blob`, imports nothing from `tree_lib`. NOT OBSERVED: no row
  stays to build.
- **S2** — The walk reads the table. No subject: this row only extends 96 S6's walk to imported names,
  and `git grep -n "ast\." -- tools/memory-tree/adopt_program.py` finds no walk at `4b5a63a17`.
  NOT OBSERVED: no walk exists to extend.
- **S3** — The plants. No subject: they were to run under 96 AC6's structural check, which carries no
  row at 96 rev-4. A plant calling `read_blobs_at` with `raw=False` also names a keyword
  `tools/memory-tree/tree_lib.py#read_blobs_at` does not take. NOT OBSERVED: no check exists to plant in.
- **S4** — The record. No subject: 96's ledger gains no walk line at rev-4, so no amendment states the
  walk's reach outside `tools/memory-tree/adopt_program.py`. NOT OBSERVED: no walk is certified.

## 3. Non-goals (OUT)

- The standard-library spellings: id 9, `TOOL-dLinkedLibrary-97`'s decode table, whose own walk is that
  unit's rev-2 to re-decide.
- The replacement decode in `tools/memory-tree/adopt_program.py#run_git`, an `errors=` reader: id 28,
  `TOOL-dLinkedLibrary-102`'s subprocess twins and `TOOL-dLinkedLibrary-97`'s keyword row.
- A bug-class checklist entry that a walk bounded to one module lists the decoding helpers of the others:
  the report's left-shift, a separate record this unit does not write.
- The rescope of this unit and the mirrors that name it: the main loop's `--rescope`.

### Edges

- **consumes-from** `TOOL-dLinkedLibrary-96` — S6's walk, S8's `raw` keyword and AC6's structural check, which rev-1's S1 to S3 extended; at 96 rev-4 those carry no row, no walk or keyword is built, and the census reads through `tools/memory-tree/adopt_program.py#read_blob`, so the edge no longer reads true and no pass of this unit extends them (id 27)

## 4. Design

### Evidence

Rev-2's probe ran on 2026-12-14 at `4b5a63a17`. It loaded `tools/memory-tree/adopt_program.py` (blob
`40cd5edbf62c`) under `python -I` by its path, with `tools/memory-tree/tree_lib.py` (blob `dc8785495452`)
beside it. It committed one scratch tree under `%TEMP%/p100` with `core.autocrlf` off, read each CI file
through `tools/memory-tree/adopt_program.py#read_blob` at that commit, the census's own call, and passed
the text to `tools/memory-tree/adopt_program.py#read_ci_jobs`. It then read the same blobs through
`tools/memory-tree/tree_lib.py#read_blobs_at`, the route rev-1 feared.

| Tree | Census route | `read_blobs_at` |
|---|---|---|
| `.gitlab-ci.yml`: a UTF-8 BOM, `include: other.yml` as its first line, a `test` job, every line CR LF | `test` refused `opaque step include other.yml` | text kept with its leading U+FEFF (id 27) |
| `.github/workflows/ci.yml`: a `test` job whose `run:` line holds the bytes E9 and FF, not UTF-8 | `test` read, no reason | None, the file's jobs lost (id 27) |

- The census reads a CI file at
  `tools/memory-tree/adopt_program.py@40cd5edbf62c:589`, inside
  `tools/memory-tree/adopt_program.py#scan_practices`, by `read_blob`, which returns
  `run_git(root, "show", ...)` (`tools/memory-tree/adopt_program.py@40cd5edbf62c:157`).
- `tools/memory-tree/adopt_program.py#run_git` decodes `encoding="utf-8"` with `errors="replace"`
  (`tools/memory-tree/adopt_program.py@40cd5edbf62c:150`), so a non-UTF-8 byte becomes U+FFFD and the file
  keeps its jobs (id 27).
- `tools/memory-tree/adopt_program.py#read_ci_jobs` drops one leading U+FEFF before its one split
  (`tools/memory-tree/adopt_program.py@40cd5edbf62c:302`), landed by unit 90's pass at `a90907caa`.
- `tools/memory-tree/adopt_program.py#check_ci_census_plant` commits each case of `FX_CI_BOM_TREES` and
  runs the real census over it (`tools/memory-tree/adopt_program.py@40cd5edbf62c:1639`), so the BOM half
  already reds through the built route: case `TOOL-dLinkedLibrary-90 AC1` is a BOM-led CR LF GitLab file
  whose first-line key refuses every job.
- `git grep -n "read_blobs_at\|ci_lines\|ast\." -- tools/memory-tree/adopt_program.py` prints nothing at
  `4b5a63a17`, and `inspect.signature` of `read_blobs_at` holds no `raw` parameter.

### Files touched (estimate)

- none: §8 F2 leaves no row to build.

### Alternatives rejected

- **Planting a non-UTF-8 CI file in the census fixture.** It pins the replacement decode, which is id 28's
  subject, and guards a `read_blobs_at` route no unit builds; §8 F2.
- **Building the walk and the table here.** It would build 96 S6's walk, which 96 rev-4 dropped, to close
  a defect no built reader has; §8 F2.

## 5. Production-readiness checklist

- security — N/A: no row builds; the census keeps a non-UTF-8 file's jobs and drops a leading BOM.
- perf / scale — N/A: no row builds.
- error / empty / loading states — N/A: no row builds.
- observability — N/A: no reason changes.
- risks — none: the finding's route is not the census's, by §4's probe.
- testing — N/A: §4's probe reads both halves of the finding through the built route.
- migration — N/A: no row builds.
- user docs — none under `help/`: nothing moves.

## 6. Acceptance criteria

N/A — no row stays to build at `4b5a63a17`. No walk, table or structural check exists for a criterion to
observe, and §4's probe reads the finding's BOM-led `include:` refused and its non-UTF-8 job kept.

## 7. Gates

`memory hygiene` · `spec tokens (a spec's own names resolve)`

No new arm: §8 F2 leaves no row to build, so rev-1's arm in `tools/memory-tree/adopt_program.py` is not
added.

## 8. Open questions

- **F1 — Which binding line does a unit the spec audit promoted carry?** Options: (a) `**Derived:**`
  naming `PLAY-dClosedLoop-2`; (b) a `part k/n` carry of the repaired unit's clause. (b) splits a clause
  unit 8 carries whole; veto 1 discards it. RESOLVED (agent, 2026-10-27, delegated): (a), rung 3, the
  precedent `TOOL-dTotalRecall-40` set for this chain. widens: none · relaxes: none
- **F2 — Does id 27 still reach the census, and does any row earn a build at `4b5a63a17`?** Options:
  (a) none does: S1 to S4 extend a walk, a keyword and a check 96 rev-4 gives no row, the census reads
  through `tools/memory-tree/adopt_program.py#read_blob` and never `read_blobs_at`, and §4's probe reads
  both halves of the finding clean on that route, so the unit retires `WONTDO` with the main loop running
  `--rescope`; (b) keep one row planting a non-UTF-8 CI file in the census fixture against the built
  route. (b) guards a defect the built route does not have, through a reader no unit seats the census on,
  and the replacement decode it would pin is id 28's, held by `TOOL-dLinkedLibrary-102`: the charter's
  yagni rule vetoes it. RESOLVED (agent, 2026-12-14, delegated): (a), the one surviving option. options:
  (a) · pick: (a) · admitted-by: principle.p18 · widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-27 · initial draft, promoted from the spec audit of units 92 to 96, id 27 (HIGH, item
  H4).
- rev-2 · 2026-12-14 · §1, §2 S1 to S4 and its row table, §3 and its Edges, §4, §5, §6 AC1 to AC4, §7,
  §8 F2, §10 · re-read at `4b5a63a17` per `2026-12-14-prompt-TOOL-dLinkedLibrary-100-rev2-brief`, items R1
  to R3. R1: unit 96 is at rev-4, committed at `aa5f5875c`, keeping only S15; no walk, `ci_lines` or `raw`
  keyword is built, and the census reads through `read_blob` and `run_git`, so S1 to S4 have no subject.
  R2: §4's probe reads a BOM-led first-line `include:` refused and a non-UTF-8 job kept through the
  built route, so F2 retires the finding with its reason. R3: the consumes-from edge to unit 96 no
  longer reads true of what this revision keeps; it stays, reworded, as the mirror of 96 rev-4's
  hands-off to this unit, which reads true. No row stays to build; F2 retires the unit `WONTDO`. Mirrors
  moved: unit 97's §3 non-goal hands id 27 to this unit and its Rollout sequences its walk pass with this
  unit's, neither of which a pass of this unit now builds; unit 102 names no edge, row or criterion
  against this unit, so none of its mirrors moves.

## 10. Reuse audit

At rev-2 no row builds, so no seam is extended. The seam rev-1 would have extended is 96 S6's walk, which
96 rev-4 does not build; the census's own reader is `tools/memory-tree/adopt_program.py#read_blob` over
`tools/memory-tree/adopt_program.py#run_git`, with the BOM drop in
`tools/memory-tree/adopt_program.py#read_ci_jobs`, reused unchanged. `git grep -n "read_blobs_at\|ci_lines\|ast\." -- tools/memory-tree/adopt_program.py`
finds no walk and no `tree_lib` blob read, so no existing seam fits beyond the reader that already holds
the finding's route.

Recall terms used: `git grep -n "read_blobs_at\|ci_lines\|ast\.\|read_blob(" -- tools/memory-tree/adopt_program.py`, and
rev-1's `python tools/memory-recall/query.py "how does the census walk prove no decode outside ci_lines" --terms "census ci_lines decode walk read_blobs_at raw tree_lib helper imported deny-by-default structural"`.
