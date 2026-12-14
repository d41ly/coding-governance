# TOOL-dLinkedLibrary-101 — the raw blob read's two arms each fail on their own staged break

**Status:** WONTDO · rev-2 · 2026-12-14 · node d · Tier-2 · base 5fede642 · streams tooling · order 38 · advances TOOL-dLinkedLibrary-26 · retired by F2, TOOL-dLinkedLibrary-96 at rev-4 builds no raw read whose arms this unit stages

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md) | log | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-102 |
| [2026-10-27-build-TOOL-dLinkedLibrary-101-deviation-1011.md](../build/2026-10-27-build-TOOL-dLinkedLibrary-101-deviation-1011.md) | deviation | — |
| [2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md](../prompts/2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-102 |
| [2026-12-14-prompt-TOOL-dLinkedLibrary-101-1-prompt-writer.md](../prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-101-1-prompt-writer.md) | log | — |
| [2026-12-14-prompt-TOOL-dLinkedLibrary-101-2-spec-writer.md](../prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-101-2-spec-writer.md) | log | — |
| [2026-12-14-prompt-TOOL-dLinkedLibrary-101-rev2-brief.md](../prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-101-rev2-brief.md) | journal | — |
| [2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round1.md](../reviews/2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round1.md) | diff-review | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-26 TOOL-dLinkedLibrary-27 TOOL-dLinkedLibrary-35 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-102 TOOL-dLinkedLibrary-103 TOOL-dLinkedLibrary-104 TOOL-dLinkedLibrary-105 TOOL-dLinkedLibrary-106 TOOL-dLinkedLibrary-107 TOOL-dLinkedLibrary-108 TOOL-dLinkedLibrary-109 |
| [2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round2.md](../reviews/2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round2.md) | diff-review | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-26 TOOL-dLinkedLibrary-27 TOOL-dLinkedLibrary-28 TOOL-dLinkedLibrary-29 TOOL-dLinkedLibrary-30 TOOL-dLinkedLibrary-31 TOOL-dLinkedLibrary-32 TOOL-dLinkedLibrary-33 TOOL-dLinkedLibrary-34 TOOL-dLinkedLibrary-35 TOOL-dLinkedLibrary-36 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-102 TOOL-dLinkedLibrary-103 TOOL-dLinkedLibrary-104 TOOL-dLinkedLibrary-105 TOOL-dLinkedLibrary-106 TOOL-dLinkedLibrary-107 TOOL-dLinkedLibrary-108 TOOL-dLinkedLibrary-109 TOOL-dLinkedLibrary-110 TOOL-dLinkedLibrary-111 |

<!-- /gen:spec-records -->

## 1. Goal

The spec audit of units 92 to 96
(`memory/builds/dLinkedLibrary/reviews/2026-10-27-review-TOOL-dLinkedLibrary-92-spec-audit.md`) confirmed
finding **id 29 at HIGH**, report item **H2**. Id 10 shares the item and is its own unit,
`TOOL-dLinkedLibrary-98`.

The defect, as rev-1 read it: `TOOL-dLinkedLibrary-96` AC8's red clause, "the raw mode decodes or folds,
or the default changes for an existing caller", named two breaks of a `raw` mode of
`tools/memory-tree/tree_lib.py#read_blobs_at` and staged neither, so neither arm was ever seen red (id 29).
This unit was promoted to stage a folding and a decoding `raw` branch against unit 98's blob (S1, S2), add
a blob without `FF` on which the default path's text is observable (S3), stage a default path that stops
folding (S4), and amend 96's ledger (S5).

**No row stays to build at rev-2.** Rev-2 re-read every row at the run head `4b5a63a17`, where unit 96 is
at rev-4, committed at `aa5f5875c`, with only its S15 left to build, and unit 98 is `WONTDO` at rev-2.

- `tools/memory-tree/tree_lib.py#read_blobs_at` takes no `raw` keyword, and 96 rev-4 gives its S8 and AC8
  no row, so no raw branch exists for S1 and S2 to stage a copy of, and no AC8 red clause for S5 to record.
- The census does not read through `read_blobs_at`. It gets a CI file's text from
  `tools/memory-tree/adopt_program.py#read_blob`, a `git show` through
  `tools/memory-tree/adopt_program.py#run_git`, whose text-mode decode folds every CR before
  `tools/memory-tree/adopt_program.py#read_ci_jobs` reads a line, so S3 and S4's default path is not the
  census route either.
- Unit 98's S1 blob and S2 precondition, which S1 and S3 read against, carry no row at 98 rev-2.

The finding does not reach the census by the route the tree builds: §4's probe stages both of the
finding's breaks on that route, a read that keeps every CR and a `read_ci_jobs` that also stops folding,
and reads every `FX_CI_BOM_TREES` case to the same rows as the built read.

**Retired by F2.** §8 F2 gives the unit no build, and the status is `WONTDO`, as `TOOL-dLinkedLibrary-92`,
`TOOL-dLinkedLibrary-98` and `TOOL-dLinkedLibrary-99` were retired. The main loop runs `--rescope`.

## 2. Scope (IN)

Each row of rev-1, re-read at `4b5a63a17` by this revision's probe (§4 Evidence). No row stays to build:
each is NOT OBSERVED here and carries no criterion, and a pass writes nothing for it.

| Row | Verdict | Evidence |
|---|---|---|
| S1 | no subject | No raw branch exists to copy: `read_blobs_at` takes no `raw` keyword, and 98's blob carries no row. |
| S2 | no subject | As S1: a decoding raw branch has no real branch to stand beside. |
| S3 | no subject; no verdict to guard, §8 F2 | It reads 98 S1 and S2, which 98 rev-2 retired; the default path is not the census route. |
| S4 | no subject; no verdict to guard, §8 F2 | It stages a default that stops folding; on the census route that break moves no row (§4). |
| S5 | no subject | 96's ledger certifies no AC8, so no amendment records its arms. |

- **S1** — The folding red. No subject: it copies the `raw` branch of
  `tools/memory-tree/tree_lib.py#read_blobs_at`, whose signature at the head holds only `root` and
  `requests` (`tools/memory-tree/tree_lib.py@dc8785495452:727`), and runs 98's probe, which 98 rev-2 gives
  no row. This only extends the staged reds of 96's raw read, which 96 rev-4 does not build. NOT OBSERVED:
  no row stays to build.
- **S2** — The decoding red. No subject, as S1: there is no raw return for a decoding copy to change.
  NOT OBSERVED: no row stays to build.
- **S3** — The default arm, made discriminating. No subject: its blob is "proved by 98 S1 and S2", and
  98 rev-2 builds neither, nor can it keep them under 96 rev-4, which leaves no raw read to observe. The
  default path's one decode folds CR LF (`tools/memory-tree/tree_lib.py@dc8785495452:779`; rev-1 cited it at
  line 364, PINNED, 2026-10-27), but no census reader calls it. NOT OBSERVED: §8 F2 gives it no build.
