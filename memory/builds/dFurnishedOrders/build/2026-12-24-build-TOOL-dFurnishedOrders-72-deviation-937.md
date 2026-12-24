# TOOL-dFurnishedOrders-72 deviation 937 — the closing review promoted a unit for its driver findings

**Serves:** deviation TOOL-dFurnishedOrders-72

- **Departs from:** dFurnishedOrders [roster]
- **Hand-off:** design-to-spec
- **Before:** the roster as the closing diff review read it, with no unit for its items M1, M4 and M5
- **After:** the roster also carries `TOOL-dFurnishedOrders-72`, which closes the three
- **Cause:** review finding
- **Reason:** `doc.build-method#m4-the-spec-audit-owed-only-where-the-build-or-its-project-declares-it` promotes a confirmed finding at a review's exit: a held owner question was recorded again after each owner message, and two driver verbs escaped the free-text gate or had no arm
- **Evidence:** `memory/builds/dFurnishedOrders/reviews/2026-12-24-review-TOOL-dFurnishedOrders-1-closing-diff-review-round1.md`; the rescope add row for `TOOL-dFurnishedOrders-72` in `memory/builds/dFurnishedOrders/RUN.md`; its spec, `memory/builds/dFurnishedOrders/spec/2026-12-24-spec-TOOL-dFurnishedOrders-72.md`
- **Risk:** additive
- **Approver:** author, the main loop of the build run, under the chain's `author-recorded` value (`PLAY-dClosedLoop-4`)
- **Follow-through:** new unit TOOL-dFurnishedOrders-72
- **Caused-by:** TOOL-dFurnishedOrders-1
- **Made-by:** owner
- **Origin:** written
