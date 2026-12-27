# DEPL-dShippedRelease-13 deviation 863 — the later stamp decides between the ref and the copy of a core verdict

**Serves:** deviation DEPL-dShippedRelease-13

- **Departs from:** `DEPL-dShippedRelease-13@rev-6` [2, S3]
- **Hand-off:** spec-to-code
- **Before:** S3 reads the ref, then the file, so the file answers only where the ref does not.
- **After:** `read_core_verdict` reads both. A verdict answers before a refusal, and the later `stamped` decides between two of one kind. The file alone still answers a dead fetch.
- **Cause:** builder discovery
- **Reason:** A second run whose ref write failed, or that was refused before the ref's writer was ready, leaves its verdict in the file alone. Read by the ref, the second refusal of S7 would never be seen and its owner item never raised. A refusal judged nothing, so it never stands before a verdict.
- **Evidence:** `tools/loop/deploy_items.py#read_core_verdict`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-13
- **Made-by:** lease-dShippedRelease
- **Origin:** written