- **S4** — The default red. No subject: on the census route a read that stops folding returns the same
  rows for every `FX_CI_BOM_TREES` case (§4), so its staged red would change no verdict. NOT OBSERVED:
  §8 F2 gives it no build.
- **S5** — The record. No subject: 96's ledger gains no AC8 line at rev-4, so no amendment records its
  two arms. NOT OBSERVED: nothing is certified over an unstaged arm.

## 3. Non-goals (OUT)

- How the blob keeps its CRs and the precondition before the read: id 10, `TOOL-dLinkedLibrary-98`,
  retired `WONTDO` at its rev-2.
- A repo-wide check that a staged red exists for every arm a red clause names: the report's left-shift
  class, a separate mechanism this unit does not build.
- The rescope of this unit and the mirrors that name it: the main loop's `--rescope`.

### Edges

- **consumes-from** `TOOL-dLinkedLibrary-96` — S8's `raw` keyword and AC8's red clause, whose two named breaks rev-1's S1 to S4 staged; at 96 rev-4 S8 and AC8 carry no row, no `raw` keyword is built and the census reads through `tools/memory-tree/adopt_program.py#read_blob`, so the edge no longer reads true and no pass of this unit stages them (id 29)
- **consumes-from** `TOOL-dLinkedLibrary-98` — S1's filter-free blob and S2's precondition, which rev-1's S1 and S3 read the staged copies against; at 98 rev-2 neither carries a row, so the edge no longer reads true of what this revision keeps (id 29)

