# DEPL-dShippedRelease-113 deviation 1005 — the verb has a usage row and a place in the loop kit's README

**Serves:** deviation DEPL-dShippedRelease-113

- **Departs from:** `DEPL-dShippedRelease-113@rev-5` [4 Files touched]
- **Hand-off:** spec-to-code
- **Before:** Files touched names the module, its fixture, the verbs guide and the help page.
- **After:** The usage table of the govkit kit holds a row of the verb, whose fingerprint the help page anchors, and the README of the loop kit states what the writer refuses and what it does not check.
- **Cause:** builder discovery
- **Reason:** A command that a help page tells a person to run is graded against that table, and the README documents every other function of the disposal. No open unit holds either file.
- **Evidence:** `tools/loop/deploy_items.py#write_clean_record`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-113
- **Made-by:** lease-dShippedRelease
- **Origin:** written
