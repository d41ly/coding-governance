# TOOL-dGradedGrowth-17 deviation 16 — quoting_cases gains one hundred and forty-nine rows and the floor is 404

**Serves:** deviation TOOL-dGradedGrowth-17

- **Departs from:** `TOOL-dGradedGrowth-17@rev-1` [§7 Gates]
- **Hand-off:** spec-to-code
- **Before:** one hundred and twenty-one rows, 41 of them red on the code as it stands, and FLOOR_ASSERTIONS at 376
- **After:** the one hundred and twenty-one rows of the spec, one with its value changed, and 28 more; 62 of the 149 are red on the code as it stands, 42 from the spec and 20 added; FLOOR_ASSERTIONS is 404, which is 253 and one hundred and forty-nine rows and two arms
- **Cause:** builder discovery
- **Reason:** Each refusal and condition this pass adds needs a row, or the arm over the cuts names it as silent.
- **Evidence:** `tools/gate-lint/sh_hygiene.py#FLOOR_ASSERTIONS`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dGradedGrowth under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dGradedGrowth-17
- **Made-by:** lease-dGradedGrowth
- **Origin:** written
