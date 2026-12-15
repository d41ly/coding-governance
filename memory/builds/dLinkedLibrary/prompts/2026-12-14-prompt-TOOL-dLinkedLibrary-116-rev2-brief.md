**Serves:** journal TOOL-dLinkedLibrary-116
**Caused-by:** TOOL-dLinkedLibrary-116

# Revision brief — TOOL-dLinkedLibrary-116, rev-2 on its builder's divergence

## The prompt

> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

> Specs ahead of builds: run spec re-alignment for the next units in parallel, ahead of their builds, so specs are ready when a builder frees up.

— the owner, 2026-12-06, during the run.

## The brief

### Goal

Revise `memory/builds/dLinkedLibrary/spec/2026-12-14-spec-TOOL-dLinkedLibrary-116.md` (rev-1) to rev-2 at the run
branch's head, so a builder can build it as written. Its builder handed the unit back from run `wf_fec34e2b-fb5`
with two defects in S6 and one minor one, and changed nothing. The status stays `INPROGRESS`: the unit is dispatched.

### Items

- **R1 — the pocket reader S6 omits.** Deleting the `reuse-lookups` row reds the `record-kinds` leg section 7 names.
  `tools/memory-tree/record_kinds.py#check_pockets` matches each entry of the git common dir against the rows'
  `<git-common-dir>/` homes, and on node a that dir holds `codebase-map/` (holding `lookups.jsonl`), homed only by
  `reuse-lookups`. The builder's in-process probe at `cbf65951d` with the row dropped returned
  `pocket codebase-map: no row's <git-common-dir>/ home matches this entry`. Read `check_pockets` and the pocket's
  other readers, then decide how the retirement treats the pocket. The candidates the builder named: keep the row and
  re-point its `writer` to one that resolves; remove the pocket on each node by an upgrade step or one-off removal,
  stated in Migration; or re-home the pocket to another row. The choice is a fork in section 8. Add `check_pockets`
  to S6's Readers by value, and make section 4 Migration and section 5's migration line agree with the pick.
- **R2 — the dead-path waiver S6 strands.** Row 73 of `memory/project/dead-path-waivers.txt` keys the
  `| reuse-lookups | ... | reuse_lookup.py | ...` line of `{prefix}/memory-tree/HYGIENE.template.md`
  (`widened:2026-12-13-build-TOOL-dLinkedLibrary-53-widen-24`). Once that region line is gone,
  `tools/check-dead-paths.sh` reads the row as a stale waiver and reds `dead-path carriers (deleted files still
  named)`. Where the R1 pick removes the line, the waiver row's deletion joins S6 and Files touched, with the leg in
  section 7. Name every other file the pick moves in Files touched: the main loop widens the dispatch from that list.
- **R3 — AC3's slug.** AC3 spells the fixture slug `tFix`; the `reuse-probed` block of
  `tools/unattended/unattended.test.sh` S4 edits runs build `tRun` with ids `ARCH-tRun-1` and `ARCH-tRun-2`. Name
  the slug its observation runs, in AC3 and anywhere else the spec spells it for that block.
- Verify S6's other readers and the claims of section 4 "The writer-resolves arm" again at the head. The builder
  found every other claim held at `cbf65951d`.
- The spec format's checks apply. Cite every `file#symbol` by its full tracked path. Write no numeric fact without an
  id, a path#symbol, PINNED or DERIVED on its line. Cite a build-method section by its `doc.` alias tag. A choice the
  items leave open is a fork in section 8, resolved under the delegated mandate, its mark
  `RESOLVED (agent, YYYY-MM-DD, delegated)`.
- List R1, R2, R3 and this brief in the section 9 rev-2 line.

### Acceptance

- Unit 116 is at rev-2, and its section 9 rev-2 line names this brief.
- `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <the spec>` exits 0.
- `python tools/check-spec-tokens.py --spec <the spec>` resolves its names.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-116` admits it.

### Gates

Run no gate leg, no suite and no bar beyond the checks above.

### Non-goals

- Code. A builder runs after this.
- Any spec but unit 116. Name any mirror the revision moves in the return.
