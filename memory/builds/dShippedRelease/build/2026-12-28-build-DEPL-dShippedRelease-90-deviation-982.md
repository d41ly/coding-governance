# DEPL-dShippedRelease-90 deviation 982 — the term reads the tip where the pin reads it, and spawns no other kit

**Serves:** deviation DEPL-dShippedRelease-90

- **Departs from:** `DEPL-dShippedRelease-90@rev-4` [2 S1]
- **Hand-off:** spec-to-code
- **Before:** The base is read from read_landing_pin, a function of the review harness's kit.
- **After:** The base is landing_prior_tip of read_landing_outcome, in this module, which is the value read_landing_pin takes its base from through the outcome verb.
- **Cause:** builder discovery
- **Reason:** A kit imports no sibling, so read_landing_pin is a process that would call back into this module for the one value. DEPL-dShippedRelease-109 S3 mints a reader of that process.
- **Evidence:** `tools/loop/deploy_items.py#read_landing_outcome`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-90
- **Made-by:** lease-dShippedRelease
- **Origin:** written
