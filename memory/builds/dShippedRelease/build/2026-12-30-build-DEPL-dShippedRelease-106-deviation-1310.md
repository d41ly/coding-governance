# DEPL-dShippedRelease-106 deviation 1310 — the residue of the retired names holds five more files

**Serves:** deviation DEPL-dShippedRelease-106

- **Departs from:** `DEPL-dShippedRelease-106@rev-13` [2 S16 to S19, 4, 6 AC8]
- **Hand-off:** spec-to-code
- **Before:** The grep prints the files of section 4 alone.
- **After:** It prints also `help/kits.md`, which tells an adopter which legs left, `skills/session-kickoff/manifest-check.sh`, whose words are the markers and not the leg, `tools/govkit/selftest.py`, which holds that no retired leg is emitted, `memory/project/dead-path-waivers.txt`, the row that waives the retired file's name.
- **Cause:** builder discovery
- **Reason:** DEPL-dShippedRelease-10 and DEPL-dShippedRelease-66 wrote them after the spec was cut. Each says that the thing is gone.
- **Evidence:** `memory/project/ended-legs.txt`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-106
- **Made-by:** lease-dShippedRelease
- **Origin:** written
