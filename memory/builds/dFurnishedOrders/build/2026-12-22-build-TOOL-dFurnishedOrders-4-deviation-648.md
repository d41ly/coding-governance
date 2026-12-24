# TOOL-dFurnishedOrders-4 deviation 648 — the kickoff manifest is re-stamped with the method's edit

**Serves:** deviation TOOL-dFurnishedOrders-4

- **Departs from:** `TOOL-dFurnishedOrders-4@rev-3` [scope]
- **Hand-off:** spec-to-code
- **Before:** Files touched lists the build method and its render and names no kickoff manifest
- **After:** The kickoff manifest's last-audit is re-stamped in the pass commit, its lookup commands over the entrypoints and over a diff read again and unchanged, and the file joins the write set
- **Cause:** builder discovery
- **Reason:** The manifest watches the build method, and its staged check refuses a commit that moves a watched file with no re-stamp
- **Evidence:** `doc.build-method#m5-recall-and-reuse`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-4
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
