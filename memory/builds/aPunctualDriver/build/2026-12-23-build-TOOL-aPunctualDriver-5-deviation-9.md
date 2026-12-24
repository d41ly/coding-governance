# TOOL-aPunctualDriver-5 deviation 9 — the read of paths also lists a commit with no parent

**Serves:** deviation TOOL-aPunctualDriver-5

- **Departs from:** TOOL-aPunctualDriver-5@rev-1 [4. Design, The rule]
- **Hand-off:** spec-to-code
- **Before:** the read is `diff-tree --stdin -r -c --name-only --no-renames`
- **After:** the read also passes `--root`, and prints a path as it is, not escaped
- **Cause:** builder discovery
- **Reason:** without the flag a commit with no parent prints no path, so product work of an unrelated history merged into the branch would be left behind unseen, which S1 forbids
- **Evidence:** tools/unattended/unattended.sh#check_handoff_product; over a scratch repository with such a commit the read as written printed nothing for it, and the read as built named its file
- **Risk:** additive
- **Approver:** author, the gov-builder pass of aPunctualDriver under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aPunctualDriver-5
- **Made-by:** owner
- **Origin:** written
