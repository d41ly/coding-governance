# TOOL-dIndexedDesign-16 — the closing review's round 2: the observations

**Serves:** log TOOL-dIndexedDesign-16
**Caused-by:** TOOL-dIndexedDesign-16

Every observation is the builder's, on 2026-12-27, node d, over this pass's tree at base `1b95db7eab`. No suite and no gate leg ran:
each group of arms was cut out and run alone, first over the parent's code and then over this pass's.

- **H1 and M1, the reader** — `tools/memory-tree/gen_build_index.py#read_blocked_units` reads each blocker item for a line of its own,
  a wrapped line whole and known unit ids alone. Every case ran through both readers first. Over the parent's readers a pinned
  revision, a trailing mark, the word none, an unknown id, a wrapped line, a second line under one item, a bare item, a section with no
  item and a tally below its items each released a unit, and an item over two findings held one it does not name. All green over the
  tree. The arms then moved onto the function, which costs no git call, with three of them kept through both readers. Deviation 701.
- **The same reader over the corpus** — over each committed spec audit that writes `**Specs:**` lines, with its HIGH section read as a
  blocker section too, it named the items' units in all but two. In those two it answered that they cannot be told apart, the stricter
  answer.
- **The backstop** — the audited hand-out of `tools/workflows/unattended-build.template.js` names every unbuilt audited unit where the
  return shows a blocker outside the blocker items, or an item about no audited unit, and orders `--design-exit` read before the first
  dispatch after any blocked audit. The `CV16` group was green over the render. Over the parent's render its `CV16 R2` rows were red,
  but for the two controls that already held, the hand-out with no blocker and the item that names its unit. Deviation 702.
- **M2, the second reader** — `tools/memory-tree/gen_build_index.py#cmd_audit_pins` asks the same function with the same known ids. Over an
  audit that pins two units and names one, both print the named unit blocked and the other clear. The parent's `--audit-pins` held both.
  An audit with no shape line that reads holds every unit it pins, there and before. Deviation 700, against TOOL-dIndexedDesign-38.
- **The class** — `memory/gotchas/counts-compared-across-two-units.md`, claimed by `memory/map/features/memory-tree-hygiene.md`: the
  brief names a dossier the codebase map does not hold, and that one claims the class beside it.
- **M3, the rows** — each row the item names whose suite this build grew is scaled by the suite's floor now over its floor at the base
  the run-state file pins, since no fix-pass record holds the arms' own timings. The `build-index selftest` and `run-selftests self-test`
  rows moved for this pass's own arms, by timing them alone. Every row stays under its leg's ceiling. The row
  `roles adopter self-test` is one this build grew and the item does not name, so it is still owed.
- **M3, the left-shift** — `tools/run-gates/run-selftests.sh#scan_floor_drift` prints each row whose suite raised its floor since the
  row last moved, and reds nothing. Its two arms were cut out with their fixture: red over the parent's runner, green over this one. Over
  the tree it no longer names a row this pass moved, and names rows that older builds left. The leg now declares that it reads history.

The render of the build harness was compared by the token substitution, first shown to reproduce the parent's render from its template.
