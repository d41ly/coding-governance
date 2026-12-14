# TOOL-dLinkedLibrary-98 — the raw blob read is observed over a blob proved to hold its CR LF bytes

**Status:** WONTDO · rev-2 · 2026-12-14 · node d · Tier-2 · base 5fede642 · streams tooling · order 38 · advances TOOL-dLinkedLibrary-26 · retired by F2, TOOL-dLinkedLibrary-96 at rev-4 builds no raw read for this unit to observe

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md) | log | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-10-27-build-TOOL-dLinkedLibrary-98-deviation-981.md](../build/2026-10-27-build-TOOL-dLinkedLibrary-98-deviation-981.md) | deviation | — |
| [2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md](../prompts/2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-12-14-prompt-TOOL-dLinkedLibrary-98-1-prompt-writer.md](../prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-98-1-prompt-writer.md) | log | — |
| [2026-12-14-prompt-TOOL-dLinkedLibrary-98-2-spec-writer.md](../prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-98-2-spec-writer.md) | log | — |
| [2026-12-14-prompt-TOOL-dLinkedLibrary-98-rev2-brief.md](../prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-98-rev2-brief.md) | journal | — |
| [2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round2.md](../reviews/2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round2.md) | diff-review | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-26 TOOL-dLinkedLibrary-27 TOOL-dLinkedLibrary-28 TOOL-dLinkedLibrary-29 TOOL-dLinkedLibrary-30 TOOL-dLinkedLibrary-31 TOOL-dLinkedLibrary-32 TOOL-dLinkedLibrary-33 TOOL-dLinkedLibrary-34 TOOL-dLinkedLibrary-35 TOOL-dLinkedLibrary-36 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 TOOL-dLinkedLibrary-103 TOOL-dLinkedLibrary-104 TOOL-dLinkedLibrary-105 TOOL-dLinkedLibrary-106 TOOL-dLinkedLibrary-107 TOOL-dLinkedLibrary-108 TOOL-dLinkedLibrary-109 TOOL-dLinkedLibrary-110 TOOL-dLinkedLibrary-111 |

<!-- /gen:spec-records -->

## 1. Goal

The spec audit of units 92 to 96
(`memory/builds/dLinkedLibrary/reviews/2026-10-27-review-TOOL-dLinkedLibrary-92-spec-audit.md`) confirmed
finding **id 10 at HIGH**, report item **H2**. Id 29 shares the item and is its own unit,
`TOOL-dLinkedLibrary-101`.

The defect, as rev-1 read it: `TOOL-dLinkedLibrary-96` AC8 was to commit a blob holding a UTF-8 BOM, CR LF
line ends and a byte `FF` by a plain `git add`, and assert that a `raw` mode of
`tools/memory-tree/tree_lib.py#read_blobs_at` returns exactly the committed bytes. Under `core.autocrlf`
the add folds every CR, so a `raw` mode that still folds CR LF would pass: AC8 would certify CR preservation
it never exercised (id 10). This unit was promoted to write that blob filter-free (S1), prove its CRs in
the object before the read (S2), compare the raw return with the bytes written (S3), and amend 96's ledger
(S4).

**No row stays to build at rev-2.** Rev-2 re-read every row at the run head `4b5a63a17`, where unit 96 is
at rev-4, committed at `aa5f5875c`, with only its S15 left to build.

- `tools/memory-tree/tree_lib.py#read_blobs_at` takes no `raw` keyword, and no `ci_lines` reader exists.
  Unit 90 at rev-4 built none, and 96 rev-4 gives its S5, S6, S8, AC6 and AC8 no row, so no probe exists
  for S1 to S3 to correct and no AC8 line for S4 to amend.
- The census does not read through `read_blobs_at`. It gets a CI file's text from
  `tools/memory-tree/adopt_program.py#read_blob`, a `git show` through
  `tools/memory-tree/adopt_program.py#run_git`, whose text-mode decode folds every CR before
  `tools/memory-tree/adopt_program.py#read_ci_jobs` reads a line.

