**Serves:** journal TOOL-dLinkedLibrary-88
**Caused-by:** TOOL-dLinkedLibrary-88

# Revision brief — TOOL-dLinkedLibrary-88, rev-3 against unit 81 as built

## The prompt

> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

> Specs ahead of builds: run spec re-alignment for the next units in parallel, ahead of their builds, so specs are ready when a builder frees up.

— the owner, 2026-12-06, during the run.

## The brief

### Goal

Revise `memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-88.md` (rev-2) to rev-3 at the run
branch's head `e94e7af5a`, so its build pass reads unit 81 as built. The status stays `DEFERRED` until its dispatch; a row
the built tree already holds carries no row, and if none is left to build, retire the unit instead, as units 57 and
75 were.

### Items

- **R1 — unit 81 is CLOSED, merged at `67fde3810`.** Its nested `read_ci_credential` inside
  `tools/memory-tree/adopt_program.py#read_ci_jobs` reads `- name:`, `- group:` and a plain key, and refuses every
  other form as `unreadable variables item <form>`. Its build decided, as a `Decided:` trailer on `7482c28d2`, that
  any non-empty value on the `variables:` line itself reads as `expression`, so a flow value such as
  `variables: [ ... ]` is refused as `expression` until this unit puts its flow test in front. Probe S1 to S5 at the
  head: say for each flow tree what it reads now, and whether `variables: {}` and `variables: []` read `importable`
  as S4 and AC5 require or are refused as `expression`. Re-state each row against that reading, and re-word every
  criterion whose `Red when:` assumes `importable` at base.
- **R2 — unit 82 is INPROGRESS, building at this revision.** Its S1 replaces 81's interim `- template:` reason with
  `unreadable credentials template <path>` at the pipeline and stage levels. S3's precedence names 82 S1's reading;
  keep it as a statement about block items, which holds whichever reason 82 lands.
- **R3 — the mirrors.** The Edges block names units 91, 94 and 96 as hands-off; say whether each still reads true of
  what this revision keeps, and name a moved mirror in the return.
- The spec format's checks apply: cite every `file#symbol` by its full tracked path, write no numeric fact without an
  id, a path#symbol, PINNED or DERIVED on its line, and cite a build-method section by its `doc.` alias tag. A choice
  the items leave open is a fork in section 8, resolved under the delegated mandate, its mark
  `RESOLVED (agent, YYYY-MM-DD, delegated)`.
- List R1 to R3 and this brief in the section 9 rev-3 line, and say outright in the spec which rows stay to build.

### Acceptance

- Unit 88 is at rev-3, or WONTDO with its retirement recorded in section 8; its section 9 rev-3 line names this brief.
- `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <the spec>` exits 0.
- `python tools/check-spec-tokens.py --spec <the spec>` resolves its names.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-88` admits it.

### Gates

Run no gate leg, no suite and no bar beyond the checks above.

### Non-goals

- Code. A builder runs after this, or the unit retires.
- Any spec but unit 88; a mirror it moves is named in the return.
