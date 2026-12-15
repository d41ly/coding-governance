**Serves:** journal TOOL-dLinkedLibrary-87
**Caused-by:** TOOL-dLinkedLibrary-87

# Revision brief — TOOL-dLinkedLibrary-87, rev-3 against units 81 and 82 as built

## The prompt

> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

> Specs ahead of builds: run spec re-alignment for the next units in parallel, ahead of their builds, so specs are ready when a builder frees up.

— the owner, 2026-12-06, during the run.

## The brief

### Goal

Revise `memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-87.md` (rev-2) to rev-3 at the run
branch's head `db2e64ad3`, so its build pass reads units 81 and 82 as built. The status stays `DEFERRED` until its
dispatch; a row the built tree already holds carries no row, and if none is left to build, retire the unit instead,
as units 57 and 75 were.

### Items

- **R1 — unit 81 is CLOSED, merged at `67fde3810`.** Its pass added four cases to
  `tools/memory-tree/adopt_program.py#FX_CI_APPLIED_BLOCKS`, `TOOL-dLinkedLibrary-81 AC1 list`, `AC1 mapping`, `AC2`
  and `AC3`, and its nested `read_ci_credential` refuses an unknown first key as `item <key>` and any non-empty
  value on the `variables:` line as `expression`. Read those cases and that reader at the head: say for each of S1,
  S2 and S5 whether a built case already plants its tree and quotes its branch's reason, and whether 81's
  acceptance ledger already names the observation S5 asks for.
- **R2 — unit 82 is CLOSED, merged at `7739abe9d`.** Its pass replaced 81's interim template reason with
  `unreadable credentials template <path>` and planted the pipeline-level and stage-level template trees as
  `TOOL-dLinkedLibrary-82 AC1` and `AC2`. 81's interim reason `unreadable variables item template` no longer exists
  in the code, so S3's scratch copy "lacking 82's template branch" has no interim fallback to read: re-decide S3 and
  its half of S4 and AC3 on that.
- **R3 — S4's staged reds.** Each built case was seen red at its own pass base. Say whether S4's three scratch-copy
  breaks still add an observation no built case gives, or are the class the built cases already red.
- **R4 — the mirrors.** The Edges block names units 91 and 96 as hands-off; say whether each still reads true of what
  this revision keeps, and name a moved mirror in the return.
- The spec format's checks apply: cite every `file#symbol` by its full tracked path, write no numeric fact without an
  id, a path#symbol, PINNED or DERIVED on its line, and cite a build-method section by its `doc.` alias tag. A choice
  the items leave open is a fork in section 8, resolved under the delegated mandate, its mark
  `RESOLVED (agent, YYYY-MM-DD, delegated)`.
- List R1 to R4 and this brief in the section 9 rev-3 line, and say outright in the spec which rows stay to build.

### Acceptance

- Unit 87 is at rev-3, or WONTDO with its retirement recorded in section 8; its section 9 rev-3 line names this brief.
- `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <the spec>` exits 0.
- `python tools/check-spec-tokens.py --spec <the spec>` resolves its names.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-87` admits it.

### Gates

Run no gate leg, no suite and no bar beyond the checks above.

### Non-goals

- Code. A builder runs after this, or the unit retires.
- Any spec but unit 87; a mirror it moves is named in the return.
