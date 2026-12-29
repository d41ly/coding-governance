# DEPL-dShippedRelease-26 deviation 1226 — the cut asks its owner about a red platform

**Serves:** deviation DEPL-dShippedRelease-26

- **Departs from:** `DEPL-dShippedRelease-26@rev-8` [2 S7]
- **Hand-off:** spec-to-code
- **Before:** `cmd_cut` runs `verify` and refuses as it exits.
- **After:** `run_cut` in `kit_release.py` does. A platform that reads `red` raises the item `kits-cut` with `decline` recommended, and one that is only unverified raises none.
- **Cause:** builder discovery
- **Reason:** The cut lives in that file. Under `every-landing` a red commit with no item would stop every later one, and a job still running would else be asked about at each landing.
- **Evidence:** `tools/govkit/kit_release.py#run_cut`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-26
- **Made-by:** lease-dShippedRelease
- **Origin:** written
