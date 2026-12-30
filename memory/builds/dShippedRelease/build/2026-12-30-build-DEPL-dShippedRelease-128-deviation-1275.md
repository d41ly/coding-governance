# DEPL-dShippedRelease-128 deviation 1275 — one kit and not two has a regenerate row and no outcome row, and the integrations kit is in the population

**Serves:** deviation DEPL-dShippedRelease-128

- **Departs from:** `DEPL-dShippedRelease-128@rev-7` [4 Evidence]
- **Hand-off:** spec-to-code
- **Before:** `review-harness` and `playbook-render` declare no `[[outcome]]` block, and the population is the list pinned at `04fefcde5c`.
- **After:** `playbook-render` declares one now, so `review-harness` is the one such kit, and `mint-no-outcome-kit` asserts it of that kit before it mints. The population holds `integrations` too, and `mint-descriptors` prints it.
- **Cause:** builder discovery
- **Reason:** The descriptors moved since the spec was grounded. The case names one kit, as S2 does, and would prove nothing once that kit gained a row.
- **Evidence:** tools/govkit/matrix.py#check_no_outcome_kit
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-128
- **Made-by:** lease-dShippedRelease
- **Origin:** written
