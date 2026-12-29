# TOOL-aNamedLanding-1 deviation 1 — a fourth reader took a local main after a ladder refusal, and stops too

**Serves:** deviation TOOL-aNamedLanding-1

- **Departs from:** `TOOL-aNamedLanding-1@rev-2` [S4, F2, Files touched]
- **Hand-off:** spec-to-code
- **Before:** three readers take a local `main` after a ladder refusal: the pre-commit hook, the run model and the playbook render
- **After:** `tools/memory-tree/routed_commits.py#resolve_landed_tip` is a fourth. After a declaration's refusal it answers no tip, with the refusal as its reason, and a set GOV_DEFAULT_BRANCH still names one. Its self-test gains one arm
- **Cause:** builder discovery
- **Reason:** its fallback names the local `main` as what has landed, which the declaration says is not the branch builds land on; the bug class invariant-held-on-one-admission-path asks for the refusal in every such reader
- **Evidence:** over a two-line declaration a direct call answers two empty strings and the refusal, and `refs/heads/main` with GOV_DEFAULT_BRANCH=main; `tools/memory-tree/routed_commits.py#resolve_landed_tip`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of TOOL-aNamedLanding-1 under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aNamedLanding-1
- **Made-by:** owner
- **Origin:** written