The finding does not reach the census by the route the tree builds: §4's probe reads every
`FX_CI_BOM_TREES` case to the same rows whether its blob kept its CRs or lost them at `git add`, and the
census fixture's own commit keeps them.

**Retired by F2.** §8 F2 gives the unit no build, and the status is `WONTDO`, as `TOOL-dLinkedLibrary-92`
and `TOOL-dLinkedLibrary-99` were retired. The main loop runs `--rescope`.

## 2. Scope (IN)

Each row of rev-1, re-read at `4b5a63a17` by this revision's probe (§4 Evidence). No row stays: each is
NOT OBSERVED here and carries no criterion, and a pass writes nothing for it.

| Row | Verdict | Evidence |
|---|---|---|
| S1 | no subject | It rewrites 96 AC8's probe, which carries no row at 96 rev-4; the census fixture already commits its CR LF plants with every CR kept. |
| S2 | no subject; no verdict to guard, §8 F2 | It guards a raw read no unit builds, and on the census route a lost CR changes no row. |
| S3 | no subject | `read_blobs_at` takes no `raw` keyword, so there is no raw return to compare. |
| S4 | no subject | 96's ledger certifies no AC8, so no amendment re-answers it. |

- **S1** — The blob, written filter-free. No subject: it corrects how 96 AC8's probe writes its blob, and
  96 rev-4 gives AC8 no row. The census fixture's commit,
  `tools/memory-tree/adopt_program.py#write_fixture`, sets `core.autocrlf` to `false` in its seed
  repository ahead of its `add -A` (`tools/memory-tree/adopt_program.py@40cd5edbf62c:1478`), and §4's
  probe read every CR of each `FX_CI_BOM_TREES` plant in its blob. NOT OBSERVED: no row stays to build.
- **S2** — The precondition. No subject: it stops a raw verdict over a folded blob, and no raw verdict is
  built. On the census route a blob that lost its CRs grades the same rows as one that kept them (§4), so
  a CR precondition there guards no verdict, the ground `TOOL-dLinkedLibrary-92` rev-3 retired its S2
  on. NOT OBSERVED: §8 F2 gives it no build.
- **S3** — The compare. No subject: `inspect.signature` of `tools/memory-tree/tree_lib.py#read_blobs_at`
  holds only `root` and `requests`, and its one decode folds CR LF
  (`tools/memory-tree/tree_lib.py@dc8785495452:779`). NOT OBSERVED: no raw return exists.
- **S4** — The record. No subject: 96's ledger gains no AC8 line at rev-4, so no amendment re-answers
  it. NOT OBSERVED: nothing is certified over a folded blob.

## 3. Non-goals (OUT)

- The staged red a folding `raw` branch must fail, and the default path's discriminating blob: id 29,
  `TOOL-dLinkedLibrary-101`, whose own rev-2 re-decides them.
- A fixture-builder check that every scratch repository a criterion commits into keeps its line ends:
  the report's left-shift, a separate mechanism this unit does not build.
- The rescope of this unit and the mirrors that name it: the main loop's `--rescope`.

### Edges

- **consumes-from** `TOOL-dLinkedLibrary-96` — S8's `raw` keyword and AC8's probe, which rev-1's S1 to S3 observed; at 96 rev-4 S8 and AC8 carry no row, no `raw` keyword is built and the census reads through `tools/memory-tree/adopt_program.py#read_blob`, so the edge no longer reads true and no pass of this unit observes them (id 10)
- **hands-off** `TOOL-dLinkedLibrary-101` — S1's filter-free blob and S2's precondition, which unit 101 reused for its staged folding copy and its no-`FF` default-path blob; at rev-2 no pass of this unit writes the blob or the precondition, so the edge no longer reads true of what this revision keeps (id 29)

## 4. Design

### Evidence

