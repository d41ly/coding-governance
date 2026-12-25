# TOOL-aBusyIdler-1 deviation 5 — the pointer says untrailed, and its bytes are counted again

**Serves:** deviation TOOL-aBusyIdler-1

- **Departs from:** `TOOL-aBusyIdler-1@rev-3` [4. Design, The pointer, as M2 will state it]
- **Hand-off:** spec-to-code
- **Before:** the pointer reads: closes in a records commit; it adds 238 bytes, and the render holds 31558 (PINNED 2026-12-25)
- **After:** the pointer reads: closes in an untrailed records commit; it adds 249 bytes, its blank line included, and the render holds 31612 with the M6 edit, against the cap of 31744 (PINNED 2026-12-25)
- **Cause:** review finding
- **Reason:** item 1 of the closing review: five agent types carry M6 and not the pointer, and the pointer did not name the trailer
- **Evidence:** `tools/memory-tree/BUILD-METHOD.template.md`
- **Risk:** editorial
- **Approver:** author, the gov-builder fix pass of aBusyIdler under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aBusyIdler-1
- **Made-by:** owner
- **Origin:** written
