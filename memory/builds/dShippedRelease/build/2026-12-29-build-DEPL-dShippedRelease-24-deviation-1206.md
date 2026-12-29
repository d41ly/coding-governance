# DEPL-dShippedRelease-24 deviation 1206 — the offer mode says the guards were not read

**Serves:** deviation DEPL-dShippedRelease-24

- **Departs from:** `DEPL-dShippedRelease-24@rev-6` [2 Scope]
- **Hand-off:** spec-to-code
- **Before:** `print_guard_state` prints one line on any word other than `ok`.
- **After:** Under `update --offer` it starts nothing and says the guards were not read. Under `GOVKIT_RERENDER=0` it is not called.
- **Cause:** builder discovery
- **Reason:** DEPL-dShippedRelease-16 built that mode since: it starts no program of the target's, and its census reds a spawn that does not ask.
- **Evidence:** `tools/govkit/govkit.py#print_guard_state`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-24
- **Made-by:** lease-dShippedRelease
- **Origin:** written
