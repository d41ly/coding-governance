**Serves:** journal TOOL-dLinkedLibrary-90
**Caused-by:** TOOL-dLinkedLibrary-90

# Revision brief — TOOL-dLinkedLibrary-90, rev-4 against units 84 and 86 as built

## The prompt

> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

> Specs ahead of builds: run spec re-alignment for the next units in parallel, ahead of their builds, so specs are ready when a builder frees up.

— the owner, 2026-12-06, during the run.

## The brief

### Goal

Revise `memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-90.md` (rev-3) to rev-4 at the run
branch's head `684b91c40`, so its build pass reads the census CI readers as built. The status stays `DEFERRED` until its
dispatch; a row the built tree already holds carries no row, and if none is left to build, retire the unit instead,
as units 57 and 75 were.

### Items

- **R1 — unit 86 is CLOSED, merged at `efa81e2af`, at its rev-4.** Its rev-4 held its S2 (the per-line CR strip) by
  the built reader and built none of S2's or AC2's CRLF plants (its section 8 F2): read its section 2 table. So 90's
  consumes-from edge to 86 names rows that were never built as 86 rows. Read how `tools/memory-tree/adopt_program.py`
  decodes and splits a CI file at the head, every dialect's reader included: is there already one decode path, does
  it strip CR, and does a leading U+FEFF survive it? Probe a BOM-led CRLF file in each dialect S3 names with
  `python -I` over scratch trees and say what each job reads. Re-decide S1, S2 and S3 on what the probe shows.
- **R2 — unit 84 is CLOSED.** Read its global `before_script:` reading at the head and say whether S3's BOM-led
  GitLab plant still grades through it.
- **R3 — the plants.** Say whether any built case of `FX_CI_STATES` or `FX_CI_APPLIED_BLOCKS` already plants a
  BOM-led or CRLF tree, and which of S3's three plants is new.
- **R4 — the mirrors.** The Edges block names units 92, 93, 96 and 102 as hands-off; say whether each still reads
  true of what this revision keeps, and name a moved mirror in the return.
- The spec format's checks apply: cite every `file#symbol` by its full tracked path, write no numeric fact without an
  id, a path#symbol, PINNED or DERIVED on its line, and cite a build-method section by its `doc.` alias tag. A choice
  the items leave open is a fork in section 8, resolved under the delegated mandate, its mark
  `RESOLVED (agent, YYYY-MM-DD, delegated)`.
- List R1 to R4 and this brief in the section 9 rev-4 line, and say outright in the spec which rows stay to build.

### Acceptance

- Unit 90 is at rev-4, or WONTDO with its retirement recorded in section 8; its section 9 rev-4 line names this brief.
- `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <the spec>` exits 0.
- `python tools/check-spec-tokens.py --spec <the spec>` resolves its names.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-90` admits it.

### Gates

Run no gate leg, no suite and no bar beyond the checks above.

### Non-goals

- Code. A builder runs after this, or the unit retires.
- Any spec but unit 90; a mirror it moves is named in the return.
