# TOOL-dGradedGrowth-10 deviation 10 — the quoting rows are 44 and the floor is 253

**Serves:** deviation TOOL-dGradedGrowth-10

- **Departs from:** `TOOL-dGradedGrowth-10@rev-1` [§2 S6]
- **Hand-off:** spec-to-code
- **Before:** quoting_cases gains thirty-one rows and FLOOR_ASSERTIONS rises from 209 to 240
- **After:** quoting_cases gains forty-four rows, the 31 of the spec unchanged and 13 more, and FLOOR_ASSERTIONS rises from 209 to 253
- **Cause:** builder discovery
- **Reason:** Each shape refused beyond the table has a row that can fail, as M2 asks, all but the `$$` glued to a `{` and the stray `esac`, which `TOOL-dGradedGrowth-17` covers. Two of the 13 hold rules of the `trap` reading that had none: a handler whose word opens unquoted, and one on a continued line.
- **Evidence:** `tools/gate-lint/sh_hygiene.py#FLOOR_ASSERTIONS`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dGradedGrowth under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dGradedGrowth-10
- **Made-by:** lease-dGradedGrowth
- **Origin:** written
