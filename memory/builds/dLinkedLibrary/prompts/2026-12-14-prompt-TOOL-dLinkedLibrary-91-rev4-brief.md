**Serves:** journal TOOL-dLinkedLibrary-91
**Caused-by:** TOOL-dLinkedLibrary-91

# Revision brief — TOOL-dLinkedLibrary-91, rev-4 against units 81 to 88 as built

## The prompt

> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

> Specs ahead of builds: run spec re-alignment for the next units in parallel, ahead of their builds, so specs are ready when a builder frees up.

— the owner, 2026-12-06, during the run.

## The brief

### Goal

Revise `memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-91.md` (rev-3) to rev-4 at the run
branch's head `6bd68c6e3`, so its build pass reads the census and the siblings it corrects as built. The status stays
`DEFERRED` until its dispatch; a row the built tree already holds carries no row, and if none is left to build, retire
the unit instead, as units 57 and 75 were.

### Items

- **R1 — every unit this one consumes is CLOSED.** Units 81 to 88 are built and merged; their last revisions
  re-read their own rows against the code, and several held or dropped rows this unit's rows correct. For each of
  S1 to S30, read the sibling text it names at that sibling's CLOSED revision and the code at the head, and say
  whether the row stands to build, is already held by the built tree, or is moot because the text it corrects no
  longer exists.
- **R2 — a CLOSED spec is not edited.** A row whose whole work is rewriting a CLOSED sibling's text cannot land as
  written: say per row whether it becomes a change to code, to a fixture, to `help/` or to this unit's own ledger,
  or retires.
- **R3 — the moved criteria.** Unit 87's rev-3 dropped its AC3 and holds its S3 by unit 82's case; unit 86's rev-4
  holds its S2 by the built reader and planted no CRLF tree; unit 88 decided that `[ ]` with a space reads `flow`.
  Re-read every row and criterion of this unit that names one of those, and re-cite it to what was built.
- **R4 — the plants and the page.** Say which of this unit's plants a built case of `FX_CI_STATES`,
  `FX_CI_APPLIED_BLOCKS` or `FX_CI_BOM_TREES` already holds, and which are new; and whether the `help/adopt.md`
  sentences its rows name already read as built.
- **R5 — the mirrors.** The Edges block names units 95 and 96 as hands-off; say whether each still reads true of
  what this revision keeps, and name a moved mirror in the return. Unit 90 is in its pass legs now and unit 94 is
  at rev-3; neither is an edge of this unit, so say only if a kept row now overlaps either.
- The spec format's checks apply: cite every `file#symbol` by its full tracked path, write no numeric fact without an
  id, a path#symbol, PINNED or DERIVED on its line, and cite a build-method section by its `doc.` alias tag. A choice
  the items leave open is a fork in section 8, resolved under the delegated mandate, its mark
  `RESOLVED (agent, YYYY-MM-DD, delegated)`.
- List R1 to R5 and this brief in the section 9 rev-4 line, and say outright in the spec which rows stay to build.

### Acceptance

- Unit 91 is at rev-4, or WONTDO with its retirement recorded in section 8; its section 9 rev-4 line names this brief.
- `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <the spec>` exits 0.
- `python tools/check-spec-tokens.py --spec <the spec>` resolves its names.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-91` admits it.

### Gates

Run no gate leg, no suite and no bar beyond the checks above.

### Non-goals

- Code. A builder runs after this, or the unit retires.
- Any spec but unit 91; a mirror it moves is named in the return.
