# DEPL-dShippedRelease-19 deviation 1247 — the check reds whatever the plan would no longer import, and a leg whose argv changed

**Serves:** deviation DEPL-dShippedRelease-19

- **Departs from:** `DEPL-dShippedRelease-19@rev-8` [2 S7]
- **Hand-off:** spec-to-code
- **Before:** The check reds five cases: a step that matches a refuse pattern, a leg with no row, a row with no grant, a row no import ruling names and a row with no leg.
- **After:** It reds each row whose job the plan no longer reads import, for any of the plan's reasons, each refused header, each fault the point registry's own check finds, each imported leg with no row, and each row whose leg is missing or runs another argv.
- **Cause:** builder discovery
- **Reason:** The plan is the one reader of what may be imported. A second list of five cases beside it would miss a job that lost its tests or gained a write grant.
- **Evidence:** `tools/integrations/ci_import.py#check_import_registration`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-19
- **Made-by:** lease-dShippedRelease
- **Origin:** written
