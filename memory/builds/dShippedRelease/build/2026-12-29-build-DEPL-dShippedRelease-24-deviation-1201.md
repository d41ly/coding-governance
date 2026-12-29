# DEPL-dShippedRelease-24 deviation 1201 — the kits' own source tree reads its tracked fragments

**Serves:** deviation DEPL-dShippedRelease-24

- **Departs from:** `DEPL-dShippedRelease-24@rev-6` [2 Scope]
- **Hand-off:** spec-to-code
- **Before:** The population is the receipt's fragment rows, and the tracked fragments only where no receipt exists.
- **After:** A receipt whose `mode` is `source` reads as none, so the tracked fragments are the population there.
- **Cause:** builder discovery
- **Reason:** Gov keeps such a receipt, and its rows name the paths of an install. Read as the population it left the runtime kit's guards out of gov's own list.
- **Evidence:** `tools/settings-merge.py#read_guard_fragments`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-24
- **Made-by:** lease-dShippedRelease
- **Origin:** written
