# TOOL-dWellOiledMachine-969 deviation 1269 — AC5 compares against the pass's base render, since unattended-build moved after 2513c881

**Serves:** deviation TOOL-dWellOiledMachine-969

- **Departs from:** TOOL-dWellOiledMachine-969@rev-4 [§6 AC5]
- **Hand-off:** spec-to-code
- **Before:** AC5 traces the base render read by `git show` at `2513c881` against the pass's render.
- **After:** AC5's probe traces `git show 71227ff3e:tools/workflows/unattended-build.js`, this pass's base, against the pass's render, over 11 argument sets and 67 prompts (PINNED 2026-12-18).
- **Cause:** builder discovery
- **Reason:** Four commits changed `tools/workflows/unattended-build.template.js` after `2513c881` (PINNED 2026-12-18), so a trace from that base differs from the pass's base in lines this pass does not move and AC5 could not attribute them. Unit 968 took the same base for the same reason (its deviation 1264).
- **Evidence:** `git log --oneline 2513c881..HEAD -- tools/workflows/unattended-build.template.js` lists 4 commits; the probe over the pass's base classifies every changed line, `bad 0` (PINNED 2026-12-18).
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of TOOL-dWellOiledMachine-969, recorded in its acceptance ledger
- **Follow-through:** ask TOOL-dWellOiledMachine-62
- **Caused-by:** TOOL-dWellOiledMachine-62
- **Made-by:** owner
