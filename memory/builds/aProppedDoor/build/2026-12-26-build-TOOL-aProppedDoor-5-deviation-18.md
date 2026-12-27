# TOOL-aProppedDoor-5 deviation 18 — four functions the inventory does not list, one of them to stay under the driver's refusal ceiling

**Serves:** deviation TOOL-aProppedDoor-5

- **Departs from:** `TOOL-aProppedDoor-5@rev-1` [§4 Inventory]
- **Hand-off:** spec-to-code
- **Before:** the inventory lists three shell functions.
- **After:** the driver also gains check_staged_work, derive_work_builds, resolve_landed_tip and read_records_root.
- **Cause:** builder discovery
- **Reason:** the hook and the push each say what a commit wrote before the one rule judges it, both need its builds and the landed tip, and the ceiling of 352 refusals (PINNED 2026-12-26) had no room for check 123 until the two sites of check 47 on a missing records root became one.
- **Evidence:** `tools/unattended/unattended.sh#check_staged_work`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of aProppedDoor under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aProppedDoor-5
- **Made-by:** lease-aProppedDoor
- **Origin:** written
