**Serves:** journal TOOL-dLinkedLibrary-99
**Caused-by:** TOOL-dLinkedLibrary-99

# Revision brief — TOOL-dLinkedLibrary-99, rev-2 against units 81 and 94 as built

## The prompt

> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

> Specs ahead of builds: run spec re-alignment for the next units in parallel, ahead of their builds, so specs are ready when a builder frees up.

— the owner, 2026-12-06, during the run.

## The brief

### Goal

Revise `memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-99.md` (rev-1) to rev-2 at the run
branch's head `d647c8a7f`, so its build pass reads the census as built. The status stays `DEFERRED` until its
dispatch; a row the built tree already holds carries no row, and if none is left to build, retire the unit instead,
as units 57, 75 and 92 were.

### Items

- **R1 — unit 94 is CLOSED, merged at `d2f468f1c`, at its rev-3.** Its rev-3 held its S1 and S3 by the built reader
  and dropped the locator and the next-line scalar test this unit extends; its pass made the item read of the nested
  `read_ci_credential` of `tools/memory-tree/adopt_program.py#read_ci_jobs` read a next-line flow value as `flow` and
  a next-line `[]` or `{}` as no variable. Read how that function finds a `variables:` value at the head, and probe
  with `python -I` over scratch trees what each job reads for S4's two trees: `variables:` at column 0 over a
  column-0 `- group: release-vars`, and over a column-0 `- name: CONFIG` item. Re-decide S1 to S5 on what the probe
  shows.
- **R2 — unit 81 is CLOSED.** Re-cite S1's item reading at the list's own indentation, 81 §5's empty block and
  79 S2's `- group:` reason to what 81 and 79 built, and cite no line of their specs by number.
- **R3 — the plants.** Say which of S4's trees a built case of `FX_CI_STATES` or `FX_CI_APPLIED_BLOCKS` already
  holds, and which are new.
- **R4 — the mirrors.** The Edges block names unit 102 as hands-off: say whether it still reads true of what this
  revision keeps, and name a moved mirror in the return.
- The spec format's checks apply: cite every `file#symbol` by its full tracked path, write no numeric fact without an
  id, a path#symbol, PINNED or DERIVED on its line, and cite a build-method section by its `doc.` alias tag. A choice
  the items leave open is a fork in section 8, resolved under the delegated mandate, its mark
  `RESOLVED (agent, YYYY-MM-DD, delegated)`.
- List R1 to R4 and this brief in the section 9 rev-2 line, and say outright in the spec which rows stay to build.

### Acceptance

- Unit 99 is at rev-2, or WONTDO with its retirement recorded in section 8; its section 9 rev-2 line names this brief.
- `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <the spec>` exits 0.
- `python tools/check-spec-tokens.py --spec <the spec>` resolves its names.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-99` admits it.

### Gates

Run no gate leg, no suite and no bar beyond the checks above.

### Non-goals

- Code. A builder runs after this, or the unit retires.
- Any spec but unit 99; a mirror it moves is named in the return.
