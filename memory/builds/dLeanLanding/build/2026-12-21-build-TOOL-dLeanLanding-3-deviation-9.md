# TOOL-dLeanLanding-3 deviation 9 — AC4's retry-order assertion also requires the exclusive retry to follow the ordinary leg's retry

**Serves:** deviation TOOL-dLeanLanding-3

- **Departs from:** `TOOL-dLeanLanding-3@rev-2` [6. Acceptance criteria]
- **Hand-off:** spec-to-code
- **Before:** AC4 asserts that the exclusive leg's .retry.leg row starts after every first attempt's end.
- **After:** The suite's AC4 assertion requires that row to start after every other attempt's end, the first attempts and the ordinary leg's tail retry alike, read from nanosecond .leg fields asserted nineteen digits each.
- **Cause:** builder discovery
- **Reason:** With the exclusive skip in run_tail_retry deleted, the exclusive retry is released in the tail only after both first attempts end, so the first-attempt bound alone stays green; bounding it by the ordinary leg's retry too is what turns AC4's own Red-when case, an exclusive leg's retry run in the tail, red.
- **Evidence:** `tools/run-gates/run-gates.sh#run_tail_retry`, and the closing diff review's H1 in memory/builds/dLeanLanding/reviews/2026-12-21-review-TOOL-dLeanLanding-1-diff-review-round1.md
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dLeanLanding under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dLeanLanding-3
- **Made-by:** lease-dLeanLanding
- **Origin:** written
