# DEPL-dShippedRelease-27 deviation 1032 — a publication refuses a parameter named as a credential is

**Serves:** deviation DEPL-dShippedRelease-27

- **Departs from:** `DEPL-dShippedRelease-27@rev-7` [2]
- **Hand-off:** spec-to-code
- **Before:** S3 refuses an address that is not `https` or that holds a userinfo part.
- **After:** It also refuses an address with a query or fragment parameter named as a credential is, such as `token` or `sig`, and never repeats a refused address. The help page says that the whole address is published.
- **Cause:** builder discovery
- **Reason:** The record is public, and a signed link carries its credential in such a parameter.
- **Evidence:** `tools/loop/deploy_items.py#check_publication`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-27
- **Made-by:** lease-dShippedRelease
- **Origin:** written
