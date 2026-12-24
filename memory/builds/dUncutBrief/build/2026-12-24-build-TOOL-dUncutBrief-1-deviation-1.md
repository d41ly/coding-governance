# TOOL-dUncutBrief-1 deviation 1 — Files touched omits the shell-role ledger row and the build index the edits move

**Serves:** deviation TOOL-dUncutBrief-1

- **Departs from:** `TOOL-dUncutBrief-1@rev-1` [4. Design]
- **Hand-off:** spec-to-code
- **Before:** Files touched lists eleven paths and none under `memory/`, though S5 grows `tools/roles/adopt-roles.test.sh`, whose code-line count `memory/project/shell-role.txt` pins.
- **After:** the pass also widens that suite row of `memory/project/shell-role.txt` from 2843 to its measured 2882 through `ratchet.py widen`, which writes `2026-12-24-build-TOOL-dUncutBrief-1-widen-1.md`, adds the acceptance ledger `2026-12-24-build-TOOL-dUncutBrief-1-1-acceptance-ledger.md`, and re-renders the generated unit row of the build README for the CLOSED status.
- **Cause:** builder discovery
- **Reason:** the ledger is shrink-only, so a grown shell file reds its leg until the row is widened through a record; the unit row of the README is generated from the spec status this pass sets; and the commit hook refuses a CLOSED unit whose criteria no log record evidences.
- **Evidence:** memory/project/shell-role.txt@f7ef665d:96
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dUncutBrief under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dUncutBrief-1
- **Made-by:** owner
- **Origin:** written
