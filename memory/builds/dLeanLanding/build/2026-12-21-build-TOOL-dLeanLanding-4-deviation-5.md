# TOOL-dLeanLanding-4 deviation 5 — eight existing bar arms reached their bar over unmet items and now override them

**Serves:** deviation TOOL-dLeanLanding-4

- **Departs from:** `TOOL-dLeanLanding-4@rev-1` [4. Design]
- **Hand-off:** spec-to-code
- **Before:** The suite's change is the fixture arms of section 7 and FLOOR_ASSERTIONS.
- **After:** Eight existing arms over the tRun and pl fixtures, the probe-gate, passing-bar, gate-bar-green, slow-bar, two-stream and orphan-reap arms among them, now pass BAR_OVR, overrides of closing-review-recorded, build-complete, keepalive-reaped and parked-decisions-surfaced, so each still reaches its bar; no assertion of theirs changed.
- **Cause:** builder discovery
- **Reason:** With the early pass each of them refuses before the bar: the probe-gate arm loses its GATEPROBE line and the slow-bar, two-stream and orphan-reap arms read a bar that never ran, while the passing-bar arms would pass over nothing. A direct probe of the tRun fixture with a red probe gate refused early without the overrides and printed the GATEPROBE line with them.
- **Evidence:** `tools/unattended/unattended.test.sh#BAR_OVR`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dLeanLanding under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dLeanLanding-4
- **Made-by:** lease-dLeanLanding
- **Origin:** written
