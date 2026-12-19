**Serves:** journal TOOL-dLinkedLibrary-75
**Caused-by:** TOOL-dLinkedLibrary-75

# Revision brief — TOOL-dLinkedLibrary-75, rev-3 against the units it repairs as they now stand

## The prompt

> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

> Specs ahead of builds: run spec re-alignment for the next units in parallel, ahead of their builds, so specs are ready when a builder frees up.

— the owner, 2026-12-06, during the run.

## The brief

### Goal

Revise `memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-75.md` (rev-2) to rev-3 at the run
branch's head `a92696c8e`, so its build pass reads every unit it repairs as that unit now stands. The status stays
`DEFERRED` until its dispatch; a row the built tree already holds, or whose repaired unit retired, carries no row,
and if none is left to build, retire the unit instead, as unit 57 was.

### Items

- **R1 — unit 74 is at rev-6, and building.** Read its spec rev-6 as the contract its pass builds to: its S20, the
  tag sweep this unit's S1 re-reads, is held by the built tree there, and its AC16 carries no row. Re-read S1, S2
  and S3 against that: whether a hyphenated tag the predicate admits survives at the head, and whether the plant
  still guards a class the tree can regress into.
- **R2 — the closed units.** `TOOL-dLinkedLibrary-19` and `-60` are CLOSED: their reuse-tag writers are the code
  this unit's predicate grades. Re-observe each row against that code and their acceptance ledgers.
- **R3 — unit 80 is at rev-4.** It keeps S5 and S6, which re-run this unit's predicate and plant at its own tip;
  say whether its consumes-from bullet still reads true of what this revision keeps, and name a moved mirror in
  the return.
- **R4 — every other row.** Re-observe each remaining row and criterion at `a92696c8e`: a criterion already green
  there carries no row.
- The spec format's checks apply: cite every `file#symbol` by its full tracked path, write no numeric fact without an
  id, a path#symbol, PINNED or DERIVED on its line, and cite a build-method section by its `doc.` alias tag. A choice
  the items leave open is a fork in section 8, resolved under the delegated mandate, its mark
  `RESOLVED (agent, YYYY-MM-DD, delegated)`.
- List R1 to R4 and this brief in the section 9 rev-3 line, and say outright in the spec which rows stay to build.

### Acceptance

- Unit 75 is at rev-3, or WONTDO with its retirement recorded in section 8; its section 9 rev-3 line names this brief.
- `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <the spec>` exits 0.
- `python tools/check-spec-tokens.py --spec <the spec>` resolves its names.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-75` admits it.

### Gates

Run no gate leg, no suite and no bar beyond the checks above.

### Non-goals

- Code. A builder runs after this, or the unit retires.
- Any spec but unit 75; a mirror it moves is named in the return.
