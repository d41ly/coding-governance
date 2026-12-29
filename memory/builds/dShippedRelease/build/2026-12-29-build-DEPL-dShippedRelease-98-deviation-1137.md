# DEPL-dShippedRelease-98 deviation 1137 — the table is the landed PUBLIC_REMOTE_PLANTS, extended, and no REMOTE_SHAPES stands beside it

**Serves:** deviation DEPL-dShippedRelease-98

- **Departs from:** `DEPL-dShippedRelease-98@rev-3` [2 S1, 4 Inventory and Supersedes, 6 AC1]
- **Hand-off:** spec-to-code
- **Before:** S1 mints REMOTE_SHAPES of eight rows in tools/govkit/selftest.py, and AC1 has the call read eight.
- **After:** PUBLIC_REMOTE_PLANTS gains a column, whether the address holds a credential, and the shapes it lacked. check_remote_shapes reads every row of it and returns a mapping from a row the ends part on to what each answered, empty when none does.
- **Cause:** builder discovery
- **Reason:** DEPL-dShippedRelease-63 and DEPL-dShippedRelease-96 landed the table after this spec was grounded, and all but one shape of S1 stood in it. A second table would be the drift this unit exists to end.
- **Evidence:** `tools/govkit/selftest.py#PUBLIC_REMOTE_PLANTS`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-98
- **Made-by:** lease-dShippedRelease
- **Origin:** written
