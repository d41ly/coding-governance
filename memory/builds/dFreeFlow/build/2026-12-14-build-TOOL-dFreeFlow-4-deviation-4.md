# TOOL-dFreeFlow-4 deviation 4 — AC6's live spawn guard in the clone refuses the unframed builder task first, so the clone also commits prompts.author

**Serves:** deviation TOOL-dFreeFlow-4

- **Departs from:** `TOOL-dFreeFlow-4@rev-2` [Acceptance criteria]
- **Hand-off:** spec-to-code
- **Before:** AC6 sends the clone's builder task, rendered with no framing, to `node tools/roles/spawn-guard.js` and expects exit 0, then 0 after a card append, then 2 naming `fact: record:<spec>@` after a spec append.
- **After:** the clone's policy file also commits `prompts.author = "requesting-worker-rendered"`; then the three spawns exit 0, 0 and 2 naming the spec's key, and under `content` the card append exits 2 naming `record:fxcard.md@`. The new arm 50 runs a copy of the guard with no policy kit beside it, where `prompts.author` is unarmed, as arm 6 does.
- **Cause:** builder discovery
- **Reason:** gov's `prompts.author` default `prompt-writer` has rule 6 refuse any task carrying no `### framing:job` block before it reads a fact key, so the steps as written exit 2 on the first spawn whatever the card does.
- **Evidence:** the first spawn in the clone exited 2: `the task carries 0 ### framing:job blocks; exactly one is required. prompts.author is prompt-writer`; with the author key committed it exited 0.
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dFreeFlow under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFreeFlow-4
- **Made-by:** lease-dFreeFlow
