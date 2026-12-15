**Serves:** journal TOOL-dLinkedLibrary-68
**Caused-by:** TOOL-dLinkedLibrary-68

# Revision brief — TOOL-dLinkedLibrary-68, rev-3 after unit 59 retired

## The prompt

> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

> Specs ahead of builds: run spec re-alignment for the next units in parallel, ahead of their builds, so specs are ready when a builder frees up.

— the owner, 2026-12-06, during the run.

## The brief

### Goal

Revise `memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-68.md` (rev-2) at the run branch's
head `4f7382255`. The unit re-points unit 59's `log-diff` onto the row grammar, and unit 59 is retired, so the
expected arm is retirement as WONTDO, recorded in section 8, as unit 57 was. Keep it `DEFERRED` at rev-3 only if a
row stands without `log-diff`.

### Items

- **R1 — unit 59 is WONTDO.** `TOOL-dLinkedLibrary-59` retired at rev-3 (`3459c2c0e`) by its section 8 F2: unit
  52's AC4 already reads the decision log's rotation and was observed at `b2bd268da`, so `log-diff`,
  `derive_log_departures` and the `log-diff` plant are never built. Read spec 59 rev-3 and say, row by row, whether
  any row of this unit holds without them.
- **R2 — the Edges.** Spec 59 rev-3 kept its hands-off bullet to this unit; name in the return whether that mirror
  moves, and do not edit spec 59.
- The spec format's checks apply as for any revision; a choice the items leave open is a fork in section 8, resolved
  under the delegated mandate, its mark `RESOLVED (agent, YYYY-MM-DD, delegated)`.
- List R1 and R2 and this brief in the section 9 rev-3 line.

### Acceptance

- Unit 68 is at rev-3, or WONTDO with its retirement recorded in section 8; its section 9 rev-3 line names this brief.
- `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <the spec>` exits 0.
- `python tools/check-spec-tokens.py --spec <the spec>` resolves its names.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-68` admits it.

### Gates

Run no gate leg, no suite and no bar beyond the checks above.

### Non-goals

- Code. A builder runs after this, or the unit retires.
- Any spec but unit 68, save an Edges mirror the revision moves, named in the return.
