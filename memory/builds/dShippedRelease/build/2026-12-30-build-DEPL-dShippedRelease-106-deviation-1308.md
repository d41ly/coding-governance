# DEPL-dShippedRelease-106 deviation 1308 — a prior tip that does not derive is an exception of its own, not an exit 3

**Serves:** deviation DEPL-dShippedRelease-106

- **Departs from:** `DEPL-dShippedRelease-106@rev-13` [2 S13, S14]
- **Hand-off:** spec-to-code
- **Before:** `derive_landing_prior_tip` exits 3 where there is no merge, and exit 2 stays the fetch's.
- **After:** It is a function and no verb. It raises `PriorUnderived` there and where the merge names another tip, and any other ValueError is a read that failed. `carries` takes the first as its answer `- · prior underived` and refuses on the second. No such answer is written over a range that stands.
- **Cause:** builder discovery
- **Reason:** DEPL-dShippedRelease-52 left it with no command line, by its deviation 947, so an exit has nobody to read it.
- **Evidence:** `tools/loop/deploy_items.py#derive_landing_carries`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-106
- **Made-by:** lease-dShippedRelease
- **Origin:** written
