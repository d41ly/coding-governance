# DEPL-dShippedRelease-27 deviation 1029 — a squash names no none beside a unit

**Serves:** deviation DEPL-dShippedRelease-27

- **Departs from:** `DEPL-dShippedRelease-27@rev-7` [2]
- **Hand-off:** spec-to-code
- **Before:** S5 writes again every indented line whose key the trailer table registers, but the four of `GOV_KEYS`.
- **After:** A `Pass: none` is left out where another commit of the squash names a unit, and a value that git folded onto a second line is joined first. Each other line is written as S5 says.
- **Cause:** builder discovery
- **Reason:** One `none` takes every unit off a commit for the readers of `Pass:`, so a union that held it would lose the attribution that the goal keeps.
- **Evidence:** `tools/loop/deploy_items.py#derive_squash_union`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-27
- **Made-by:** lease-dShippedRelease
- **Origin:** written
