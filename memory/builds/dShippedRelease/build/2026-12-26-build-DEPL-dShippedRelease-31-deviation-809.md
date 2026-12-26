# DEPL-dShippedRelease-31 deviation 809 — the reader refuses a column off the register's list and a value that is no text

**Serves:** deviation DEPL-dShippedRelease-31

- **Departs from:** `DEPL-dShippedRelease-31@rev-5` [2 S2]
- **Hand-off:** spec-to-code
- **Before:** `read_adopter_rows` refuses a missing, repeated or brand-spelling `key`, empty `names`, a `grant` off the set and a `remote` carrying a credential
- **After:** it also refuses any column the register does not declare, and a `remote`, `branch` or `grant` that is not text
- **Cause:** builder discovery
- **Reason:** arm 10 refused a row still declaring `carried` while reading the file itself; reading through the reader would drop that refusal, and one rule over every undeclared column keeps it
- **Evidence:** `tools/govkit/govkit.py#check_adopter_rows`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-31
- **Made-by:** lease-dShippedRelease
- **Origin:** written
