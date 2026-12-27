# DEPL-dShippedRelease-55 deviation 950 — the walk ends at any release record, not at the floor alone

**Serves:** deviation DEPL-dShippedRelease-55

- **Departs from:** `DEPL-dShippedRelease-55@rev-6` [2, S2 and 4, How an outcome counts]
- **Hand-off:** spec-to-code
- **Before:** The walk stops at the newest verified commit alone, and a landing with no record above that floor is still lacked, one under a newer record of any other outcome included.
- **After:** The walk ends at the newest commit with a release record in the environment, whatever its outcome, as DEPL-dShippedRelease-15 left it. A landing with no record that lies between the verified commit and a newer record is passed over, for held, rolled-forward, rolled-back, halted and unverified alike. The two rules agree on verified and on an environment with no record.
- **Cause:** builder discovery
- **Reason:** The goal is that a re-tick promotes nothing older. After a rolled-forward the environment runs the newer commit, so the rule as written promotes an older one over it, and the design row calls every commit a pick passed over superseded. The case run over the rule as written picks the older landing for each of the five outcomes. DEPL-dShippedRelease-86 states the stop built here.
- **Evidence:** `tools/integrations/release.py#read_pick_candidate`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-55
- **Made-by:** lease-dShippedRelease
- **Origin:** written
