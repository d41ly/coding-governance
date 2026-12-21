# TOOL-dWellOiledMachine-968 deviation 1266 — the suite's needles move with F3's code spans too, a reach the section 7 arm does not name

**Serves:** deviation TOOL-dWellOiledMachine-968

- **Departs from:** TOOL-dWellOiledMachine-968@rev-4 [§7 New arm AC5]
- **Hand-off:** spec-to-code
- **Before:** §7's AC5 arm re-points each tier2-review suite arm whose prompt needle spans a value line R3 adds or a boundary R4 cuts.
- **After:** The pass also re-points each needle whose text a unit's F3 code span moved, such as `CELLS of your slice` to its spanned spelling, in 45 lines (PINNED 2026-12-18) of `tools/workflows/tier2-review.test.sh`, and the probe-rule arm (AC6) to the region's text.
- **Cause:** builder discovery
- **Reason:** F3 spans the first word of 135 units (PINNED 2026-12-18), so a needle reading that word unspanned no longer matches the prompt it asserts on, and the arm reds, or a negative arm passes on nothing.
- **Evidence:** A scratch scan of the suite's literals against the AC5 traces finds no needle the base prompts hold and the pass's do not, `missing` 2, both a non-needle; a re-point is kept only where the spanned unit renders that text. The suite itself was not run: its arms are owed to the close (PINNED 2026-12-18).
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of TOOL-dWellOiledMachine-968, recorded in its acceptance ledger
- **Follow-through:** ask TOOL-dWellOiledMachine-62
- **Caused-by:** TOOL-dWellOiledMachine-62
- **Made-by:** owner
