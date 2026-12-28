# TOOL-aNamedLanding-1 deviation 5 — the improve kit read the remote's HEAD by itself, and follows the ladder now

**Serves:** deviation TOOL-aNamedLanding-1

- **Departs from:** `TOOL-aNamedLanding-1@rev-2` [S2, S3, S6, Files touched]
- **Hand-off:** spec-to-code
- **Before:** the spec names no file of `tools/improve/`, a kit that main gained after the spec's base
- **After:** `tools/improve/prove.py` carries the `remote_ladder_py` block, and its `read_defaults` asks the ladder of each remote whose pointer is set, so a copy holds the declared branch beside the default one and points at the declared one. A refusal of the ladder is `prove.Refused`. `tools/improve/improve.py#derive_range` takes the branch from there. LANDING_ROWS counts the one line left, the kit's README says both, and the self-test gains one arm
- **Cause:** builder discovery
- **Reason:** both sites are direct reads of the pointer, which the gate of S6 refuses, and under a declaration the improvement step would measure from the fork off the default branch. In the improver's clone, which has no remote, the pointer is taken as it stands with the branches beside it at its commit, because the ladder follows one hop and reading the clone's tree would be a second
- **Evidence:** `tools/improve/selftest.py#check_declared_branch`, red 9 of 10 over the tree before this change and green after; `tools/improve/prove.py#read_defaults`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of TOOL-aNamedLanding-1 under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aNamedLanding-1
- **Made-by:** owner
- **Origin:** written
