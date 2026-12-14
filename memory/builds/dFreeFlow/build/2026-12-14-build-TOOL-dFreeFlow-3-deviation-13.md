# TOOL-dFreeFlow-3 deviation 13 — the spec-writer role was not trimmed at the close bar; its budget was raised to the measured bytes

**Serves:** deviation TOOL-dFreeFlow-3

- **Departs from:** `TOOL-dFreeFlow-3@rev-3` [§5]
- **Hand-off:** spec-to-code
- **Before:** §5 risks says the role grows by about 300 bytes against its budget of 8660 (PINNED: memory/builds/dFreeFlow/spec/2026-12-14-spec-TOOL-dFreeFlow-3.md@c76758a0:344), and that a breach is trimmed at the close bar
- **After:** the static block was 8965 bytes at `71ac11eeb` and 9306 after unit 3 (PINNED: memory/builds/dFreeFlow/reviews/2026-12-14-review-TOOL-dFreeFlow-1-closing-diff-review-round1.md@286be885:89); nothing was trimmed, and TOOL-dFreeFlow-14 raised the budget to the measured bytes
- **Cause:** review finding
- **Reason:** the closing review's M3 found the role 646 bytes over its budget with no trim made; TOOL-dFreeFlow-14 resolved its fork F1 under principle.p18 by raising the budget rather than trimming, because gov-builder and gov-orienter sit at 0 and 1 bytes of headroom and a trim of the shared charter excerpt would red them (PINNED: memory/builds/dFreeFlow/reviews/2026-12-14-review-TOOL-dFreeFlow-1-closing-diff-review-round1.md@286be885:84)
- **Evidence:** TOOL-dFreeFlow-14's AC7: the rendered gov-spec-writer block measures 9306 bytes, equal to its new budget at 38121d2b9
- **Risk:** loosening
- **Approver:** author, the main loop of dFreeFlow under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFreeFlow-14
- **Made-by:** lease-dFreeFlow
