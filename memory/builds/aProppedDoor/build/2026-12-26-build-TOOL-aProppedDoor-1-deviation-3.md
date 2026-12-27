# TOOL-aProppedDoor-1 deviation 3 — preflight prints the count of paths on a line of its own

**Serves:** deviation TOOL-aProppedDoor-1

- **Departs from:** `TOOL-aProppedDoor-1@rev-1` [§4 Which base, §5]
- **Hand-off:** spec-to-code
- **Before:** section 4 gives the one line preflight prints, with no count in it, and section 5 says the caller prints the count of paths.
- **After:** a line with the count of changed paths, and of those outside the folder, comes before the line that names the tip, and a fourth wording says that nothing was measured.
- **Cause:** builder discovery
- **Reason:** both sections hold only with two lines, and the line with the tip stays the one before the refusal, as AC6 asks.
- **Evidence:** `tools/unattended/unattended.sh#check_branch_carried`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of aProppedDoor under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aProppedDoor-1
- **Made-by:** lease-aProppedDoor
- **Origin:** written
