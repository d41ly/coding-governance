# TOOL-dSettledFork-3 deviation 2 — the commit's tree is read with its case kept, not as checkOriented folds it

**Serves:** deviation TOOL-dSettledFork-3

- **Departs from:** `TOOL-dSettledFork-3@rev-1` [4. Design, Judging a commit]
- **Hand-off:** spec-to-code
- **Before:** the tree the commit resolves to is read by extractCommitTarget as checkOriented reads it, which folds every path to lower case first
- **After:** extractCommitTarget's directories are resolved against the payload cwd through buildNativePath, case kept, and only the two toplevels are compared folded
- **Cause:** builder discovery
- **Reason:** checkOriented admits with a witness where the folded path does not exist; this check refuses there, so on a case-sensitive host the fold would refuse every commit
- **Evidence:** tools/hooks/scratch-guard.js#scanCommitShape
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dSettledFork under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dSettledFork-3
- **Made-by:** lease-dSettledFork
- **Origin:** written