Rev-2's probe ran on 2026-12-14 at `4b5a63a17`. It loaded `tools/memory-tree/adopt_program.py` (blob
`40cd5edbf62c`) under `python -I` by its path, with `tools/memory-tree/tree_lib.py` (blob `dc8785495452`)
beside it, and committed each case of `tools/memory-tree/adopt_program.py#FX_CI_BOM_TREES` three ways
under a scratch root in `%TEMP%`: a plain `git add` with the repository's `core.autocrlf` at `true`, the
same at `input`, and `tools/memory-tree/adopt_program.py#write_fixture`, the census fixture's own commit.
It counted the CRs of the written bytes and of `git cat-file -p HEAD:<path>`, read the file through
`tools/memory-tree/adopt_program.py#read_blob`, the census's own call, and passed the text to
`tools/memory-tree/adopt_program.py#read_ci_jobs`.

| Case | Written | Blob, `add` at `true` | Blob, `add` at `input` | Blob, `write_fixture` | Text read | Rows |
|---|---|---|---|---|---|---|
| `TOOL-dLinkedLibrary-90 AC1` | 7 CRs (DERIVED, §4's probe) | 0 CRs | 0 CRs | 7 CRs | 0 CRs | equal across the three |
| `TOOL-dLinkedLibrary-90 AC2` | 6 CRs (DERIVED, §4's probe) | 0 CRs | 0 CRs | 6 CRs | 0 CRs | equal across the three |
| `TOOL-dLinkedLibrary-90 AC3` | 11 CRs (DERIVED, §4's probe) | 0 CRs | 0 CRs | 11 CRs | 0 CRs | equal across the three |

- Every blob kept its leading `EF BB BF` in all three commits.
- `git config --show-origin --get-all core.autocrlf` on this node now prints `input` from
  `C:/Program Files/Git/etc/gitconfig` alone (PINNED, 2026-12-14); rev-1 read `true` from two files.
  `input` folds CR LF at `git add` too, as the table's fourth column shows.
- The census reads a CI file at `tools/memory-tree/adopt_program.py@40cd5edbf62c:589`, inside
  `tools/memory-tree/adopt_program.py#scan_practices`, by `read_blob`, which returns
  `run_git(root, "show", ...)` (`tools/memory-tree/adopt_program.py@40cd5edbf62c:157`).
- `tools/memory-tree/adopt_program.py#run_git` runs git with `text=True`
  (`tools/memory-tree/adopt_program.py@40cd5edbf62c:150`), whose decode turns CR LF and a lone CR into LF,
  and `read_ci_jobs` folds CR LF again before its one split
  (`tools/memory-tree/adopt_program.py@40cd5edbf62c:302`).
- `tools/memory-tree/adopt_program.py#check_ci_census_plant` commits each case of `FX_CI_BOM_TREES` through
  `write_fixture` and runs the real census over it
  (`tools/memory-tree/adopt_program.py@40cd5edbf62c:1639`).
- `git grep -n "ci_lines\|raw=True" -- tools` prints nothing at `4b5a63a17`.

### Files touched (estimate)

- none: §8 F2 leaves no row to build.

### Alternatives rejected

- **A CR precondition in the census fixture.** It compares each plant's CR count with its blob, but a lost
  CR changes no census row, so its red changes no verdict; this is `TOOL-dLinkedLibrary-92` S2, which 92
  rev-3 retired on that ground; §8 F2.
- **Building rev-1's probe over a new `raw` keyword.** It would build 96 S8's keyword, which 96 rev-4
  dropped, to observe a read no census path takes; §8 F2.

## 5. Production-readiness checklist

- security — N/A: no row builds; the census reads CR LF and LF files to the same rows.
- perf / scale — N/A: no row builds.
- error / empty / loading states — N/A: no row builds.
- observability — N/A: no reason changes.
- risks — none: the finding's raw read is not the census's route, by §4's probe.
- testing — N/A: §4's probe reads the census route over folded and kept blobs.
- migration — N/A: no row builds.
- user docs — none under `help/`: nothing moves.

## 6. Acceptance criteria

N/A — no row stays to build at `4b5a63a17`. No raw read, probe or AC8 line exists for a criterion to
observe, and §4's probe reads every BOM-led CR LF case to the same rows whether its blob kept its CRs.

## 7. Gates

`memory hygiene` · `spec tokens (a spec's own names resolve)`

No new arm: §8 F2 leaves no row to build, so rev-1's probe is not run and no arm is added.

## 8. Open questions

- **F1 — Which binding line does a unit the spec audit promoted carry?** Options: (a) `**Derived:**`
  naming `PLAY-dClosedLoop-2`; (b) a `part k/n` carry of the repaired unit's clause. (b) splits a clause
  unit 8 carries whole; veto 1 discards it. RESOLVED (agent, 2026-10-27, delegated): (a), rung 3, the
  precedent `TOOL-dTotalRecall-40` set for this chain. widens: none · relaxes: none
- **F2 — Does id 10 still reach the census, and does any row earn a build at `4b5a63a17`?** Options:
  (a) none does: S1 to S4 correct a probe, a keyword and a ledger line 96 rev-4 gives no row, the census
  reads through `tools/memory-tree/adopt_program.py#read_blob` and never `read_blobs_at`, its fixture keeps
  every CR, and §4's probe reads a folded blob to the same rows, so the unit retires `WONTDO` with the
  main loop running `--rescope`; (b) keep one row adding a CR precondition to the census fixture against
  the built route; (c) build rev-1's probe over a new `raw` keyword. (b) certifies CR bytes
  `tools/memory-tree/adopt_program.py#run_git` folds before every reader, so its red changes no verdict,
  and (c) builds a keyword no census path reads: the charter's yagni rule vetoes both. RESOLVED (agent,
  2026-12-14, delegated): (a), the one surviving option. options: (a) · pick: (a) · admitted-by:
  principle.p18 · widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-27 · initial draft, promoted from the spec audit of units 92 to 96, id 10 (HIGH, item
  H2, which id 29 shares).
- rev-2 · 2026-12-14 · §1, §2 S1 to S4 and its row table, §3 and its Edges, §4, §5, §6 AC1 to AC3, §7,
  §8 F2, §10 · re-read at `4b5a63a17` per `2026-12-14-prompt-TOOL-dLinkedLibrary-98-rev2-brief`, items R1
  to R3. R1: unit 96 is at rev-4, committed at `aa5f5875c`, keeping only S15; no `ci_lines` or `raw`
  keyword is built, and the census reads through `read_blob` and `run_git`, so S1 to S4 have no subject.
  R2: §4's probe reads every `FX_CI_BOM_TREES` case to the same rows over a folded and a kept blob, and
  `write_fixture` keeps every CR, so F2 retires the finding with its reason. R3: the consumes-from edge
  to unit 96 no longer reads true; it stays, reworded, as the mirror of 96 rev-4's hands-off to this
  unit, which reads true. The hands-off to unit 101 no longer reads true, since no pass of this unit
  writes S1's blob or S2's precondition. No row stays to build; F2 retires the unit `WONTDO`. Mirrors
  moved: unit 101's consumes-from edge, its S1 and S3, its Rollout and its §10 seam read this unit's blob
  and probe, which no pass will build; unit 102 names no edge, row or criterion against this unit, so
  none of its mirrors moves.

## 10. Reuse audit

At rev-2 no row builds, so no seam is extended. The seam rev-1 would have extended is 96 AC8's probe of
`tools/memory-tree/tree_lib.py#read_blobs_at`, which 96 rev-4 does not build; the census's own reader is
`tools/memory-tree/adopt_program.py#read_blob` over `tools/memory-tree/adopt_program.py#run_git`, and its
fixture commit is `tools/memory-tree/adopt_program.py#write_fixture`, both reused unchanged.
`git grep -n "ci_lines\|raw=True" -- tools` finds no raw read, so no existing seam fits beyond the reader
and the fixture that already hold the finding's route.

Recall terms used: `git grep -n "read_blobs_at\|ci_lines\|raw=True\|autocrlf" -- tools/memory-tree/adopt_program.py tools/memory-tree/tree_lib.py`, and
rev-1's `python tools/memory-recall/query.py "how does a scratch repository keep crlf bytes for a raw blob read" --terms "read_blobs_at raw crlf autocrlf scratch repository hash-object no-filters cat-file od precondition"`.
