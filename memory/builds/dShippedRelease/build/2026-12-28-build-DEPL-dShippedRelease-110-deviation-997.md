# DEPL-dShippedRelease-110 deviation 997 — the refused disposal's new line is on the help page and in the kit's README

**Serves:** deviation DEPL-dShippedRelease-110

- **Departs from:** `DEPL-dShippedRelease-110@rev-4` [4 Files touched, 5 user docs]
- **Hand-off:** spec-to-code
- **Before:** Files touched names the module and its fixture alone, and no surface a reader of the help meets changes.
- **After:** help/deploy.md states the line a refused report prints and its two words, and the loop kit's README does too.
- **Cause:** builder discovery
- **Reason:** The page already tells the reader which reports are refused and how to repair each, and the line is what that reader now sees. The declared write set holds both files.
- **Evidence:** `tools/loop/deploy_items.py#run_review_disposal`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-110
- **Made-by:** lease-dShippedRelease
- **Origin:** written
