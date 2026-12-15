# TOOL-dFreeFlow-14 deviation 9 — arm 51's item-stricter row declares item.build.tstrict with the fixture's layer register moved aside, since the loop kit refuses its inputs otherwise

**Serves:** deviation TOOL-dFreeFlow-14

- **Departs from:** `TOOL-dFreeFlow-14@rev-2` [Design]
- **Hand-off:** spec-to-code
- **Before:** §4 M1 "Arm 51's rows": the fixture's loop definition gains `item.build.tstrict` for gov-builder, whose `inputs` declare `field.input.spec` and `field.brief.non-goals` with no `?`, rendered over the same brief.
- **After:** the row appends `item.build.tstrict` after the unresolved-optional row has rendered, and renders it with the fixture's `layers.toml` moved aside and restored after, since `loop_lib` refuses an item input that names no layer tag of the playbook kit's register wherever that register resolves, and that refusal fails every render over the loop file.
- **Cause:** builder discovery
- **Reason:** an item input is `<layer tag>:<what it reads>` under the loop grammar, so a `field.` input is declarable only where the layer register is absent; with it present the tstrict row and the tpass render beside it each exit 1 naming the layer tag, not the field.
- **Evidence:** `tools/loop/loop_lib.py`'s item-input check, `the item item.build.tstrict input 'field.input.spec' names no layer tag of the playbook kit's layers.toml`, printed by a scratch run of arm 51 with the item appended over the register.
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dFreeFlow under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFreeFlow-14
- **Made-by:** lease-dFreeFlow
