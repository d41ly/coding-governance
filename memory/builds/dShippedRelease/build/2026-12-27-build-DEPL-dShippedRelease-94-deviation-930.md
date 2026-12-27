# DEPL-dShippedRelease-94 deviation 930 — the landing the lease is judged by is the newest one the landing records name

**Serves:** deviation DEPL-dShippedRelease-94

- **Departs from:** `DEPL-dShippedRelease-94@rev-4` [2 S1]
- **Hand-off:** spec-to-code
- **Before:** `test_late_records_lease(slug, root)` asks `test_carry_forward_landing`, and no commit is named for it.
- **After:** The commit is that of the newest landing record that reads and names the build, the one no other recorded landing contains, by `test_newest_carried`. Where two are newest each has to carry, and no record is no.
- **Cause:** builder discovery
- **Reason:** The landed `test_carry_forward_landing(slug, sha, root)` takes a commit and the lander knows the slug alone. The lease stands as the last landing left it, so an older one that deferred units does not open the lander for a build finished since.
- **Evidence:** `tools/loop/deploy_items.py#test_newest_carried`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-94
- **Made-by:** lease-dShippedRelease
- **Origin:** written
