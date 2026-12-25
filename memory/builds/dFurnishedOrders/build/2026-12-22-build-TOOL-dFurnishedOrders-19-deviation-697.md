# TOOL-dFurnishedOrders-19 deviation 697 — no kit version line moves in the pass

**Serves:** deviation TOOL-dFurnishedOrders-19

- **Departs from:** `TOOL-dFurnishedOrders-19@rev-3` [design]
- **Hand-off:** spec-to-code
- **Before:** The rollout moves `KIT_ROLES_VERSION` and the workflows kit's version line, and the files list names the review harness for that line alone
- **After:** Neither version line moves and the review harness is untouched, so the kit epoch leg's finding on the two kits is the lander's to clear
- **Cause:** builder discovery
- **Reason:** The brief makes a kit version line the lander's to mint
- **Evidence:** `tools/roles/roles_lib.py#KIT_ROLES_VERSION`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-19
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
