# TOOL-aPunctualDriver-4 deviation 10 — the count line says DEFERRED where it read DEFERRED specs

**Serves:** deviation TOOL-aPunctualDriver-4

- **Departs from:** TOOL-aPunctualDriver-4@rev-1 [4. Design, The list at preflight]
- **Hand-off:** spec-to-code
- **Before:** the count line has one form, `none of <n> live spec(s) declares .governance/policy.toml`
- **After:** it has two; where no spec is live and the DEFERRED ones were read it prints `none of <n> DEFERRED spec(s), none being live, declares .governance/policy.toml`
- **Cause:** review finding
- **Reason:** deviation 7 reads the DEFERRED specs where none is live, and the one form then called them live
- **Evidence:** tools/unattended/unattended.sh#print_owner_writes; item L2 of `memory/builds/aPunctualDriver/reviews/2026-12-23-review-TOOL-aPunctualDriver-1-diff-review-round1.md`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of aPunctualDriver under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aPunctualDriver-4
- **Made-by:** owner
- **Origin:** written
