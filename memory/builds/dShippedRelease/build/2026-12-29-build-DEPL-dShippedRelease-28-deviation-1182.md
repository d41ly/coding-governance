# DEPL-dShippedRelease-28 deviation 1182 — a stage level is compared with its own workflow row, and one your policy already answers is not asked

**Serves:** deviation DEPL-dShippedRelease-28

- **Departs from:** `DEPL-dShippedRelease-28@rev-5` [4 The inputs]
- **Hand-off:** spec-to-code
- **Before:** A level of [effort.stages.*] is proposed where it differs from the declared effort of the role.
- **After:** It is proposed where it differs from the effort of its stage row, else of the role. A level whose key your policy already sets to another value is named and not proposed.
- **Cause:** builder discovery
- **Reason:** The seed gov ships has a stage level that equals its stage row and differs from the role, so every install would propose gov its own value. And an accept over a set key would undo the newer choice of the owner.
- **Evidence:** `tools/playbook/adopt_declarations.py#derive_house_proposals`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-28
- **Made-by:** lease-dShippedRelease
- **Origin:** written
