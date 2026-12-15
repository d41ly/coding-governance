**Serves:** journal TOOL-dLinkedLibrary-93
**Caused-by:** TOOL-dLinkedLibrary-93

# Revision brief — TOOL-dLinkedLibrary-93, rev-3 against units 71 and 90 as built

## The prompt

> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

> Specs ahead of builds: run spec re-alignment for the next units in parallel, ahead of their builds, so specs are ready when a builder frees up.

— the owner, 2026-12-06, during the run.

## The brief

### Goal

Revise `memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-93.md` (rev-2) to rev-3 at the run
branch's head `9e18a4576`, so its build pass reads the census as built. The status stays `DEFERRED` until its
dispatch; a row the built tree already holds carries no row, and if none is left to build, retire the unit instead,
as units 57 and 75 were.

### Items

- **R1 — unit 90 is CLOSED, merged at `cbd49d6ae`, at its rev-4.** It built no `ci_lines` and no second read path:
  its S1 drops one leading U+FEFF where `tools/memory-tree/adopt_program.py#read_ci_jobs` splits its text, and its S2,
  the CR strip, is held by the built reader. So this unit's consumes-from edge to 90 names things that were never
  built. Read how `read_ci_jobs` decodes and splits a CI file at the head, and probe with `python -I` over scratch
  trees what every job reads in a file holding each break other than LF: a lone CR, CR LF, U+0085, U+2028, U+2029,
  a form feed and a vertical tab. Re-decide S1 to S3 on what the probe shows.
- **R2 — unit 71 is CLOSED.** Name its one file-wide refusal function as built and re-cite S2's call to it.
- **R3 — the plants.** Say which of this unit's plants a built case of `FX_CI_STATES`, `FX_CI_APPLIED_BLOCKS` or
  `FX_CI_BOM_TREES` already holds, and which are new.
- **R4 — the mirrors.** The Edges block names units 96 and 102 as hands-off. Unit 91's rev-4 dropped its AC17, the
  call-site listing unit 96 adds this unit's call to: say whether each edge still reads true of what this revision
  keeps, and name a moved mirror in the return.
- The spec format's checks apply: cite every `file#symbol` by its full tracked path, write no numeric fact without an
  id, a path#symbol, PINNED or DERIVED on its line, and cite a build-method section by its `doc.` alias tag. A choice
  the items leave open is a fork in section 8, resolved under the delegated mandate, its mark
  `RESOLVED (agent, YYYY-MM-DD, delegated)`.
- List R1 to R4 and this brief in the section 9 rev-3 line, and say outright in the spec which rows stay to build.

### Acceptance

- Unit 93 is at rev-3, or WONTDO with its retirement recorded in section 8; its section 9 rev-3 line names this brief.
- `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <the spec>` exits 0.
- `python tools/check-spec-tokens.py --spec <the spec>` resolves its names.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-93` admits it.

### Gates

Run no gate leg, no suite and no bar beyond the checks above.

### Non-goals

- Code. A builder runs after this, or the unit retires.
- Any spec but unit 93; a mirror it moves is named in the return.
