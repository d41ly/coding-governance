# TOOL-aProppedDoor-2 deviation 9 — five functions the inventory does not list, one of them to stay under the driver's refusal ceiling

**Serves:** deviation TOOL-aProppedDoor-2

- **Departs from:** `TOOL-aProppedDoor-2@rev-1` [§4 Inventory]
- **Hand-off:** spec-to-code
- **Before:** the inventory lists four shell functions and one Python function.
- **After:** the driver also gains write_opening_commit, read_worktree_tree, write_audit_opt_in, check_keepalive_id and check_run_markers.
- **Cause:** builder discovery
- **Reason:** REFUSAL_CEILINGS allows 352 refusals and the driver held 352 (PINNED 2026-12-26), so the two byte-identical sites of check 9 in the preflight became one helper to make room for check 122, and check 8 became a helper because two verbs ask it.
- **Evidence:** `tools/unattended/unattended.sh#check_run_markers`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of aProppedDoor under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aProppedDoor-2
- **Made-by:** lease-aProppedDoor
- **Origin:** written
