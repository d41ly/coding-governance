**Serves:** journal TOOL-dLinkedLibrary-81
**Caused-by:** TOOL-dLinkedLibrary-81

# Revision brief — TOOL-dLinkedLibrary-81, rev-5 against unit 79 as built

## The prompt

> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

> Specs ahead of builds: run spec re-alignment for the next units in parallel, ahead of their builds, so specs are ready when a builder frees up.

— the owner, 2026-12-06, during the run.

## The brief

### Goal

Revise `memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-81.md` (rev-4) to rev-5 at the run
branch's head `762399554`, so its build pass reads unit 79 as built and every other unit it reads as that unit now stands.
The status stays `DEFERRED` until its dispatch; a row the built tree already holds, or whose repaired unit retired,
carries no row, and if none is left to build, retire the unit instead, as units 57 and 75 were.

### Items

- **R1 — unit 79 is CLOSED, merged at `66eba9d3a`.** Its rev-4 built, inside
  `tools/memory-tree/adopt_program.py#read_ci_jobs`, the credential read of every block applied to a job: GitHub's
  workflow-level `env:`, GitLab's top-level `variables:` and `default:`'s `id_tokens:` and `secrets:`, and Azure's
  pipeline-level and stage-level `variables:` and a job's `- group:` item, read as `group <name>`, with a block's
  reason last in a job's chain (79's section 8 F2) and the cases of
  `tools/memory-tree/adopt_program.py#FX_CI_APPLIED_BLOCKS`. Read that code and 79's acceptance ledger as the
  contract this unit extends, and re-read each row against it. Say for each of S1 to S4 whether the item form it names is already read or refused there. The spec cites 79 by line range; those
  lines moved at 79's rev-4, so cite 79 by row id or its code by full tracked path instead.
- **R2 — every other row.** Re-observe each remaining row and criterion at `762399554`: a criterion already green there
  carries no row.
- **R3 — the mirrors.** The Edges block names units 79, 87, 88, 91, 94 and 99; say whether each still reads true of what this revision
  keeps, and name a moved mirror in the return.
- The spec format's checks apply: cite every `file#symbol` by its full tracked path, write no numeric fact without an
  id, a path#symbol, PINNED or DERIVED on its line, and cite a build-method section by its `doc.` alias tag. A choice
  the items leave open is a fork in section 8, resolved under the delegated mandate, its mark
  `RESOLVED (agent, YYYY-MM-DD, delegated)`.
- List R1 to R3 and this brief in the section 9 rev-5 line, and say outright in the spec which rows stay to build.

### Acceptance

- Unit 81 is at rev-5, or WONTDO with its retirement recorded in section 8; its section 9 rev-5 line names this brief.
- `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <the spec>` exits 0.
- `python tools/check-spec-tokens.py --spec <the spec>` resolves its names.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-81` admits it.

### Gates

Run no gate leg, no suite and no bar beyond the checks above.

### Non-goals

- Code. A builder runs after this, or the unit retires.
- Any spec but unit 81; a mirror it moves is named in the return.
