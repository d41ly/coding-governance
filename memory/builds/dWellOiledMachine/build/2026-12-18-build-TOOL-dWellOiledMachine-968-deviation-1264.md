# TOOL-dWellOiledMachine-968 deviation 1264 — AC5 compares against the pass's base render, since tier2-review moved after 2513c881

**Serves:** deviation TOOL-dWellOiledMachine-968

- **Departs from:** TOOL-dWellOiledMachine-968@rev-4 [§6 AC5, AC1]
- **Hand-off:** spec-to-code
- **Before:** AC5 traces the base render read by `git show` at `2513c881` against the pass's render, and AC1 pins `15` at that base.
- **After:** AC5's probe traces `git show 9dc4fcbf5:tools/workflows/tier2-review.js`, this pass's base, against the pass's render, over 13 argument sets and 156 prompts (PINNED 2026-12-18).
- **Cause:** builder discovery
- **Reason:** Five commits changed tier2-review after `2513c881` (`cd9a7e690`, `73c5498b3`, `dc6308540`, `9d2e17da8`, `f4ff05a16`), so a trace from `2513c881` differs from the pass's base in lines this pass does not move and AC5 could not attribute them.
- **Evidence:** `cmp` of the `2513c881` render with `git show 9dc4fcbf5:tools/workflows/tier2-review.js` reports a difference; the probe over the pass's base classifies every changed line, `bad 0` (PINNED 2026-12-18).
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of TOOL-dWellOiledMachine-968, recorded in its acceptance ledger
- **Follow-through:** ask TOOL-dWellOiledMachine-62
- **Caused-by:** TOOL-dWellOiledMachine-62
- **Made-by:** owner
