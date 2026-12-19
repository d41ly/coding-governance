# TOOL-dEarlyRed-13 deviation 20 — the dirty-at-A case reds only with the binding's clean-tree test removed beside the writer's

**Serves:** deviation TOOL-dEarlyRed-13

- **Departs from:** `TOOL-dEarlyRed-13@rev-1` [7. Gates]
- **Hand-off:** spec-to-code
- **Before:** §7's New arm line for the six 7c cases names their red break as the writer's clean-tree test removed, among others
- **After:** the dirty-at-A case is built as §4 states, and its red-first break at the close removes both the writer's clean-tree test in run-gates.sh and check_entry_bound's tree_clean comparison in attr_cache.py, since either one alone keeps the miss
- **Cause:** builder discovery
- **Reason:** a bar that started on a dirty tree writes tree_clean no into its own run record's header, so an entry it keeps with the writer's test gone is still refused by the binding; arm 7d's header tree_clean case grades the binding's half alone
- **Evidence:** tools/run-gates/attr_cache.py#check_entry_bound
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dEarlyRed under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dEarlyRed-13
- **Made-by:** lease-dEarlyRed
