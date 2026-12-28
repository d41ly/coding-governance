# DEPL-dShippedRelease-134 deviation 1077 — a release record whose git log failed is asked for again, and says what git said

**Serves:** deviation DEPL-dShippedRelease-134

- **Departs from:** `DEPL-dShippedRelease-134@rev-4` [2 and 3]
- **Hand-off:** spec-to-code
- **Before:** The spec says nothing of the read of one record's text, which answers any failed git log as a commit that is not here.
- **After:** read_record asks read_record_message, the one DEPL-dShippedRelease-136 made for the landing record, up to twice. One failure is read by the next try. Two are a dead probe with git's exit and its last line. The states and the exits are as they were.
- **Cause:** builder discovery
- **Reason:** It is the fault of the ask DEPL-dShippedRelease-165 on the release record's own path, and the unit's brief asks for it in this pass.
- **Evidence:** `tools/integrations/release.py#read_record`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-134
- **Made-by:** lease-dShippedRelease
- **Origin:** written
