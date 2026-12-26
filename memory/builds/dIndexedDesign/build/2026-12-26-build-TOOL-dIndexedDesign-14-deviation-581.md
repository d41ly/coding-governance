# TOOL-dIndexedDesign-14 deviation 581 — five pages that state the graded section are not in Files touched

**Serves:** deviation TOOL-dIndexedDesign-14

- **Departs from:** `TOOL-dIndexedDesign-14@rev-7` [§4 Files touched]
- **Hand-off:** spec-to-code
- **Before:** Files touched names help/experiments.md and tools/roles/README.md as the only pages
- **After:** tools/memory-tree/HYGIENE.template.md with its render memory/HYGIENE.md, tools/memory-tree/README.md, help/reuse.md and help/roles.md state the graded section, the new mode and the filled slot
- **Cause:** builder discovery
- **Reason:** Each said the section is not graded, or described the scout's classes or the spec writer's slot as they were before this unit, so each would have been stale at the commit
- **Evidence:** tools/memory-tree/tree_lib.py#check_reuse_scout
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dIndexedDesign under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dIndexedDesign-14
- **Made-by:** lease-dIndexedDesign
- **Origin:** written
