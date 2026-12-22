# TOOL-dFurnishedOrders-6 deviation 768 — the fragment's failure word is taken where the policy key is unset

**Serves:** deviation TOOL-dFurnishedOrders-6

- **Departs from:** `TOOL-dFurnishedOrders-6@rev-6` [3. Non-goals]
- **Hand-off:** spec-to-code
- **Before:** The unit sets nothing about what a failed hook does; `runtime.hook-failure` owns it.
- **After:** The fragment declares `failure` as `open`, which the dispatcher takes wherever no source sets `runtime.hook-failure`; a key some source sets decides instead, and one that cannot be read is closed.
- **Cause:** review finding
- **Reason:** The fold of deviation 759 found its After reversed: it says the word is taken only where the key cannot be read.
- **Evidence:** `tools/runtime/dispatch.js#resolveFailureMode`
- **Risk:** additive
- **Approver:** author, the main loop of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-6
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
