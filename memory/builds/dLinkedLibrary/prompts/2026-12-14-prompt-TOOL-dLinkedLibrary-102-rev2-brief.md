**Serves:** journal TOOL-dLinkedLibrary-102
**Caused-by:** TOOL-dLinkedLibrary-102

# Revision brief — TOOL-dLinkedLibrary-102, rev-2 against the settled units 89 to 101

## The prompt

> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

> Specs ahead of builds: run spec re-alignment for the next units in parallel, ahead of their builds, so specs are ready when a builder frees up.

— the owner, 2026-12-06, during the run.

## The brief

### Goal

Revise `memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-102.md` (rev-1) to rev-2 at the run
branch's head `b049fbb79`, so its build pass reads the census and the ledgers as built. The status stays `DEFERRED`
until its dispatch; a row the built tree already holds, or whose subject no unit builds, carries no row, and if none
is left to build, retire the unit instead, as units 92, 97 to 101 were.

### Items

- **R1 — the units this one repairs are settled.** Units 89, 90, 93, 94 and 95 are CLOSED; 92, 97, 98, 99, 100 and
  101 are WONTDO; 96 is at rev-4 and builds its S15 alone. Read each one's spec and acceptance ledger at the head, and
  re-decide S1 to S21 and AC1 to AC15 on what the tree holds: a row whose subject a retired unit was to build, or
  that rests on `ci_lines`, a decode walk, or a `raw` keyword of
  `tools/memory-tree/tree_lib.py#read_blobs_at`, none of which exists, has no subject. A row that amends a ledger
  of a CLOSED unit stays only if that ledger still lacks what it records.
- **R2 — the findings.** For each report id a row carries, say whether its defect still reaches the tree by the route
  the tree does build. Where it does, keep a row that closes it against the built route; where it does not, drop the
  row with its reason. A choice this leaves open is a fork in section 8, resolved under the delegated mandate. Probe
  with `python -I` over scratch trees under `%TEMP%/<short>` where a reading decides it.
- **R3 — the mirrors.** Say whether each consumes-from edge, to units 71, 79, 89, 90 and 92 to 99, still reads true of
  what this revision keeps, and name every moved mirror in the return. Edit no other spec.

- The spec format's checks apply: cite every `file#symbol` by its full tracked path, write no numeric fact without an
  id, a path#symbol, PINNED or DERIVED on its line, and cite a build-method section by its `doc.` alias tag. A choice
  the items leave open is a fork in section 8, resolved under the delegated mandate, its mark
  `RESOLVED (agent, YYYY-MM-DD, delegated)`.
- List R1 to R3 and this brief in the section 9 rev-2 line, and say outright in the spec which rows stay to build.

### Acceptance

- Unit 102 is at rev-2, or WONTDO with its retirement recorded in section 8; its section 9 rev-2 line names this brief.
- `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <the spec>` exits 0.
- `python tools/check-spec-tokens.py --spec <the spec>` resolves its names.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-102` admits it.

### Gates

Run no gate leg, no suite and no bar beyond the checks above.

### Non-goals

- Code. A builder runs after this, or the unit retires.
- Any spec but unit 102; a mirror it moves is named in the return.
