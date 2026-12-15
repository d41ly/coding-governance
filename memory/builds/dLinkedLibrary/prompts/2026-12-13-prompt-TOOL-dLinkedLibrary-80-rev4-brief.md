**Serves:** journal TOOL-dLinkedLibrary-80
**Caused-by:** TOOL-dLinkedLibrary-80

# Revision brief — TOOL-dLinkedLibrary-80, rev-4 against the units it repairs as they now stand

## The prompt

> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

> Specs ahead of builds: run spec re-alignment for the next units in parallel, ahead of their builds, so specs are ready when a builder frees up.

— the owner, 2026-12-06, during the run.

## The brief

### Goal

Revise `memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-80.md` (rev-3) to rev-4 at the run
branch's head `4594a443c`, so its build pass reads every unit it repairs as that unit now stands. The status stays
`DEFERRED` until its dispatch; a row the built tree already holds, or whose repaired unit retired, carries no row,
and if none is left to build, retire the unit instead, as unit 57 was.

### Items

- **R1 — the retired units.** `TOOL-dLinkedLibrary-66` and `-68` are WONTDO, each by its own section 8. Every row
  completing one of them (S21, S22, S23, S24, S25 and their criteria, per the Edges bullets) is re-read: say for each
  whether it still stands on code another unit built, or goes with the retired unit. Unit 68's row-grammar read of
  `derive_log_departures` is never built.
- **R2 — unit 74 is at rev-6.** Read its spec rev-6 as the contract its pass builds to: it keeps four rows (S14,
  S18 narrowed, S21, S26 re-written onto unit 64 rev-7 S14), its S16 moved into unit 64 rev-7 S13, and its hands-off
  bullet to this unit marks each handed row as built there, moved to unit 64, or held. Every row of this unit
  consuming a 74 row (S1 to S4, S7 to S10, S12 to S15, S26 to S28) is re-read against that bullet.
- **R3 — the closed units.** `TOOL-dLinkedLibrary-64` (rev-7, its S13 on `set_region` rather than
  `splice_region`), `-67`, `-69`, `-71` and `-72` are CLOSED. Re-observe each row completing one of them (S3, S13,
  S16 to S20, S29, S30, and S1's population) against the code and its acceptance ledger: still owed, already holds,
  or a seam the unit built differently, re-cited to where it now sits.
- **R4 — unit 75 is unbuilt at rev-2.** S5 and S6 re-run 75's predicate; keep them contingent on 75 as its spec
  now stands, re-read against that spec.
- **R5 — every other row.** Re-observe each remaining row and criterion at `4594a443c`: a criterion already green
  there carries no row.
- **R6 — the mirrors.** Unit 86's S19 reads an AC12 amendment line in 74's ledger that 74 rev-6 no longer writes;
  name in the return any Edges mirror this revision moves, and edit no other spec.
- The spec format's checks apply: cite every `file#symbol` by its full tracked path, write no numeric fact without an
  id, a path#symbol, PINNED or DERIVED on its line, and cite a build-method section by its `doc.` alias tag. A choice
  the items leave open is a fork in section 8, resolved under the delegated mandate, its mark
  `RESOLVED (agent, YYYY-MM-DD, delegated)`.
- List R1 to R6 and this brief in the section 9 rev-4 line, and say outright in the spec which rows stay to build.

### Acceptance

- Unit 80 is at rev-4, or WONTDO with its retirement recorded in section 8; its section 9 rev-4 line names this brief.
- `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <the spec>` exits 0.
- `python tools/check-spec-tokens.py --spec <the spec>` resolves its names.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-80` admits it.

### Gates

Run no gate leg, no suite and no bar beyond the checks above.

### Non-goals

- Code. A builder runs after this, or the unit retires.
- Any spec but unit 80; a mirror it moves is named in the return.
