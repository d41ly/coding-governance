# DEPL-dShippedRelease-74 deviation 1221 — the install the cases drive ships this kit alone

**Serves:** deviation DEPL-dShippedRelease-74

- **Departs from:** `DEPL-dShippedRelease-74@rev-7` [6 AC1]
- **Hand-off:** spec-to-code
- **Before:** The case runs `apply` with the integrations kit.
- **After:** The case runs the deployer's own `apply` over a scratch source that holds a copy of this kit whose descriptor requires no other. In a tree with no deployer the case says that it drove nothing.
- **Cause:** builder discovery
- **Reason:** Each kit it requires asks a project for answers of its own, so no scratch install of them all ends at exit 0, and none has a part in the render. The deployer is installed in no project.
- **Evidence:** `tools/integrations/ci/ci_emit.py#write_source`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-74
- **Made-by:** lease-dShippedRelease
- **Origin:** written
