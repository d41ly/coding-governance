# TOOL-dEarlyRed-12 deviation 21 — AC11's grep also prints unattended.test.sh's shadowed FLOOR_ASSERTIONS pin, which stays at 675

**Serves:** deviation TOOL-dEarlyRed-12

- **Departs from:** `TOOL-dEarlyRed-12@rev-1` [6. Acceptance criteria]
- **Hand-off:** spec-to-code
- **Before:** AC11 reads every FLOOR_ASSERTIONS= and FLOOR_SHARD_1= line of the two suites and wants each above its 79b244c0 value by the assertions the unit adds there
- **After:** gate-guard.test.sh 239 to 252, and unattended.test.sh FLOOR_ASSERTIONS 4394 to 4395 and FLOOR_SHARD_1 738 to 739, each with a RAISED comment; the shadowed FLOOR_ASSERTIONS=675 line, which its own comment says a bump does nothing to, is left as it was
- **Cause:** builder discovery
- **Reason:** the grep matches a second, shadowed assignment the effective pin overrides, and raising a pin that pins nothing would record coverage that does not exist
- **Evidence:** tools/unattended/unattended.test.sh#FLOOR_ASSERTIONS
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dEarlyRed under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dEarlyRed-12
- **Made-by:** lease-dEarlyRed
