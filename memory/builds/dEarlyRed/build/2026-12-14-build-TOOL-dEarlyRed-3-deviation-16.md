# TOOL-dEarlyRed-3 deviation 16 — the sibling-ownership rule also holds the two suites ceded to the spec-writer session

**Serves:** deviation TOOL-dEarlyRed-3

- **Departs from:** `TOOL-dEarlyRed-3@rev-1` [4. Design]
- **Hand-off:** spec-to-code
- **Before:** a suite is sibling-owned under skills/session-kickoff/, tools/drift-audit/ or tools/lexicon/, or by the scratch-guard and pre-commit stems, and every other suite is this build's to edit
- **After:** the sweep also treats tools/workflows/unattended-build.test.sh and tools/memory-tree/check-memory-hygiene.test.sh as sibling-owned, since the build README cedes both to the spec-writer session; neither holds a member, so no edit and no ask follows
- **Cause:** builder discovery
- **Reason:** the build README's rules outrank the spec on file ownership and never edit the two ceded files, so the spec's rule as written would have let a member there be edited
- **Evidence:** memory/builds/dEarlyRed/README.md@cfd99f58:47
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dEarlyRed under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dEarlyRed-3
- **Made-by:** lease-dEarlyRed
