# TOOL-aBusyIdler-2 deviation 2 — the case gains more than three things

**Serves:** deviation TOOL-aBusyIdler-2

- **Departs from:** `TOOL-aBusyIdler-2@rev-4` [4. Design, The case, the sentence "It gains three things, and its name stays"]
- **Hand-off:** spec-to-code
- **Before:** the case gains three things, all over the repository: the counts, the planted failure of the first id read, and the third key
- **After:** it also counts the clone's `cat-file blob` and `cat-file --batch-check` starts apart from the repository's, answers the clone's id reads with exit 0, reads a second key over the clone, and asserts two starts of each form there; its name stays
- **Cause:** review finding
- **Reason:** item M1 of the diff review, round 1: no committed test noticed an absent mirror being kept; the exit 0 is planted because git refuses the kit's path outside the clone with exit 128, and that failure alone kept the counts at two on a reader without the `!!doc` term
- **Evidence:** `tools/policy/check_policy.py`
- **Risk:** additive
- **Approver:** author, the gov-builder fix pass of aBusyIdler under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aBusyIdler-2
- **Made-by:** owner
- **Origin:** written
