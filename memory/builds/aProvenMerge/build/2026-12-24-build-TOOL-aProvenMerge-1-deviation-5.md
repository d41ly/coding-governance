# TOOL-aProvenMerge-1 deviation 5 — the closing review adds nine rows to the suite, one of them for a rule with no criterion

**Serves:** deviation TOOL-aProvenMerge-1

- **Departs from:** TOOL-aProvenMerge-1@rev-1 [6. Gates]
- **Hand-off:** spec-to-code
- **Before:** eight new arms, F7s to F7z, `FLOOR_ASSERTIONS` up by eight, no arm for AC2, and no criterion for the sentence that a failed read refuses in every step
- **After:** nine more rows, F7aa to F7af, `FLOOR_ASSERTIONS` up by nine more; F7ad covers AC2 and F7af covers the failed reads, for which the spec still has no criterion
- **Cause:** review finding
- **Reason:** the review found five behaviours that no arm could turn red
- **Evidence:** memory/builds/aProvenMerge/reviews/2026-12-24-review-TOOL-aProvenMerge-1-diff-review-round1.md, H1 and M1 to M4; memory/builds/aProvenMerge/build/2026-12-24-build-TOOL-aProvenMerge-1-1-acceptance-ledger.md
- **Risk:** additive
- **Approver:** author, the gov-builder pass of aProvenMerge under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aProvenMerge-1
- **Made-by:** owner
- **Origin:** written
