# DEPL-dShippedRelease-5 deviation 1070 — the close passes where no release can come and the policy lets that pass, as the item does

**Serves:** deviation DEPL-dShippedRelease-5

- **Departs from:** `DEPL-dShippedRelease-5@rev-6` [2 S1, S7]
- **Hand-off:** spec-to-code
- **Before:** S7 lets check_released hold only once the chain ends in verified or close-unreleased, while S1 passes the item under fallback-reported with nothing written on the chain.
- **After:** check_released asks derive_release_gap as the item does, so under fallback-reported the close passes with the same line, and under refuse it is held on it.
- **Cause:** builder discovery
- **Reason:** Held on the chain alone, a build that S1 passed would wait for an answer that nothing asks for.
- **Evidence:** `tools/loop/deploy_items.py#check_released`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-5
- **Made-by:** lease-dShippedRelease
- **Origin:** written
