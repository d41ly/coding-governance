# DEPL-dShippedRelease-13 deviation 862 — a refused --publish leaves the record it was asked to publish

**Serves:** deviation DEPL-dShippedRelease-13

- **Departs from:** `DEPL-dShippedRelease-13@rev-6` [2, S1 and S2]
- **Hand-off:** spec-to-code
- **Before:** S1 has every exit of the post-merge script that has resolved the sha write the record, REFUSED among them.
- **After:** `write_refusal` writes both records for a bar and neither under `--publish`, and `--publish` leaves the last-verdict file to the last bar.
- **Cause:** builder discovery
- **Reason:** A refused publication judged nothing. A REFUSED written there would replace the verdict it was asked to publish.
- **Evidence:** `tools/run-gates/post-merge.sh#write_refusal`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-13
- **Made-by:** lease-dShippedRelease
- **Origin:** written
