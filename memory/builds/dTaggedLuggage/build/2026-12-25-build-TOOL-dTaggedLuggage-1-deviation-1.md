# TOOL-dTaggedLuggage-1 deviation 1 — Files touched omits the spec's own records table and the live view, which the pass moves

**Serves:** deviation TOOL-dTaggedLuggage-1

- **Departs from:** `TOOL-dTaggedLuggage-1@rev-1` [4. Design]
- **Hand-off:** spec-to-code
- **Before:** Files touched names the build README for the index generator's regions, and neither the spec file nor `memory/LIVE.md`.
- **After:** the pass also commits the re-rendered `gen:spec-records` region of the unit's own spec, which gains one row for the acceptance ledger and one for this record. No authored line of the spec moves. It commits `memory/LIVE.md` too, whose row for this build now counts one landed-unclosed unit.
- **Cause:** builder discovery
- **Reason:** the index generator writes each record a unit gains into that unit's spec as well as the build README, and counts a non-terminal unit whose id tracked product source names in the live view, so a commit that leaves either file out leaves a stale index.
- **Evidence:** memory/builds/dTaggedLuggage/spec/2026-12-25-spec-TOOL-dTaggedLuggage-1.md@04d2221c:178
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dTaggedLuggage under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dTaggedLuggage-1
- **Made-by:** owner
- **Origin:** written
