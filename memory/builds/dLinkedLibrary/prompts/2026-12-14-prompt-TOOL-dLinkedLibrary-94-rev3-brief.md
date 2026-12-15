**Serves:** journal TOOL-dLinkedLibrary-94
**Caused-by:** TOOL-dLinkedLibrary-94

# Revision brief — TOOL-dLinkedLibrary-94, rev-3 against units 81 and 88 as built

## The prompt

> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

> Specs ahead of builds: run spec re-alignment for the next units in parallel, ahead of their builds, so specs are ready when a builder frees up.

— the owner, 2026-12-06, during the run.

## The brief

### Goal

Revise `memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-94.md` (rev-2) to rev-3 at the run
branch's head `15feb28c4`, so its build pass reads the census's Azure `variables:` reader as built. The status stays
`DEFERRED` until its dispatch; a row the built tree already holds carries no row, and if none is left to build, retire
the unit instead, as units 57 and 75 were.

### Items

- **R1 — unit 88 is CLOSED, merged at `417860e5d`.** Read the nested `read_ci_credential` of
  `tools/memory-tree/adopt_program.py#read_ci_jobs` at the head: where it reads a `variables:` value on the key's
  line, the order of its empty-collection, flow and scalar tests, and what its pass decided for `[ ]` with a space.
  Section 4's cites of 88's spec lines are now cites of a spec, not of the code: re-cite the code as it stands.
- **R2 — what a next-line value reads today.** Unit 81 is CLOSED, and units 82, 86 and 87 since changed the same
  reader. Probe each of S4's trees with `python -I` over scratch trees at the head and say what every job reads: is a
  `variables:` with nothing after its colon read as a block, and what does a deeper `[`, `{` or `${{` line read under
  it? Re-decide S1, S2 and S3 on what the probe shows, and keep S1's locator only if no built reading already
  locates the value.
- **R3 — the plants.** Say which of S4's trees a built case of `FX_CI_APPLIED_BLOCKS` or `FX_CI_STATES` already
  plants, and which are new. Units 87 and 88 plant the same-line `${{ parameters.vars }}` and `{}` forms.
- **R4 — the rollout and the mirrors.** Unit 90 is in its build pass now and changes only where `read_ci_jobs`
  splits its text; this unit builds after it. Say whether the Rollout's map re-render is still owed by what this
  revision keeps, and trim the Files touched list to it. The Edges block names units 99 and 102 as hands-off: say
  whether each still reads true of what this revision keeps, and name a moved mirror in the return.
- The spec format's checks apply: cite every `file#symbol` by its full tracked path, write no numeric fact without an
  id, a path#symbol, PINNED or DERIVED on its line, and cite a build-method section by its `doc.` alias tag. A choice
  the items leave open is a fork in section 8, resolved under the delegated mandate, its mark
  `RESOLVED (agent, YYYY-MM-DD, delegated)`.
- List R1 to R4 and this brief in the section 9 rev-3 line, and say outright in the spec which rows stay to build.

### Acceptance

- Unit 94 is at rev-3, or WONTDO with its retirement recorded in section 8; its section 9 rev-3 line names this brief.
- `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <the spec>` exits 0.
- `python tools/check-spec-tokens.py --spec <the spec>` resolves its names.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-94` admits it.

### Gates

Run no gate leg, no suite and no bar beyond the checks above.

### Non-goals

- Code. A builder runs after this, or the unit retires.
- Any spec but unit 94; a mirror it moves is named in the return.
