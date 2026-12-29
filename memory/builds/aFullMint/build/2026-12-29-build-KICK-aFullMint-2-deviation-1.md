# KICK-aFullMint-2 deviation 1 — a merge is never passed over against a parent the stamp's commit already contains

**Serves:** deviation KICK-aFullMint-2

- **Departs from:** `KICK-aFullMint-2@rev-1` [§4 The walk of check 5]
- **Hand-off:** spec-to-code
- **Before:** S2 prints the first parent the commit is version-only against, and the walk goes on from it, which the spec calls git's own rule.
- **After:** read_version_only_parent skips a parent of a merge that is a strict ancestor of the last-audit commit, and one arm more, a merge back to files below the stamp, holds it red.
- **Cause:** builder discovery
- **Reason:** git's rule does not follow such a parent while another parent differs. Without the skip, a merge that keeps the files from before the stamp, with the versions raised, drops an audited change and reads green, where it is red today and the goal keeps any other change red.
- **Evidence:** `skills/session-kickoff/manifest-check.sh#read_version_only_parent`; the arm read exit 0 with the skip removed and exit 1 with it (DERIVED from the builder's probe)
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of aFullMint under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** KICK-aFullMint-2
- **Made-by:** lease-aFullMint
- **Origin:** written
