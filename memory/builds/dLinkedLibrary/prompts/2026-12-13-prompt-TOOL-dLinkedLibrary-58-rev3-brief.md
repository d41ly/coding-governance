**Serves:** journal TOOL-dLinkedLibrary-58
**Caused-by:** TOOL-dLinkedLibrary-58

# Revision brief — TOOL-dLinkedLibrary-58, rev-3 against the unit 42 pass that built its absent-conf rows

## The prompt

> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

> Specs ahead of builds: run spec re-alignment for the next units in parallel, ahead of their builds, so specs are ready when a builder frees up.

— the owner, 2026-12-06, during the run.

## The brief

### Goal

Revise `memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-58.md` (rev-2) to rev-3 at the run
branch's head `51efd6fa8`, so its build pass builds only the gap still open, or retire the unit if none is. The status
stays `DEFERRED`.

### Items

- **B1 — what is already built.** A main-loop probe at `51efd6fa8`, over a scratch target holding
  `codebase-map/map_lib.py` at the root where `tools/govkit/upgrade_steps.py#resolve_kit_dir` probes and no
  `.unattended.conf`, observed AC1 and AC2 as written: `up` exits 0 and creates no conf, `witness` exits 0,
  `down` restores both files and leaves no conf, and a lookup-naming `MAP_CLI` written after `up` makes
  `witness` exit 1. `tools/govkit/steps/retire_reuse_lookup.py#derive_paths` names the conf only where a
  `MAP_CLI` names the lookup, and `#cmd_witness` reads an absent conf as adding no condition. S1 to S3 are
  built by TOOL-dLinkedLibrary-3 (`b4199ec1c`) and TOOL-dLinkedLibrary-42 (`74a38311b`).
- **B2 — the gap still open.** S4 and AC3: the step program's docstring names no map-only population; its one
  sentence on the case reads "a target with no conf add no condition". That is a docstring line, with
  `grep` as its observation.
- Narrow section 1, section 2, section 6 and section 7 to B2, restating S1 to S3 and AC1, AC2 as built and kept
  as regression observations. Settle as a fork under the delegated mandate whether one docstring sentence earns a
  unit of its own, or folds into another unit that writes this file (units 57, 69, 70 or 74), and mirror any Edges
  change.
- If B1 and B2 leave nothing to build, settle retirement as a fork under the delegated mandate and say so in
  section 1 and section 9: the main loop runs `--rescope`.
- Keep the spec under the hygiene size warning: tighten prose you touch rather than add beside it.
- Cite every `file#symbol` by its full tracked path, and write no numeric fact without an id, a path#symbol,
  PINNED or DERIVED on its line. A new fork's mark reads `RESOLVED (agent, YYYY-MM-DD, delegated)`.
- List B1, B2 and this brief in the section 9 rev-3 line, with any Edges mirror moved.

### Acceptance

- Unit 58 is at rev-3; its section 9 rev-3 line names this brief.
- `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <the spec>` exits 0.
- `python tools/check-spec-tokens.py --spec <the spec>` resolves its names.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-58` admits it.

### Gates

Run no gate leg, no suite and no bar beyond the checks above.

### Non-goals

- Code. A builder runs after this, or the unit retires.
- Any spec but unit 58, save an Edges mirror the revision moves, named in the return.
