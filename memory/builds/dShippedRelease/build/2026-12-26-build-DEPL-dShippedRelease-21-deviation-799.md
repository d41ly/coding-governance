# DEPL-dShippedRelease-21 deviation 799 — selfcheck admits the pathless generated row here

**Serves:** deviation DEPL-dShippedRelease-21

- **Departs from:** `DEPL-dShippedRelease-21@rev-5` [S8]
- **Hand-off:** spec-to-code
- **Before:** S8 gives lib a `[[generated]]` row with no `path`, and AC3 has selfcheck exit 0 over it, while the repair of arm 6c that this needs is DEPL-dShippedRelease-78's
- **After:** arm 6c passes a pathless row of a not-installable entry that holds `write`, `check`, `stage` and `why`, and reds one that lacks any, with a planted arm for each half
- **Cause:** builder discovery
- **Reason:** arm 6c refuses every row with no `path`, so AC3 fails until it is changed, and that unit builds last
- **Evidence:** `tools/govkit/govkit.py#selfcheck`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-21
- **Made-by:** lease-dShippedRelease
- **Origin:** written
