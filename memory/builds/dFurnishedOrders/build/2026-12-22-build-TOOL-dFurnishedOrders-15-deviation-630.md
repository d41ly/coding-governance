# TOOL-dFurnishedOrders-15 deviation 630 — the tester's repository limit is enforced, so its never entry names the hook

**Serves:** deviation TOOL-dFurnishedOrders-15

- **Departs from:** `TOOL-dFurnishedOrders-15@rev-5` [design]
- **Hand-off:** spec-to-code
- **Before:** section 4 writes the never entry for a repository path as unenforced, since the role arm grades the spec and product classes alone.
- **After:** the entry names scratch-guard.js role arm as its enforcer, and the unenforced one is writing outside the scratch path the task names; the entry saying the tester holds no Write or Edit is gone.
- **Cause:** builder discovery
- **Reason:** the hook refuses a role whose writes is none on every repository path: probed writes to a spec, a product file and other paths were each refused, and one in the scratch folder was admitted.
- **Evidence:** `tools/hooks/scratch-guard.js#checkRoleClass`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-15
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
