# TOOL-dSettledFork-1 deviation 1 — the hook's suite reads the two new flags

**Serves:** deviation TOOL-dSettledFork-1

- **Departs from:** `TOOL-dSettledFork-1@rev-2` [4. Design, Files touched]
- **Hand-off:** spec-to-code
- **Before:** the files-touched list names `tools/unattended/gate-guard.js` and not the suite that holds its deny text
- **After:** `tools/unattended/gate-guard.test.sh` is written too: its Q1 token list gains `--pick` and `--withheld`
- **Cause:** builder discovery
- **Reason:** S7 changes what the question refusal prints, and the Q1 token list is the one arm that reads that text, so without it the two flags could leave the route unseen. The dispatch declared the path.
- **Evidence:** `tools/unattended/gate-guard.js#renderAskDeny`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dSettledFork under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dSettledFork-1
- **Made-by:** lease-dSettledFork
- **Origin:** written
