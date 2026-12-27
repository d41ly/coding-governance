# TOOL-aLeanOrder-1 deviation 3 — the spec revised for closing review round 3's fixes

**Serves:** deviation TOOL-aLeanOrder-1

- **Departs from:** TOOL-aLeanOrder-1@rev-3
- **Hand-off:** spec-revised
- **Before:** every caller of `owner-question` is said to get the run's start, and the owner fixture of the runtime kit is not named.
- **After:** the builder's and the spec writer's role texts name `--build` (S6, AC13), and the owner fixture is restaged for the run's window (AC14).
- **Cause:** review finding
- **Reason:** the review showed that two role texts got no window, and that the fixture still expected the old answer.
- **Evidence:** `memory/builds/aLeanOrder/reviews/2026-12-27-review-TOOL-aLeanOrder-1-diff-review-round3.md`, and the rev-4 line of the spec's §9, at commit 0e3ad3a2.
- **Risk:** additive
- **Approver:** spec writer, the gov-spec-writer pass that amended the spec from `memory/builds/aLeanOrder/prompts/2026-12-27-prompt-TOOL-aLeanOrder-1-10-fix-brief.md`
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aLeanOrder-1
- **Made-by:** lease-aLeanOrder
- **Origin:** written
