# DEPL-dShippedRelease-133 deviation 1049 — a report of another tree reaches this one by a person's copy, since no landing precedes the disposal

**Serves:** deviation DEPL-dShippedRelease-133

- **Departs from:** `DEPL-dShippedRelease-133@rev-4` [5 risks]
- **Hand-off:** spec-to-code
- **Before:** Section 5 says that the report must reach this tree by the records landing before the disposal, and that S3's second line says so.
- **After:** The line says that the report is not in this tree. The help page tells the person to copy the file to the same path here and to run the command again, and the verb copies nothing.
- **Cause:** builder discovery
- **Reason:** The records landing carries the report after the disposal, so it cannot bring it here ahead of one. The copy by the verb is DEPL-dShippedRelease-144's.
- **Evidence:** `help/deploy.md#review-a-landing`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-133
- **Made-by:** lease-dShippedRelease
- **Origin:** written
