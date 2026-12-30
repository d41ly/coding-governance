# DEPL-dShippedRelease-125 deviation 1406 — a landing vouches for the two texts it files, and for no other

**Serves:** deviation DEPL-dShippedRelease-125

- **Departs from:** `DEPL-dShippedRelease-13@rev-8` [2 S12]
- **Hand-off:** spec-to-code
- **Before:** A landing receipt ratifies where the build has its mandate on the default branch and the landing record of its sha names the build, whatever the text filed under it says.
- **After:** The whole text is `default-branch-red <sha>` or `landing-review <sha> <finding id>` of the sha of the receipt, asked at the filing and at the read, and a finding is a confirmed one of the disposed review of that landing by the new verb `confirmed-finding`, asked at the read alone.
- **Cause:** builder discovery
- **Reason:** The closing review's H2: any session could file words of its own under a landed build and have them ratified as the owner's request.
- **Evidence:** `tools/runtime/intake.py#check_landing_ratifies`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-125
- **Made-by:** lease-dShippedRelease
- **Origin:** written
