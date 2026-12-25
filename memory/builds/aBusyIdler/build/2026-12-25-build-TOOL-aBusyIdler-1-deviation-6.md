# TOOL-aBusyIdler-1 deviation 6 — M6 is edited after all

**Serves:** deviation TOOL-aBusyIdler-1

- **Departs from:** `TOOL-aBusyIdler-1@rev-3` [4. Design, The pointer, as M2 will state it]
- **Hand-off:** spec-to-code
- **Before:** M6 needs no edit: its list of passes is closed, and this commit is not one
- **After:** the list of passes in M6 stays as it is, and its sentence on the two commits of a unit now excepts a unit with nothing left to build beside the fix passes
- **Cause:** review finding
- **Reason:** item 1 of the closing review: the sentence said that every unit takes a pass commit and closes in a `Pass: none` commit
- **Evidence:** `tools/memory-tree/BUILD-METHOD.template.md`
- **Risk:** additive
- **Approver:** author, the gov-builder fix pass of aBusyIdler under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aBusyIdler-1
- **Made-by:** owner
- **Origin:** written
