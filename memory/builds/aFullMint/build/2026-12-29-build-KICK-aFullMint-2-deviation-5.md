# KICK-aFullMint-2 deviation 5 — a merge is passed over by what its other parents changed, not by where the stamp stands

**Serves:** deviation KICK-aFullMint-2

- **Departs from:** `KICK-aFullMint-2@rev-2` [§4 The walk of check 5]
- **Hand-off:** spec-to-code
- **Before:** S2, §4 and AC4 pass over no merge against a parent that is a strict ancestor of the commit last-audit names.
- **After:** read_version_only_parent accepts a parent only where every other parent, since its one merge base with it, moved no watched path or version markers alone; the ancestry test is gone.
- **Cause:** builder discovery
- **Reason:** One commit of its own on the stale side, or a stamp bundled with the audited change, made the stale parent no strict ancestor of that commit, so a merge that dropped an audited change read green, which the goal forbids. The new test also holds the case the old one held.
- **Evidence:** `skills/session-kickoff/manifest-check.sh#read_version_only_parent`; finding 7 of the closing review, round 1; a probe over the checker before and after: three stale shapes exit 0 before and red after (DERIVED from the builder's probe)
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of aFullMint under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** KICK-aFullMint-2
- **Made-by:** lease-aFullMint
- **Origin:** written
