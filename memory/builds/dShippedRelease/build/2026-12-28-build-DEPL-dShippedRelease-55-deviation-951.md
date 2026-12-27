# DEPL-dShippedRelease-55 deviation 951 — the floor is the reader that stood, renamed

**Serves:** deviation DEPL-dShippedRelease-55

- **Departs from:** `DEPL-dShippedRelease-55@rev-6` [2, S1 and 4, Inventory]
- **Hand-off:** spec-to-code
- **Before:** derive_pick_floor is minted, and no tools/integrations/ exists to hold a reader of the newest verified commit.
- **After:** read_last_verified of DEPL-dShippedRelease-15 answered the same question for the rollback, so it is renamed derive_pick_floor and its one caller with it. The rollback reads the floor, and the walk does not need to.
- **Cause:** builder discovery
- **Reason:** A second function with the same body would be two answers to one question.
- **Evidence:** `tools/integrations/release.py#derive_pick_floor`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-55
- **Made-by:** lease-dShippedRelease
- **Origin:** written
