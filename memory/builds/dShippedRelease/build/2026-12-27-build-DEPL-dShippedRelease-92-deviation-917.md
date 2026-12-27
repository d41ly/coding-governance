# DEPL-dShippedRelease-92 deviation 917 — a records landing still holds the commit of the build's move

**Serves:** deviation DEPL-dShippedRelease-92

- **Departs from:** `DEPL-dShippedRelease-92@rev-3` [2, S1]
- **Hand-off:** spec-to-code
- **Before:** A commit of the build's folder passes with a `Pass: none` trailer or under the subject `card snapshot(<slug>): <state>`.
- **After:** It passes too under the subject `loop transition(<slug>): `, and a subject admits only a commit with no `Pass:` trailer at all.
- **Cause:** builder discovery
- **Reason:** The commit of the build's own move carries no `Pass:` trailer and rides the same landing since DEPL-dShippedRelease-59, so the rule as written would refuse every walk that records its close.
- **Evidence:** `tools/loop/deploy_items.py#test_records_commit`
- **Risk:** loosening
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-92
- **Made-by:** lease-dShippedRelease
- **Origin:** written
