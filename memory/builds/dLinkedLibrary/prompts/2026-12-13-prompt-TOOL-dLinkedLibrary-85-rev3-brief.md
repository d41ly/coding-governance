**Serves:** journal TOOL-dLinkedLibrary-85
**Caused-by:** TOOL-dLinkedLibrary-85

# Revision brief — TOOL-dLinkedLibrary-85, rev-3 against the unit 78 pass that built its header

## The prompt

> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

> Specs ahead of builds: run spec re-alignment for the next units in parallel, ahead of their builds, so specs are ready when a builder frees up.

— the owner, 2026-12-06, during the run.

## The brief

### Goal

Revise `memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-85.md` (rev-2) to rev-3 at the run
branch's head `a19950747`, so its build pass builds only the gap still open, or retire the unit if none is. The
build pass at `a19950747` returned a divergence and committed nothing; the status stays `INPROGRESS`.

### Items

- **B1 — what unit 78 already built.** At `a19950747`, the header test inside
  `tools/memory-tree/adopt_program.py#read_ci_jobs`'s nested `derive_block_lines`, written by TOOL-dLinkedLibrary-78
  (`ee5f7c617`), already admits an optional dash before an optional key, so it reads `      - run: | # release`,
  `- run: &a |` and `- run: !!str |2-`, and still refuses `- - |` and `- run: "|"`. The code never used 77's
  section 4 probe pattern. S1 and S3 are built; section 1's claim that the census refuses the third form no longer
  holds, and AC1 and AC2 hold at `a19950747` (the builder's `python3 -I` probe of S4's three steps read
  `npm publish`, `npm publish` and importable, and no unreadable-scalar refusal).
- **B2 — the gap still open.** S2 is unbuilt: `derive_block_lines` ends a block at the first line indented no
  deeper than the header line itself, the dash's column, not the key's. AC3 cannot see the difference, because
  `- run: echo done` sits at the dash's column and ends the block under either measure. The case that tells them
  apart is a sibling key at the key's column after the block. TOOL-dLinkedLibrary-91's S16 already names it:
  `        name: npm publish` at column 8 between the `npm test` block and `- run: echo done`, which a
  dash-measured extent reads as script and refuses.
- Narrow section 1, section 2, section 6 and section 7 to B2: restate S1 and S3 as built by
  TOOL-dLinkedLibrary-78, keep S4's three steps as regression plants, and give S2 a criterion and a plant whose
  failing case the code at `a19950747` stages, the sibling-key case above. Settle whether 91's S16 plant moves into
  this unit as a new fork under the delegated mandate, and mirror any Edges change in unit 91.
- If B1 and B2 leave nothing to build, settle retirement as a fork under the delegated mandate and say so in
  section 1 and section 9: the main loop runs `--rescope`.
- Keep the spec under the hygiene size warning: tighten prose you touch rather than add beside it.
- Cite every `file#symbol` by its full tracked path, and write no numeric fact without an id, a path#symbol,
  PINNED or DERIVED on its line. A new fork's mark reads `RESOLVED (agent, YYYY-MM-DD, delegated)`.
- List B1, B2 and this brief in the section 9 rev-3 line, with any Edges mirror moved.

### Acceptance

- Unit 85 is at rev-3; its section 9 rev-3 line names this brief.
- `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <the spec>` exits 0.
- `python tools/check-spec-tokens.py --spec <the spec>` resolves its names.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-85` admits it.

### Gates

Run no gate leg, no suite and no bar beyond the checks above.

### Non-goals

- Code. A builder runs after this, or the unit retires.
- Any spec but unit 85, save an Edges mirror the revision moves, named in the return.
