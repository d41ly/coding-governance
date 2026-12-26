# DEPL-dShippedRelease-21 deviation 794 — the version rules S2 names moved before this unit built

**Serves:** deviation DEPL-dShippedRelease-21

- **Departs from:** `DEPL-dShippedRelease-21@rev-5` [S2]
- **Hand-off:** spec-to-code
- **Before:** S2 says `check-kit-versions.sh` alone reads the deployer's constant and that arm 5's rule passes over a not-installable entry
- **After:** that script is retired and arm 5 is gone; `govkit.py version` reads the constant, and its version line, its marker basis and its epoch each pass over a not-installable entry, whose own constant's marker is still held
- **Cause:** builder discovery
- **Reason:** DEPL-dShippedRelease-10 replaced both with one version check. Without the epoch half the deployer reads as an entry with no shipped source to date, a finding at every run and a refused mint
- **Evidence:** `tools/govkit/govkit.py#derive_epoch_state`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-21
- **Made-by:** lease-dShippedRelease
- **Origin:** written
