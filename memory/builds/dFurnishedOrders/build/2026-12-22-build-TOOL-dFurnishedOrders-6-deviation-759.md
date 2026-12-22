# TOOL-dFurnishedOrders-6 deviation 759 — the fragment declares its failure word

**Serves:** deviation TOOL-dFurnishedOrders-6

- **Departs from:** `TOOL-dFurnishedOrders-6@rev-5` [3. Non-goals]
- **Hand-off:** spec-to-code
- **Before:** The unit sets nothing about what a failed hook does; `runtime.hook-failure` owns it.
- **After:** The fragment declares `failure` as `open`, the fallback the dispatcher takes only where that key cannot be read.
- **Cause:** builder discovery
- **Reason:** The merger refuses a fragment with no `failure` field, and `open` is the word that matches the hook's own arm below the fail-closed version.
- **Evidence:** `tools/roles/answered-calls.fragment.json#failure`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-6
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
