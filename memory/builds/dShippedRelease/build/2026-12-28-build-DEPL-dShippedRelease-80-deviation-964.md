# DEPL-dShippedRelease-80 deviation 964 — the help page names the refused record and the dead probe where it tells what the review step prints

**Serves:** deviation DEPL-dShippedRelease-80

- **Departs from:** `DEPL-dShippedRelease-80@rev-6` [5 user docs]
- **Hand-off:** spec-to-code
- **Before:** The user docs row reads N/A, no surface a reader of `help/` meets changes.
- **After:** The table of what `--deploy review` prints gains a row for `refused`, exit 1, and one for `dead probe`, exit 2. It named `absent` alone.
- **Cause:** builder discovery
- **Reason:** S3 states three answers that stop the verb, and a reader who met one of the other two found it nowhere in that table.
- **Evidence:** `help/deploy.md#review-a-landing`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-80
- **Made-by:** lease-dShippedRelease
- **Origin:** written
