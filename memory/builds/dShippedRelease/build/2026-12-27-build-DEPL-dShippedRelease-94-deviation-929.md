# DEPL-dShippedRelease-94 deviation 929 — a refusal lets records by on a cause it knows, and a lease that reads unknown lets nothing by

**Serves:** deviation DEPL-dShippedRelease-94

- **Departs from:** `DEPL-dShippedRelease-94@rev-4` [2 S1, 4]
- **Hand-off:** spec-to-code
- **Before:** S1 admits a `lease refused —` line of any cause but `offline`.
- **After:** It admits the causes `live-holder`, `tombstone` and `offered`, the ones the landed fence prints without `--after`, and no other. A build lease `--claims` reads `unknown` admits nothing either.
- **Cause:** builder discovery
- **Reason:** A cause that a later fence adds would else open the lander by default. The fence reads a malformed lease as `live-holder`, which is a lease nobody could read, the red state of AC2.
- **Evidence:** `tools/loop/deploy_items.py#derive_fence_cause`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-94
- **Made-by:** lease-dShippedRelease
- **Origin:** written
