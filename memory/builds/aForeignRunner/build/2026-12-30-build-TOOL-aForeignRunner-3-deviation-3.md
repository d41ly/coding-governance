# TOOL-aForeignRunner-3 deviation 3 — a cache is found by its name and never by printing it

**Serves:** deviation TOOL-aForeignRunner-3

- **Departs from:** `TOOL-aForeignRunner-3@rev-1` [4]
- **Hand-off:** spec-to-code
- **Before:** §10 says the new caches opt in as _SUBJ and _BC_MEMO do, which build_commit asks with declare -p, and the cost table of §4 names no cost for that test
- **After:** build_commit asks compgen -A arrayvar for each cache, the two old ones included, so an array declared with no value does not opt in
- **Cause:** builder discovery
- **Reason:** declare -p prints the whole array to answer: 13 ms a call for the 17426 subjects, PINNED 2026-12-30, and more for the memo's lists, on every one of the calls the unit exists to make cheap
- **Evidence:** tools/unattended/lib-unattended.sh#build_commit
- **Risk:** additive
- **Approver:** author, the gov-builder pass of aForeignRunner under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aForeignRunner-3
- **Made-by:** lease-aForeignRunner
- **Origin:** written
