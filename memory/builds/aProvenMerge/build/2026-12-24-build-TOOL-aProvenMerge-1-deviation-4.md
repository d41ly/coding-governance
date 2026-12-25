# TOOL-aProvenMerge-1 deviation 4 — the path loop is a for loop split on newlines

**Serves:** deviation TOOL-aProvenMerge-1

- **Departs from:** TOOL-aProvenMerge-1@rev-1 [4. Design / The code]
- **Hand-off:** spec-to-code
- **Before:** the code block reads the paths with `while IFS= read -r one` from a here-string
- **After:** `set -f; local IFS=$lf`, then a `for` loop over `$paths` with the same body
- **Cause:** external
- **Reason:** the pass leg `shell hygiene (a loop fed by a command substitution)` refuses the here-string form, and a row in its registry would only waive it
- **Evidence:** the glob and space names probed in memory/builds/aProvenMerge/build/2026-12-24-build-TOOL-aProvenMerge-1-1-acceptance-ledger.md
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of aProvenMerge under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aProvenMerge-1
- **Made-by:** owner
- **Origin:** written
