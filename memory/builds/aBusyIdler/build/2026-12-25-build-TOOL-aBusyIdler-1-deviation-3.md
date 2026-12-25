# TOOL-aBusyIdler-1 deviation 3 — the pointer is longer than the spec counted, on a larger guide

**Serves:** deviation TOOL-aBusyIdler-1

- **Departs from:** `TOOL-aBusyIdler-1@rev-2` [4. Design, The pointer]
- **Hand-off:** spec-to-code
- **Before:** the pointer adds 237 bytes, to a guide of 30713 bytes on the branch that lands first (PINNED 2026-12-24)
- **After:** the pointer adds 238 bytes, its blank line included, to a guide of 31320 bytes, and the render holds 31558 bytes against the cap of 31744 (PINNED 2026-12-25)
- **Cause:** builder discovery
- **Reason:** the size was read before that branch and other work landed, and the count was one byte short; the wording is the one of section 4 and AC2 holds
- **Evidence:** `memory/guides/BUILD-METHOD.md`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of aBusyIdler under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aBusyIdler-1
- **Made-by:** owner
- **Origin:** written
