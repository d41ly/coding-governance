**Serves:** journal TOOL-dLinkedLibrary-57
**Caused-by:** TOOL-dLinkedLibrary-57

# Revision brief — TOOL-dLinkedLibrary-57, rev-3 against the unit 42 pass that built its witness rows

## The prompt

> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

> Specs ahead of builds: run spec re-alignment for the next units in parallel, ahead of their builds, so specs are ready when a builder frees up.

— the owner, 2026-12-06, during the run.

## The brief

### Goal

Revise `memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-57.md` (rev-2) to rev-3 at the run
branch's head `51efd6fa8`, so its build pass builds only the gap still open, or retire the unit if none is. The status
stays `DEFERRED`.

### Items

- **B1 — what unit 42 already built.** At `51efd6fa8`, `tools/govkit/steps/retire_reuse_lookup.py#cmd_up` re-points
  only a `MAP_CLI` naming the lookup and leaves a blank or foreign value byte for byte, and
  `tools/govkit/steps/retire_reuse_lookup.py#cmd_witness` (TOOL-dLinkedLibrary-42, `74a38311b`) reds a
  `MAP_CLI` naming the lookup and a `MAP_CLI` naming a missing `house_index.py`. A main-loop probe at `51efd6fa8`,
  over scratch targets holding `codebase-map/map_lib.py` at the root where
  `tools/govkit/upgrade_steps.py#resolve_kit_dir` probes, observed AC1, AC2 and AC3 as written: all three hold. S3
  is built, and S2's first two table rows hold through the current-value read alone.
- **B2 — the gap still open.** S1 is unbuilt: the witness never reads the before-image, and its own docstring
  says so ("nor the value the before-image recorded"). S2's third row is the one behaviour only S1 gives: a
  foreign `MAP_CLI` hand-edited after `up` to another foreign value, such as `other/cli.py` to
  `other/cli2.py`, passes the witness at `51efd6fa8` and should exit 1 naming the value. No criterion stages it.
- Narrow section 1, section 2, section 6 and section 7 to B2: restate S3 and AC1 to AC3 as built by
  TOOL-dLinkedLibrary-42, keep them as regression observations, and give S1 and S2's third row a criterion whose
  failing case the code at `51efd6fa8` stages, the foreign-to-foreign edit above. Settle as a fork under the delegated
  mandate whether that behaviour earns a build at all, given units 69, 70 and 74 re-point and complete this
  witness; check their Edges and mirror any change.
- If B1 and B2 leave nothing to build, settle retirement as a fork under the delegated mandate and say so in
  section 1 and section 9: the main loop runs `--rescope`.
- Keep the spec under the hygiene size warning: tighten prose you touch rather than add beside it.
- Cite every `file#symbol` by its full tracked path, and write no numeric fact without an id, a path#symbol,
  PINNED or DERIVED on its line. A new fork's mark reads `RESOLVED (agent, YYYY-MM-DD, delegated)`.
- List B1, B2 and this brief in the section 9 rev-3 line, with any Edges mirror moved.

### Acceptance

- Unit 57 is at rev-3; its section 9 rev-3 line names this brief.
- `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <the spec>` exits 0.
- `python tools/check-spec-tokens.py --spec <the spec>` resolves its names.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-57` admits it.

### Gates

Run no gate leg, no suite and no bar beyond the checks above.

### Non-goals

- Code. A builder runs after this, or the unit retires.
- Any spec but unit 57, save an Edges mirror the revision moves, named in the return.
