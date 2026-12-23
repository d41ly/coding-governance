# TOOL-dFurnishedOrders-30 deviation 852 — the kickoff manifest is re-stamped by this pass, not left to unit 37

**Serves:** deviation TOOL-dFurnishedOrders-30

- **Departs from:** `TOOL-dFurnishedOrders-30@rev-5` [4. Design]
- **Hand-off:** spec-to-code
- **Before:** The Files touched list names no kickoff manifest, and section 3 hands its re-stamp after the manifest-check.sh edit to TOOL-dFurnishedOrders-37
- **After:** The last-audit line of the manifest is re-stamped in this pass commit, its claims on the checker read again and none moved
- **Cause:** builder discovery
- **Reason:** The pre-commit ratchet refuses a commit staging a watched file with no re-stamp, so the hand-off cannot hold; the re-stamp of TOOL-dFurnishedOrders-37 still covers its own edits
- **Evidence:** `skills/session-kickoff/manifest-check.sh#check_card_map`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-30
- **Made-by:** owner
- **Origin:** written
