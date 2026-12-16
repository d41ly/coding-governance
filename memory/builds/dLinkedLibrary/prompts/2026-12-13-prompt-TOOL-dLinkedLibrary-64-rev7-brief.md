**Serves:** journal TOOL-dLinkedLibrary-64
**Caused-by:** TOOL-dLinkedLibrary-64

# Revision brief — TOOL-dLinkedLibrary-64, rev-7 against unit 52 as built

## The prompt

> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

> Specs ahead of builds: run spec re-alignment for the next units in parallel, ahead of their builds, so specs are ready when a builder frees up.

— the owner, 2026-12-06, during the run.

## The brief

### Goal

Revise `memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-64.md` (rev-6) to rev-7 at the run
branch's head `4f7382255`, so its build pass reads units 52, 53 and the kits they touched as they now stand. The
status stays `DEFERRED` until its dispatch; a row the built tree already holds carries no row, and if none is left
to build, retire the unit instead, as unit 57 was.

### Items

- **R1 — unit 52 is CLOSED.** `TOOL-dLinkedLibrary-52` built at `82d2575bf` (its round-1 code minors, 31 open rows,
  the commit `7ff956656` and its checklist commit), merged at `a1f8160a2`, and closed at `b2bd268da`. Every row of
  this unit that completes a row of 52 (S7, S13, S15, S19, S23 and their criteria, per the Edges bullet) is re-read
  against the code and the acceptance ledger
  `memory/builds/dLinkedLibrary/build/2026-12-13-build-TOOL-dLinkedLibrary-52-acceptance-ledger.md` as built: say
  for each whether it is still owed, already holds, or names a seam 52 built differently.
- **R2 — every other row.** Re-observe each of S1 to S23 and AC1 to AC17 at `4f7382255`: a criterion already green
  there carries no row, and a row whose seam moved is re-cited to where it now sits.
- **R3 — unit 59 is WONTDO** (`3459c2c0e`, its section 8 F2). Drop or re-word any row or cite that names it.
- The spec format's checks apply: cite every `file#symbol` by its full tracked path, write no numeric fact without an
  id, a path#symbol, PINNED or DERIVED on its line, and cite a build-method section by its `doc.` alias tag. A choice
  the items leave open is a fork in section 8, resolved under the delegated mandate, its mark
  `RESOLVED (agent, YYYY-MM-DD, delegated)`.
- List R1 to R3 and this brief in the section 9 rev-7 line, and say outright in the spec which rows stay to build.

### Acceptance

- Unit 64 is at rev-7, or WONTDO with its retirement recorded in section 8; its section 9 rev-7 line names this brief.
- `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <the spec>` exits 0.
- `python tools/check-spec-tokens.py --spec <the spec>` resolves its names.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-64` admits it.

### Gates

Run no gate leg, no suite and no bar beyond the checks above.

### Non-goals

- Code. A builder runs after this, or the unit retires.
- Any spec but unit 64, save an Edges mirror the revision moves, named in the return.
