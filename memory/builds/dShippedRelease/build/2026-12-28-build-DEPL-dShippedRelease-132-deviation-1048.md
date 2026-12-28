# DEPL-dShippedRelease-132 deviation 1048 — the fold stood before this pass, which adds its arm and states the rule

**Serves:** deviation DEPL-dShippedRelease-132

- **Departs from:** `DEPL-dShippedRelease-132@rev-4` [2 S1, 4 Files touched, 5 user docs, 7]
- **Hand-off:** spec-to-code
- **Before:** This unit lands the fold in read_report_range, touches two Python files, owes no user doc and plants two openings.
- **After:** DEPL-dShippedRelease-109 landed the fold, so no line of the read moved. This pass adds the arm facts-range-fold, whose plants hold the quoted command, a cut at one end each, and a second range that shares one end, or that ends where this one starts. The docstrings and tools/workflows/README.md state the rule and what stays ambiguous.
- **Cause:** builder discovery
- **Reason:** The read was built with its own unit on 2026-12-28, after this spec was grounded. The kit README describes the key range and did not say that a second spelling is no second range.
- **Evidence:** `tools/workflows/README.md#read_report_range`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-132
- **Made-by:** lease-dShippedRelease
- **Origin:** written
