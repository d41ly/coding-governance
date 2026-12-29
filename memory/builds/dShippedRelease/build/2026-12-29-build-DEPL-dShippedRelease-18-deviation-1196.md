# DEPL-dShippedRelease-18 deviation 1196 — the refusal lives in kit_release.py

**Serves:** deviation DEPL-dShippedRelease-18

- **Departs from:** `DEPL-dShippedRelease-18@rev-4` [2 Scope S4, 4 Files touched]
- **Hand-off:** spec-to-code
- **Before:** cmd_cut of govkit.py calls read_gov_first, and the files touched name no other program of the cut.
- **After:** run_cut of kit_release.py calls it, which is where cmd_cut hands every cut and where the landed refusals are. help/releases.md, the page of the cut, says it too.
- **Cause:** builder discovery
- **Reason:** DEPL-dShippedRelease-3 built cmd_cut as one call of that module, so a refusal in govkit.py would miss the cuts that the cadence makes.
- **Evidence:** `tools/govkit/kit_release.py#run_cut`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-18
- **Made-by:** lease-dShippedRelease
- **Origin:** written
