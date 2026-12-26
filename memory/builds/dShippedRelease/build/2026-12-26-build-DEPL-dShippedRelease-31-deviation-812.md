# DEPL-dShippedRelease-31 deviation 812 — the kickoff manifest is re-stamped with the conf it watches

**Serves:** deviation DEPL-dShippedRelease-31

- **Departs from:** `DEPL-dShippedRelease-31@rev-5` [4 Files touched]
- **Hand-off:** spec-to-code
- **Before:** Files touched names `.unattended.conf` and no kickoff manifest
- **After:** `memory/guides/SESSION-KICKOFF.md` carries a new `last-audit` stamp and no other change
- **Cause:** builder discovery
- **Reason:** the manifest watches `.unattended.conf`, and the commit hook refuses a watched file staged without the re-stamp; the change there is two comments, which no claim of the manifest reads
- **Evidence:** `skills/session-kickoff/manifest-check.sh`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-31
- **Made-by:** lease-dShippedRelease
- **Origin:** written
