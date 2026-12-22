# TOOL-dFurnishedOrders-3 deviation 691 — no kit version line moves in the pass

**Serves:** deviation TOOL-dFurnishedOrders-3

- **Departs from:** `TOOL-dFurnishedOrders-3@rev-4` [design]
- **Hand-off:** spec-to-code
- **Before:** The rollout moves the version lines of the runlog and roles kits, and the files list names the two libraries that hold them
- **After:** Neither library changed, so the kit epoch leg's finding on the two kits is the lander's to clear
- **Cause:** builder discovery
- **Reason:** The brief makes a kit version line the lander's to mint, and nothing else in the unit needs either library
- **Evidence:** `tools/runlog/runlog_lib.py#KIT_RUNLOG_VERSION`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-3
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
