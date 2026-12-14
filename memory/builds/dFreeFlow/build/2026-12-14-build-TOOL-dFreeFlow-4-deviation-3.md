# TOOL-dFreeFlow-4 deviation 3 — arm 42 is re-pointed to content too, beside the six arms section 7 names

**Serves:** deviation TOOL-dFreeFlow-4

- **Departs from:** `TOOL-dFreeFlow-4@rev-2` [Gates]
- **Hand-off:** spec-to-code
- **Before:** §7 names arms 34, 36, 37, 38, 40 and 48 of `tools/roles/adopt-roles.test.sh` as the existing arms whose subject is copied content, re-pointed to `content`.
- **After:** arm 42 commits `roles.handoff-inputs = "content"` in its fixture too, through the same `write_fixture_policy` helper the six arms call. (PINNED: the check_arm label)
- **Cause:** builder discovery
- **Reason:** S8's rule is every arm whose subject is copied content; half of arm 42's subject is the handed copy of its `input:prompt` file left out of the graded text, and under `reference` that block holds only the reference line, so the arm would pass with that half never exercised.
- **Evidence:** arm 42's header: "a clean second render is the handed copy not graded"; the reference render of AC1 hands `input:spec` as one fenced reference line and no line of the file.
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dFreeFlow under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFreeFlow-4
- **Made-by:** lease-dFreeFlow
