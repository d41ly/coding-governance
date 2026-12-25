# TOOL-aBusyIdler-2 deviation 3 — the reader before the edit does not red the clone's two lines

**Serves:** deviation TOOL-aBusyIdler-2

- **Departs from:** `TOOL-aBusyIdler-2@rev-4` [6. Gates, the New arm line of `tools/policy/check_policy.py`]
- **Hand-off:** spec-to-code
- **Before:** the arm's red state is the reader before the edit, under which the new count lines of the extended case are WRONG
- **After:** that reader reds the four count lines over the repository and the kit's directory only; the two lines over the clone hold on it, since it keeps nothing, and their red state is a reader whose `whole` is `ids.status === 0`
- **Cause:** review finding
- **Reason:** the two lines added for item M1 of the diff review, round 1, watch for a kept failure and not for a repeated read, so only a reader that keeps an absent mirror turns them
- **Evidence:** `tools/policy/check_policy.py`
- **Risk:** additive
- **Approver:** author, the gov-builder fix pass of aBusyIdler under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aBusyIdler-2
- **Made-by:** owner
- **Origin:** written
