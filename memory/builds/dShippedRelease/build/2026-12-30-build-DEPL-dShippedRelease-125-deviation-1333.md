# DEPL-dShippedRelease-125 deviation 1333 — the guards of the two deploy legs

**Serves:** deviation DEPL-dShippedRelease-125

- **Departs from:** `DEPL-dShippedRelease-125@rev-11` [2 S38, 6 AC27]
- **Hand-off:** spec-to-code
- **Before:** The self-test of the Deploy items is guarded by the loop kit and two siblings.
- **After:** Both rows hold an empty guard, as DEPL-dShippedRelease-106 S15 left them and as the spec's own edge to DEPL-dShippedRelease-144 asks.
- **Cause:** builder discovery
- **Reason:** A leg with no guard skips no edit.
- **Evidence:** `tools/govkit/registry.toml`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-125
- **Made-by:** lease-dShippedRelease
- **Origin:** written
