# DEPL-dShippedRelease-78 deviation 1287 — the driver's reader answers GATE_POST_MERGE, and the lander gains no verb

**Serves:** deviation DEPL-dShippedRelease-78

- **Departs from:** `DEPL-dShippedRelease-78@rev-15` [2 S36, 6 AC26]
- **Hand-off:** spec-to-code
- **Before:** `run_deploy_core` reads the key through a new verb of the lander, `push-main.sh --read-policy-key`.
- **After:** It reads the key at the landed commit through the driver's own copy of `read_policy_key`, as DEPL-dShippedRelease-13 left it. No verb is added.
- **Cause:** builder discovery
- **Reason:** The finding is that a parser in Python would be held by nothing. None exists: the four shell copies of `read_policy_key` are one text, read by hash in this pass, and a second road to one of them would be a second home.
- **Evidence:** `tools/loop/deploy_items.py#READ_POLICY_KEY_SH`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-78
- **Made-by:** lease-dShippedRelease
- **Origin:** written
