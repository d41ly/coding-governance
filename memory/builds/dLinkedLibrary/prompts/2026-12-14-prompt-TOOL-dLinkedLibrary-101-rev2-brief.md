**Serves:** journal TOOL-dLinkedLibrary-101
**Caused-by:** TOOL-dLinkedLibrary-101

# Revision brief — TOOL-dLinkedLibrary-101, rev-2 against unit 96 at its rev-4

## The prompt

> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

> Specs ahead of builds: run spec re-alignment for the next units in parallel, ahead of their builds, so specs are ready when a builder frees up.

— the owner, 2026-12-06, during the run.

## The brief

### Goal

Revise `memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-101.md` (rev-1) to rev-2 at the run
branch's head `4b5a63a17`, so its build pass reads the census as built. The status stays `DEFERRED` until its
dispatch; a row the built tree already holds, or whose subject no unit builds, carries no row, and if none is left
to build, retire the unit instead, as units 92 and 99 were.

### Items

- **R1 — unit 96 is at rev-4, committed at `aa5f5875c`.** Its rev-4 keeps only its S15 and holds no row for its S5,
  S6 or S8, nor for its AC6 or AC8: unit 90 at rev-4 built no `ci_lines`, no decode walk exists, and
  `tools/memory-tree/tree_lib.py#read_blobs_at` has no `raw` keyword, nor does the census read through it. Read at
  the head how `tools/memory-tree/adopt_program.py#read_ci_jobs` and its callers get a CI file's text, and re-decide
  S1 to S5 of this unit on what the tree holds. Unit 98 is re-aligned at the same head and rests on the same rows of 96, so decide each row that consumes 98 S1 or S2 on whether 98 can keep them under R1. A row that only extends the staged reds of the raw read of unit 96 has no subject.
- **R2 — the finding.** If the defect this unit's finding names still reaches the census by the route the tree does
  build, say so in section 8 as a fork, resolved under the delegated mandate: keep a row that closes it against the
  built route, or retire it with the reason. Probe with `python -I` over scratch trees under `%TEMP%/<short>` where
  a reading decides it.
- **R3 — the mirrors.** Say whether its consumes-from edges to units 96 and 98 still read true of what this revision keeps, and name every moved
  mirror in the return, unit 102's among them.

- The spec format's checks apply: cite every `file#symbol` by its full tracked path, write no numeric fact without an
  id, a path#symbol, PINNED or DERIVED on its line, and cite a build-method section by its `doc.` alias tag. A choice
  the items leave open is a fork in section 8, resolved under the delegated mandate, its mark
  `RESOLVED (agent, YYYY-MM-DD, delegated)`.
- List R1 to R3 and this brief in the section 9 rev-2 line, and say outright in the spec which rows stay to build.

### Acceptance

- Unit 101 is at rev-2, or WONTDO with its retirement recorded in section 8; its section 9 rev-2 line names this brief.
- `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <the spec>` exits 0.
- `python tools/check-spec-tokens.py --spec <the spec>` resolves its names.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-101` admits it.

### Gates

Run no gate leg, no suite and no bar beyond the checks above.

### Non-goals

- Code. A builder runs after this, or the unit retires.
- Any spec but unit 101; a mirror it moves is named in the return.
