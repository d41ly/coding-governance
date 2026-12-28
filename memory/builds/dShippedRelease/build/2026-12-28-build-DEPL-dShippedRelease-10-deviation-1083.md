# DEPL-dShippedRelease-10 deviation 1083 — a step names the kit it needs by main's landed key, and one predicate answers for both rules

**Serves:** deviation DEPL-dShippedRelease-10

- **Departs from:** `DEPL-dShippedRelease-10@rev-10` [4, Inventory and Migration]
- **Hand-off:** spec-to-code
- **Before:** a row's optional `needs-kits` lists the kits a step needs beside its own, and `derive_unclaimed_steps` answers the ids a target passes over.
- **After:** a row's optional `needs-kit` names one kit more, and `test_step_owed` answers for one row: owed where the claims hold the entry whose descriptor declares it and that kit; every row is owed over gov's own source receipt and over a receipt with no `kits` list.
- **Cause:** builder discovery
- **Reason:** main landed the same rule as TOOL-aSkippedRung-1 under the key `needs-kit` while this build ran, so the landed key and predicate stand and this unit's own-entry rule, its running-update claims and its one printed line join them, at the merge `31f432ffd3`.
- **Evidence:** `tools/govkit/upgrade_steps.py#test_step_owed`
- **Risk:** additive
- **Approver:** author, the main loop of dShippedRelease under build.divergence proceed-recorded, at the merge of main
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-10
- **Made-by:** lease-dShippedRelease
- **Origin:** written
