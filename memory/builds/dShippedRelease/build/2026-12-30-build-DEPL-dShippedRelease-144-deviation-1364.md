# DEPL-dShippedRelease-144 deviation 1364 — a record whose disposal did not end is taken away again

**Serves:** deviation DEPL-dShippedRelease-144

- **Departs from:** `DEPL-dShippedRelease-144@rev-7` [2 S10]
- **Hand-off:** spec-to-code
- **Before:** A disposal that raises takes the record this run wrote away; one that answers 2, since the write of the field failed, leaves it for the same command to take again.
- **After:** Any exit but 0 takes the record away as well, and the same command writes it again. It stays where the landing's review names it by then, or where nobody can read whether it does, so a field whose write was answered too late never points at no file.
- **Cause:** builder discovery
- **Reason:** The closing review's M1 asks for it: a refused disposal answers 2 and raises nothing, so the file a hostile landing record had steered stayed where it was written.
- **Evidence:** `tools/loop/deploy_items.py#write_landing_report`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-144
- **Made-by:** lease-dShippedRelease
- **Origin:** written
