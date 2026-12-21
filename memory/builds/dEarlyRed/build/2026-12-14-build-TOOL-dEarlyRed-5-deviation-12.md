# TOOL-dEarlyRed-5 deviation 12 — a cached INHERITED or MIXED line names the cached run, which AC5 reads and the reason column alone cannot show

**Serves:** deviation TOOL-dEarlyRed-5

- **Departs from:** `TOOL-dEarlyRed-5@rev-1` [3. Non-goals (OUT)]
- **Hand-off:** spec-to-code
- **Before:** section 3 moves only the reason text and the summary tail, while AC5 wants the GATE attr line reading INHERITED to name cached run, and that line form prints no reason
- **After:** an INHERITED or MIXED line whose verdict the cache answered appends · from R's cached run <run id> before passes or blocks, read from a new global A_CRUN; the record columns, the exit code and the blocks derivation are unchanged
- **Cause:** builder discovery
- **Reason:** the INHERITED and MIXED tails print counts and the R sha and never A_WHY, which lands only in the attribution record, so AC5 cannot hold without the line naming the run
- **Evidence:** tools/run-gates/run-gates.sh@4b3a3a20:5744
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dEarlyRed under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dEarlyRed-5
- **Made-by:** lease-dEarlyRed
