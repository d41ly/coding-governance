**Serves:** journal TOOL-dLinkedLibrary-74
**Caused-by:** TOOL-dLinkedLibrary-74

# Revision brief — TOOL-dLinkedLibrary-74, rev-6 against the units it repairs as they now stand

## The prompt

> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

> Specs ahead of builds: run spec re-alignment for the next units in parallel, ahead of their builds, so specs are ready when a builder frees up.

— the owner, 2026-12-06, during the run.

## The brief

### Goal

Revise `memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-74.md` (rev-5) to rev-6 at the run
branch's head `040f241b8`, so its build pass reads every unit it repairs as that unit now stands. The status stays
`DEFERRED` until its dispatch; a row the built tree already holds, or whose repaired unit retired, carries no row,
and if none is left to build, retire the unit instead, as unit 57 was.

### Items

- **R1 — the retired units.** `TOOL-dLinkedLibrary-54`, `-56`, `-57`, `-58`, `-59`, `-66` and `-68` are WONTDO,
  each by its own section 8. Every row completing one of them (S1 to S6, S11, S12, S15, S17, S25, S27, S28, S29 and
  their criteria, per the Edges bullets) is re-read: say for each whether it still stands on code another unit
  built, or goes with the retired unit. Unit 59's order check and docstring (S5, S6) and unit 68's `derive_row_re`
  read are never built.
- **R2 — the closed units.** `TOOL-dLinkedLibrary-19`, `-55`, `-60`, `-61`, `-63`, `-65` and `-67` are CLOSED.
  Re-observe each row completing one of them against the code and its acceptance ledger: still owed, already
  holds, or a seam the unit built differently, re-cited to where it now sits.
- **R3 — unit 64 is building at rev-7.** Read its spec rev-7 as the contract its pass builds to: S13 lands on
  `set_region` rather than `splice_region`, and its section 8 F3 rejects rev-6's `id_value_re` copy, so this
  unit's S26 and AC22, which build on that copy, are re-written or dropped; S16, S22 and AC12 are re-read against
  rev-7's held rows.
- **R4 — every other row.** Re-observe each remaining row and criterion at `040f241b8`: a criterion already green there
  carries no row.
- The spec format's checks apply: cite every `file#symbol` by its full tracked path, write no numeric fact without an
  id, a path#symbol, PINNED or DERIVED on its line, and cite a build-method section by its `doc.` alias tag. A choice
  the items leave open is a fork in section 8, resolved under the delegated mandate, its mark
  `RESOLVED (agent, YYYY-MM-DD, delegated)`.
- List R1 to R4 and this brief in the section 9 rev-6 line, and say outright in the spec which rows stay to build.

### Acceptance

- Unit 74 is at rev-6, or WONTDO with its retirement recorded in section 8; its section 9 rev-6 line names this brief.
- `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <the spec>` exits 0.
- `python tools/check-spec-tokens.py --spec <the spec>` resolves its names.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-74` admits it.

### Gates

Run no gate leg, no suite and no bar beyond the checks above.

### Non-goals

- Code. A builder runs after this, or the unit retires.
- Any spec but unit 74, save an Edges mirror the revision moves, named in the return; unit 80 is re-aligned after
  this one.
