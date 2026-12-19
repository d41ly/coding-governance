# TOOL-dEarlyRed-5 deviation 11 — the age probe makes the R worktree on first need, since a cached INHERITED verdict made none

**Serves:** deviation TOOL-dEarlyRed-5

- **Departs from:** `TOOL-dEarlyRed-5@rev-1` [4. Design]
- **Hand-off:** spec-to-code
- **Before:** section 4 "The reader" says an INHERITED verdict from the cache sets A_LSET, A_RARGV, A_RSIG and A_RBOUND so the age probe runs unchanged
- **After:** derive_age no longer returns when ATTR_WT is empty; it calls add_attr_worktree, the helper the R run now shares, and an age that cannot get its worktree reads age unproven
- **Cause:** builder discovery
- **Reason:** derive_age returned at once when no R worktree existed, and a cache hit never makes one, so under GATE_INHERITED_RED_MAX_AGE an aged red the cache answered would carry no age and its ask would never escalate
- **Evidence:** tools/run-gates/run-gates.sh@4b3a3a20:5583
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dEarlyRed under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dEarlyRed-5
- **Made-by:** lease-dEarlyRed
