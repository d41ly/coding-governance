# DEPL-dShippedRelease-56 deviation 891 — every status line that names a moved ref reads as a lost race

**Serves:** deviation DEPL-dShippedRelease-56

- **Departs from:** `DEPL-dShippedRelease-56@rev-5` [4, Files touched]
- **Hand-off:** spec-to-code
- **Before:** No file of the governance ref writer is named, and a push refused by a remote whose ref moved is not spoken of.
- **After:** `write_gov_ref` in `tools/lib/gov-ref.sh`, its inlined copies and an arm of `tools/lib/resolve-python.test.sh`: a status line that names a moved or deleted ref answers lost, so the caller's retry runs. A lock file, a hook's refusal and a policy refusal stay refusals, and so does `(reference already exists)`.
- **Cause:** builder discovery
- **Reason:** The fix brief of 2026-12-27 sends this repair, DEPL-dShippedRelease-156, through this unit. A remote moved by its own update hook, under both ref stores, gave `(incorrect old value provided)` for a moved ref, `(reference does not exist)` for a deleted one and `(reference already exists)` for a created one. The same git gives that last wording to a lock file on an update too, so its text does not tell a lost create from a lock.
- **Evidence:** `tools/lib/gov-ref.sh#write_gov_ref`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-56
- **Made-by:** lease-dShippedRelease
- **Origin:** written
