# TOOL-dWellOiledMachine-969 deviation 1270 — the workflow syntax check reads a `git commit` after a JSON line-break escape, a path Files touched does not list

**Serves:** deviation TOOL-dWellOiledMachine-969

- **Departs from:** TOOL-dWellOiledMachine-969@rev-4 [§4 Files touched, §6 AC6]
- **Hand-off:** spec-to-code
- **Before:** Files touched names no change to `tools/workflows/check-workflow-syntax.js`, and AC6 reads the region's lines as code lines its commit pass grades (spec 968 §4 "Evidence").
- **After:** The pass widens that check's `COMMIT_LITERAL`, which asked for a word boundary before `git`, to accept a preceding JSON newline escape as well, so a `git commit` after a JSON `\n` escape in a rendered `PROMPTS` line is graded.
- **Cause:** builder discovery
- **Reason:** The spec commit block now lives in the `commit` section's one JSON string, where its commit line follows `\n`, and `\b` reads no edge between `n` and `g`. The discovery pass would grade 0 lines beside the build harness render and exit 1 as a dead probe, and the suite's GH36 floor arm would red.
- **Evidence:** HEAD's check over the pass's render printed `graded 0 git commit line(s)`; the widened check printed `graded 1`. A scratch fixture holding `"a\ngit commit -q -m x\nb"` exited 0 under HEAD's check and 1 under the widened one, naming its line (PINNED 2026-12-18).
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of TOOL-dWellOiledMachine-969, recorded in its acceptance ledger
- **Follow-through:** ask TOOL-dWellOiledMachine-62
- **Caused-by:** TOOL-dWellOiledMachine-62
- **Made-by:** owner