## 4. Design

### Evidence

Rev-2's probe ran on 2026-12-14 at `4b5a63a17`. It extracted the head's `tools/` by `git archive` under a
scratch root in `%TEMP%`, loaded `tools/memory-tree/adopt_program.py` (blob `40cd5edbf62c`) under
`python -I` by its path, with `tools/memory-tree/tree_lib.py` (blob `dc8785495452`) beside it, and read each
case of `tools/memory-tree/adopt_program.py#FX_CI_BOM_TREES` four ways through
`tools/memory-tree/adopt_program.py#read_ci_jobs`: (a) its text with CR LF folded, as the built read gives
it; (b) its written text with every CR kept, the break where the read stops folding; (c) the same text
through a copy of `read_ci_jobs` whose own `.replace("\r\n", "\n")` is removed, the break where both folds
stop; (d) the census's own route, the case committed by
`tools/memory-tree/adopt_program.py#write_fixture` and read back by
`tools/memory-tree/adopt_program.py#read_blob`.

| Case | Written | Blob, `write_fixture` | Text, `read_blob` | Rows, reads (a) to (d) |
|---|---|---|---|---|
| `TOOL-dLinkedLibrary-90 AC1` | 7 CRs (DERIVED, §4's probe) | 7 CRs | 0 CRs | equal, and the case's own states |
| `TOOL-dLinkedLibrary-90 AC2` | 6 CRs (DERIVED, §4's probe) | 6 CRs | 0 CRs | equal, and the case's own states |
| `TOOL-dLinkedLibrary-90 AC3` | 11 CRs (DERIVED, §4's probe) | 11 CRs | 0 CRs | equal, and the case's own states |

- Read (c) holds because `read_ci_jobs` strips each line's right end in its one split
  (`tools/memory-tree/adopt_program.py@40cd5edbf62c:302`), which drops a kept closing CR, so neither fold
  on the route decides a row.
- The census reads a CI file at `tools/memory-tree/adopt_program.py@40cd5edbf62c:589`, inside
  `tools/memory-tree/adopt_program.py#scan_practices`, by `read_blob`, which returns
  `run_git(root, "show", ...)` (`tools/memory-tree/adopt_program.py@40cd5edbf62c:157`), and `run_git` runs
  git with `text=True` (`tools/memory-tree/adopt_program.py@40cd5edbf62c:150`).
- `git grep -n "ci_lines\|raw=True" -- tools` prints no raw read at `4b5a63a17`, and every
  `read_blobs_at` caller is outside the census: no `tools/memory-tree/adopt_program.py` line calls it.
- Between `4b5a63a17` and the worktree head `80d3d7b09`, only unit 95's `read_flow_step` change touches
  `tools/memory-tree/adopt_program.py`, and no line of the read route.

### Files touched (estimate)

- none: §8 F2 leaves no row to build.

### Alternatives rejected

- **Staging the two breaks on the census route as a durable plant.** §4's probe shows neither break moves
  a row, so its red changes no verdict; the charter's yagni rule vetoes it, §8 F2.
- **Building rev-1's staged copies over a new `raw` keyword.** It would build 96 S8's keyword, which 96
  rev-4 dropped, to stage reds for a read no census path takes; §8 F2.

## 5. Production-readiness checklist

- security — N/A: no row builds; the census reads CR LF and LF files to the same rows.
- perf / scale — N/A: no row builds.
- error / empty / loading states — N/A: no row builds.
- observability — N/A: no reason changes.
- risks — none: the finding's raw read is not the census's route, by §4's probe.
- testing — N/A: §4's probe stages both breaks on the census route.
- migration — N/A: no row builds.
- user docs — none under `help/`: nothing moves.

## 6. Acceptance criteria

N/A — no row stays to build at `4b5a63a17`. No raw read, staged copy or AC8 line exists for a criterion to
observe, and §4's probe reads every BOM-led CR LF case to the same rows under both of the finding's breaks.

## 7. Gates

`memory hygiene` · `spec tokens (a spec's own names resolve)`

No new arm: §8 F2 leaves no row to build, so rev-1's staged copies are not run and no arm is added.

## 8. Open questions

- **F1 — Which binding line does a unit the spec audit promoted carry?** Options: (a) `**Derived:**`
  naming `PLAY-dClosedLoop-2`; (b) a `part k/n` carry of the repaired unit's clause. (b) splits a clause
  unit 8 carries whole; veto 1 discards it. RESOLVED (agent, 2026-10-27, delegated): (a), rung 3, the
  precedent `TOOL-dTotalRecall-40` set for this chain. widens: none · relaxes: none
- **F2 — Does id 29 still reach the census, and does any row earn a build at `4b5a63a17`?** Options:
  (a) none does: S1 and S2 stage copies of a raw branch 96 rev-4 does not build, S3 rests on 98 S1 and S2,
  which 98 rev-2 retired, S4's default path is not the census route, and S5 amends an AC8 line 96 rev-4
  gives no row; the census reads through `tools/memory-tree/adopt_program.py#read_blob`, and §4's probe
  reads both of the finding's breaks on that route to the built rows, so the unit retires `WONTDO` with
  the main loop running `--rescope`; (b) keep one row staging the two breaks on the census route as a
  plant; (c) build rev-1's staged copies over a new `raw` keyword. (b) stages breaks that move no row, so
  its red changes no verdict, and (c) builds a keyword no census path reads: the charter's yagni rule
  vetoes both. RESOLVED (agent, 2026-12-14, delegated): (a), the one surviving option. options: (a) ·
  pick: (a) · admitted-by: principle.p18 · widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-27 · initial draft, promoted from the spec audit of units 92 to 96, id 29 (HIGH, item
  H2, which id 10 shares).
- rev-2 · 2026-12-14 · §1, §2 S1 to S5 and its row table, §3 and its Edges, §4, §5, §6 AC1 to AC3, §7,
  §8 F2, §10 · re-read at `4b5a63a17` per `2026-12-14-prompt-TOOL-dLinkedLibrary-101-rev2-brief`, items R1
  to R3. R1: unit 96 is at rev-4, committed at `aa5f5875c`, keeping only S15; no `raw` keyword or
  `ci_lines` is built, the census reads through `read_blob` and `run_git`, and 98 rev-2 keeps neither S1
  nor S2, so S1 to S5 have no subject. R2: §4's probe stages both breaks on the census route and reads
  every `FX_CI_BOM_TREES` case to the built rows, so F2 retires the finding with its reason. R3: neither
  consumes-from edge reads true of what this revision keeps; both stay, reworded, as the mirrors of 96
  rev-4's and 98 rev-2's hands-off edges to this unit, which read true. No row stays to build; F2 retires
  the unit `WONTDO`. Mirrors moved: none; unit 102 names no edge, row or criterion against this unit, only
  its §3 line naming units 97 to 101 as the audit's other HIGH findings, which still reads true.

## 10. Reuse audit

At rev-2 no row builds, so no seam is extended. The seam rev-1 would have extended is 96 AC8's probe of
`tools/memory-tree/tree_lib.py#read_blobs_at`, which 96 rev-4 does not build; the census's own reader is
`tools/memory-tree/adopt_program.py#read_blob` over `tools/memory-tree/adopt_program.py#run_git`, and its
fixture commit is `tools/memory-tree/adopt_program.py#write_fixture`, both reused unchanged by §4's probe.
`git grep -n "ci_lines\|raw=True" -- tools` finds no raw read, so no existing seam fits beyond the reader
and the fixture that already hold the finding's route.

Recall terms used: `git grep -n "read_blobs_at\|ci_lines\|raw=True" -- tools`, and rev-1's
`python tools/memory-recall/query.py "how does a scratch repository keep crlf bytes for a raw blob read" --terms "read_blobs_at raw crlf autocrlf scratch repository hash-object no-filters cat-file od precondition"`.
