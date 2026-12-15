**Serves:** journal TOOL-dLinkedLibrary-59
**Caused-by:** TOOL-dLinkedLibrary-59

# Revision brief — TOOL-dLinkedLibrary-59, rev-3 against unit 52 as built

## The prompt

> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

> Specs ahead of builds: run spec re-alignment for the next units in parallel, ahead of their builds, so specs are ready when a builder frees up.

— the owner, 2026-12-06, during the run.

## The brief

### Goal

Revise `memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-59.md` (rev-2) to rev-3 at the run
branch's head `5ccb2fbc2`, so its build pass reads the decision log and unit 52 as they now stand. The status stays
`DEFERRED` until its dispatch; if no row is left to build, retire it instead, as unit 57 was.

### Items

- **R1 — unit 52 is CLOSED.** `TOOL-dLinkedLibrary-52` built at `82d2575bf`, merged at `a1f8160a2`, and its S7 and
  AC4 were done by the main loop at `b2bd268da`: the strays went back under `## DEPL — deployer`, the re-keyed rows
  to their base bytes, two notes appended at the end, and `row-duplicates` widened. AC4 was observed there by
  checking that every line `git diff 5fede642 -- memory/DECISIONS.md` removes is a row of
  `memory/archive/DECISIONS.2026-12-06.md`; that commit's message records the observation. Read 52's acceptance
  ledger `memory/builds/dLinkedLibrary/build/2026-12-13-build-TOOL-dLinkedLibrary-52-acceptance-ledger.md` and that
  commit, then say whether this unit's `log-diff` verb still earns its build. It may be the reusable form of that
  check, or a verb nobody reads now that 52 is closed; if it earns nothing, retire it as WONTDO.
- **R2 — S4 names a ledger answer that does not exist.** S4 has 52's ledger answer AC4 AMENDED. The ledger marks AC4
  owed to the main loop, and the main loop answered it. Re-word S4 or drop it.
- **R3 — names and cites.** `tools/memory-tree/decision_rubric.py` changed in 52's pass (`7ff956656`); re-cite every
  name the rows use against it as it now stands. The goal cites `memory/DECISIONS.md:3`, a bare `path:line`, and the
  rotation as unit 1's S8 at order 8, which ran as `TOOL-dLinkedLibrary-1` into
  `memory/archive/DECISIONS.2026-12-06.md`; cite each as it now stands.
- The spec format's checks apply: cite every `file#symbol` by its full tracked path, write no numeric fact without an
  id, a path#symbol, PINNED or DERIVED on its line, and cite a build-method section by its `doc.` alias tag. A choice
  the items leave open is a fork in section 8, resolved under the delegated mandate, its mark
  `RESOLVED (agent, YYYY-MM-DD, delegated)`.
- List R1 to R3 and this brief in the section 9 rev-3 line.

### Acceptance

- Unit 59 is at rev-3, or WONTDO with its retirement recorded in section 8; its section 9 rev-3 line names this brief.
- `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <the spec>` exits 0.
- `python tools/check-spec-tokens.py --spec <the spec>` resolves its names.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-59` admits it.

### Gates

Run no gate leg, no suite and no bar beyond the checks above.

### Non-goals

- Code. A builder runs after this, or the unit retires.
- Any spec but unit 59, save an Edges mirror the revision moves, named in the return.
