# DEPL-dShippedRelease-4 deviation 882 — a closed lease reads already closed whoever asks

**Serves:** deviation DEPL-dShippedRelease-4

- **Departs from:** `DEPL-dShippedRelease-4@rev-8` [2, S17]
- **Hand-off:** spec-to-code
- **Before:** S17 has `--unlease` print `already closed` over a `landed` tombstone, after the writer check.
- **After:** `run_unlease` prints it over a `landed` or a `withdrawn` lease before it judges the writer.
- **Cause:** builder discovery
- **Reason:** It writes nothing there. A second node that finishes a walk does not hold the lease the first one ended, so the writer check stopped it short of `deploy.close`.
- **Evidence:** `tools/unattended/unattended.sh#run_unlease`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-4
- **Made-by:** lease-dShippedRelease
- **Origin:** written
