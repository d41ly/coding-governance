**Serves:** journal TOOL-dLinkedLibrary-96
**Caused-by:** TOOL-dLinkedLibrary-96

# Revision brief — TOOL-dLinkedLibrary-96, rev-4 against units 87 to 91 as built

## The prompt

> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

> Specs ahead of builds: run spec re-alignment for the next units in parallel, ahead of their builds, so specs are ready when a builder frees up.

— the owner, 2026-12-06, during the run.

## The brief

### Goal

Revise `memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-96.md` (rev-3) to rev-4 at the run
branch's head `47b60d6cb`, so its build pass reads the census as built. The status stays `DEFERRED` until its
dispatch; a row the built tree already holds carries no row, and if none is left to build, retire the unit instead,
as units 57, 75 and 92 were.

### Items

- **R1 — every unit this batch repairs is CLOSED.** Units 87, 88, 89, 90 and 91 are merged, each at its own last
  revision, and several rows here say "at 87's pass" or "at 90's pass" of passes that are now done. For each of S1 to
  S21, read what the built tree at the head holds, in `tools/memory-tree/adopt_program.py`,
  `tools/memory-tree/tree_lib.py#read_blobs_at`, `tools/lib/resolve-python.test.sh` and `help/adopt.md`, and probe
  with `python -I` over scratch trees where a row names a reading. A row the built tree already holds, or whose
  target the closed unit's own revision moved, dropped or retired, carries no row.
- **R2 — the sibling revisions.** Unit 92 is WONTDO; unit 93 is at rev-3 and in its pass, and no longer names a
  `ci_lines` or its own call into the file-wide function; unit 91 at rev-4 dropped its AC17, AC18 and AC29 and its
  S17, S22, S24 and S29. Re-decide each row that consumes one of those, and re-word or drop each Edges line whose
  source no longer builds what it names.
- **R3 — the mirrors.** The hands-off edges to units 97, 98, 100, 101 and 102 hand on S6, S8 and AC4, AC6, AC8 and
  AC20: say for each whether it still reads true of what this revision keeps, and name every moved mirror in the
  return.
- The spec format's checks apply: cite every `file#symbol` by its full tracked path, write no numeric fact without an
  id, a path#symbol, PINNED or DERIVED on its line, and cite a build-method section by its `doc.` alias tag. A choice
  the items leave open is a fork in section 8, resolved under the delegated mandate, its mark
  `RESOLVED (agent, YYYY-MM-DD, delegated)`.
- List R1 to R3 and this brief in the section 9 rev-4 line, and say outright in the spec which rows stay to build.

### Acceptance

- Unit 96 is at rev-4, or WONTDO with its retirement recorded in section 8; its section 9 rev-4 line names this brief.
- `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <the spec>` exits 0.
- `python tools/check-spec-tokens.py --spec <the spec>` resolves its names.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-96` admits it.

### Gates

Run no gate leg, no suite and no bar beyond the checks above.

### Non-goals

- Code. A builder runs after this, or the unit retires.
- Any spec but unit 96; a mirror it moves is named in the return.
