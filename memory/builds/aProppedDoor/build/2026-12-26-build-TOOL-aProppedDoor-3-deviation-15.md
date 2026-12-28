# TOOL-aProppedDoor-3 deviation 15 — ten functions the inventory does not list

**Serves:** deviation TOOL-aProppedDoor-3

- **Departs from:** `TOOL-aProppedDoor-3@rev-1` [§4 Inventory]
- **Hand-off:** spec-to-code
- **Before:** the inventory lists two shell functions, three Python functions and two of JavaScript.
- **After:** the driver also gains resolve_runtime_tool, print_confirm_lines, write_branch_push and write_opening_stage, lifecycle.py read_held_tags and print_attendance, breakpoints.py read_confirmation, and the suites write_owner_record, check_driver_ran and write_landing_fixture.
- **Cause:** builder discovery
- **Reason:** the push and the commit of an opening are each made twice now, the runtime kit's path is needed as well as its output, and the breakpoints judge a confirmation by git ancestry, which the runtime kit does not read.
- **Evidence:** `tools/unattended/unattended.sh#resolve_runtime_tool`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of aProppedDoor under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aProppedDoor-3
- **Made-by:** lease-aProppedDoor
- **Origin:** written
