# DEPL-dShippedRelease-87 deviation 1232 — the refusal of a file with no marker is read under a declared table alone

**Serves:** deviation DEPL-dShippedRelease-87

- **Departs from:** `DEPL-dShippedRelease-87@rev-6` [6 AC2]
- **Hand-off:** spec-to-code
- **Before:** A run with a `gov-bar.yml` holding no marker exits 2, whether the project declares the table or not.
- **After:** It exits 2 where the table is declared, as the case `refusals` of DEPL-dShippedRelease-8 holds it. With no table `render` reads no destination, so it exits 3 and the bytes stay.
- **Cause:** builder discovery
- **Reason:** A project that asked for nothing has nothing to refuse. DEPL-dShippedRelease-89 and DEPL-dShippedRelease-125 S24 state what such a file reads there.
- **Evidence:** `tools/integrations/ci/ci_emit.py#write_workflow`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-87
- **Made-by:** lease-dShippedRelease
- **Origin:** written
