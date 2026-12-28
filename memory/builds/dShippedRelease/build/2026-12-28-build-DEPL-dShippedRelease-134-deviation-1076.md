# DEPL-dShippedRelease-134 deviation 1076 — the line names what clears it, and the tick exits 2

**Serves:** deviation DEPL-dShippedRelease-134

- **Departs from:** `DEPL-dShippedRelease-134@rev-4` [2 S3 and 5, user docs]
- **Hand-off:** spec-to-code
- **Before:** The tick prints nothing, dead probe, the first eight digits and off this clone's line, and the page says that a pull clears it.
- **After:** The line goes on with what this clone's line is, the default branch as the remote has it now, how many more such releases there are, and the two acts that clear it: put the commit back on the branch, or delete the ref it names from the remote. The tick exits 2, as every dead read does. The page and the kit's README say so, and that no pull is needed.
- **Cause:** builder discovery
- **Reason:** The record is written once and no tick deletes it, so a line with no act on it would hold the environment for ever. A pull changes nothing, since the line is the remote's.
- **Evidence:** `tools/integrations/release.py#check_releases_placed`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-134
- **Made-by:** lease-dShippedRelease
- **Origin:** written
