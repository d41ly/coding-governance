# DEPL-dShippedRelease-52 deviation 946 — the derived tip reads the nearest merge the lander prepared, not the nearest merge of any kind

**Serves:** deviation DEPL-dShippedRelease-52

- **Departs from:** `DEPL-dShippedRelease-52@rev-5` [2, S1]
- **Hand-off:** spec-to-code
- **Before:** T is the nearest merge on the first-parent line of the SHA, whatever made it, and the value is its first parent.
- **After:** T is the nearest such merge whose subject is the one the lander writes, naming the tip it was made on, and that tip has to be T's own first parent. Any other merge is passed over, and one that names another tip is refused.
- **Cause:** builder discovery
- **Reason:** A close that is itself a merge, and the attended landing's own reconcile, have a commit of the build as their first parent, so the plain rule answers a tip inside the landing and says nothing. The lander's subject proves the tip, and what is passed over only makes the range wider.
- **Evidence:** `tools/push-main.sh#write_prepared_merge`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-52
- **Made-by:** lease-dShippedRelease
- **Origin:** written
