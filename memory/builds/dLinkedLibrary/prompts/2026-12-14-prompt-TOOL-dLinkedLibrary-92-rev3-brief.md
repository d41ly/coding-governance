**Serves:** journal TOOL-dLinkedLibrary-92
**Caused-by:** TOOL-dLinkedLibrary-92

# Revision brief — TOOL-dLinkedLibrary-92, rev-3 against unit 90 as built

## The prompt

> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

> Specs ahead of builds: run spec re-alignment for the next units in parallel, ahead of their builds, so specs are ready when a builder frees up.

— the owner, 2026-12-06, during the run.

## The brief

### Goal

Revise `memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-92.md` (rev-2) to rev-3 at the run
branch's head `9e18a4576`, so its build pass reads the census as built. The status stays `DEFERRED` until its
dispatch; a row the built tree already holds carries no row, and if none is left to build, retire the unit instead,
as units 57 and 75 were.

### Items

- **R1 — unit 90 is CLOSED, merged at `cbd49d6ae`, at its rev-4.** Its S3 trees live in `FX_CI_BOM_TREES`, each
  opening with U+FEFF and ending every line with CR LF, and `check_ci_census_plant` joins them into its whole-file
  trees. Read how `tools/memory-tree/adopt_program.py#check_ci_census_plant` writes and commits a plant's files at
  the head, the encoding, newline and `core.autocrlf` it uses, and probe with `python -I` over scratch trees whether
  each committed blob of those trees keeps its leading `efbbbf` and its CR bytes. Re-decide S1 to S3 on what the
  probe shows.
- **R2 — the proof.** Say whether any built check already compares a planted file's bytes with its committed blob,
  or would go red if a plant's bytes were rewritten on commit, and keep S2's proof by object id only if none does.
- **R3 — the mirrors.** Unit 90's rev-4 dropped its per-line CR strip, held by the built reader: re-read every line of
  this spec that names it. The Edges block names unit 102 as hands-off: say whether it still reads true of what this
  revision keeps, and name a moved mirror in the return.
- The spec format's checks apply: cite every `file#symbol` by its full tracked path, write no numeric fact without an
  id, a path#symbol, PINNED or DERIVED on its line, and cite a build-method section by its `doc.` alias tag. A choice
  the items leave open is a fork in section 8, resolved under the delegated mandate, its mark
  `RESOLVED (agent, YYYY-MM-DD, delegated)`.
- List R1 to R3 and this brief in the section 9 rev-3 line, and say outright in the spec which rows stay to build.

### Acceptance

- Unit 92 is at rev-3, or WONTDO with its retirement recorded in section 8; its section 9 rev-3 line names this brief.
- `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <the spec>` exits 0.
- `python tools/check-spec-tokens.py --spec <the spec>` resolves its names.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-92` admits it.

### Gates

Run no gate leg, no suite and no bar beyond the checks above.

### Non-goals

- Code. A builder runs after this, or the unit retires.
- Any spec but unit 92; a mirror it moves is named in the return.
