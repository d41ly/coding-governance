**Serves:** journal TOOL-dLinkedLibrary-79
**Caused-by:** TOOL-dLinkedLibrary-79

# Revision brief — TOOL-dLinkedLibrary-79, rev-4 against unit 74 as built

## The prompt

> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

> Specs ahead of builds: run spec re-alignment for the next units in parallel, ahead of their builds, so specs are ready when a builder frees up.

— the owner, 2026-12-06, during the run.

## The brief

### Goal

Revise `memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-79.md` (rev-3) to rev-4 at the run
branch's head `7834c75f9`, so its build pass reads every unit it repairs or reads as that unit now stands. The status
stays `DEFERRED` until its dispatch; a row the built tree already holds, or whose repaired unit retired, carries no
row, and if none is left to build, retire the unit instead, as units 57 and 75 were.

### Items

- **R1 — unit 74 is CLOSED, merged at `7834c75f9`.** Its rev-6 built S18 narrowed to GitLab's `secrets:` and
  `id_tokens:` keys on a job, in `tools/memory-tree/adopt_program.py#read_ci_jobs`, with the `oidc` and `vault`
  jobs of `FX_CI_TREE` and the `ci-job` row of `help/adopt.md`. Read that code and 74's acceptance ledger as
  the contract this unit extends: re-read S1 to S5 against it, and cite the read by its full tracked path.
- **R2 — the units this one's rows read.** `TOOL-dLinkedLibrary-51` S5, `-63` S1 and S3, `-71` S2 and `-76`:
  re-observe each as the tree holds it at the head, closed or not, and say for each row whether the block it names
  is already read.
- **R3 — the mirrors.** The Edges block names units 81, 82, 86 and 102; say whether each still reads true of
  what this revision keeps, and name a moved mirror in the return.
- **R4 — every other row.** Re-observe each remaining row and criterion at `7834c75f9`: a criterion already green there
  carries no row.
- The spec format's checks apply: cite every `file#symbol` by its full tracked path, write no numeric fact without an
  id, a path#symbol, PINNED or DERIVED on its line, and cite a build-method section by its `doc.` alias tag. A choice
  the items leave open is a fork in section 8, resolved under the delegated mandate, its mark
  `RESOLVED (agent, YYYY-MM-DD, delegated)`.
- List R1 to R4 and this brief in the section 9 rev-4 line, and say outright in the spec which rows stay to build.

### Acceptance

- Unit 79 is at rev-4, or WONTDO with its retirement recorded in section 8; its section 9 rev-4 line names this brief.
- `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <the spec>` exits 0.
- `python tools/check-spec-tokens.py --spec <the spec>` resolves its names.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-79` admits it.

### Gates

Run no gate leg, no suite and no bar beyond the checks above.

### Non-goals

- Code. A builder runs after this, or the unit retires.
- Any spec but unit 79; a mirror it moves is named in the return.
