**Serves:** journal TOOL-dLinkedLibrary-95
**Caused-by:** TOOL-dLinkedLibrary-95

# Revision brief — TOOL-dLinkedLibrary-95, rev-3 against unit 91 at rev-4 and the built reader

## The prompt

> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

> Specs ahead of builds: run spec re-alignment for the next units in parallel, ahead of their builds, so specs are ready when a builder frees up.

— the owner, 2026-12-06, during the run.

## The brief

### Goal

Revise `memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-95.md` (rev-2) to rev-3 at the run
branch's head `d647c8a7f`, so its build pass reads the census as built. The status stays `DEFERRED` until its
dispatch; a row the built tree already holds carries no row, and if none is left to build, retire the unit instead,
as units 57, 75 and 92 were.

### Items

- **R1 — unit 91 is at rev-4, its pass in progress.** Its rev-4 holds its S6 `<child>` rule and S11 node-start alias
  test by the built reader, which units 83 and 84 built; its pass plants only S7, S9 and S11's glob trees. So this
  unit's consumes-from edge to 91 names rules 91 no longer builds. Read the nested `read_flow_step` and the GitLab
  job-wide walk of `tools/memory-tree/adopt_program.py#read_ci_jobs` at the head, and probe with `python -I` over
  scratch trees what each job reads for every tree S2 and S3 plant, and for S1's token inside a flow sequence.
  Re-decide S1 to S4 on what the probe shows.
- **R2 — the plants.** Say which of S2's and S3's trees a built case of `FX_CI_DEFAULT_LINES`, `FX_CI_JOB_WIDE` or
  `FX_CI_STATES`, or one of unit 91's planned cases, already holds, and which are new.
- **R3 — the mirrors.** The Edges block names unit 102 as hands-off: say whether it still reads true of what this
  revision keeps, and name a moved mirror in the return.
- The spec format's checks apply: cite every `file#symbol` by its full tracked path, write no numeric fact without an
  id, a path#symbol, PINNED or DERIVED on its line, and cite a build-method section by its `doc.` alias tag. A choice
  the items leave open is a fork in section 8, resolved under the delegated mandate, its mark
  `RESOLVED (agent, YYYY-MM-DD, delegated)`.
- List R1 to R3 and this brief in the section 9 rev-3 line, and say outright in the spec which rows stay to build.

### Acceptance

- Unit 95 is at rev-3, or WONTDO with its retirement recorded in section 8; its section 9 rev-3 line names this brief.
- `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <the spec>` exits 0.
- `python tools/check-spec-tokens.py --spec <the spec>` resolves its names.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-95` admits it.

### Gates

Run no gate leg, no suite and no bar beyond the checks above.

### Non-goals

- Code. A builder runs after this, or the unit retires.
- Any spec but unit 95; a mirror it moves is named in the return.
