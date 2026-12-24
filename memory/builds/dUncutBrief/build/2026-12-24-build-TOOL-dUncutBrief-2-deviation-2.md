# TOOL-dUncutBrief-2 deviation 2 — Files touched omits the build index and the acceptance ledger the closing pass writes

**Serves:** deviation TOOL-dUncutBrief-2

- **Departs from:** `TOOL-dUncutBrief-2@rev-1` [4. Design]
- **Hand-off:** spec-to-code
- **Before:** Files touched lists five paths and none under `memory/`, though the pass that builds the unit sets its spec to CLOSED.
- **After:** the pass also writes the acceptance ledger `2026-12-24-build-TOOL-dUncutBrief-2-1-acceptance-ledger.md` and re-renders the generated blocks of the build README and of this spec, and the generated `memory/LIVE.md`, which drops the build's row.
- **Cause:** builder discovery
- **Reason:** the unit row of the README is generated from the spec status this pass sets, and the commit hook refuses a CLOSED unit whose criteria no log record evidences.
- **Evidence:** memory/builds/dUncutBrief/README.md@a67ef5a0:54
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dUncutBrief under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dUncutBrief-2
- **Made-by:** owner
- **Origin:** written
